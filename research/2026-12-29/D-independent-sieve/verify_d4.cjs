"use strict";
const assert=require("node:assert/strict");
function gcd(a,b){a=Math.abs(a);while(b)[a,b]=[b,a%b];return a;}
function admiss(N,q){return Array.from({length:q},(_,i)=>i).filter(v=>gcd(v,q)===1&&gcd(N-v,q)===1);}
function sign(a,p){a=((a%p)+p)%p;if(a===0)return 0;for(let b=1;b<p;b++)if(b*b%p===a)return 1;return -1;}
let lift=0,signTests=0,smallPrimeExceptions=[];
for(let N=2;N<=100;N+=2)for(let q=1;q<=40;q++)for(let t=1;t<=8;t++){
 const k=q*t,base=admiss(N,q),large=admiss(N,k),bins=new Map(base.map(x=>[x,0]));
 for(const x of large){assert.ok(bins.has(x%q));bins.set(x%q,bins.get(x%q)+1);}
 assert.equal(large.length%base.length,0);for(const [_,n] of bins)assert.equal(n,large.length/base.length);lift++;}
for(const N of [8,10,24,36,70,110,210])for(const J of [[5],[7],[11],[5,7],[5,11],[7,11],[5,7,11]]){
 const q=J.reduce((a,b)=>a*b,1),v=admiss(N,q),sum=v.reduce((a,b)=>a+J.reduce((x,l)=>x*sign(b,l),1),0);
 let num=1,den=1;for(const l of J){if(N%l===0){num=0;}else{num*=-sign(N,l);den*=l-2;}}
 assert.equal(sum*den,v.length*num===0?0:v.length*num);assert.ok(Math.abs(sum)*3<=v.length);signTests++;}
for(const N of [8,10]){let v=admiss(N,3);assert.equal(v.length,1);smallPrimeExceptions.push({N,admissible:v,constantSign:sign(v[0],3)});}
console.log(JSON.stringify({CRTUniformFiberChecks:lift,quadraticCharacterMeanChecks:signTests,mod3Counterexamples:smallPrimeExceptions},null,2));