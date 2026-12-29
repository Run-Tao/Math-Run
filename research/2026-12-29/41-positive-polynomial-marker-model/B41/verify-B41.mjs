import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);let a=n/g,b=d/g;return b<0n?[-a,-b]:[a,b]};
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const neg=([a,b])=>[-a,b],sub=(a,b)=>add(a,neg(b)),inv=([a,b])=>rat(b,a);
const eq=(a,b)=>assert.deepEqual(a,b);
const prime=n=>n>=2&&Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(p=>n%p!==0);
const chi=[
{q:1,f:n=>1},
{q:3,f:n=>n%3===0?0:n%3===1?1:-1},
{q:4,f:n=>n%2===0?0:n%4===1?1:-1},
{q:5,f:n=>n%5===0?0:[1,4].includes(n%5)?1:-1}
];
const sets=[[7,11,13],[17,19,23]];
let crt=0,norm=0,support=0,mom=0,positiveBlocks=0,solved=0;
for(let Ni of [[30,42],[50,64],[90,106]]){
 const Bs=sets.map((B,i)=>B.filter(p=>gcd(p,Ni[i])===1));
 const H=Bs.map(B=>B.reduce((s,p)=>add(s,rat(1n,BigInt(p-1))),[0n,1n]));
 let main=[0n,1n];for(let p of Bs[0])for(let q of Bs[1])main=add(main,rat(1n,BigInt((p-1)*(q-1))));
 eq(main,mul(H[0],H[1]));norm++;
 for(let i=0;i<chi.length;i++)for(let j=0;j<chi.length;j++)for(let p of Bs[0])for(let q of Bs[1]){
  const d=p*q,M=lcm(lcm(chi[i].q,chi[j].q),d);
  let s=0,c=0;
  for(let n=1;n<=M;n++)if(gcd(n,M)===1&&(n-Ni[0])%p===0&&(n-Ni[1])%q===0){s+=chi[i].f(n)*chi[j].f(n);c++;}
  assert.equal(s,i===j?c:0);crt++;
 }
}
for(let X of [200,500,1000,2000,5000,8000]){
 const N=[4*X,4*X+2],Bs=sets.map((B,i)=>B.filter(p=>gcd(p,N[i])===1));
 const H=Bs.map(B=>B.reduce((s,p)=>add(s,rat(1n,BigInt(p-1))),[0n,1n]));
 const I=Array.from({length:X},(_,i)=>X+i).filter(prime),W=new Map();
 for(let n of I){
  const w=Bs.reduce((s,B,i)=>mul(s,mul([BigInt(B.filter(p=>(N[i]-n)%p===0).length),1n],inv(H[i]))),[1n,1n]);
  if(w[0]>0n){W.set(n,w);assert(N.every(Ni=>!prime(Ni-n)));support++;}
 }
 let k=chi.length, G=Array.from({length:k},()=>Array.from({length:k},()=>[0n,1n])),d=Array.from({length:k},()=>[0n,1n]);
 for(let i=0;i<k;i++){
  for(let j=0;j<k;j++)for(const [n,w] of W)G[i][j]=add(G[i][j],mul(w,[BigInt(chi[i].f(n)*chi[j].f(n)),1n]));
  d[i]=[BigInt(I.reduce((s,n)=>s+chi[i].f(n),0)),1n];
  for(const [n,w] of W)d[i]=sub(d[i],mul(w,[BigInt(chi[i].f(n)),1n]));
 }
 let A=G.map((r,i)=>r.concat([d[i]])),singular=false;
 for(let i=0;i<k;i++){let j=i;while(j<k&&A[j][i][0]===0n)j++;if(j===k){singular=true;break;}
  [A[i],A[j]]=[A[j],A[i]];let f=inv(A[i][i]);A[i]=A[i].map(x=>mul(x,f));
  for(let j=0;j<k;j++)if(j!==i){let g=A[j][i];A[j]=A[j].map((x,l)=>sub(x,mul(g,A[i][l])))}
 }
 if(singular)continue;solved++;
 const c=A.map(row=>row[k]),Wp=new Map([...W].map(([n,w])=>[n,mul(w,c.reduce((s,x,i)=>add(s,mul(x,[BigInt(chi[i].f(n)),1n])),[1n,1n]))]));
 if([...Wp.values()].every(w=>w[0]>=0n))positiveBlocks++;
 for(let i=0;i<k;i++){
  const dst=[BigInt(I.reduce((s,n)=>s+chi[i].f(n),0)),1n];
  let src=[0n,1n];for(const [n,w] of Wp)src=add(src,mul(w,[BigInt(chi[i].f(n)),1n]));eq(src,dst);mom++;
 }
}
console.log(JSON.stringify({passed:true,crt_primitive_orthogonality_exact:crt,marker_normalization_exact:norm,true_prime_support_examples:support,reweighted_moments_exact:mom,solved_blocks:solved,nonnegative_small_reweighted_blocks_observed:positiveBlocks,engine:'V8 exact integer/BigInt rational finite checks with unit weights; positivity observed at finite sizes, theorem asymptotic',lean_run:false},null,2));