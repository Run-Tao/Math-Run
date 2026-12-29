
const g=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a};
const R=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=g(a,b);return[a/d,b/d]};
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],min=(a,b)=>lt(a,b)?a:b;
const Q=10n**16n;const ceil=a=>(a[0]*Q+a[1]-1n)/a[1];
const gamma=R(94,1000),Ymax=R(1,3),Ymin=R(332,1000),t0=R(9958,10000),lam=R(4948,10000);
let m=0n,sw=0n,n=0;
function upperF(s){if(!lt(s,R(4)))return R(575,1000);if(!lt(R(3),s))return div(R(2),s);return min(R(2,3),div(R(23,10),s))}
function logUp(x){let z=div(sub(x,R(1)),add(x,R(1))),z2=mul(z,z),z3=mul(z,z2),z5=mul(z3,z2),z7=mul(z5,z2);return mul(R(2),add(add(z,div(z3,R(3))),add(div(z5,R(5)),div(z7,mul(R(7),sub(R(1),z2))))))}
for(let i=9400;i<33334;i++){
 let left=R(i,100000),right=min(R(i+1,100000),Ymax);if(!lt(left,right))continue;
 let width=sub(right,left),s=div(sub(lam,right),gamma);
 m+=ceil(mul(R(1,2),mul(upperF(s),div(width,left))));
 let x=div(sub(sub(R(1),left),Ymin),Ymin);
 let int=div(logUp(x),mul(left,sub(t0,left)));
 sw+=ceil(mul(mul(R(2),gamma),mul(width,int)));n++;
}
let remain=549n*Q/1000n-m-sw;
console.log("medium",m.toString(),"switch",sw.toString(),"remain",remain.toString(),"cells",n);

if(!(remain>3n*Q/1000n))throw Error("tiny marker raw lower margin");
if(!(16n*3n*1000n>500n*94n))throw Error("true detector lower .005");
let count=0;const ck=(v,msg)=>{if(!v)throw Error(msg);count++};
const subs=a=>{let z=[];for(let m=0;m<(1<<a.length);m++){let s=0,j=0;for(let i=0;i<a.length;i++)if(m>>i&1){s+=a[i];j++}z.push([s,j])}return z};
function FG(a,t2){let f=0,g2=0;for(let [s,j] of subs(a)){let v=Math.max(0,t2-2*s),e=j%2?-1:1;f+=e*v;g2+=e*v*v}return[f,g2]}
let seed=67890;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let j=1;j<=9;j++)for(let i=0;i<250;i++){
 let a=Array.from({length:j},()=>1+rnd(80)),B=a.reduce((x,y)=>x+y,0),mu=j%2?-1:1;
 let [f,g2]=FG(a,B),D4=2*B*(1-mu)*f+(1+mu)*g2;
 let exact=j===1?4*B*B:j===2?8*a[0]*a[1]:0;
 ck(D4===exact,"all rank midpoint exact detector");
 for(let t2 of [1,B,Math.max(1,B-rnd(B)),Math.min(2*B-1,B+rnd(B))]){
   let [f1,g1]=FG(a,t2),[f2,g2r]=FG(a,2*B-t2);
   let L2=f1-mu*f2,Q4=g1+mu*g2r+2*(B-t2)*L2;
   ck(L2===(j===1?2*B:0),"reflected linear detector");
   ck(Q4===(j===2?8*a[0]*a[1]:0),"reflected quadratic detector");
   ck(2*B*L2+Q4===exact,"exact reflected whole equality");
 }
}
console.log("PASS exact A48 algebra checks:",count);
