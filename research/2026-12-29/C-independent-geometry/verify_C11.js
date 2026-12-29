// Node 16+. Exact BigInt checks for the planted-sign binomial formula.
"use strict";const stat={subsetIdentities:0,binomialSigns:0,slopeChecks:0,tailParameters:0,examples:[]};
function ok(a,k){if(!a)throw Error(k);stat[k]++}
function choose(n,r){let b=1n;for(let i=1;i<=r;i++)b=b*BigInt(n-i+1)/BigInt(i);return b}
for(let k=3;k<=15;k+=2){const j=(k-1)/2,a=400*k,T=(4*j+1)*a/4;
 for(let seed=0;seed<8;seed++){
  const A=Array.from({length:k},(_,i)=>a+(17*i+3*seed)%7-3);
  let total=0n,D=0,sub=new Int32Array(1<<k),card=new Uint8Array(1<<k);
  for(let m=0;m<(1<<k);m++){
   if(m){let x=m&-m,i=31-Math.clz32(x);sub[m]=sub[m^x]+A[i];card[m]=card[m^x]+1}
   ok((sub[m]<T)===(card[m]<=j),"subsetIdentities");
   if(sub[m]<T){let sign=card[m]%2?-1:1;D+=sign;total+=BigInt(sign*(T-sub[m]))}
  }
  const s=j%2?-1n:1n,B=choose(k-1,j),AA=BigInt(A.reduce((v,x)=>v+x,0));
  ok(total*BigInt(k-1)===s*B*(BigInt((k-1)*T)-BigInt(j)*AA),"binomialSigns");
  ok(BigInt(D)===s*B,"slopeChecks");
 }
}
for(let sign of [1,-1])for(let amp of [2,3,10,100,10000,1e6,1e9]){
 let found=false;
 for(let k=9;k<501;k+=2){const j=(k-1)/2;if((j%2?1:-1)!==sign)continue;
  const L=16*(4*j+1),a=4,T=4*j+1;
  // equal markers: bracket=-a/4=-1; >= factor 2 margin for narrow band perturbation
  if(choose(k-1,j)>=2n*BigInt(amp*L)){
   ok(k<100*Math.log(2+amp),"tailParameters");stat.examples.push({sign,amp,k});found=true;break}
 }if(!found)throw Error("no k");
}
console.log(JSON.stringify(stat,null,2));
