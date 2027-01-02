"use strict";
// Exhaustive small-modulus regression for actual Q-squarepart compression.
// Finite validation only, not the analytic proof.
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const vp=(n,p)=>{let v=0;while(n%p===0){n/=p;v++}return v};
const primes=[3,5,7,11,13,17,19,23,29,31];
let cases=0,residues=0,leadingBad=0,valuationOdd=0,valuationEven=0,valuationFull=0,whenNoRoot=0,rootsFound=0;
for(let p of primes)for(let e=1;e<=(p<=3?3:p<=7?2:1);e++){
 let mod=p**(2*e);
 for(let a=1;a<=12;a++)if(gcd(a,p)===1)for(let k=1;k<=18;k++){
  let A=a*a*k+1,D0=4*a*a*k+3,regular=A%p===0,V=vp(D0,p),l,expectedNo=false;
  if(regular){leadingBad++;l=1}
  else if(V>=2*e){valuationFull++;l=p**e}
  else if(V%2){valuationOdd++;expectedNo=true;l=1}
  else{valuationEven++;l=p**(V/2)}
  let stride=mod/l,classes=new Set,roots=0;
  for(let b=0;b<mod;b++){if((A*b*b+a*b+a*a)%mod===0){classes.add(b%stride);roots++;if(regular && (2*A*b+a)%p===0)throw Error("nonunit derivative")}}
  if(expectedNo&&roots)throw Error(JSON.stringify({p,e,a,k,V,roots}));
  if(!expectedNo&&classes.size>(regular||V>=2*e?1:2))throw Error(JSON.stringify({p,e,a,k,V,roots,classes:classes.size}));
  if(l*l>D0||D0%(l*l)!==0)throw Error("bad compression divisor");
  if(classes.size*l!==roots)throw Error("not whole classes");
  cases++;residues+=mod;rootsFound+=roots;if(!roots)whenNoRoot++;
 }
}
let unitSquareCases=0;
for(let L=2;L<=120;L++){
 let m=L,w=0,p2=0;for(let p=2;p<=m;p++)if(m%p===0){let e=0;while(m%p===0){m/=p;e++}if(p===2)p2=e;else w++}
 let cap=2**w*(p2>=3?4:p2===2?2:1);
 for(let z=1;z<L;z++)if(gcd(z,L)===1){let n=0;for(let s=0;s<L;s++)if(s*s%L===z)n++;if(n>cap)throw Error("squareclasses");unitSquareCases++}
}
console.log(JSON.stringify({cases,residues,leadingBad,valuationOdd,valuationEven,valuationFull,whenNoRoot,rootsFound,unitSquareCases}));

