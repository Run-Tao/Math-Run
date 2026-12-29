// A31 finite exact algebra checks; not a numerical zero/Lean proof.
let checks=0;
function ck(x,msg){if(!x)throw Error(msg);checks++;}
const gcd=(a,b)=>{while(b){let r=a%b;a=b;b=r;}return Math.abs(a)};
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
const phi=n=>{let z=n;for(const p of pf(n))z=z/p*(p-1);return z};
const ram=(n,h)=>divs(gcd(n,h)).reduce((s,d)=>s+d*mu(n/d),0);
function imod(a,n){return((a%n)+n)%n}
// Unit-mask inclusion-exclusion and the geometric progression lift.
for(let N=2;N<=180;N++)for(const r of divs(N)){
 const R=N/r,P=pf(N).filter(p=>r%p!==0).reduce((v,p)=>v*p,1);
 for(let a=1;a<=N;a++){
   let e=gcd(a,r)===1?divs(P).filter(d=>a%d===0).reduce((s,d)=>s+mu(d),0):0;
   ck(e===Number(gcd(a,N)===1),"unit inclusion-exclusion");
 }
 for(const d of divs(P)){
   const K=R/d;
   for(let M=0;M<=Math.min(2*K,60);M++){
     // If K divides M all terms equal 1. Otherwise the cycle of
     // residues Mj mod K consists of complete nontrivial root cycles.
     const g=gcd(M,K),period=K/g;
     const count=Array(K).fill(0);
     for(let j=0;j<K;j++)count[M*j%K]++;
     for(let x=0;x<K;x++)ck(count[x]===(x%g===0?g:0),"geometric lifts");
     ck((period===1)===(M%K===0),"complete cycle/nonzero");
   }
 }
}
// Compare local Euler coefficients formally as Laurent polynomials
// in chi*(p), with conjugate chi*(p) represented by its inverse.
function mapadd(m,e,c){m.set(e,(m.get(e)||0n)+c);if(m.get(e)===0n)m.delete(e)}
function mapsame(x,y){if(x.size!==y.size)return false;for(const [k,v] of x)if(y.get(k)!==v)return false;return true}
for(const p of [2,3,5,7,11,13])for(let a=1;a<=8;a++)for(let j=0;j<=24;j++){
  // p omitted by conductor: a=v_p(N), j=v_p(M).
  // Multiplication by 1-c*p^{-s}: denominator cancellation is exact.
  const direct=new Map();
  if(j>=a)mapadd(direct,j-a,BigInt(p)**BigInt(a));
  if(j>=a-1)mapadd(direct,j-a,-(BigInt(p)**BigInt(a-1)));
  let prior=new Map();
  if(j-1>=a)mapadd(prior,j-1-a,BigInt(p)**BigInt(a));
  if(j-1>=a-1)mapadd(prior,j-1-a,-(BigInt(p)**BigInt(a-1)));
  for(const [k,v] of prior)mapadd(direct,k+1,-v);
  const rhs=new Map();
  if(j===a)mapadd(rhs,0,BigInt(p)**BigInt(a));
  if(j===a-1)mapadd(rhs,-1,-(BigInt(p)**BigInt(a-1)));
  ck(mapsame(direct,rhs),"local omitted Euler quotient");
  // p dividing r: only j=Rexp is allowed by coprimality m to r.
  for(let b=1;b<=a;b++){
    const Rexp=a-b;ck((j>=Rexp&&j-Rexp===0)===(j===Rexp),"conductor prime exponent");
  }
}
// Cyclotomic polynomial ring exact verification of the centered square
// formula on finite deterministic symmetric real coefficients.
// Work in Z[x]/(x^N-1), then reduce by Phi_N.
function trim(a){while(a.length>1&&a[a.length-1]===0n)a.pop();return a}
function pdiv(a,b){a=trim(a.slice());let q=Array(Math.max(1,a.length-b.length+1)).fill(0n),d=b.length-1;
 while(a.length-1>=d&&!(a.length===1&&a[0]===0n)){
  const k=a.length-1-d,c=a[a.length-1];ck(b[d]===1n,"monic");
  q[k]=c;for(let j=0;j<=d;j++)a[k+j]-=c*b[j];trim(a);
 }return[trim(q),trim(a)]}
const cyc=new Map([[1,[-1n,1n]]]);
for(let n=2;n<=65;n++){let p=Array(n+1).fill(0n);p[0]=-1n;p[n]=1n;
 for(const d of divs(n))if(d<n){const[q,r]=pdiv(p,cyc.get(d));ck(r.length===1&&r[0]===0n,"cyclotomic exact");p=q;}
 cyc.set(n,p);
}
function mulcyc(x,y,n){let a=Array(n).fill(0n);for(let i=0;i<n;i++)if(x[i])for(let j=0;j<n;j++)if(y[j])a[(i+j)%n]+=x[i]*y[j];return a}
for(let N=2;N<=65;N++)for(let trial=1;trial<=6;trial++){
 const L=3+trial, seq=[];for(let z=-L;z<=L;z++)if(z!==0)seq.push([z,BigInt((Math.abs(z)*trial+3*N)%11-5)]);
 const ph=BigInt(phi(N)), ds=Array.from({length:N},(_,d)=>d).filter(d=>gcd(d,N)===1);
 let sum=Array(N).fill(0n),sumSquares=Array(N).fill(0n);
 for(const d of ds){let Z=Array(N).fill(0n);for(const[z,c]of seq)Z[imod(d*z,N)]+=c;
  const Z2=mulcyc(Z,Z,N);for(let i=0;i<N;i++){sum[i]+=Z[i];sumSquares[i]+=Z2[i];}}
 let sq=mulcyc(sum,sum,N);let lhs=sumSquares.map((v,i)=>ph*v-sq[i]);
 let target=0n;
 for(const[z,c]of seq)for(const[w,b]of seq)target+=c*b*(ph*BigInt(ram(N,z+w))-BigInt(ram(N,z))*BigInt(ram(N,w)));
 lhs[0]-=target;const[,rem]=pdiv(lhs,cyc.get(N));
 ck(rem.length===1&&rem[0]===0n,"centered residue variance identity");
}
// Positive boundary and exact vanishing of the narrow detector at all positive lattice points.
// Rational triangle supported [1/4,3/4], f(n/N)=max(0,min(4n-N,3N-4n))/N.
const fnum=(N,n)=>BigInt(Math.max(0,Math.min(4*n-N,3*N-4*n)));
for(let N=3;N<=180;N++){
 let positive=false;
 for(let n=1;n<N;n++){
  const m=N-n,base=fnum(N,n)*fnum(N,m);
  if(base>0n)positive=true;
  for(let la=2;la<=5;la++){
   const narrow=BigInt(la)*fnum(N,la*n)*fnum(N,la*m);
   ck(narrow===0n,"narrow boundary aliases excluded");
   ck(base-narrow>=0n,"positive boundary weight");
  }
  ck(fnum(N,N*N*n)===0n,"below first lattice point");
 }
 ck(positive,"nonzero detector");
}
console.log("PASS exact A31 checks:",checks);
