// Finite integer/rational identities supporting A18, not a proof of PNT or contour estimates.
let tests=0;
const assert=(p,m)=>{if(!p)throw Error(m);++tests};
for(let M=1;M<=40;M++){
  const c=Array.from({length:M+1},(_,d)=>BigInt((d*d+d+3)%17-8));
  for(let n=1;n<=1200;n++){
    let coeff=0n, rough=n>1;
    for(let d=1;d<=M;d++)if(n%d===0){
      coeff+=c[d];if(d>1)rough=false;
    }
    if(rough)assert(coeff===c[1],"rough coefficient");
    if(n===1)assert(coeff===c[1],"constant coefficient");
  }
}
for(let q of [7,11,17,31,101]){
 for(let n=1;n<q/2;n++)for(let j=1;j<q/2;j++){
   assert(Number(n%q===j%q)-Number((n+j)%q===0)===Number(n===j),"odd projection");
 }
}
for(let u=-20;u<=20;u++)for(let v=-10;v<=10;v++)for(let r=1;r<=7;r++){
 // z=(u+iv)/7; S=r/5. Clear denominators in completed square identity.
 const U=BigInt(u), V=BigInt(v), R=BigInt(r), D=7n,E=5n;
 const left=(E+R)*(E*((U-D)**2n+V*V)+R*(U*U+V*V));
 const right=((E+R)*U-E*D)**2n+(E+R)**2n*V*V+R*E*D*D;
 assert(left===right,"complex completed square");
}
assert(261n*4n<96n*11n,"e series < 11/4 bound");
assert(11n**3n<25n*4n**3n,"(11/4)^3 <25");
assert(3n*16n===4n*12n,"constant conversion 3/4*1/16=3/64");
console.log("PASS "+tests+" exact finite checks; no numerical L-function estimates or Lean verification.");
