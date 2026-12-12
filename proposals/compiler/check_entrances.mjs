// Use integer units on finite recorded cells. These are interface checks,
// not a search over all real-valued measures or all legal RW transcripts.
function checkEntrances() {
  function check(ok,tag) { if (!ok) throw Error(tag) }
  const seq = (n,f) => Array.from({length:n},(_,i)=>f(i))
  const sum = xs => xs.reduce((u,v)=>u+v,0n)
  let cells=0, comparisons=0, restorations=0, examples=0
  for (let k=2;k<=18;k++) for (const variant of ["null","components","measured"]) {
    const K=BigInt(k), N=1000n*K
    // The unit of effective rates is zeta/2. Tiny entry prices are in
    // N^-40 units. SCALE is divisible by both inverse units.
    const SCALE=16n*K*K*N**40n, xi=SCALE/(N**10n)
    const zeta=xi/(8n*K*K), tau=SCALE/N**40n, num=variant==="null"?k-1:k
    const price = seq(k,j=>j<num ? BigInt(j)*tau/K : 0n)
    const split = Math.floor(k/2)
    const group = j=>variant==="components" ? j : Number(j>=(variant==="null"?num:split))
    const open = (i,j)=>variant!=="components" || i>=j
    const f = (j,cell)=>{
      if (variant==="null") return j<num?2n:0n
      if (variant==="components") return 2n*BigInt(j)
      return cell===group(j)?3n:1n
    }
    const corrections = seq(2,c=>seq(k,j=>price[j]+zeta*f(j,c)/2n))
    // Two recorded cells with different genuine promises and weights.
    // Multiply all physical rates by 4k to avoid any division residue.
    const w=[2n,3n], reserve=SCALE/8n
    const grants = seq(2,c=>{
      const cap = sum(corrections[c])
      check(cap<=xi,"pointwise cap")
      const common=w[c]*(SCALE-cap)-4n*reserve
      check(common>=0n,"balance")
      const b=seq(k,j=>K*((j===0?(4n-w[c])*SCALE:0n)+w[c]*corrections[c][j])+common)
      check(sum(b)+4n*K*reserve===4n*K*SCALE,"rates sum")
      cells++
      return b
    })
    // Columns of V are tied after price support. The frozen competitor
    // can lead by a small amount consistent with the entry tolerance.
    for (let i=0;i<k;i++) {
      const mass=i>=num?[0n,0n]:(i<split?[9n,2n]:[3n,6n])
      // S is four times the effective mass. V is in those same units.
      const S=mass[0]*w[0]+mass[1]*w[1]
      const value = j=> (2n*SCALE-price[j]+(j>=num ? tau/K:0n))*S
      const physical = j=>K*value(j)+sum(mass.map((v,c)=>
        v*(grants[c][j]-(j===0?K*(4n-w[c])*SCALE:0n))))
      for(let j=0;j<k;j++) if(open(i,j)) {
        const own = physical(i), rival=physical(j)
        check(own>=rival,"exact support")
        if(i<num && group(i)!==group(j))
          check(own-rival>=K*zeta*S/2n,"outside advantage")
        check(value(j)-value(i)<=xi*S,"restoration")
        comparisons++
        if(i<num && value(j)>value(i)) restorations++
      }
    }
  }
  // Two obstructions at high rank. Equal residual grants leave a
  // collision. Including the selected offers in the last market can
  // instead cancel all differences.
  for (let p=4;p<=120;p++) {
    const plus = seq(p,j=>j===0?p+9:9)
    check(plus.reduce((x,y)=>x+y,0)+p*6===16*p,"stock mass")
    check(plus[0]-p===plus[1] && plus[0]>plus[1] && plus[1]>6,"collision")
    for (let d=1;d<p;d++) {
      const a = seq(p,j=>j<d?9:7)
      const y = a.map(v=>100-v)
      const total=y.reduce((x,z)=>x+z,0)
      check(a.every((v,j)=>v+y[j]===100),"lost lead")
      check(total>=4*p && (100-9)*2*p>=total,"gain")
      examples++
    }
  }
  return {cells,comparisons,restorations,examples}
}

console.log(checkEntrances())
