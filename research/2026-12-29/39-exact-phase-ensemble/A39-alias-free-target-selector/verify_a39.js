// A39 exact finite phase/cosine selector and PSD barrier algebra.
// Not an actual prime-pair lower bound or Lean proof.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
function mod(a,n){return((a%n)+n)%n}
function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=bgcd(a,b);return[a/g,b/g]}
const A=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const M=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const EQ=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const LE=(x,y)=>x[0]*y[1]<=y[0]*x[1];
const amp=R(1,4);
// Exact Fourier harmonic selection: theta density 1+2alpha cos(2pi theta)
// has constant and ±1 coefficients.
function harmonic(k){return k===0?R(1):Math.abs(k)===1?amp:R(0)}
for(let k=-100;k<=100;k++)for(let C=2;C<=17;C++){
 let c=R(0);
 for(const [j,w] of [[-1,amp],[0,R(1)],[1,amp]])if(j+k===0)c=A(c,w);
 // Integer C shifts do not alter the selected harmonic.
 ck(EQ(c,harmonic(k))&&mod(C*k,1)===0,"integer center first-harmonic selector");
}
// Formal cosine packet product at rational frequencies with common denominator.
// Coefficients stored as formal Laurent exponential rational monomials.
function mapadd(m,k,v){m.set(k,A(m.get(k)||R(0),v));if(m.get(k)[0]===0n)m.delete(k)}
function mapsame(a,b){if(a.size!==b.size)return false;for(const[k,v]of a)if(!b.has(k)||!EQ(v,b.get(k)))return false;return true}
for(let u=-12;u<=12;u++)for(let v=-12;v<=12;v++){
 let p=new Map(),q=new Map();
 for(const i of [-1,1])for(const j of [-1,1])mapadd(p,i*u+j*v,R(1,4));
 for(const i of [-1,1]){mapadd(q,i*(u+v),R(1,4));mapadd(q,i*(u-v),R(1,4))}
 ck(mapsame(p,q),"cosine product sum/difference");
}
// Support/positivity-only toy characteristic phi*(s)=max(0,1-|s|).
// Actual smooth phi in manuscript has same vanishing/strict interior positivity.
// Tests depend only on this support geometry, not on using this toy as the test.
function phiStar(n,d){return Math.abs(n)>=d?R(0):R(d-Math.abs(n),d)}
function selector(u,v,d,mode,lambda=1){ // u,v rational positive numerators
 const k=mode===0?u+v:u-v;
 if(k%d!==0)throw Error("not integer line");
 const c=harmonic(lambda*k/d),p=A(phiStar(lambda*(u-v),d),phiStar(lambda*(u+v),d));
 return M(c,p);
}
for(let d=2;d<=120;d++){
 for(let k=1;k<=7;k++)for(let u=1;u<k*d;u++){
  const v=k*d-u,upper=selector(u,v,d,0);
  ck((upper[0]>0n)===(k===1),"exact target sum and alias selection");
  for(const lambda of [2,3,4,7])ck(selector(u,v,d,0,lambda)[0]===0n,"lower sum alias dilation zero");
 }
 for(let k=-5;k<=5;k++)if(k!==0)
  for(let v=1;v<=3*d;v++){
   const u=v+k*d;if(u<=0)continue;
   ck(selector(u,v,d,1)[0]===0n,"ordinary nonzero difference annihilated");
   for(const lambda of [2,4])ck(selector(u,v,d,1,lambda)[0]===0n,"dilated ordinary difference annihilated");
  }
}
// Direct even target lattice for primitive q (simulate odd unit products).
for(const q of [3,5,7,11,13,17,19,23,29])for(let p=3;p<6*q;p+=2)if(p%q)
 for(let pp=3;pp<6*q;pp+=2)if(pp%q){
  const N=2*q;
  if((p+pp)%q===0){ck((p+pp)%N===0,"even target sum line");
    ck((selector(p,pp,N,0)[0]>0n)===(p+pp===N),"exact weighted target only");
    ck(selector(p,pp,N,0,2)[0]===0n&&selector(p,pp,N,0,4)[0]===0n,"lower inverse sum phases absent");
  }
  if(p!==pp&&(p-pp)%q===0){ck((p-pp)%N===0,"even difference line");ck(selector(p,pp,N,1)[0]===0n,"ordinary offdiag exact zero");}
 }
// Normalized dilations preserve trace and subtract log(lambda) times trace from log moment.
// Model log base variable log(2)=L2, log(4)=2L2, exact signed scale combinations.
for(let trace=-10;trace<=10;trace++)for(let moment=-12;moment<=12;moment++){
 const T=BigInt(trace),M0=BigInt(moment);
 for(const L2 of [1n,3n,7n]){
  const m1=M0-T*L2,m2=M0-2n*T*L2;
  ck(T-2n*T+T===0n,"signed scale trace zero");
  ck(M0-2n*m1+m2===0n,"signed scale log moment zero");
 }
}
// Finite-dimensional Cauchy PSD boundary: arbitrary complex coordinates F_i at u,1-u.
for(let n=1;n<=12;n++)for(let t=1;t<=20;t++){
 let U=0n,V=0n,W=0n;
 for(let i=0;i<n;i++){
  let a=BigInt((i*t+2)%11-5),b=BigInt((i+3*t)%13-6);
  let c=BigInt((2*i+t)%7-3),d=BigInt((3*i+2*t)%9-4);
  U+=a*a+b*b;V+=c*c+d*d;W+=a*c-b*d;
 }
 ck(W*W<=U*V,"PSD forward boundary Cauchy");
 ck(2n*W<=U+V,"integrated symmetric pair bound");
}
console.log("PASS exact A39 checks:",count);
