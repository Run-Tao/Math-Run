// A34 exact finite Gauss/primitive projector/near-geometry arithmetic.
// No analytic estimate or Lean claim.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
const mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return Math.abs(a)}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let v=n;for(const p of pf(n))v=v/p*(p-1);return v}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
const ram=(n,h)=>divs(gcd(n,h)).reduce((s,d)=>s+d*mu(n/d),0);
const primCount=n=>divs(n).reduce((s,d)=>s+mu(n/d)*phi(d),0);
const smooth=(x,n)=>pf(x).every(p=>n%p===0);
function inv(a,n){if(n===1)return 0;for(let x=1;x<n;x++)if(a*x%n===1)return x;throw Error("inverse");}
// Exact general missing-prime multiplier support and inclusion-exclusion coefficient.
for(let N=2;N<=190;N++)for(const r of divs(N)){
 const R=N/r,P=pf(N).filter(p=>r%p!==0).reduce((v,p)=>v*p,1),R0=R/P;
 ck(Number.isInteger(R0)&&gcd(P,r)===1,"R0 integer/local units");
 const ds=divs(P);
 for(let M=1;M<=3*N;M++)if(smooth(M,N)){
  let c=0,validTerms=0,phase=0;
  for(const d of ds)if(M%(R/d)===0&&gcd(M/(R/d),r)===1){
   c+=mu(d)*(R/d);validTerms++;
   if(r>1){let val=mod((M/(R/d))*inv(d,r),r);
    if(validTerms===1)phase=val;
    else ck(val===phase,"divisor-independent character phase");}
  }
  const support=M%R0===0&&smooth(M/R0,P);
  ck((validTerms>0)===support,"exact general multiplier support");
  if(support){
   ck(c===R0*ram(P,M/R0),"general Ramanujan tail");
   if(r>1)ck(phase===mod((M/R0)*inv(P,r),r),"global character phase");
  }else ck(c===0,"off support coefficient");
 }
}
// Local squared Euler geometric sums and logarithmic moments.
for(const p of [2,3,5,7,11,13,17])for(let K=0;K<=24;K++){
 const P=BigInt(p),W=(P-1n)**2n;
 let a=0n,b=0n;
 for(let j=0;j<=K;j++){
  let c=j===0?1n:W, v=P**BigInt(K-j);a+=c*v;b+=BigInt(j)*c*v;
 }
 ck(a===P**BigInt(K+1)-P+1n,"Ramanujan square Euler mass");
 ck(b===P**BigInt(K+1)-BigInt(K+1)*P+BigInt(K),"Ramanujan square log moment");
}
// Exact general conductor probability and local exponent-loss expectation.
function exp(n,p){let k=0;while(n%p===0){n/=p;k++;}return k;}
for(let N=2;N<=700;N++){
 const ds=divs(N),cs=ds.map(primCount);
 ck(cs.reduce((a,b)=>a+b,0)===phi(N),"all conductor mass");
 ck(cs.every(x=>x>=0),"nonnegative primitive counts");
 for(const p of pf(N)){
  let loss=0;for(let j=0;j<ds.length;j++)loss+=cs[j]*(exp(N,p)-exp(ds[j],p));
  ck(loss*(p-1)===phi(N),"exact general conductor log expectation");
  let pA=exp(N,p);
  for(let k=1;k<=pA;k++){
   const mass=ds.reduce((s,r,i)=>s+(exp(N,p)-exp(r,p)>=k?cs[i]:0),0);
   const q=p**pA; ck(mass*phi(q)===phi(N)*phi(p**(pA-k)),"exact local conductor tail");
   ck(mass*p**k<=2*phi(N),"uniform tail upper");
  }
 }
}
// Near geometry for all modulus sizes: |z-z'|≤H, d>2H.
for(let d=1;d<=100;d++)for(let H=1;H<=Math.min(20,d+2);H++)
 for(let z=1;z<=2*d+3;z++){
  let pos=0,neg=0;
  for(let w=Math.max(1,z-H);w<=z+H;w++){
   if(mod(z-w,d)===0){pos++;if(d>2*H)ck(z===w,"large divisor positive only diagonal");}
   if(mod(z+w,d)===0){neg++;if(d>2*H)ck(Math.min(mod(2*z,d),mod(-2*z,d))<=H,"negative exceptional location");}
  }
  ck(pos<=Math.floor(2*H/d)+1&&neg<=Math.floor(2*H/d)+1,"small divisor congruence row");
  if(d>2*H)ck(neg<=1,"large divisor unique negative");
 }
