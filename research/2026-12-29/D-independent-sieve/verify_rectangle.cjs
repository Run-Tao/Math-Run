"use strict";
const assert=require('node:assert/strict');
const N=10000000,Q=3,prime=new Uint8Array(N+1);prime.fill(1,2);for(let i=2;i*i<=N;i++)if(prime[i])for(let j=i*i;j<=N;j+=i)prime[j]=0;
const rows=[],cols=[];
for(let r=128;r<256;r++)if(prime[r]&&r%Q===2)rows.push(r);
for(let s=4096;s<70000;s++)if(prime[s]&&s%Q===1)cols.push(s);
let common=cols,used=[];
for(let t=0;t<5;t++){let best=[],chosen=0;for(const r of rows){if(used.includes(r))continue;
  const v=common.filter(s=>{const p=N-r*s;return p>=N/8&&p<=7*N/8&&prime[p]===1;});
  if(v.length>best.length){best=v;chosen=r;}}
 if(!chosen)break;used.push(chosen);common=best;}
const allP=used.flatMap(r=>common.map(s=>N-r*s)),unique=new Set(allP);
assert.equal(unique.size,allP.length);assert.ok(allP.every(p=>prime[p]===1));
assert.ok(used.every(r=>prime[r]===1&&r%Q===2)&&common.every(s=>prime[s]===1&&s%Q===1));
assert.ok(used.length>=4&&common.length>=4);
console.log(JSON.stringify({N,Q,interval:[N/8,7*N/8],rows:used,columns:common,rectangle:used.map(r=>common.map(s=>N-r*s)),distinctPrimeOutputs:unique.size,theoremNotTestedAsymptotically:true},null,2));