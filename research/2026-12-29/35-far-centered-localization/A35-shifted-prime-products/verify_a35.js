// A35 exact finite arithmetic/algebra tests, not an analytic or Lean proof.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
const mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return Math.abs(a)}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let a=n;for(const p of pf(n))a=a/p*(p-1);return a}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
const primCount=r=>divs(r).reduce((s,d)=>s+mu(r/d)*phi(d),0);
// Exact centering and small-whole/large-diagonal/near/far accounting.
// Work with twice the parity projector (integers, no floating values).
for(let r=2;r<=70;r++)for(let e=0;e<2;e++)for(let trial=1;trial<=3;trial++){
 const z=Array.from({length:2*r+4},(_,i)=>i+1).filter(x=>gcd(x,r)===1);
 const b=x=>BigInt((x*trial+r)%13-6);
 let raw=0n,cent=0n,ss=0n,diagMass=0n;
 for(const x of z){ss+=b(x);diagMass+=b(x)**2n;}
 for(const d of divs(r))for(const x of z)for(const y of z){
  const u=BigInt(mu(r/d)),p=BigInt(phi(d))*(BigInt(Number(mod(x-y,d)===0))+(e?-1n:1n)*BigInt(Number(mod(x+y,d)===0)));
  raw+=u*b(x)*b(y)*p;
  cent+=u*b(x)*b(y)*(p-BigInt(e===0?2:0));
 }
 ck(raw===cent,"principal Möbius centering independent d");
 for(const D of [1,Math.max(1,Math.floor(r/3)),r])for(const H of [1,4,Math.max(1,Math.floor(r/5))]){
  let smallWhole=0n,largeDiag=0n,largeNear=0n,largeFar=0n,smallDiag=0n,smallNear=0n,smallFar=0n;
  for(const d of divs(r))for(const x of z)for(const y of z){
   const u=BigInt(mu(r/d)),p=BigInt(phi(d))*(BigInt(Number(mod(x-y,d)===0))+(e?-1n:1n)*BigInt(Number(mod(x+y,d)===0)))-BigInt(e===0?2:0);
   const all=u*b(x)*b(y)*p,diag=(x===y)?u*BigInt(phi(d))*b(x)**2n:0n;
   const near=(Math.abs(x-y)<=H)?all-diag:0n,far=(Math.abs(x-y)>H)?all:0n;
   if(d<=D){smallWhole+=all;smallDiag+=diag;smallNear+=near;smallFar+=far}
   else {largeDiag+=diag;largeNear+=near;largeFar+=far}
  }
  ck(smallWhole===smallDiag+smallNear+smallFar,"small whole cannot skip reallocation");
  ck(cent===smallWhole+largeDiag+largeNear+largeFar,"large retained centered far decomposition");
  ck(largeDiag+smallDiag===BigInt(primCount(r))*diagMass,"full ordinary positive diagonal coefficient");
 }
}
// Absolute local Euler series in Z[sqrt(p)] with integer polynomial arithmetic.
// With q=sqrt(p), (1+(p-1)sum_{j=1}^K q^-j) q^K
// equals (q+2)q^K-(q+1), giving exact infinite local mass sqrt(p)+2.
function qmul(x,y,p){return[x[0]*y[0]+BigInt(p)*x[1]*y[1],x[0]*y[1]+x[1]*y[0]]}
function add(x,y){return[x[0]+y[0],x[1]+y[1]]}
function sub(x,y){return[x[0]-y[0],x[1]-y[1]]}
function scale(x,a){return[x[0]*a,x[1]*a]}
for(const p of [2,3,5,7,11,13,17,19])for(let K=0;K<=30;K++){
 let pw=[[1n,0n]];for(let j=1;j<=K;j++)pw.push(qmul(pw[j-1],[0n,1n],p));
 let lhs=pw[K];for(let j=1;j<=K;j++)lhs=add(lhs,scale(pw[K-j],BigInt(p-1)));
 let rhs=sub(qmul([2n,1n],pw[K],p),[1n,1n]);
 ck(lhs[0]===rhs[0]&&lhs[1]===rhs[1],"absolute Ramanujan Euler mass");
}
// Same external prime deletion when divisor >2*max slope, plus gcd shift condition.
for(let d=3;d<=100;d++)for(let l=2;l<=d;l++)if(gcd(l,d)===1)
 for(let v=1;v<d/2;v++)for(let w=1;w<d/2;w++){
  ck((mod(v*l-w*l,d)===0)===(v===w),"same prime positive congruence only identical slope");
  ck(mod(v*l+w*l,d)!==0,"same prime negative congruence excluded");
 }
for(let d=2;d<=35;d++)for(let v=1;v<=8;v++)for(let w=1;w<=8;w++)if(gcd(v*w,d)===1)
 for(let l=2;l<=15;l++)for(let l2=2;l2<=15;l2++){
  const g=gcd(v,w);
  for(const t of [v*l-w*l2,v*l+w*l2])if(t%d===0)
   ck((t/d)%g===0,"primitive slope gcd divides shift index");
 }
// Rational polynomial radial integration exact: continuous two-scale line identity.
// Test F0(x)=(1-x) on [0,1], F1(x)=x(1-x) on [0,1] (algebra only).
function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=bgcd(a,b);return[a/g,b/g]}
const A=(x,y)=>R(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);
const S=(x,y)=>R(x[0]*y[1]-x[1]*y[0],x[1]*y[1]);
const M=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const D=(x,y)=>R(x[0]*y[1],x[1]*y[0]);
const LE=(x,y)=>x[0]*y[1]<=y[0]*x[1];
const EQ=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const min=(x,y)=>LE(x,y)?x:y,max=(x,y)=>LE(x,y)?y:x;
function pow(x,k){let a=R(1);for(let i=0;i<k;i++)a=M(a,x);return a}
function pmul(x,y){let a=Array.from({length:x.length+y.length-1},()=>R(0));
 for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)a[i+j]=A(a[i+j],M(x[i],y[j]));return a;}
function Fpol(e,a,b){ // F_e(a*x+b) on its support
 const y=[b,a],oneMinus=[S(R(1),b),S(R(0),a)];
 return e?pmul(y,oneMinus):oneMinus;
}
function integral(poly,lo,hi){if(LE(hi,lo))return R(0);let v=R(0);
 for(let j=0;j<poly.length;j++)v=A(v,D(M(poly[j],S(pow(hi,j+1),pow(lo,j+1))),R(j+1)));return v}
function plusG(e,h){return LE(R(1),h)?R(0):integral(pmul(Fpol(e,R(1),R(0)),Fpol(e,R(1),h)),R(0),S(R(1),h))}
function sumJ(e,h){return integral(pmul(Fpol(e,R(1),R(0)),Fpol(e,R(-1),h)),max(R(0),S(h,R(1))),min(R(1),h))}
for(let e=0;e<2;e++)for(let k=0;k<=30;k++)for(let la=2;la<=7;la++){
 const h=R(k,15),l=R(la),inv=D(R(1),l),lh=M(l,h);
 const Gscaled=M(l,integral(pmul(Fpol(e,l,R(0)),Fpol(e,l,lh)),R(0),S(inv,h)));
 ck(EQ(Gscaled,plusG(e,lh)),"positive line dilation");
 const Jscaled=M(l,integral(pmul(Fpol(e,l,R(0)),Fpol(e,R(-la),lh)),max(R(0),S(h,inv)),min(inv,h)));
 ck(EQ(Jscaled,sumJ(e,lh)),"sum line dilation");
}
console.log("PASS exact A35 checks:",count);