// Enumerate all characters as exact exponents into roots of order phi(n).
function chars(n){
 if(n===1)return [[0],[new Map([[0,0]])],1];
 const U=Array.from({length:n},(_,a)=>a).filter(a=>gcd(a,n)===1),ph=U.length;
 let H=[1],cs=[new Map([[1,0]])];
 for(const u of U)if(!H.includes(u)){
  let pw=[1],uK=u,k=1;while(!H.includes(uK)){pw.push(uK);uK=uK*u%n;k++}
  const next=[];
  for(const c of cs)for(let e=0;e<ph;e++)if(k*e%ph===c.get(uK)){
   const a=new Map();for(let j=0;j<k;j++)for(const v of H)a.set(v*pw[j]%n,(c.get(v)+j*e)%ph);next.push(a);
  }
  H=[...next[0].keys()];cs=next;
 }
 ck(cs.length===ph,"character enumeration");
 return[U,cs,ph];
}
function isprim(c,U,r){return pf(r).every(p=>U.filter(u=>mod(u,r/p)===mod(1,r/p)).some(u=>c.get(u)!==0))}
function trim(a){while(a.length>1&&a[a.length-1]===0n)a.pop();return a}
function pdiv(a,b){a=trim(a.slice());let d=b.length-1,q=Array(Math.max(1,a.length-d)).fill(0n);
 while(a.length-1>=d&&!(a.length===1&&a[0]===0n)){
  let k=a.length-1-d,c=a[a.length-1];ck(b[d]===1n,"monic");q[k]=c;
  for(let j=0;j<=d;j++)a[k+j]-=c*b[j];trim(a);
 }return[trim(q),trim(a)]}
const CY=new Map([[1,[-1n,1n]]]);
function cyclo(n){if(CY.has(n))return CY.get(n);let a=Array(n+1).fill(0n);a[0]=-1n;a[n]=1n;
 for(const d of divs(n))if(d<n){const[q,r]=pdiv(a,cyclo(d));ck(r.length===1&&r[0]===0n,"cyclotomic division");a=q;}
 CY.set(n,a);return a;
}
function eq0(a,L,msg){const[,r]=pdiv(a,cyclo(L));ck(r.length===1&&r[0]===0n,msg)}
// Literal primitive parity projector, including d=1,2, on small general moduli.
for(let r=2;r<=36;r++){
 const[U,cs,ph]=chars(r),pr=cs.filter(c=>isprim(c,U,r));
 ck(pr.length===primCount(r),"general primitive count");
 for(let e=0;e<2;e++){
  const P=pr.filter(c=>mod(2*c.get(r-1),2*ph)===e*ph);
  for(const z of U)for(const w of U){
   // Multiply formula by 2 to avoid any possible half coefficients.
   const target=divs(r).reduce((s,d)=>s+mu(r/d)*phi(d)*(Number(mod(z-w,d)===0)+(e?-1:1)*Number(mod(z+w,d)===0)),0);
   const poly=Array(ph).fill(0n);
   for(const c of P)poly[mod(c.get(z)-c.get(w),ph)]+=2n;
   poly[0]-=BigInt(target);eq0(poly,ph,"all-divisor primitive parity projector");
  }
 }
}
// Verify actual finite Gauss equality for primitive r and induced character mod N,
// directly in the common cyclotomic ring rather than by floating phase.
for(let N=2;N<=25;N++)for(const r of divs(N))if(r>1){
 const[U,cs,ph]=chars(r),P=pf(N).filter(p=>r%p!==0).reduce((v,p)=>v*p,1),R0=N/r/P;
 const pr=cs.filter(c=>isprim(c,U,r)),L=N*ph/gcd(N,ph),UN=Array.from({length:N},(_,a)=>a).filter(a=>gcd(a,N)===1);
 for(const c of pr)for(let M=1;M<=4*N;M++)if(smooth(M,N)){
  const poly=Array(L).fill(0n);
  for(const a of UN)poly[mod((L/N)*M*a-(L/ph)*c.get(a%r),L)]++;
  if(M%R0===0&&smooth(M/R0,P)){
   const v=M/R0,phase=c.get(mod(v*inv(P,r),r)),factor=BigInt(R0*ram(P,v));
   for(const a of U)poly[mod((L/r)*a-(L/ph)*c.get(a)+(L/ph)*phase,L)]-=factor;
  }
  eq0(poly,L,"exact general Gauss factor with Ramanujan tail");
 }
}
console.log("PASS exact A34 checks:",count);
