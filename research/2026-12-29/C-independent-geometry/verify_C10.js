// Node 16+, no dependencies. Finite tests do NOT verify the asymptotic sieve or BV.
"use strict";const out={rampPrefix:0,shortMarkerEquality:0,secantMajorant:0,secantLimit:0,realMarkedNegative:0,actualExamples:[],balancedSupport:0,triangularSlope:0};
function ok(x,k){if(!x)throw Error(k);out[k]++}
function spline(A,t){let z=0;for(let j=0;j<(1<<A.length);j++){let s=0,b=1;
 for(let i=0;i<A.length;i++)if((j>>i)&1){s+=A[i];b=-b}z+=b*Math.max(0,t-s)}return z}
for(let L=10;L<=80;L++)for(let T=1;2*T<L-1;T+=3)for(let a=T+1;2*a<L;a+=2){
 for(let t=0;t<=T;t++){ok(spline([L],t)===spline([a,L-a],t),"rampPrefix");
 ok([L].filter(x=>x<=t).length===[a,L-a].filter(x=>x<=t).length,"shortMarkerEquality")}
}
for(let L=9;L<75;L++)for(let a=1;2*a<=L;a++)for(let b=1;b<L/2;b++){
  const d=(spline([a,L-a],L/2)-spline([a,L-a],L/2-b))/b;
  const dp=(spline([L],L/2)-spline([L],L/2-b))/b;
  ok(d>=0&&d<=1&&dp===1,"secantMajorant");
  ok(!d||a>L/2-b,"balancedSupport");if(a<L/2-b)ok(d===0,"secantLimit");
}
for(let a=9;a<=10;a++)for(let b=11;b<=12;b++)for(let t=13;t<18;t++){
  ok(spline([a,b,211,217,240,1000-a-b-211-217-240],t+1)-spline([a,b,211,217,240,1000-a-b-211-217-240],t)===-1,"triangularSlope");
}
const M=120000,sp=new Uint32Array(M+1);
for(let j=2;j<=M;j++)if(!sp[j])for(let k=j;k<=M;k+=j)if(!sp[k])sp[k]=j;
function factors(n){let s=[];while(n>1){s.push(sp[n]);n/=sp[n]}return s}
for(const N of [2002,4112,8888,16384,32768,65536,100002]){
 let nSeen=0;for(let p=Math.ceil(N/3);p<=2*N/3;p++)if(sp[p]===p){
  const m=N-p,A=factors(m);
  if(A.length<2||new Set(A).size!==A.length||A[0]!==3||A[1]!==5||A[2]===7)continue;
  const deriv=(T)=>{let z=0;for(let i=0;i<(1<<A.length);i++){
   let d=1,s=1;for(let j=0;j<A.length;j++)if(i>>j&1){d*=A[j];s=-s}if(d<=T)z+=s}return z};
  ok(deriv(2)===1&&deriv(6)===-1,"realMarkedNegative");nSeen++;
 }
 out.actualExamples.push({N,valid:nSeen});
}
console.log(JSON.stringify(out,null,2));
