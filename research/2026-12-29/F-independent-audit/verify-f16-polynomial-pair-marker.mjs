// Node >=18. Exact rational margin and finite examples, not a proof of the asymptotic sieve.
const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n;};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const d=gcd(a,b);return b<0n?[-a/d,-b/d]:[a/d,b/d]};
const add=(a,b)=>q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
function atanhLog(u,m,upper){let a=u,S=q(0),t=mul(u,u);for(let j=0;j<m;j++){S=add(S,div(a,q(2*j+1)));a=mul(a,t);}if(upper)S=add(S,div(a,mul(q(2*m+1),sub(q(1),t))));return mul(q(2),S);}
if(!lt(q(1098,1000),atanhLog(q(1,2),7,false)))throw Error('log3');
let I=q(0);const cells=128;
for(let i=0;i<cells;i++){const u=q(i+1,2*cells+i+1);I=add(I,div(atanhLog(u,5,true),q(2*cells+i)));}
if(!lt(I,q(15,100)))throw Error('log integral');
let HH=q(0);for(let i=1;i<=40;i++)HH=add(HH,q(1,i));let term=q(1),E=q(1);for(let i=1;i<=30;i++){term=div(mul(term,HH),q(i));E=add(E,term);}
if(!lt(q(41),mul(q(57,100),E)))throw Error('Euler constant');
let fac=1n;for(let i=1n;i<=28n;i++)fac*=i;if(!lt(q(2,fac),q(1,1000)))throw Error('Buchstab tail');
const a=q(19,100),b=q(192,1000),D=q(53,100),g=q(1,60),t=sub(sub(sub(q(1,2),b),mul(q(4),g)),q(1,1000));
const margin=sub(sub(sub(mul(sub(q(1),b),q(1098,2000)),mul(sub(t,g),q(115,200))),mul(mul(q(4),sub(sub(D,a),t)),q(571,1000))),mul(q(4),g));
if(!lt(q(2,100),margin))throw Error('signed margin');
// Examples in the actual interval where r=7 is eligible; rough exponent here is asymptotically weak at these small N.
let centers=0,records=0,minCases=1e9,sample=null;
const max=27500,spf=Array(max+1).fill(0);
for(let i=2;i<=max;i++)if(!spf[i])for(let j=i;j<=max;j+=i)if(!spf[j])spf[j]=i;
const pp=[];for(let i=2;i<=max;i++)if(spf[i]===i)pp.push(i);
for(let N=25800;N<=27500;N+=100){
 const n0=BigInt(N),r=7n;if(!(r**100n>n0**19n&&r**125n<=n0**24n))continue;
 let local=0;
 for(let P=7;P<N;P+=7){
   const n=N-P;if(spf[n]!==n||N%n===0)continue;
   let m=P,fs=[];while(m>1){const p=spf[m];fs.push(p);m/=p;}
   if(fs.length<3||fs.length>30||new Set(fs).size<fs.length||BigInt(fs[0])**60n<=n0)continue;
   const Q=fs.find(p=>p!==7&&(7n*BigInt(p))**100n>n0**53n);
   if(!Q)continue;
   if((7n*BigInt(Q))**60n>n0**59n)throw Error('cofactor upper');
   local++;if(!sample)sample={N,n,P,r:7,q:Q,factors:fs};
 }
 centers++;minCases=Math.min(minCases,local);records+=local;
}
const receipt={area_upper_lt_015:true,raw_margin_lower:margin.map(String).join('/'),explicit_ordinal_cap:30,even_centers:centers,actual_distinct_prime_examples:records,minimum_examples_per_tested_center:minCases,first:sample};console.log(JSON.stringify(receipt));