// Run with node proposals/directed/check_limits.mjs. No imports.
// All prices and readings are integers in a common currency. The gap in these
// small tests is 1/4096. Its magnitude is arbitrary in the upper-bound proof.
function verifyLimits() {
  let runs=0, changed=0, interior=0, permutations=0, seed=5279;
  const check=(v,s)=>{if(!v)throw Error(s)};
  const integer=(n)=>{check(Number.isSafeInteger(n),"unsafe arithmetic");return n};
  const sum=(a)=>integer(a.reduce((x,y)=>x+y,0));
  const min=(a)=>Math.min(...a), max=(a)=>Math.max(...a);
  const array=(k,f)=>Array.from({length:k},(_,i)=>f(i));
  const noise=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%31-15};
  function solve(V,D) {
    const k=V.length;
    let score=-Infinity,M;
    const search=(a,n)=>{
      if(a.length===k) {
        permutations++;
        if(n>score){score=n; M=a.slice()}
        return;
      }
      for(let j=0;j<k;j++)if(!a.includes(j))search([...a,j],integer(n+V[a.length][j]));
    };
    search([],0);
    const p=array(k,()=>0);
    for(let t=0;t<k;t++)for(let i=0;i<k;i++)for(let j=0;j<k;j++)
      p[j]=Math.max(p[j],integer(p[M[i]]+V[i][j]-V[i][M[i]]));
    const net=M.map((j,i)=>V[i][j]-p[j]);
    for(let i=0;i<k;i++)for(let j=0;j<k;j++)check(net[i]>=V[i][j]-p[j],"support");
    check(min(p)===0&&max(p)<=D,"price range");
    return {M,p,net};
  }
  for(const k of [4,5,6])for(let t=0;t<160;t++) {
    const g=4096,R=g*(g*g-1),P=32*k*R,D=4*R,center=2*R,delta=2*(g*g-1);
    const signs=array(k,i=>i<Math.ceil(k/2)?-1:1);
    const V=signs.map((h,i)=>{
      const row=array(2*k,j=>(j<k?17:15)*(g+h)**2*g);
      if(i!==0&&i!==k-1&&t!==0)for(let j=0;j<k;j++){
        const change=noise()*Math.floor(R/1000);
        row[j]+=change; row[j+k]-=change;
      }
      // In original units S=(g+h)/(2g) and T=(g-h)/(2g).
      check(sum(row)===(32*k)*(g+h)**2*g,"total");
      check(min(row)>=14*R&&max(row)<=18*R,"diameter");
      return row;
    });
    const plus=solve(V.map(x=>x.slice(0,k)),D);
    const minus=solve(V.map(x=>x.slice(k)),D);
    const diff=plus.net.map((v,i)=>v-minus.net[i]);
    check(diff[0]<=center-delta&&diff[k-1]>=center+delta,"anchoring readers");
    const ds=diff.filter(v=>center-delta<v&&v<center+delta).sort((a,b)=>a-b);
    if(ds.length)interior++;
    ds.unshift(center-delta);ds.push(center+delta);
    let shift,width=-1; // Shift and all subsequent payments use doubled units.
    for(let j=1;j<ds.length;j++)if(ds[j]-ds[j-1]>width) {
      width=ds[j]-ds[j-1]; shift=ds[j]+ds[j-1];
    }
    check(width*(k+1)>=2*delta,"pigeonhole");
    const side=diff.map(x=>2*x>shift?1:-1);
    check(side[0]===-1&&side[k-1]===1,"nonempty cut");
    if(side.some((s,i)=>s!==signs[i]))changed++;
    const first=side.map((s,i)=>s>0?plus.M[i]:minus.M[i]+k);
    const price=first.map(j=>j<k?2*plus.p[j]+shift:2*minus.p[j-k]);
    check(max(price)-min(price)<=2*(D+2*center),"shifted prices");
    const rest=array(2*k,j=>j).filter(j=>!first.includes(j));
    check(rest.length===k,"disjoint lots");
    const other=solve(V.map(row=>rest.map(j=>row[j])),D);
    const second=other.M.map(j=>rest[j]);
    const raw=second.map((j,i)=>-price[i]-2*other.p[other.M[i]]);
    const payment=raw.map(x=>x-min(raw));
    check(sum(payment)<P,"payment budget");
    for(let i=0;i<k;i++){
      const totals=array(k,j=>integer(2*(V[i][first[j]]+V[i][second[j]])+payment[j]));
      for(let j=0;j<k;j++){
        const lead=totals[i]-totals[j];
        check(lead>=0,"envy");
        if(side[i]!==side[j])check(integer(lead*(k+1))>=2*delta,"cut");
      }
    }
    runs++;
  }
  check(changed>0&&interior>0,"exercise endogenous groups and interior marks");
  let cells=0, budgets=0;
  for(let n=1;n<=400;n++)for(let v=0;2*v<=n;v++){
    // The increase is one unit, the compensation is v/(n-v).
    check(n-v>=v&&v*(n-v)-(n-v)*v===0,"nonmajority compensation");cells++;
  }
  for(let m=2;m<=400;m++)for(let a=1;2*a<=m;a++){
    check(2*(m**3-a**3-(m-a)**3)>=3*m*m*a,"cube");budgets++;
  }
  // With alpha=3/k^2 and lambda=1/1000 the rival gain is above
  // (10 + 5/4) alpha/k whenever 4 k^2 > 45 * 3 * 10000.
  check(4*10000**2>45*3*10000,"tilt");
  return {runs,permutations,changed,interior,cells,budgets};
}
const result=verifyLimits();
if(typeof text==="function")text(result);else console.log(result);
