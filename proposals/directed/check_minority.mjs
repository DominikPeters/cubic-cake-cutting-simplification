// Deterministic finite graph and query-accounting fixtures. Run with Node.js 18+.
const rows = n => Array.from({length: n}, (_, i) => i)
function requireThat(x, what) {
  if (!x) throw Error(what)
}

function oneRound() {
  let seed = 9328
  const rand = () => ((seed = Math.imul(1664525, seed) + 1013904223 >>> 0) / 2**32)
  let cases = 0, matched = 0, claims = 0
  for (let k=4; k<=45; k++) for (let b=1; 3*b<=k; b++) for (let z=0; z<5; z++) {
    const n = k-b, names = rows(k)
    let L = 0
    const tests = names.map(() => rows(3).map(() => {
      const a = rand()>.5 ? 1 : -1
      return names.map(i => {
        if (rand()>.08 || L+1>=(k-2*b+1)*(k-2*b)) return 0
        L++
        return i<n ? a : rand()>.5 ? 1 : -1
      })
    }))
    const missing = tests.map(t => rows(n).filter(i => t.every(w => w[i]===0)))
    const good = names.filter(j => missing[j].length>b)
    requireThat(good.length>=2*b, 'supply')
    const M = names.map(i => -1), u=[]
    for (const i of rows(b)) {
      M[n+i] = good[i]
      const r = missing[good[b+i]].find(h => !u.includes(h))
      requireThat(r!==undefined, 'distinct free ordinary holders')
      u.push(r)
      M[r] = good[b+i]
    }
    const rest = names.filter(j => !M.includes(j))
    for (const i of names) if (M[i]<0) M[i]=rest.pop()
    function agrees(i, h, word) {
      const chosen = h>=n ? word[h] || 1 :
        u.includes(h) ? word[n+u.indexOf(h)] || 1 :
        word.slice(0,n).find(a=>a) || 1
      return !word[i] || word[i]===chosen
    }
    const seen = names.map(i => names.map(h => tests[M[h]].every(w => agrees(i,h,w))))
    for (const i of names) requireThat(seen[i][i], 'holder')
    for (const i of names) for (const h of names) for (const j of names) {
      seen[h][j] ||= seen[h][i] && seen[i][j]
    }
    requireThat(seen.every(line => line.every(Boolean)), 'strong')
    cases++
    matched+=k
    claims+=k*k
  }
  return {cases,matched,claims}
}

function doubling() {
  let tests = 0
  // Enumerate every orientation pattern of the last tested label.
  for (const b of [1,2,7,23]) for (const h of rows(2*b).map(i => i+1)) {
    for (let a=1; a<=20*b; a++) {
      let prior=0, lost=0
      for (let q=b; a>lost; q*=2) {
        const used=Math.min(a-lost,q), copies=Math.ceil(used/b)
        const cost=prior+used+h*copies
        for (let bits=0; bits<2**copies; bits++) {
          const removed = bits ? h : used
          requireThat(cost<=6*(b+lost+removed),'amortized appearances')
          requireThat(bits || used===q || used===a-lost,'progress or purity')
          tests++
        }
        prior=cost
        lost+=used
      }
    }
  }
  return tests
}

function adaptive() {
  let seeds=0, cheap=0, strong=0
  for (const k of [16,32,64]) for (let b=1; b<=k/8; b++) for (let seed=1; seed<=10; seed++) {
    seeds++
    let state=seed
    const rand = () => ((state = Math.imul(1664525,state) + 1013904223 >>> 0) / 2**32)
    const core=k/2, limit=k/4, n=k-b, names=rows(k), A=rows(n), B=names.slice(n)
    const live=names.map(()=>new Set(names))
    const active=names.map(j=>j>=core)
    let L=0
    function verify(alternate) {
      const winners=names.filter(j=>active[j]).slice(0,b)
      const holder=names.map(()=>-1), free = new Set(A)
      for (let i=0; i<b; i++) holder[winners[i]]=n+i
      for (let j=k-1; j>=0; j--) if (holder[j]===-1) {
        const h=A.find(i=>free.has(i) && live[j].has(i))
        requireThat(h!==undefined,'greedy extension')
        holder[j]=h
        free.delete(h)
      }
      const edges=names.map(()=>[])
      for (const j of names) {
        requireThat(live[j].has(holder[j]),'holder survives')
        for (const i of live[j]) if (!alternate || (i<n)===(holder[j]<n)) edges[i].push(holder[j])
      }
      for (const i of names) {
        const reached=new Set([i])
        for (const v of reached) for (const u of edges[v]) reached.add(u)
        requireThat(reached.size===(alternate ? (i<n ? n : b) : k),'connectivity')
      }
      if (alternate) cheap++
      else strong++
    }
    while (active.filter(Boolean).length>b) {
      const tests=names.map(j=> {
        const pool=A.filter(i=>live[j].has(i))
        const size=1+Math.floor(rand()*limit)
        return rows(size).map(()=>pool.splice(Math.floor(rand()*pool.length),1)[0])
      })
      // At every round test all remaining B and the A samples above.
      verify(true)
      for (const j of names) {
        L+=tests[j].length+B.filter(i=>live[j].has(i)).length
        const loss=A.filter(i=>!live[j].has(i)).length+tests[j].length
        if (loss>limit) active[j]=false
        for (const h of active[j] ? tests[j] : B) live[j].delete(h)
      }
      const count=active.filter(Boolean).length
      requireThat(L>=(k-core-count)*(limit+1),'charge for switches')
      if (count>b) verify(false)
    }
  }
  return {seeds,cheap,strong}
}

const results={oneRound:oneRound(),doubling:doubling(),adaptive:adaptive()}
console.log(results)
