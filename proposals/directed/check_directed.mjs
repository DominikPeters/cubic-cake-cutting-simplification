function checkDirected() {
  let checks = 0, patterns = 0, states = 0, trims = 0, projections = 0
  function assert(ok) {
    ++checks
    if (!ok) throw Error("failed check " + checks)
  }
  function size(n, g, j) {
    return Math.floor(n / g) + Number(j < n % g)
  }
  // One group either loses its smaller sample or all its larger
  // sample. This enumerates also every partial larger loss possible
  // when the entire smaller group leaves.
  const cache = new Map()
  function outcomes(z, y, b) {
    const key = [z,y,b].join()
    if (cache.has(key)) return cache.get(key)
    const g = Math.ceil(z/b)
    let pairs = 0, appearances = y
    let possibilities = [0]
    for (let j=0; j<g; ++j) {
      const m = size(z,g,j), n = size(y,g,j)
      assert(m <= b && m <= n)
      const whole = Math.floor(n/b), tail = n%b
      const count = whole + Number(tail > 0)
      pairs += count
      appearances += m*count
      const group = [n]
      for (let h=0; h<=whole; ++h) {
        for (const r of (tail ? [0,tail] : [0])) {
          const lost = h*b+r
          if (lost < n) group.push(m*256+lost)
        }
      }
      possibilities = [...new Set(possibilities.flatMap(a=>group.map(t=>t+a)))]
    }
    assert(pairs <= y && appearances <= 3*y)
    const result = possibilities.map(t=>[Math.floor(t/256), t%256])
    cache.set(key,result)
    return result
  }
  for (let b=1; b<=10; ++b) {
    const memo = new Map()
    function visit(a,c,q) {
      const key = [a,c,q].join()
      if (memo.has(key)) return memo.get(key)
      ++states
      const z = Math.min(q,a), y = Math.min(q,c)
      let maxRounds=0, excess=-Infinity
      for (const [dx,dy] of outcomes(z,y,b)) {
        ++patterns
        const loss = dx+dy, a2 = Math.min(a-dx,c-dy), c2 = a+c-loss-a2
        assert(loss>0)
        if (a>=q) assert(loss>=q)
        let rounds = 1, cost = q - 24*loss
        if (a2>0) {
          const up = 8*loss>=q
          if (!up) {
            assert(q>b)
            assert(16*a2*(a2+c2)<=15*a*(a+c))
          }
          const later = visit(a2,c2,up ? q*2 : q/2)
          rounds += later.rounds
          cost += later.excess
        }
        maxRounds=Math.max(maxRounds,rounds)
        excess=Math.max(excess,cost)
      }
      assert(excess<=2*q)
      const result = {rounds:maxRounds,excess}
      memo.set(key,result)
      return result
    }
    for (let a=1; a<=32; ++a) for (let c=a; c+a<=64; ++c) {
      const v=visit(a,c,b)
      assert(v.excess<=2*b && v.rounds<=a+c)
    }
  }
  // Units are integer ticks. grant <= own+error. Only near ties
  // are measured. Arbitrary retained values test the unmeasured side.
  const D = 1000, err = D
  for (let own=50; own<=160; ++own) for (let price=0; price<=120; price+=5)
    for (let grant=0; grant<=own+1; ++grant) {
      for (const spare of [0,87,4500]) {
        const tested = price>0 && D*grant>(D-price)*own+spare
        const cap = tested ? Math.min(grant*D,(D-price)*grant+err) : grant*D
        assert(cap<=(D-price)*own+spare+2*err)
        for (const selfPrice of [0,19,60,120]) {
          const mine=(D-selfPrice)*own-err
          const offerMargin=(selfPrice-price)*own+spare
          assert(mine-cap+offerMargin>=-3*err)
          ++trims
        }
      }
    }
  // Repeated rows sit at opposite ends of one statistic.
  // An extra coordinate suffices in this family to annihilate both
  // clusters. Integer coordinate scores retain all triangular signals.
  for(let J=16; J<=144; ++J) {
    const b=Math.floor(J/8), repeats=J
    const original=[...Array(repeats).fill(-2*J),
                    ...Array.from({length:J},(_,i)=>i+1),
                    ...Array(repeats).fill(2*J)]
    const k=original.length
    for(let i=1;i<k;++i)
      if(original[i-1]<original[i]) assert(Math.min(i,k-i)>=repeats)
    const projected=[...Array(2*repeats).fill(0),
                     ...Array.from({length:J},(_,i)=>i+1)].sort((a,b)=>b-a)
    assert(projected[b-1]-projected[b]>=1 && 2*b<=J/4)
    for (let i=1;i<=J;++i) {
      // Normalizing by the reference awards in the counterexample
      // puts the ordinary group above every specialist on every band.
      assert(4*J+i<2*(4*J))
      // Relative half-band excess is i/(4J). Test mean i/(8 J^2).
      assert(i*512*k*k*k>=8*J*J)
    }
    ++projections
  }
  // Common-pile margins in multiples of the error. rho = h/N.
  // Use very conservative epsilon <= rho/N^2. The shrinking-tail
  // inequalities are checked against the original round's mass.
  let pools=0
  for (let k=2n;k<=400n;++k) {
    const N=1000n*k, rho=N*N, h=N*rho
    for (let t=1n;t<=k+1n;++t) {
      const bound=h-(t+1n)-(rho+1n)
      assert(bound>2n*(rho+1n))
      // At rho_actual <= N^(-12), in units N^(-14).
      assert(N**14n>3n*k*(N**6n+t+1n+2n*(rho+1n)))
      ++pools
    }
  }
  let dense=0, paths=0
  for(let k=16n;k<=512n;++k) {
    // All values here are multiplied by 10 k^8/alpha.
    const z=10n, beta=k**8n, low=beta-z, unit=10n*k**8n*(1000n*k)**12n
    const err=3n*z+20n*k*k*z
    assert(30n*k**4n<low && low<beta && 100n*err<beta)
    for (const r of [0n,1n,2n]) for (const c of [0n,unit/2n,unit/2n+1n,unit-beta+z]) {
      const t=c+r*beta
      if (t>unit+z) continue
      assert(2n*(t+z)-(c+r*low-2n*z)<=t+6n*z)
      if (r>0n && c===0n) assert(2n*(t+2n*z)-(r*low-z)<=t+7n*z)
      if ((c<=unit/2n && r>0n) || (c>unit/2n && r===0n)) {
        for(const mass of [t-err,t+err]) {
          assert(mass>0n && mass<unit)
          assert(8n*mass*(unit-mass)>unit*beta)
          assert(mass*(unit-mass)>2n*unit*err)
          ++dense
        }
      }
    }
  }
  // Exhaust small feasible price vectors against the path minimum.
  for(let seed=0;seed<64;++seed) {
    const ids=[0,1,2], h=ids.map(i=>seed>>(2*i)&3)
    const w=ids.map(i=>ids.map(j=>h[j]-h[i]-(i===j?0:(seed+3*i+j*i)%4)))
    let p=[0,0,0]
    for(let n=1;n<3;++n) p=ids.map(j=>Math.max(0,...ids.map(i=>p[i]+w[i][j])))
    const valid=q=>ids.every(i=>ids.every(j=>q[j]>=q[i]+w[i][j]))
    assert(valid(p))
    for(let t=0;t<125;++t) {
      const q=ids.map(i=>Math.floor(t/(5**i))%5)
      if(!valid(q))continue
      for(const i of ids) for(const j of ids) {
        assert(p[i]<=q[i])
        assert(100-p[i]-w[i][j]>=100-q[i]-w[i][j])
        ++paths
      }
    }
  }
  return {checks,states,patterns,trims,projections,pools,dense,paths}
}
console.log(checkDirected())
