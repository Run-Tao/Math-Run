import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);return [n/g,d/g]};
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const eq=(x,y)=>assert.deepEqual(x,y);
const mu=(n)=>{let k=0;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;k++;if(n%p===0)return 0;}if(n>1)k++;return k%2?-1:1;};
function factors(n){let out=[];for(let p=2;p*p<=n;p++)if(n%p===0){out.push(p);while(n%p===0)n/=p;}if(n>1)out.push(n);return out;}
const divs=(n)=>Array.from({length:n},(_,i)=>i+1).filter(i=>n%i===0);
const phi=(n)=>factors(n).reduce((r,p)=>r/p*(p-1),n);
const lcm=(a,b)=>a/gcd(a,b)*b;
const a=(t)=>factors(t).reduce((r,p)=>mul(r,rat(BigInt(p-1),BigInt(p*p-p-1))),[1n,1n]);
let local=0,conditionalSplit=0,occupation=0,models=0,aggregate=0;
for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43,47]){
 const Ap=rat(BigInt(p*(p-1)-1),BigInt(p*(p-1)));
 const ap=a(p);
 eq(mul(Ap,ap),rat(1n,BigInt(p)));local++;
 const inv=rat(BigInt(p),BigInt(p-1));
 eq(mul(mul(Ap,inv),add([1n,1n],mul([-1n,1n],ap))),rat(BigInt((p-1)**2-1),BigInt((p-1)**2)));local++;
}
// Exact split for d=d1*d2 with d1|u, (d2,u)=1.
// Since a([d,u])=a(u)*a(d2), sum over all d1 cancels when u>1.
for(let u=1;u<=100;u++)if(mu(u))for(let v=1;v<=80;v++)if(mu(v)&&gcd(u,v)===1){
 let s=[0n,1n];
 for(let d1 of divs(u)){const d=d1*v;const x=a(lcm(d,u));eq(x,mul(a(u),a(v)));s=add(s,mul([BigInt(mu(d)),1n],x));conditionalSplit++}
 eq(s,u===1?mul([BigInt(mu(v)),1n],a(v)):[0n,1n]);
}
// phi factorization including prime overlap j² and squarefree t.
for(let j=1;j<=40;j++)if(mu(j))for(let t=1;t<=50;t++)if(mu(t)){
 let q=lcm(j*j,t);
 assert.equal(phi(q)*phi(gcd(j,t)),j*phi(j)*phi(t));aggregate++;
}
// Exact occupancy polynomial: its constant (empty u) coefficient is 1.
for(let b=1;b<=8;b++)for(let k=1;k<=b;k++){
 let constant=0;
 for(let mask=0;mask<(1<<b);mask++){
  const pop=(mask.toString(2).match(/1/g)||[]).length;if(pop>=k)continue;
  for(let s=mask;;s=(s-1)&mask){constant+=((s.toString(2).match(/1/g)||[]).length%2?-1:1);if(s===0)break;}
 }
 assert.equal(constant,1);occupation++;
}
// Toy model identity: two disjoint bands, threshold 2. Use simple positive base 7.
const bands=[[3,5],[7,11]],K=2,base=7;
for(let n=13;n<=5000;n++){
 const v=bands.filter(B=>B.some(p=>n%p===0)).length;
 const m=mu(n),unmarked=v<K;
 const A=base*(1+(unmarked?m:0));
 assert(A>=0&&A<=2*base);if(v>=K)assert.equal(A,base);
 if(factors(n).length===1&&m===-1&&n>11)assert.equal(A,0);
 if(unmarked)assert.equal(A*m*m,base*(m*m+m));
 assert.equal(A*m,base*m+(unmarked?base*m*m:0));models++;
}
console.log(JSON.stringify({passed:true,local_euler_exact:local,conditional_split_exact:conditionalSplit,phi_overlap_exact:aggregate,occupancy_constant_exact:occupation,model_exact:models,engine:'V8 / BigInt rational; finite algebra checks only',lean_run:false},null,2));