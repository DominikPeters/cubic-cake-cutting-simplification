// Exact arithmetic checks for the proposed high-rank replacement.
// Run with node proposals/copies/check.mjs. No imports or random seed from the host.
function check(ok, message) {
  if (!ok) throw new Error(message)
}
let seed = 12597
function pick(n) {
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0
  return seed % n
}
const abs = x => x < 0n ? -x : x
const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0n)
const counts = { choices: 0, payments: 0, pairs: 0, fractional: 0,
                 exceptional: 0, bothSigns: 0, nonadjacent: 0, tiesAvoided: 0 }

function alternatives(S, A, m, theta) {
  const L = S[0].length - 1
  const all = S.map((_, i) => i)
  const good = all.filter(i => S[i].every((x, t) => t === L || x <= A*S[i][t+1]))
  check(S.every(row => row[L] <= theta), "last units")
  const coeff = Array.from({length:L+1}, () => Array(L+1).fill(0n))
  for (let t = 0; t < L; t++) {
    let active = good.slice()
    const y = S.map(s => s[t])
    for (let u = t+1; u <= L; u++) {
      check(active.every(i => abs(y[i]) <= S[i][u-1]+theta), "carry bound")
      let lastLow = []
      let found = false
      for (let q = -A; q <= A; q++) {
        const hi = active.filter(i => y[i]-q*S[i][u] > theta)
        const lo = active.filter(i => y[i]-q*S[i][u] < -theta)
        if (hi.length >= m && lo.length >= m) {
          const z = coeff[t].map(x => -x)
          z[t] = 1n
          z[u] = -q
          const scores = S.map(x => dot(x,z))
          check(scores.filter(x => x > theta).length >= m &&
                scores.filter(x => x < -theta).length >= m, "witness signs")
          check(z.every(x => abs(x) <= A), "choice fits")
          return {z}
        }
        if (hi.length < m) {
          coeff[t][u] = q
          active = active.filter(i => !hi.includes(i) && !lastLow.includes(i))
          for (const i of active) y[i] -= q*S[i][u]
          check(active.every(i => -theta-S[i][u] <= y[i] && y[i] <= theta),
                "adjacent integers bracket the surviving rows")
          found = true
          break
        }
        lastLow = lo
      }
      check(found, "a feasible coefficient exists")
    }
    const errors = S.map(s => s[t]-dot(s,coeff[t]))
    check(errors.filter(x => abs(x)>2n*theta).length <=
          S.length-good.length+2*(m-1)*(L-t), "exceptions per level")
    check(active.every(i => errors[i] === y[i] && abs(y[i]) <= 2n*theta), "residual")
    if (coeff[t].slice(t+2).some(x => x !== 0n)) counts.nonadjacent++
  }
  return {coeff}
}

function pay(S, coeff, A, theta) {
  const L = coeff.length-1
  const D = 100n*BigInt(L+1)*A
  const scale = 37n
  const prices = S.map(() => BigInt(pick(Number(scale))))
  const errors = S.map(s => s.map((v,t) => v-dot(s,coeff[t])))
  let plus = false, minus = false
  const paid = S.map((row, i) => {
    const q = row.map(() => 0n)
    q[0] = -prices[i]
    const d = [], n = []
    for (let t=0; t<=L; t++) {
      const e = errors[i][t]
      if (abs(e) > 2n*theta) {
        d[t] = e > 0n ? scale : -scale
        plus ||= e > 0n
        minus ||= e < 0n
        counts.exceptional++
      } else {
        const t0 = ((q[t]%scale)+scale)%scale
        d[t] = t0*2n>scale ? scale-t0 : -t0
        check((q[t]+d[t])%scale === 0n && 2n*abs(d[t]) <= scale, "whole copy")
      }
      n[t] = (D/3n)*scale+q[t]+d[t]
      if (n[t]%scale) counts.fractional++
      check(0n <= n[t] && 2n*n[t] <= D*scale, "supply")
      for (let u=t+1; u<=L; u++) q[u] -= d[t]*coeff[t][u]
    }
    return {n,d}
  })
  if (plus && minus) counts.bothSigns++
  S.forEach((row, i) => {
    const base = (D/3n)*scale*row.reduce((s,v)=>s+v,0n)
    const adjusted = paid.map(({n,d},j) => {
      const val = dot(row,n)+prices[j]*row[0]
      check(val === base+dot(errors[i],d), "price identity for arbitrary observer")
      return val
    })
    adjusted.forEach((v,j) => {
      check(adjusted[i]+4n*BigInt(L+1)*scale*theta >= v, "corrected envy bound")
      errors[i].forEach((e,t) => {
        if (abs(e) > 2n*theta) check((paid[i].d[t]-paid[j].d[t])*e >= 0n,
                                      "extreme protects exceptional row")
      })
      counts.pairs++
    })
  })
  counts.payments++
}

// These small numerical instances check the algebra, not the asymptotic cutoff.
for (let h = 0; h < 400; h++) {
  const theta = 5n, A = 10n, m = 3
  const popular = [394n, 113n, 38n, 12n, 4n]
  const S = Array.from({length:20}, (_,i) => {
    if (i === 0) return [3000n, 40n, 10n, 4n, 1n]
    if (i === 1) return [11n, 500n, 15n, 5n, 1n]
    if (h%2 === 0) return popular.map(x => x+BigInt(pick(2)))
    const v = [BigInt(1+pick(5))]
    for (let j=0; j<4; j++) v.unshift(v[0]*BigInt(1+pick(9)))
    return v
  })
  const result = alternatives(S,A,m,theta)
  if (result.z) counts.choices++
  else pay(S,result.coeff,A,theta)
}
for (const key of ["payments","choices","exceptional","fractional","bothSigns","nonadjacent"])
  check(counts[key] > 0, "missing coverage "+key)

// Distinguish every count word even with different readers' scales.
// Deliberately put each reader at an exact tie for a different forbidden word.
const D = 3, p = 35, places = 4
const words = Array.from({length:(D+1)**places}, (_,j) =>
  Array.from({length:places}, (_,i) => BigInt(Math.floor(j/(D+1)**i)%(D+1))))
const bad = new Set()
for (let i=0; i<p; i++) {
  const units = words[0].map((_,r) => BigInt(2+pick(5))*100n**BigInt(places-1-r))
  const target = dot(words[i], units)
  const forbidden = words.map((h,j)=>abs(dot(h, units)-target)<1n ? j : -1).filter(j=>j>=0)
  check(forbidden.length === 1, "at most one near tie")
  bad.add(forbidden[0])
  counts.tiesAvoided++
}
check(bad.size < words.length, "a common perturbation survives")

// Exponents in ten-thousandths. Strict inequalities absorb log factors.
check(276*10625 < 294*10000, "cost of replicated allocator")
check(10000+20-625 < 9400, "ratio outliers")
check(1*10000+2*9500 < 29400, "adaptive boundaries")
check(20000+9400 < 29500, "direct boundaries after retry")
check(20*625 > 10000, "number of perturbation words")
check(20*4+4 < 100, "minimum precision for the margin")
console.log("Integer choices and payments passed",counts)
