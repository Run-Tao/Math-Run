// Node.js: node verify-f17-buchstab-rank.mjs (all proof comparisons use BigInt).
const M=500, t=141*M/5, Q=10n**17n, ceil=(a,b)=>(a+b-1n)/b;
let H=Array(t+1).fill(Q), Z=[Q]; // h=0, for u>=0
for(let h=1;h<=Math.floor(t/M);++h){
 let N=Array(t+1).fill(0n);
 for(let j=h*M+1;j<=t;++j)N[j]=N[j-1]+ceil(H[j-M],BigInt(j-1));
 Z.push(N[t]); H=N;
}
const tail=h=>Z.slice(h).reduce((x,y)=>x+y,0n);
function ok(a){if(!a)throw Error("proof comparison failed");}
ok(1000n*tail(6)<291n*Q);ok(1000n*tail(5)<1123n*Q);
// All v-interval endpoints are multiples of 1/6000; s=K/4, gamma=1/60,
// cutoff Lambda=307/1000. cap4omega <= 4*.571 when x+v <= .530.
// F16 upper cf/F bounds are re-used. Rational pairs stored as two BigInts.
const F=(n,d=1)=>[BigInt(n),BigInt(d)], plus=([a,b],[c,d])=>[a*d+b*c,b*d],neg=([a,b])=>[-a,b],
 sub=(a,b)=>plus(a,neg(b)),mul=([a,b],[c,d])=>[a*c,b*d],
 lt=([a,b],[c,d])=>a*d<c*b, min=(a,b)=>lt(a,b)?a:b, max=(a,b)=>lt(a,b)?b:a;
const g=F(1,60),a=F(19,100),b=F(192,1000),D=F(53,100),La=F(307,1000);
const vb=k=>sub(La,mul(F(k,4),g)),vMax=sub(D,a);
let B=mul(max(F(0),sub(vMax,vb(4))),F(2284,1000));
for(let k=4;k<=16;k++){
 const v0=k===16?g:max(g,vb(k+1)),v1=min(vMax,vb(k));
 const Fu=k<=12?F(8,k):min(F(2,3),F(92,10*k));
 B=plus(B,mul(max(F(0),sub(v1,v0)),k===16?F(575,1000):Fu));
}
let gross=sub(sub(mul(sub(F(1),b),F(549,1000)),B),mul(F(4),g));
let net=sub(gross,mul(mul(F(4),g),F(1123,1000)));
ok(lt(F(9,1000),net));ok(lt(F(8,1000),net));
const gcd=(a,b)=>b===0n?a:gcd(b,a%b),str=([a,b])=>{const d=gcd(a,b);return (a/d).toString()+"/"+(b/d).toString();};
const receipt={grid_denominator:M,scale:Q.toString(),last_u:"141/5",tail_h_at_least_6_upper:tail(6).toString()+"/"+Q.toString(),tail_h_at_least_5_upper:tail(5).toString()+"/"+Q.toString(),raw_margin_after_semiprime_and_middle:str(gross),net_after_all_h_at_least_5:str(net),advertised_rank_range:[3,6]};
console.log(JSON.stringify(receipt));