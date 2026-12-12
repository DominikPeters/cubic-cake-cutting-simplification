// Arithmetic checks for assignment.md. Run with node check_assignment.mjs.
// Tests the finite menu algebra independently of the physical rounding.
function verify() {
  const requireThat = (ok, msg) => { if (!ok) throw Error(msg) }
  const range = p => Array.from({length:p}, (_, i) => i)
  const sum = xs => xs.reduce((a,b) => a+b, 0)
  const counts = {familySizes:0, testPairs:0, menus:0, shifted:0, comparisons:0}
  for (let k=3; k<=60; ++k) {
    ++counts.familySizes
    const m=k-1
    for (let i=0; i<=m; ++i) {
      // i=0 is the specialist. D density relative to the row's
      // D total, multiplied by 4m. Use doubled signed tests.
      const vals=range(2*m).map(j => 4*m + (1+(j>>1)===i ? (j%2 ? -i:i) : 0))
      requireThat(sum(vals)===8*m*m, "mass")
      for (let j=1; j<=m; ++j) {
        const F = vals[2*j-2]-vals[2*j-1]
        requireThat(F === (i===j ? 2*i : 0), "triangular witness")
        ++counts.testPairs
      }
    }
    const a=64*k
    requireThat(6 <= a && 45 <= 2*a, "stock bounds")
    requireThat(45*m < 4*(a-1) && 9 < m*(a-1), "demand")
    requireThat(5 < 3*(4096*k-1), "dispersion")
    requireThat(3*m < 16*k, "support")
    const err = (1000*k)**-10, l = 1/a
    const price = 3*l + 2*k*err
    requireThat(m*price<1/4 && price+2*err/l<1 && l>2*(k+1)*err, "old holdings")
  }
  // Exact maximum assignment followed by longest-path prices.
  function solve(V) {
    const p=V.length, buyers=range(p), perm=[]
    let top=-Infinity, M
    function step(total) {
      const i=perm.length
      if (i===p) {
        if (total>top) { top=total; M=perm.slice() }
        return
      }
      for (const j of buyers) if (!perm.includes(j)) {
        perm.push(j)
        step(total+V[i][j])
        perm.pop()
      }
    }
    step(0)
    const P=buyers.map(()=>0)
    for (let t=0; t<p-1; ++t) {
      for (const i of buyers) for (const j of buyers) {
        P[j]=Math.max(P[j], P[M[i]]+V[i][j]-V[i][M[i]])
      }
    }
    const U=buyers.map(i=>V[i][M[i]]-P[M[i]])
    requireThat(Math.min(...P)===0 && Math.max(...P)<=Math.max(...V.flat()), "price bound")
    for (const i of buyers) for (const j of buyers)
      requireThat(U[i] >= V[i][j]-P[j], "demand support")
    return {M,P,U}
  }
  let seed=127
  function random(n) {
    seed=(Math.imul(seed,1664525)+1013904223)>>>0
    return Math.floor(seed*n/4294967296)
  }
  for (let p=4; p<=6; ++p) for (let trial=0; trial<120; ++trial) {
    const ids=range(p), b=1+trial%2
    // First b buyers favor plus, next b favor minus.
    // Unlisted rows have no accuracy guarantees.
    const V=[0,1].map(s=>ids.map(i=>ids.map(()=>
      i<2*b ? ((i<b)===(s===0) ? 80:40)+random(3) : 1+random(220)
    )))
    const A=V.map(solve), g=8
    const D=ids.map(i=>A[0].U[i]-A[1].U[i])
    const marks=[-g,...D.filter(d=>Math.abs(d)<g),g].sort((a,b)=>a-b)
    let w=0,t
    for (let i=1;i<marks.length;++i) {
      if (marks[i]-marks[i-1]>w) {
        w=marks[i]-marks[i-1]
        t=(marks[i]+marks[i-1])/2
      }
    }
    ++counts.menus
    if (t!==0) ++counts.shifted
    const S=D.map(d=>d>t ? 0:1)
    for (let i=0;i<2*b;++i) requireThat(S[i]===Number(i>=b), "priority")
    const W=V[0].map((_,i)=>ids.map(j=>V[1-S[j]][i][A[1-S[j]].M[j]]))
    const R=solve(W)
    const H=ids.map(i=>A[S[i]].P[A[S[i]].M[i]] + (S[i] ? 0:t) + R.P[R.M[i]])
    const a=H.map(h=>Math.max(...H)-h)
    const units=p*1000000
    requireThat(1000*p*Math.max(...a)<units && sum(a)<units, "affordability")
    // Settlement grants a[j] plus the same constant to every label.
    const val=(i,j)=>V[S[j]][i][A[S[j]].M[j]] + W[i][R.M[j]] + a[j]
    for (const i of ids) for (const j of ids) {
      const diff=val(i,i)-val(i,j)
      requireThat((p+1)*diff >= (S[i]===S[j] ? 0:g), "directed comparison")
      ++counts.comparisons
    }
  }
  requireThat(counts.shifted>0, "shift coverage")
  return counts
}
console.log(verify())
