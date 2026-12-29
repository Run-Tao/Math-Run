// A32 exact finite arithmetic identities; no analytic or Lean proof.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
const mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){while(b){let c=a%b;a=b;b=c;}return Math.abs(a)}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function phi(n){let v=n;for(const p of pf(n))v=v/p*(p-1);return v}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
function divs(n){let d=[];for(let k=1;k<=n;k++)if(n%k===0)d.push(k);return d}
function ram(n,h){return divs(gcd(n,h)).reduce((s,d)=>s+d*mu(n/d),0)}
const primes=Array.from({length:48},(_,i)=>i+3).filter(q=>pf(q).length===1&&pf(q)[0]===q);
const inv=(a,n)=>{for(let k=1;k<n;k++)if(a*k%n===1)return k;throw Error("not unit")};
// CRT additive exponent: e_N(Ma) = e_m(M q^-1 a_m)e_q(M m^-1 a_q).
for(let m=2;m<=30;m+=2)for(const q of primes)if(gcd(m,q)===1){
 const N=m*q,iq=inv(q,m),im=inv(m,q);
 for(let a=0;a<N;a++)for(const M of [0,1,2,3,5,7,11,19,q,N-1])
  ck(mod(M*a,N)===mod(q*M*iq*(a%m)+m*M*im*(a%q),N),"CRT exponential exponent");
}
// Half-block positive and negative congruence; q odd.
for(const q of primes)for(let j=0;j<14;j++){
 const z=[];for(let n=1;n<=(j+1)*q;n++)
  if(2*n>=j*q&&2*n<(j+1)*q&&n%q!==0)z.push(n);
 for(const x of z)for(const y of z){
  ck((x%q===y%q)===(x===y),"positive half-block congruence");
  ck((x+y)%q!==0,"negative half-block exclusion");
 }
}
// Enumerate exact all characters as exponent maps into roots of order phi(n).
// Extend through successive cyclic quotient generators.
function chars(n){
 const units=Array.from({length:n},(_,a)=>a).filter(a=>gcd(a,n)===1), ph=units.length;
 let H=[1], cs=[new Map([[1,0]])];
 for(const u of units)if(!H.includes(u)){
  let powers=[1],uK=u,k=1;
  while(!H.includes(uK)){powers.push(uK);uK=uK*u%n;k++}
  const next=[];
  for(const c of cs)for(let e=0;e<ph;e++)if((k*e)%ph===c.get(uK)){
   const p=new Map();
   for(let j=0;j<k;j++)for(const a of H)p.set(a*powers[j]%n,(c.get(a)+j*e)%ph);
   next.push(p);
  }
  H=[...next[0].keys()];cs=next;
 }
 ck(cs.length===ph,"character count");
 return[units,cs,ph];
}
for(let n=2;n<=38;n++){
 const[U,cs,ph]=chars(n);
 for(const c of cs)for(const a of U)for(const b of U)ck(c.get(a*b%n)===(c.get(a)+c.get(b))%ph,"character multiplicativity");
 // Exact orthogonality as a complete equally populated cyclic root cycle.
 for(const a of U)for(const b of U){
  const counts=Array(ph).fill(0);
  for(const c of cs)counts[mod(c.get(a)-c.get(b),ph)]++;
  let step=ph;for(let k=1;k<ph;k++)if(counts[k])step=gcd(step,k);
  for(let k=0;k<ph;k++)ck(counts[k]===(k%step===0?step:0),"unit orthogonality/root cycle");
  ck((step===ph)===(a===b),"orthogonal character labels");
 }
 if(n>2&&pf(n).length===1&&pf(n)[0]===n){
  // Parity orthogonality on q-half group.
  for(const a of U)for(const b of U)for(let parity=0;parity<2;parity++){
   const ex=[];for(const c of cs)if(c.get(n-1)===parity*ph/2)ex.push(mod(c.get(a)-c.get(b),ph));
   ck(ex.length===ph/2,"parity split");
   const result= a===b?1:(mod(a+b,n)===0?(parity?-1:1):0);
   if(result)ck(ex.every(k=>k===(result===1?0:ph/2)),"nonzero parity projector");
   else {
    const cnt=Array(ph).fill(0);for(const k of ex)cnt[k]++;
    const x0=ex[0];let step=ph;for(const k of ex)step=gcd(step,mod(k-x0,ph));
    ck(step<ph,"nontrivial parity cycle");
    for(let k=0;k<ph;k++)ck(cnt[k]===(mod(k-x0,step)===0?step/2:0),"zero parity projector");
   }
  }
 }
}
// Gauss Parseval diagonal coefficient from unit orthogonality:
// sum_{chi} |sum_{a unit} chi(a)e_m(Ma)|^2 = phi^2.
// Verify the sum exactly via cyclotomic polynomials for m with small groups.
function trim(a){while(a.length>1&&a[a.length-1]===0n)a.pop();return a}
function divpoly(a,b){a=trim(a.slice());let d=b.length-1,q=Array(Math.max(1,a.length-d)).fill(0n);
 while(a.length-1>=d&&!(a.length===1&&a[0]===0n)){
  let k=a.length-1-d,c=a[a.length-1];ck(b[d]===1n,"monic divisor");q[k]=c;
  for(let j=0;j<=d;j++)a[k+j]-=c*b[j];trim(a);
 }return[trim(q),trim(a)]}
