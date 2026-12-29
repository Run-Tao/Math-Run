// Small finite Bernoulli-CRT and deletion tests, exact integer numerators.
"use strict";const out={lcmMoments:0,deletedFactorDecompositions:0,holderBounds:0,localLikelihoods:0,eulerSix:0,examples:[]};
function ok(v,k){if(!v)throw Error(k);out[k]++}
function mass(S,ps){let m=1n;for(let i=0;i<ps.length;i++)if(!(S>>i&1))m*=BigInt(ps[i]-1);return m}
const idx=A=>Array.from({length:A}).map((_,i)=>i);
function ramp(S,A,T){let x=0;for(let d=S;;d=(d-1)&S){let s=0,sgn=1;for(let i of idx(A.length))if(d>>i&1){s+=A[i];sgn=-sgn}x+=sgn*Math.max(0,T-s);if(!d)break}return x}
function mu(S){let z=1;while(S){S&=S-1;z=-z}return z}
for(const ps of [[2,3,5],[2,3,5,7],[2,3,5,7,11]]){
 let A=ps.map(p=>Math.round(Math.log(p)*5)),den=ps.reduce((v,p)=>v*BigInt(p),1n),full=(1<<ps.length)-1;
 for(let T=5;T<=23;T+=2){
  let m6=0n;for(let s=0;s<=full;s++)m6+=mass(s,ps)*BigInt(ramp(s,A,T))**6n;
  // Accumulate the six-fold expansion by union of six divisor masks.
  let hist=new Map([[0,1n]]);for(let i=0;i<6;i++){let next=new Map();
   for(let [u,z] of hist)for(let d=0;d<=full;d++){
    let w=T;for(let j of idx(ps.length))if(d>>j&1)w-=A[j];w=Math.max(0,w)*mu(d);
    next.set(u|d,(next.get(u|d)||0n)+z*BigInt(w));}
   hist=next;
  }
  let expansion=0n;for(let [u,z] of hist){let F=1n;for(let j of idx(ps.length))if(u>>j&1)F*=BigInt(ps[j]);expansion+=z*(den/F)}
  ok(m6===expansion,"lcmMoments");
  for(let bad=1;bad<=full;bad+=3)for(let s=0;s<=full;s++){
   let D=s&bad,rest=s&~bad,v=0n,six=0n,nm=0n;
   for(let d=D;;d=(d-1)&D){let shift=0;for(let j of idx(ps.length))if(d>>j&1)shift+=A[j];
    let w=BigInt(ramp(rest,A,T-shift));v+=BigInt(mu(d))*w;six+=w**6n;nm++;if(!d)break;}
   ok(v===BigInt(ramp(s,A,T)),"deletedFactorDecompositions");ok(v**6n<=nm**5n*six,"holderBounds");
  }
  out.examples.push({nPrimes:ps.length,T,sixthNumerator:String(m6),denominator:String(den)});
 }
}
for(let l of [3,5,7,11,13,17,19,23,29]){
 let p=BigInt(l),a=p-1n,b=p*p-p-1n;
 ok(a*p>=b&&(b-a)*p<=(p-1n)*b,"localLikelihoods");
 for(let mask=0;mask<64;mask++){
  // local Euler sum over whether l divides the square-divisor variable
  const phi0=mask?p-1n:1n,phi2=p*(p-1n);
  const leftNum=phi2-phi0,leftDen=phi0*phi2;
  const rightNum=b*(mask?a:1n),rightDen=phi2*(mask?b:1n);
  ok(leftNum*rightDen===rightNum*leftDen,"eulerSix");
 }
}
console.log(JSON.stringify(out,null,2));
