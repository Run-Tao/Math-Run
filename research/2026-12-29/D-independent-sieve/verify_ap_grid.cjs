"use strict";
const assert=require('node:assert/strict');
// Exact Eratosthenes membership; searches arithmetic-progression rows and columns,
// not just an unrestricted K(3,3). No probabilistic primality test.
const N=10000000,Q=3,is=new Uint8Array(N+1);is.fill(1,2);
for(let p=2;p*p<=N;p++)if(is[p])for(let m=p*p;m<=N;m+=p)is[m]=0;
let witness=null;
outer:for(let u=32;u<512;u++)if(is[u]&&u%Q===2)
 for(let d=Q;u+2*d<512;d+=Q)if(is[u+d]&&is[u+2*d]){
  const cols=[],rows=[u,u+d,u+2*d],common=new Set();
  for(let v=4096;v<220000;v++)if(v%Q===1&&is[v]&&rows.every(r=>{
   let p=N-r*v;return p>=N/8&&p<=7*N/8&&is[p];})){cols.push(v);common.add(v);}
  for(const v of cols)for(const mid of cols){let e=mid-v;if(e<=0)continue;
   if(common.has(v+2*e)){
    const ss=[v,v+e,v+2*e],primeGrid=rows.map(r=>ss.map(s=>N-r*s));
    assert.equal(new Set(primeGrid.flat()).size,9);assert.ok(primeGrid.flat().every(p=>is[p]));
    const A=primeGrid;for(let i=0;i<3;i++){assert.equal(A[i][0]+A[i][2],2*A[i][1]);
      assert.equal(A[0][i]+A[2][i],2*A[1][i]);}
    assert.equal(A[1][1]-A[1][0]-A[0][1]+A[0][0],-d*e);
    witness={N,Q,u,d,v,e,rows,columns:ss,primeGrid,mixedDifference:-d*e,
      meaning:"one finite array, not verification of an asymptotic theorem"};break outer;}}}
assert.ok(witness);console.log(JSON.stringify(witness,null,2));