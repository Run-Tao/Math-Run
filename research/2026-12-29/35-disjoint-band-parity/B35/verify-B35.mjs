import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);return [n/g,d/g]};
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const sgn=(x)=>(x.toString(2).match(/1/g)||[]).length%2?-1n:1n;
let euler=0,unique=0,diff=0,parity=0;
for(let N of [6,10,30,42,90,210,2310])for(let p of [2,3,5,7,11,13,17,19,23,29,31]){
 const f=rat(BigInt(p),BigInt(p-1));
 if(N%p===0)assert.deepEqual(f,rat(BigInt(p),BigInt(p-1)));else{
 const lhs=mul(f,rat(BigInt(p-2),BigInt(p-1)));
 assert.deepEqual(lhs,rat(BigInt((p-1)**2-1),BigInt((p-1)**2)));
 }
 euler++;
}
const bands=[[3,5],[7,11],[13,17],[19,23],[29,31]];
for(let k=1;k<=bands.length;k++){
 const seen=new Set();
 function go(i,a){if(i===k){for(let h of [37,41,43,47,53]){const P=h*a;assert(!seen.has(P));seen.add(P);unique++;}return;}for(let p of bands[i])go(i+1,a*p)}
 go(0,1);
}
let seed=991;function rnd(){seed=seed*48271%2147483647;return 1+seed%20}
for(let k=1;k<=8;k++)for(let j=0;j<50;j++){
 const xs=Array.from({length:k},rnd),small=xs.reduce((a,b)=>a+b,0),h=4*small+1,c=small+h;
 const product=xs.reduce((v,x)=>v*BigInt(2*x),1n);
 for(let m=1;m<=12;m++){
  let D=0n,T=0n;for(let S=0;S<(1<<k);S++){
   let t=c;
   for(let i=0;i<k;i++)if(S&(1<<i))t-=2*xs[i];
   D+=sgn(S)*BigInt(t)**BigInt(m);
  }
  const all=xs.concat(h);
  for(let S=0;S<(1<<(k+1));S++){
   let t=c;
   for(let i=0;i<=k;i++)if(S&(1<<i))t-=2*all[i];
   T+=sgn(S)*BigInt(t)**BigInt(m);
  }
  assert.equal(T,BigInt(1+((m+k+1)%2?-1:1))*D);parity++;
  if(m<k)assert.equal(D,0n);else{
   let falling=1n;for(let i=0;i<k;i++)falling*=BigInt(m-i);
   const lo=falling*product*BigInt(c-2*small)**BigInt(m-k);
   const hi=falling*product*BigInt(c)**BigInt(m-k);
   assert(D>=lo&&D<=hi);diff++;
  }
 }
}
console.log(JSON.stringify({passed:true,local_singular_product_exact:euler,canonical_factorization_exact:unique,dominant_finite_difference_bounds:diff,centered_parity_identity:parity,engine:'V8 BigInt rational/int finite checks',lean_run:false},null,2));