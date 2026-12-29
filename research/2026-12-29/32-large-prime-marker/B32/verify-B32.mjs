import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);let a=n/g,b=d/g;return b<0n?[-a,-b]:[a,b]};
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const inv=([a,b])=>rat(b,a);
const eq=(a,b)=>assert.deepEqual(a,b);
function factor(n){let out=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0)n/=p,k++;out.push([p,k]);}if(n>1)out.push([n,1]);return out;}
const mu=(n)=>{let a=factor(n);return a.some(x=>x[1]>1)?0:a.length%2?-1:1};
const phi=(n)=>factor(n).reduce((r,[p])=>r/p*(p-1),n);
const h=(n)=>factor(n).reduce((r,[p])=>mul(r,rat(1n,BigInt(p-2))),[1n,1n]);
let energy=0,crt=0,raw=0,comparison=0,modN=0;
for(const N of [6,14,30,42,66,90,210])for(let z=2;z<=25;z++){
 const support=Array.from({length:z},(_,i)=>i+1).filter(d=>mu(d)&&gcd(d,N)===1&&d%2===1);
 const H=support.reduce((r,d)=>add(r,h(d)),[0n,1n]); const ls=new Map();
 for(const d of support){
   const U=support.filter(k=>k*d<=z&&gcd(k,d)===1).reduce((r,k)=>add(r,h(k)),[0n,1n]);
   ls.set(d,mul(mul(mul([BigInt(mu(d)*phi(d)),1n],h(d)),inv(H)),U));
 }
 eq(ls.get(1),[1n,1n]);let S=[0n,1n];
 for(const d of support)for(const e of support)S=add(S,mul(mul(ls.get(d),ls.get(e)),rat(1n,BigInt(phi(lcm(d,e))))));
 eq(S,inv(H));energy++;
}
for(let r=2;r<40;r++)for(let N=1;N<r;N++)if(gcd(N,r)===1){
 let c=0;for(let u=0;u<r;u++)for(let v=0;v<r;v++)if(u*v%r===N){c++;assert.equal(gcd(u,r),1);assert.equal(gcd(v,r),1);}
 assert.equal(c,phi(r));crt++;
}
const ps=[3,5,7,11,13,17,19,23];
for(let N=30;N<150;N+=2)for(const a of ps)for(const b of ps)if(a!==b&&gcd(a*b,N)===1){
 for(let h0=1;h0*Math.max(a,b)<N;h0++){const n1=N-a*h0,n2=N-b*h0;if(gcd(n1*n2,N)!==1)continue;
  for(const [r] of factor(gcd(n1,n2)))if(r>2){assert.equal((a-b)%r,0);assert.equal(gcd(n1/r,a),1);assert.equal((r*(n1/r)-N)%a,0);raw++;}
 }
 for(let k=1;k<N;k++)if(gcd(k,N)===1)for(let l=1;l<N;l++)if(gcd(l,N)===1&&(b*k-a*l)%N===0){
  const t=(b*k-a*l)/N;if(!t||Math.abs(t)>4*Math.max(a,b))continue;
  for(const [r] of factor(gcd(k,l)))if(r>8&&Math.abs(t/r)<Math.min(a,b)){
   assert.equal(t%r,0);const u=k/r,v=l/r;
   assert.equal(b*u-a*v,N*(t/r));assert(gcd(u,a)===1&&gcd(v,b)===1);comparison++;
  }
 }
}
for(let N=4;N<=100;N+=2)for(let n=1;n<N;n++)for(let v=1;v<N;v++){
 assert.equal((n+v)%N===0,n+v===N);modN++;
}
console.log(JSON.stringify({passed:true,selberg_exact:energy,unit_product_residues:crt,raw_common_prime_congruences:raw,comparison_divided_congruences:comparison,macro_mod_N_equality:modN,sieve_total_factor:4*Math.log(2),ideal_level_factor:2*Math.log(2),slice_0_point1:4*Math.log(1/0.9),engine:'V8 / BigInt rational and integers; finite checks only',lean_run:false},null,2));