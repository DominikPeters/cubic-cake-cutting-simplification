// Exact integer fixtures for the interface after physical rounding.
// Run with Node.js 18+. No attempt is made to simulate the RW oracle.
function checkCompiler() {
  const check = (ok, label) => { if (!ok) throw Error(label) }
  const seq = (n, f) => Array.from({length:n}, (_,i) => f(i))
  const abs = x => x < 0n ? -x : x
  const sum = xs => xs.reduce((u,v)=>u+v, 0n)
  const max = xs => xs.reduce((u,v)=>u>v?u:v)
  const min = xs => -max(xs.map(x=>-x))
  let random = 4931
  function pick(n) {
    random = (Math.imul(1664525,random)+1013904223)>>>0
    return Math.floor(random*n/4294967296)
  }
  function support(a, allowed) {
    const n = a.length, path = []
    let best, optimum
    function visit(i,mask,value) {
      if (i === n) {
        if (optimum === undefined || value > optimum) {
          best = path.slice()
          optimum = value
        }
        return
      }
      for (let j=0;j<n;j++) if (allowed[i][j] && !(mask & (1<<j))) {
        path[i] = j
        visit(i+1,mask | (1<<j),value+a[i][j])
      }
    }
    visit(0,0,0n)
    check(!!best,"no matching")
    const price = Array(n).fill(0n)
    for (let r=0;r<n;r++) for (let i=0;i<n;i++) {
      const h = best[i]
      for (let j=0;j<n;j++) if (allowed[i][j])
        price[h] = max([price[h],price[j]+a[i][j]-a[i][h]])
    }
    for (let i=0;i<n;i++) for (let j=0;j<n;j++) if (allowed[i][j]) {
      const h = best[i]
      check(a[i][h]+price[h]>=a[i][j]+price[j],"support")
    }
    return {best,price}
  }

  const counts = {fixtures:0,rematched:0,cross:0,frozen:0,insertions:0,ballotCases:0}
  for (let p=2;p<=6;p++) for (let nulls=0;nulls<=2;nulls++) for (let run=0;run<16;run++) {
    // All amounts are in scaled units, W identical across the positive rows.
    const k = p+nulls, K = BigInt(k), P = 1000n*(K+2n), D = P**12n
    const t = 2+run%(p-1)
    const U0 = 100n*K*P**3n*D**44n, W = U0/(P**3n*D**15n)
    const eta = W/D**10n, delta = eta/D**5n, g = eta/D**3n
    const U = seq(p,i=>U0+BigInt(pick(11)-5)*U0/(10n*D**(i<t ? 15n : 10n)))
    const listed = i => i<t
    const noise = scale => BigInt(pick(21)-10)*(scale/(1000n*K))*K
    const open = seq(p,i=>seq(p,j=>i===j || run%2===0 || pick(3)!==0))
    const full = seq(p,()=>Array(p).fill(true))
    const plus = seq(p,i=>{
      // Q_i = 1/2 + 4*z_i*eta_i/P^8 in normalized units.
      const z = listed(i) ? BigInt(2*i-2*Math.floor(t/2)+1) : 0n
      const rowEta = U[i]/(P**3n*D**25n)
      check(abs(W-U[i]/(P**3n*D**15n))<=(listed(i)?rowEta/D**5n:rowEta),"reserve")
      const ideal = U[i]/D + z*rowEta/(D*P**8n)
      return seq(p,()=>ideal+noise(listed(i)?delta:eta))
    })
    const minus = plus.map((r,i)=>r.map(x=>2n*(U[i]/D)-x))
    const menus = [minus,plus].map(a=>{
      const {best,price} = support(a,full)
      const h = price.map(x=>max(price)-x)
      check(max(h)<=4n*eta,"family price")
      return {a,best,h,net:best.map((j,i)=>a[i][j]-h[j])}
    })
    const diff = seq(p,i=>menus[1].net[i]-menus[0].net[i])
    const cuts = [-g,...diff.filter(x=>abs(x)<g),g].sort((a,b)=>a<b?-1:a>b?1:0)
    let width = -1n, shift
    for (let j=1;j<cuts.length;j++) if (cuts[j]-cuts[j-1]>width) {
      width = cuts[j]-cuts[j-1]
      const v = cuts[j]+cuts[j-1]
      check(v%2n===0n,"integral midpoint")
      shift = v/2n
    }
    const sign = diff.map(x=>Number(x>shift))
    for (let i=0;i<t;i++) check(sign[i]===Number(i>=Math.floor(t/2)),"listed minority")
    const chosen = sign.map((s,i)=>menus[s].best[i])
    const fees = chosen.map((j,i)=>menus[sign[i]].h[j]+(sign[i]?shift:0n))
    const offer = seq(p,i=>chosen.map((j,l)=>menus[sign[l]].a[i][j]))
    check(new Set(chosen.map((j,i)=>sign[i]*p+j)).size===p,"collision")
    // Splice the leftover stock into the base and introduce zero-sum errors.
    const grant = seq(p,i=>{
      const Y = U[i]-W-2n*BigInt(p)*(U[i]/D)
      const L = sum(plus[i])+sum(minus[i])-sum(offer[i])
      check(L>0n && (Y+L)%K===0n,"splice")
      const G = seq(k,()=> (Y+L)/K+noise(listed(i)?delta:eta))
      G[k-1]+=Y+L-sum(G)
      check(min(G)>0n && sum(G)+sum(offer[i])+W===U[i],"mass")
      return G
    })
    // Prepared positive bases are tied. Frozen labels have the minimum lead.
    const base = grant.map((r,i)=>r.map((v,j)=>U[i]+v-(j<p?0n:U[i]/(20n*K*D**15n))))
    const {best,price} = support(base,open)
    if (best.some((j,i)=>i!==j)) counts.rematched++
    const net = best.map((j,i)=>price[j]-fees[i])
    const pi = net.map(x=>x-min(net))
    check(4n*sum(pi)<=W && max(pi)<=(4n*K+6n)*eta,"spare and backup")
    for (let i=0;i<p;i++) {
      const own = base[i][best[i]]+offer[i][i]
      for (let l=0;l<p;l++) if (open[i][best[l]]) {
        const rival = base[i][best[l]]+offer[i][l]
        const gap = own+pi[i]-rival-pi[l]
        check(gap>=0n && rival-own<=(4n*K+6n)*eta,"support and unpaid backup")
        if (sign[i]!==sign[l]) {
          check(gap*BigInt(p+1)>=g && gap*D**15n>4n*W,"opposite family")
          counts.cross++
        }
      }
      for (let j=p;j<k;j++) {
        check((own-base[i][j])*40n*K*D**15n>=U[i],"frozen rival")
        counts.frozen++
      }
    }
    counts.fixtures++
  }

  // Abstract signed moment columns with previously listed errors <= 1 = e_f/4.
  for (let k=2;k<=60;k++) {
    const K=BigInt(k), eo=1000n*K*K, den=4n*K*K, q=Array(k).fill(0n)
    for (let a=1;a<k;a++) {
      const f=seq(k,i=>i<a?BigInt(pick(3)-1):i===a?(a%2?1n:-1n)*(eo+1n):0n)
      let j=0n
      while (j<K && q.slice(0,a).some(x=>10n*K*K*abs(q[a]+j*f[a]-x)<=eo*den)) j++
      check(j<K,"forbidden steps")
      for (let i=0;i<k;i++) q[i]+=j*f[i]
      for (let i=0;i<=a;i++) for (let h=0;h<i;h++)
        check(20n*K*K*abs(q[i]-q[h])>=eo*den,"online gap")
      counts.insertions++
    }
  }
  // Check every one-label losing-side size and either holder choice.
  for (let b=1;b<=32;b++) for (let x=1;x<=64;x++) for (let y=1;y<=64;y++) {
    const selected=Math.min(x,b)+Math.min(y,b)
    for (const lose of [x,y]) {
      const lost=Math.min(lose,b)
      check(selected<=2*lost || (lose===lost && selected<=2*b),"ballot")
      counts.ballotCases++
    }
  }
  check(counts.cross>0 && counts.frozen>0 && counts.rematched>0,"coverage")
  return counts
}

console.log(checkCompiler())
