// Deterministic Node/V8 enumeration, exact arithmetic at the chosen scales.
"use strict";const M=30000,spf=new Uint32Array(M+1);
for(let p=2;p<=M;p++)if(!spf[p])for(let n=p;n<=M;n+=p)if(!spf[n])spf[n]=p;
const P=n=>n>=2&&spf[n]===n;
function fs(n){let a=[];while(n>1){a.push(spf[n]);n/=spf[n]}return a}
const out={fiberSplits:0,primeMinoritySums:0,rootBijections:0,dilationPrimeCases:0,restrictedWeightSwaps:0,samples:[]};
function ok(v,k){if(!v)throw Error(k);out[k]++}
function mod(x,l){return (x%l+l)%l}
for(const [N,U,h] of [[958,17,5],[1458,21,6],[2352,25,7],[4500,30,7],[8832,32,8],[16002,41,9]]){
 const roots=[];
 for(let p=3;p<N;p+=2)if(P(p)&&N%p){
  const m=N-p,f=fs(m);
  if(Math.min(p,m)>=2*U+3*h+3&&f.length>=1&&f.length<=2&&new Set(f).size===f.length&&f.every(r=>r**8>=N))
   roots.push({p,m,r:f.length===1?1:f[0],t:f.at(-1)});
 }
 let cells=0,all=0,prime=0,fib=0,by=new Map(),wRows=0,rat=0;
 for(let u=U+1;u<=2*U;u++)for(let k=1;k<=h;k++)for(let v=1;v<=h;v++){
  let ap=h+k,am=-2*h+v;let count=0,pc=0,rr=new Map(),cellid=cells++;
  const A=[N,N-u,N+u,0,u-ap,-u-am]; // forbidden roots in m
  for(const x of roots){
   if(!P(x.p-u)||!P(x.p+u)||!P(x.m-u+ap)||!P(x.m+u+am))continue;
   count++;if(x.r===1)pc++;else{rr.set(x.r,1+(rr.get(x.r)||0));
    ok(x.p+x.r*x.t===N&&P(x.r)&&P(x.t)&&x.r<x.t,"primeMinoritySums")}
  }
  let ss=0;for(let [r,vv] of rr){ss+=vv;if(!by.has(r))by.set(r,0);by.set(r,by.get(r)+1);wRows+=1/r;}
  ok(count===pc+ss,"fiberSplits");all+=count;prime+=pc;fib+=rr.size;
  if(cellid%47===0)for(let r of [3,5,7,11,13,17,19])for(let ell of [2,3,5,7,11,13,17,19,23]){
   const rootnum=new Set(A.map(a=>mod(a,ell))).size;
   let actual=0;for(let t=0;t<ell;t++)if(t===0||A.filter(a=>a!==0).some(a=>mod(r*t-a,ell)===0))actual++;
   if(ell!==r)ok(rootnum===actual,"rootBijections");
   else {let kills=A.filter(a=>a!==0).some(a=>mod(a,r)===0);
    ok(actual===(kills?ell:1),"dilationPrimeCases");}
  }
 }
 for(let [r,z] of by)rat+=z/r;
 ok(Math.abs(wRows-rat)<=1e-7,"restrictedWeightSwaps");
 out.samples.push({N,totalCells:cells,witnesses:all,primeRoots:prime,semiprimeRoots:all-prime,nonemptyCompositeFibres:fib,distinctDilationPrimes:by.size});
}
console.log(JSON.stringify(out,null,2));
