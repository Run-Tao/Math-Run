// Node 16+, no dependencies; finite identities, no asymptotic claims.
"use strict"; const out={images:0,degreeIdentities:0,sieveRootPairs:0,incidenceIdentities:0,correctionWitnesses:0,diagonalEquivalences:0,integerTailDecompositions:0,samples:[]};
function ok(b,k){if(!b)throw Error(k);out[k]++}
const M=40000,spf=new Uint32Array(M+1);
for(let i=2;i<=M;i++)if(!spf[i])for(let j=i;j<=M;j+=i)if(!spf[j])spf[j]=i;
const isP=n=>n>1&&spf[n]===n;
function factors(n){let a=[];while(n>1){a.push(spf[n]);n/=spf[n]}return a}
for(const [N,U,h] of [[400,15,3],[558,18,4],[1170,20,5],[2556,27,7],[4500,40,9],[8832,48,12]]){
  let root=[];for(let p=2;p<N;p++)if(isP(p)&&N%p){
   let m=N-p,a=factors(m);if(a.length<1||a.length>2||new Set(a).size!==a.length||a.some(q=>q**8<N)||Math.min(p,m)<2*U+3*h+3)continue;root.push(p);
  }
  let E=0,EG=0,max=0,rich=0,edges=[],deg=new Map();
  for(let p of root)for(let u=U+1;u<=2*U;u++)if(isP(p+u)&&isP(p-u)){
   edges.push([p,u]);let m=N-p,sl=0,sr=0;
   for(let j=1;j<=h;j++){sl+=+isP(m-u+h+j);sr+=+isP(m+u-2*h+j)}
   EG+=sl*sr;
   for(let s of [-1,1]){
    const q=p+s*u;deg.set(s+":"+q,1+(deg.get(s+":"+q)||0));
    ok(p===q-s*u&&p-s*u===q-2*s*u&&m===N-q+s*u,"images");
    for(let l of [3,5,7,11,13,17]){
     const roots=[2*q,q,2*(q-N)],factor=[q,2*N-q,N];
     const pairs=+(roots[0]%l===roots[1]%l)+ +((roots[0]-roots[2])%l===0)+ +((roots[1]-roots[2])%l===0);
     ok(pairs===factor.filter(f=>f%l===0).length,"sieveRootPairs");
    }
   }
  }
  for(const [k,v] of deg){const [ss,qq]=k.split(":").map(Number);let recomputed=0;
   for(let u=U+1;u<=2*U;u++){let p=qq-ss*u;if(root.includes(p)&&isP(qq-2*ss*u))recomputed++}
   ok(recomputed===v,"degreeIdentities");
  }
  for(let u=U+1;u<=2*U;u++)for(let j=1;j<=h;j++)for(let k=1;k<=h;k++){
   const d1=h+j,d2=-2*h+k;let local=0;
   for(let p of root)if(isP(p+u)&&isP(p-u)){
    const m=N-p;
    if(!isP(m-u+d1)||!isP(m+u+d2))continue;
    ok((p+u)+(m-u+d1)===N+d1&&(p-u)+(m+u+d2)===N+d2,"correctionWitnesses");
    local++;
   }
   E+=local;if(local)rich++;if(local>max)max=local;
  }
  ok(E===EG,"incidenceIdentities");
  for(let p of root){let m=N-p;for(let u=1;u<=2*U;u++)if(isP(p-u)&&isP(m+u))ok((p-u)+(m+u)===N,"diagonalEquivalences")}
  out.samples.push({N,U,h,roots:root.length,paths:edges.length,allTriples:U*h*h,positiveTriples:rich,fullConfigurations:E,max});
}
for(let n=2;n<1400;n++){
 const ps=[...new Set(factors(n))];let sum=0;
 for(let m=0;m<(1<<ps.length);m++){let v=1;for(let i=0;i<ps.length;i++)if(m>>i&1)v*=1/((ps[i]-1)**2)+2/(ps[i]-1);sum+=v}
 let k=ps.reduce((z,p)=>z*p/(p-1),1);ok(Math.abs(k*k-sum)<1e-9,"integerTailDecompositions");
}
console.log(JSON.stringify(out,null,2));
