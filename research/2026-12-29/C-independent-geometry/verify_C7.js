// Node >=16. Deterministic finite identity tests, not an asymptotic proof.
"use strict";
const out={chenCore:0,weights:0,starVectors:0,edgeDoubleCount:0,parityIdentities:0,localFactors:0,inclusions:0,samples:[]};
function ok(v,k){if(!v)throw Error(k);out[k]++;}
const M=150000,spf=new Uint32Array(M+1);
for(let p=2;p<=M;p++)if(!spf[p])for(let n=p;n<=M;n+=p)if(!spf[n])spf[n]=p;
const prime=n=>n>=2&&spf[n]===n;
function factor(n){let a=[];while(n>1){a.push(spf[n]);n/=spf[n];}return a}
for(let N=400;N<=4400;N+=62){
 let T2=0,roughP2=0,nonSF=0,smallP=0,origin=0,B=new Set();
 const medium=x=>x**8>=N&&x**3<N;
 for(let m=2;m<N;m++){
  let fs=factor(m);if(fs.length===3&&medium(fs[0])&&fs[1]**3>=N&&fs.every(x=>N%x))B.add(N-m);
 }
 for(let p=2;p<N;p++)if(prime(p)&&N%p){
  let m=N-p,fs=factor(m);if(fs.some(x=>x**8<N))continue;
  let med=new Set(fs.filter(medium)).size,w2=2-med;
  T2+=w2;
  if(m===1){origin++;continue}
  let sf=new Set(fs).size===fs.length;
  if(!sf){nonSF++;continue}
  if(fs.length<=2){roughP2++;continue}
  if(med>=2){ok(w2<=0,"weights");continue}
  ok(med===1&&fs.length===3,"weights");
  if(p**3<N){smallP++;continue}
  ok(B.has(p),"weights");
 }
 for(let a of B)if(factor(a).every(x=>x**3>=N||N%x===0))T2--;
 ok(T2<=2*(roughP2+nonSF+smallP+origin),"chenCore");
}
for(const [N,h] of [[800,12],[1458,16],[2500,12],[3000,16],[5336,16],[11664,20]]){
 const D=[...Array(h)].map((_,i)=>i+1);
 const mset=[];for(let p=2;p<N;p++)if(prime(p)&&N%p){
  let m=N-p,fs=factor(m);
  if(Math.min(m,p)<(N/(Math.log(N)**4))||m<=2*h+2||m<2||fs.length>2||new Set(fs).size!==fs.length||fs.some(x=>x**8<N))continue;
  mset.push(m);
 }
 let E=0,viaRows=0,max=0,rich=0;
 for(let m of mset){
  let left=0,right=0;
  for(let j of D){left+=+prime(m-2*h+j);right+=+prime(m+h+j)}
  viaRows+=left*right;
 }
 for(let j of D)for(let k of D){
  const a=j-2*h,b=k+h; let K=0,S=0,G=0;
  for(let m of mset)if(prime(m+a)&&prime(m+b)){K++;S+=prime(m)?-1:1;G+=+prime(m)}
  E+=K;max=Math.max(K,max);if(K)rich++;ok(K-S===2*G,"parityIdentities");
  // Within the positive trimmed boxes evenness restrictions are exact (prime 2 not a leaf).
  ok(!K||(!(a%2)&&!(b%2)),"starVectors");
  for(let ell of [3,5,7,11,13,17]){
   let roots=[0,N,-a,-b],counts=new Map();
   for(let t of roots){let v=(t%ell+ell)%ell;counts.set(v,(counts.get(v)||0)+1)}
   const pairs=[...counts.values()].reduce((v,c)=>v+c*(c-1)/2,0);
   ok(roots.length-counts.size<=pairs,"localFactors");
  }
 }
 ok(E===viaRows,"edgeDoubleCount");out.samples.push({N,h,k:mset.length,activeVectorPairs:rich,all:h*h,incidences:E,max});
}
for(let H of [8,16,32,48])for(let B of [-H*3,H])for(let a=0;a<H/4;a++)
 for(let N of [900,1200])for(let p=100;p<160;p++){
  const t=p-a,q=N-p;ok(N-t+B>=q+B&&N-t+B+3*H/4<=q+B+H,"inclusions");
 }
console.log(JSON.stringify(out,null,2));
