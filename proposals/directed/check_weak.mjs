// Run with node check_weak.mjs. Only ECMAScript built-ins are used.
// Exact arithmetic checks for the local estimates in weak.md.
let assertions = 0;
function check(ok, label) {
  if (!ok) throw new Error(label);
  ++assertions;
}

// Small rational arithmetic. No floating point tests on the thresholds.
const f = (p, q = 1n) => [BigInt(p), BigInt(q)];
const one = f(1);
const add = ([p,q], [r,s]) => [p*s + q*r, q*s];
const sub = ([p,q], [r,s]) => [p*s - q*r, q*s];
const mul = ([p,q], [r,s]) => [p*r, q*s];
const le = ([p,q], [r,s]) => p*s <= q*r;
const lt = ([p,q], [r,s]) => p*s < q*r;
const invPow = (n,t) => f(1, n**BigInt(t));

let splits = 0;
function testScales(k, a, T) {
  ++splits;
  const c = k-a;
  const N = 1000n*k;
  const n = 1000n*a;
  const tau = invPow(N,T);
  const ta = invPow(n,T);
  const tb = invPow(1000n*c,T);
  const h = invPow(N,16);
  const cost = mul(f(2n*a*c),h);
  const s = mul(f(1,4096n*k),mul(tau,tau));
  check(le(s,mul(h,tb)), "old s fits B");
  check(le(s,mul(f(1,4),ta)), "old s fits A");
  check(le(s,invPow(N,15)), "old debt fits A");
  check(le(cost,invPow(N,14)), "A value of B");
  check(le(cost,f(1,100)), "A retains .99");
  check(lt(add(invPow(N,14),invPow(N,15)),invPow(N,12)), "cross gap");

  const grant = sub(f(1,2n*a),mul(f(1,100),ta));
  check(le(f(1,3n*a),grant), "reference gift");
  check(le(f(49,100),sub(f(1,2),mul(f(1,100),ta))), "reference tail");
  check(lt(add(f(100,396),f(2,100)),f(49,100)), "reference deficits");
  check(lt(invPow(n,325*(T+41)),mul(f(1,100),ta)), "measured trigger");

  const xi = invPow(n,10);
  const gift = invPow(n,9);
  const base = mul(sub(f(3,4),xi),f(1,a));
  check(le(f(1,2n*a),sub(base,f(1,8n*a))), "first base");
  check(le(mul(f(500),xi),mul(f(1,2n*a),gift)), "proportional gain");
  const highTail = sub(one,mul(f(2),gift));
  check(le(add(xi,mul(f(2),gift)),mul(invPow(n,8),highTail)), "high shortfall");
  check(lt(f(2,100),mul(f(1,4),highTail)), "Q mean drift");
  for (const gain of [grant, f(1,2n*a), mul(f(499),xi)]) {
    check(lt(invPow(N,12),mul(f(99,100),gain)), "gain in W units");
  }

  for (const t of [tau,one]) {
    const m = mul(t,f(1,1024n*k));
    const eps = mul(f(1,1000n*k),mul(t,m));
    const short = mul(f(1,4096n*k),mul(t,t));
    const ownA = sub(one,m);
    check(le(add(m,short),mul(f(1,20n*a),mul(t,ownA))), "old LP outside");
    for (const [w,size] of [[m,c],[ownA,a]]) {
      const rate = mul(f(1,8),mul(t,w));
      const lower = sub(rate,eps);
      const upper = add(rate,eps);
      const tail = sub(sub(w,rate),eps);
      check(le(m,w), "LP floor");
      check(le(short,mul(f(1,4),mul(t,w))), "old LP internal");
      check(le(mul(f(1,10),mul(t,w)),lower), "LP gift low");
      check(le(upper,mul(f(1,6),mul(t,w))), "LP gift high");
      check(le(mul(f(1,2),w),tail), "LP reserve");
      check(lt(add(mul(f(1,4),mul(t,w)),upper),mul(t,tail)), "LP deficit");
      const worst = add(mul(f(2),eps),mul(f(1,20n*size),mul(t,w)));
      check(le(worst,mul(f(1,size),lower)), "LP external");
    }
    const hSmall = mul(f(1,256n*a*a*c),t);
    const opp = mul(f(2n*a*c),hSmall);
    check(le(opp,mul(f(1,128n*a),t)), "direct cost of B");
    check(le(f(1,10),mul(sub(one,opp),sub(f(1,8),f(1,100)))), "direct low");
    check(le(add(f(1,8),f(1,100)),f(1,6)), "direct high");
    check(le(f(1,2),mul(sub(one,opp),sub(f(7,8),f(1,100)))), "direct reserve");
    check(lt(add(f(1,4),f(1,6)),f(1,2)), "direct deficit");
    check(lt(add(opp,mul(f(1,40n*a),t)),mul(f(1,10n*a),t)), "direct external");
  }
}
for (const k of [...Array.from({length:39},(_,i)=>BigInt(2+i)), 64n,1000n,10000n]) {
  const sizes = k<=64n ? Array.from({length:Number(k-1n)},(_,i)=>BigInt(i+1))
                       : [1n,2n,k/2n,k-2n,k-1n];
  for (const a of sizes) for (const T of [40,81]) testScales(k,a,T);
}

