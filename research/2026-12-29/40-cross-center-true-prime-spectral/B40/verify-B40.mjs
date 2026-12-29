import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);let a=n/g,b=d/g;return b<0n?[-a,-b]:[a,b]};
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const neg=([a,b])=>[-a,b];
const sub=(x,y)=>add(x,neg(y));
const inv=([a,b])=>rat(b,a);
const eq=(a,b)=>assert.deepEqual(a,b);
const prime=n=>n>=2&&Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(p=>n%p);
const chi=[
 {q:1,f:n=>1},
 {q:3,f:n=>n%3===0?0:n%3===1?1:-1},
 {q:4,f:n=>n%2===0?0:n%4===1?1:-1},
 {q:5,f:n=>n%5===0?0:[1,4].includes(n%5)?1:-1}
];let crt=0,gram=0,branch=0,bf=0;
for(let i=0;i<chi.length;i++)for(let j=0;j<chi.length;j++)
 for(let d of [7,11,13,7*11])for(let R=1;R<d;R++)if(gcd(R,d)===1){
  const M=lcm(lcm(chi[i].q,chi[j].q),d);let s=0,c=0;
  for(let n=1;n<=M;n++)if(gcd(n,M)===1&&n%d===R){s+=chi[i].f(n)*chi[j].f(n);c++}
  assert.equal(s,i===j?c:0);crt++;
 }
const primes=[7,11,13,17,19,23,29];
for(let m=0;m<=6;m+=2){
 let trunc=[0n,1n],err=[0n,1n],prod=[1n,1n];
 for(let p of primes)prod=mul(prod,rat(BigInt(p-2),BigInt(p-1)));
 for(let mask=0;mask<(1<<primes.length);mask++){
  let w=[1n,1n],k=0;for(let i=0;i<primes.length;i++)if(mask>>i&1){w=mul(w,rat(1n,BigInt(primes[i]-1)));k++;}
  if(k<=m)trunc=add(trunc,k%2?neg(w):w);
  if(k===m+1)err=add(err,w);
 }
 let gap=sub(trunc,prod);assert(gap[0]>=0n);assert(sub(err,gap)[0]>=0n);bf++;
}
for(let X of [150,200,300,500,800]){
 const I=Array.from({length:X},(_,i)=>i+X).filter(prime);
 const centers=[4*X,4*X+2,4*X+8]; // P>N_i-n positive big
 const D=I.filter(n=>centers.some(N=>prime(N-n))),S=I.filter(n=>!D.includes(n));
 if(S.length<8)continue;
 const k=chi.length, G=Array.from({length:k},()=>Array(k).fill(0n)),d=Array(k).fill(0n);
 for(let i=0;i<k;i++)for(let j=0;j<k;j++)G[i][j]=BigInt(S.reduce((s,n)=>s+chi[i].f(n)*chi[j].f(n),0));
 for(let i=0;i<k;i++)d[i]=BigInt(D.reduce((s,n)=>s+chi[i].f(n),0));
 let A=G.map((row,i)=>row.concat(d[i]).map(x=>[x,1n]));let singular=false;
 for(let i=0;i<k;i++){let j=i;while(j<k&&A[j][i][0]===0n)j++;if(j===k){singular=true;break;}
  [A[i],A[j]]=[A[j],A[i]];let f=inv(A[i][i]);A[i]=A[i].map(x=>mul(x,f));
  for(let q=0;q<k;q++)if(q!==i){let g=A[q][i];A[q]=A[q].map((x,l)=>sub(x,mul(g,A[i][l])))}
 }
 if(singular)continue;
 const c=A.map(row=>row[k]);
 const weights=new Map(S.map(n=>[n,c.reduce((v,x,i)=>add(v,mul(x,[BigInt(chi[i].f(n)),1n])),[1n,1n])]));
 for(let i=0;i<k;i++){
  const dst=I.reduce((s,n)=>s+BigInt(chi[i].f(n)),0n);
  const src=S.reduce((s,n)=>add(s,mul(weights.get(n),[BigInt(chi[i].f(n)),1n])),[0n,1n]);eq(src,[dst,1n]);gram++;
 }
 for(let n of S)assert(centers.every(N=>!prime(N-n)));branch+=S.length;
}
console.log(JSON.stringify({passed:true,distinct_primitive_character_CRT_orthogonality:crt,bonferroni_product_bounds:bf,exact_rational_moment_reweight:gram,common_prime_supported_survivors:branch,engine:'V8 exact integer and BigInt rational finite checks (unit weights, not asymptotic Λ)',lean_run:false},null,2));