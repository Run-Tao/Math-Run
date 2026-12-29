// A40 exact harmonic, FE coefficient, conductor and extraction algebra.
// Not a Goldbach proof, FE analytic audit, or Lean verification.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
const mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return Math.abs(a)}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let x=n;for(const p of pf(n))x=x/p*(p-1);return x}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=bgcd(a,b);return[a/g,b/g]}
const A=(x,y)=>R(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);
const M=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const EQ=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const alpha=R(1,4);
// Length-N phase integration is exact Fourier constant extraction on the integer lattice.
function harmonic(j,N){return j===0?R(1):Math.abs(j)===N?alpha:R(0);}
for(let N=2;N<=120;N++)for(let j=-3*N;j<=3*N;j++){
 let a=R(0);
 for(const[k,c] of [[-N,alpha],[0,R(1)],[N,alpha]])if(k+j===0)a=A(a,c);
 ck(EQ(a,harmonic(j,N)),"length N harmonic selector");
 for(const K of [1,2,5,13])ck(mod(K*N*j,N)===0,"multiple-N center exactly neutral");
}
// Lattice sum/difference support. Toy tent represents only the support/positivity
// geometry of the actual smooth phi_*, not its exact values.
function ph(n,N){return Math.abs(n)>=N?R(0):R(N-Math.abs(n),N)}
function W(n,m,N,s){
 const a=harmonic(s*(n+m),N);return M(a,A(ph(s*(n-m),N),ph(s*(n+m),N)));
}
function U(n,m,N,s){
 const a=harmonic(s*(n-m),N);return M(a,A(ph(s*(n-m),N),ph(s*(n+m),N)));
}
for(let N=2;N<=48;N++)for(let n=1;n<=2*N;n++)for(let m=1;m<=2*N;m++){
 ck((W(n,m,N,1)[0]>0n)===(n+m===N),"all-even target only");
 if(n!==m)ck(U(n,m,N,1)[0]===0n,"ordinary offdiagonal zero");
 for(const s of [2,4]){
   ck((W(n,m,N,s)[0]>0n)===(s*(n+m)===N),"lower target line only");
   if(n!==m)ck(U(n,m,N,s)[0]===0n,"lower ordinary offdiag zero");
   if((n+m)%N===0)ck(W(n,m,N,s)[0]===0n,"lower original target congruence absent");
   // Individual parity product can be nonzero only on the sum/difference support.
   const zPlus=harmonic(s*(n+m),N),zMinus=harmonic(s*(n-m),N);
   ck((zPlus[0]!==0n||zMinus[0]!==0n)===(s*(n+m)===N||s*(n-m)===N||s*(m-n)===N||n===m),"individual parity support lines");
 }
}
// Primitive FE coefficient a_{-w}(n)*n^{-w}=b_w(n) exactly via jets.
// Use integer prime-log placeholders; jet entries are derivatives at 0.
function jetmul(a,b){return[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]}
for(let n=1;n<=400;n++){
 let a=[1,0,0],b=[1,0,0],lgn=0,k=n;
 for(const p of pf(n)){
  let j=0;while(k%p===0){k/=p;j++;}
  const L=p; lgn+=j*L;
  // a_{-w}(p^j)=e^{jwL}-e^{(j-1)wL}
  a=jetmul(a,[0,L,(2*j-1)*L*L]);
  // b_w(p^j)=1-e^{-wL}
  b=jetmul(b,[0,L,-L*L]);
 }
 const prod=jetmul(a,[1,-lgn,lgn*lgn]);
 ck(prod.every((v,i)=>v===b[i]),"primitive FE coefficient identity");
 ck(b[0]===Number(n===1),"b0 sparse index");
 ck((b[1]!==0)===(pf(n).length===1),"b primepower derivative");
 if(pf(n).length>=3)ck(b[2]===0,"b second derivative support");
}
// Complete primitive conductor/parity partition for units of N, with r=1 excluded.
for(let N=2;N<=40;N++){
 for(let n=1;n<=N;n++)if(gcd(n,N)===1)for(let m=1;m<=N;m++)if(gcd(m,N)===1)
  for(let e=0;e<2;e++){
   let sum=0;
   for(const r of divs(N))if(r>1)for(const d of divs(r))
      sum+=mu(r/d)*phi(d)*(Number((n-m)%d===0)+(e?-1:1)*Number((n+m)%d===0));
   const target=phi(N)*(Number((n-m)%N===0)+(e?-1:1)*Number((n+m)%N===0))-(e===0?2:0);
   ck(sum===target,"all inducing primitive parity partition, doubled");
  }
 for(const r of divs(N))if(r>1)for(const s of [1,2,4])ck(EQ(M(R(N,r*s),R(r)),R(N,s)),"common inverse physical scale");
}
// Nonunit true-pair exception (only N=2p), and integer count of endpoint partners.
for(let N=4;N<=120;N+=2){
 for(const p of pf(N)){const pp=N-p;if(pp>=2&&pf(pp).length===1&&pf(pp)[0]===pp)ck(p===pp&&N===2*p,"nonunit true Goldbach pair trivial");}
 for(const s of [1,2,4])for(let n=1;n<2*N;n++){
  let partners=0;
  for(let m=1;m<=(3*N+1);m++)if(s*(n-m)===0||s*(n-m)===N||s*(m-n)===N||s*(n+m)===N)partners++;
  ck(partners<=4,"at most four phase-supported endpoint partners");
 }
}
console.log("PASS exact A40 checks:",count);