// Test the left side of (2) against exhaustive cell assignments.
// Rows all have the same denominator. Zeros and ties are included.
const profiles = [
  [[6,0,0],[0,6,0],[0,0,6]],
  [[1,2,3],[0,2,4],[2,2,2]],
  [[3,0,3],[3,0,3],[3,0,3]],
  [[5,1,0],[0,5,1],[1,0,5]],
];
let dualCases = 0;
for (const rows of profiles) for (let split=1; split<7; ++split) {
  for (let code=0; code<64; ++code) {
    const weights = [code%4,(code>>2)%4,(code>>4)%4];
    const byCell = [[0,0],[0,0],[0,0]];
    for (let i=0; i<3; ++i) for (let j=0; j<3; ++j) {
      byCell[j][(split>>i)&1] += rows[i][j]*weights[i];
    }
    const dual = byCell.reduce((s,[x,y])=>s+Math.min(x,y),0);
    let brute = Infinity;
    for (let assignment=0; assignment<8; ++assignment) {
      let wrong = 0;
      for (let i=0; i<3; ++i) for (let j=0; j<3; ++j) {
        if (((assignment>>j)&1) !== ((split>>i)&1)) wrong += weights[i]*rows[i][j];
      }
      brute = Math.min(brute,wrong);
    }
    check(dual===brute,"support function");
    ++dualCases;
  }
}

// Dyadic interval construction on eight blocks of sixteen integer units.
// Every non-null B row has 1, 2, 4 or 8 active blocks so four successive
// half marks exist exactly on the grid, with possible plateaus.
const row = blocks => blocks.flatMap(x=>Array(16).fill(x));
const mass = (v,lo=0,hi=v.length) => v.slice(lo,hi).reduce((s,x)=>s+x,0);
const bRows = [
  [0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1],
  [1,0,0,0,1,0,0,0],[0,1,0,1,0,1,0,1],[1,1,1,1,1,1,1,1],
].map(row);
const aRows = [
  [0,0,0,0,0,0,0,0],[8,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,8],
  [1,1,1,1,1,1,1,1],[1,0,0,2,0,0,4,1],[0,1,2,1,0,1,2,1],
].map(row);
let dyadicCases = 0;
for (const A1 of aRows) for (const A2 of aRows) {
  const agg = A1.map((x,t)=>x+A2[t]);
  for (const B1 of bRows) for (const B2 of bRows) {
    for (const denom of [4,5,7,8,11,15,16,19,31]) {
      let L=0;
      while ((2<<L)<=denom) ++L;
      const used = Array(agg.length).fill(false);
      for (const v of [B1,B2]) if (mass(v)>0) {
        let lo=0,hi=v.length;
        for (let j=0; j<L; ++j) {
          const target = mass(v,lo,hi)/2;
          let cut=lo, soFar=0;
          while (cut<hi && soFar<target) soFar += v[cut++];
          check(soFar===target,"dyadic mark");
          if (mass(agg,lo,cut)<=mass(agg,cut,hi)) hi=cut;
          else lo=cut;
        }
        check(mass(v,lo,hi)*(1<<L)===mass(v),"exact retained B mass");
        check(mass(agg,lo,hi)*(1<<L)<=mass(agg),"aggregate bound");
        used.fill(true,lo,hi);
      }
      const kept = v => v.reduce((s,x,t)=>s+(used[t]?x:0),0);
      for (const v of [B1,B2]) check(kept(v)*denom>=mass(v),"union B floor");
      for (const v of [A1,A2]) check(kept(v)*denom<=8*mass(v),"union A ceiling");
      ++dyadicCases;
    }
  }
}
console.log(JSON.stringify({assertions,splits,dualCases,dyadicCases}));