const cycs=new Map([[1,[-1n,1n]]]);
function cyclo(n){
 if(cycs.has(n))return cycs.get(n);
 let v=Array(n+1).fill(0n);v[0]=-1n;v[n]=1n;
 for(const d of divs(n))if(d<n){const[p,r]=divpoly(v,cyclo(d));ck(r.length===1&&r[0]===0n,"cyclotomic division");v=p;}
 cycs.set(n,v);return v;
}
for(let m=2;m<=24;m++){
 const[U,cs,ph]=chars(m),L=m*ph/gcd(m,ph),cy=cyclo(L);
 for(let M=0;M<m;M++){
  const pol=Array(L).fill(0n);
  for(const c of cs)for(const a of U)for(const b of U)
    pol[mod((L/m)*M*(a-b)-(L/ph)*(c.get(a)-c.get(b)),L)]++;
  pol[0]-=BigInt(ph*ph);
  const[,r]=divpoly(pol,cy);ck(r.length===1&&r[0]===0n,"exact Gauss Parseval");
 }
}
// Ramanujan smooth-mass local factors and Euler logarithmic moments.
for(const p of [2,3,5,7,11,13])for(let a=1;a<=5;a++)for(let K=a;K<=12;K++){
 // Avoid very large brute divisors: formula at p^j is exactly 0,-p^(a-1),phi.
 const P=BigInt(p),pa=P**BigInt(a),base=P**BigInt(a-1);
 let s=0n;for(let j=0;j<=K;j++){
  const c=j<a-1?0n:j===a-1?-base:pa-base;
  if(a<=3&&p<=5)ck(c===BigInt(ram(p**a,p**Math.min(j,a))),"Ramanujan local value");
  s+=c*P**BigInt(K-j);
 }
 // Truncated sum is -p^(a-1-K); exact remaining geometric tail cancels.
 ck(s===-base,"local principal mass exact tail cancellation");
 let A=0n,B=0n;
 for(let j=0;j<=K;j++){const v=P**BigInt(K-j);A+=v;B+=BigInt(j)*v;}
 ck(A*(P-1n)===P**BigInt(K+1)-1n,"Euler mass");
 ck(B*(P-1n)**2n===P**BigInt(K+1)-BigInt(K+1)*P+BigInt(K),"Euler log moment");
}
// Auxiliary block phase: finite Gaussian integer coefficients.
// Fourier covariance constant is incoherent norm, coherent value at phase 0
// includes precisely all cross blocks.
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],conj=x=>[x[0],-x[1]];
for(let J=2;J<=35;J++)for(let t=1;t<=9;t++){
 const A=Array.from({length:J},(_,j)=>[BigInt((j*t+3)%13-6),BigInt((2*j+5*t)%9-4)]);
 const C=Array.from({length:2*J-1},()=>[0n,0n]);
 let direct=[0n,0n];for(const a of A)direct=add(direct,a);const full=mul(direct,conj(direct));
 let d=[0n,0n];for(let i=0;i<J;i++)for(let j=0;j<J;j++)C[i-j+J-1]=add(C[i-j+J-1],mul(A[i],conj(A[j])));
 for(const a of A)d=add(d,mul(a,conj(a)));
 ck(C[J-1][0]===d[0]&&C[J-1][1]===0n,"block phase constant");
 let f=[0n,0n];for(const c of C)f=add(f,c);ck(f[0]===full[0]&&f[1]===full[1],"coherent phase zero");
 for(let l=1;l<J;l++)ck(C[J-1+l][0]===C[J-1-l][0]&&C[J-1+l][1]===-C[J-1-l][1],"Hermitian covariance");
}
console.log("PASS exact A32 checks:",count);
