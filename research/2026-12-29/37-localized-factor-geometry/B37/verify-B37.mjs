import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);return [n/g,d/g]};
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
function factors(n){let out=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0)n/=p,k++;out.push([p,k]);}if(n>1)out.push([n,1]);return out}
const mu=n=>{let f=factors(n);return f.some(x=>x[1]>1)?0:f.length%2?-1:1};
const a=n=>factors(n).reduce((w,[p])=>mul(w,rat(BigInt(p-1),BigInt(p*p-p-1))),[1n,1n]);
const divs=n=>Array.from({length:n},(_,i)=>i+1).filter(i=>n%i===0);
const lcm=(a,b)=>a/gcd(a,b)*b;
let ratios=0,splits=0,signed=0,aggregate=0;
for(let p of [3,5,7,11,13,17,19,23,29,31,37,41,43]){
 const ap=a(p),inv=[ap[1],ap[1]-ap[0]];
 assert.deepEqual(mul(ap,inv),rat(BigInt(p-1),BigInt(p*(p-2))));ratios++;
}
for(let u of [11,13,17,19,11*17,13*19])for(let v of [1,3,5,7,3*5,3*7,5*7])for(let d2=1;d2<=45;d2++)if(mu(d2)&&gcd(d2,u*v)===1){
 let s=[0n,1n];for(let d1 of divs(v)){
  const d=d1*d2;assert.deepEqual(a(lcm(u*d,v)),mul(mul(a(u),a(v)),a(d2)));
  s=add(s,mul([BigInt(mu(d1)),1n],a(lcm(u*d,v))));splits++;
 }
 assert.deepEqual(s,v===1?mul(a(u),a(d2)):[0n,1n]);
}
for(let u of [11,13,17,19,11*17,13*19])for(let d=1;d<=30;d++)if(mu(d)&&gcd(d,u)===1)
 for(let v of [1,3,5,7,15,21]){let l=lcm(u*d,v);
 for(let j=1;j<=60;j++){
  let P=l*j;
  const lhs=mu(P)**2*mu(P/u)*mu(d);
  const rhs=mu(l/u)*mu(d)*mu(j)*(gcd(j,l)===1?1:0);
  assert.equal(lhs,rhs);signed++;
 }
}
const phi=n=>factors(n).reduce((s,[p])=>s/p*(p-1),n);
for(let u of [11,13,17,19,11*17,13*19])for(let v of [1,3,5,7,15,21])for(let j=1;j<=30;j++)if(mu(j)){
 const t=u*v,q=lcm(j*j,t);
 assert.equal(phi(q)*phi(gcd(j,t)),j*phi(j)*phi(t));aggregate++;
}
console.log(JSON.stringify({passed:true,exact_local_ratio:ratios,nontrivial_avoidance_split: splits,signed_cofactor_lcm_identity:signed,phi_overlap:aggregate,engine:'V8 BigInt rational and exact integers',lean_run:false},null,2));