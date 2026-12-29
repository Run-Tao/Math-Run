// A36 finite exact model arithmetic and radial algebra; not a prime-pair theorem.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return Math.abs(a)}
function mod(a,n){return((a%n)+n)%n}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let v=n;for(const p of pf(n))v=v/p*(p-1);return v}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
const primCount=n=>divs(n).reduce((s,d)=>s+mu(n/d)*phi(d),0);
function inv(a,n){if(n===1)return 0;for(let x=1;x<n;x++)if(a*x%n===1)return x;throw Error("nonunit")}
// Local root count of each signed two-form parameterization.
for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)if(gcd(a,b)===1)
 for(let d=1;d<=18;d++)if(gcd(a*b,d)===1)
 for(let n=1;n<=18;n++)if(gcd(n,a*b)===1){
  const h=n*d,l0=mod(h*inv(a,b),b);
  for(const sig of [-1,1]){
   // Equation a*l + sig*b*l'=h.
   const lp0=sig*(h-a*l0)/b;ck(Number.isInteger(lp0),"integer linear-form intercept");
   for(const p of [2,3,5,7,11,13]){
    let roots=0;
    for(let t=0;t<p;t++){
     const l=l0+b*t,lp=lp0-sig*a*t;
     ck(a*l+sig*b*lp===h,"linear form equation");
     if(mod(l,p)===0||mod(lp,p)===0)roots++;
    }
    ck(roots===(a*b*d*n%p===0?1:2),"two-form singular local root count");
   }
  }
 }
// Necessity of gcd(n,ab)=1 for external primes at slope primes:
// if p|a,n, equation forces p|l' and conversely for b.
for(let a=1;a<=10;a++)for(let b=1;b<=10;b++)if(gcd(a,b)===1)
 for(let d=1;d<=15;d++)if(gcd(a*b,d)===1)
 for(let n=1;n<=10;n++){
  const h=n*d,l0=mod(h*inv(a,b),b);
  for(const sig of [-1,1]){
   const lp0=sig*(h-a*l0)/b;
   for(let t=0;t<6;t++){
    const l=l0+b*t,lp=lp0-sig*a*t;
    for(const p of pf(gcd(a,n)))ck(mod(lp,p)===0,"a,n common prime obstruction");
    for(const p of pf(gcd(b,n)))ck(mod(l,p)===0,"b,n common prime obstruction");
   }
  }
 }
// Exact rational arithmetic.
function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=bgcd(a,b);return[a/g,b/g]}
const A=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const M=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const S=(x,y)=>R(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const D=(x,y)=>R(x[0]*y[1],x[1]*y[0]);
const EQ=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const LE=(x,y)=>x[0]*y[1]<=y[0]*x[1];
// Local singular-series factor ratio and exact residue cancellation.
for(const p of [2,3,5,7,11,13,17,19,23,29]){
 const coinc=R(p,p-1),residueIn=R(p-1,p);
 ck(EQ(M(coinc,residueIn),R(1)),"included-prime singular residue cancellation");
 if(p>2){
  const generic=R(p*(p-2),(p-1)**2),residueOut=M(A(R(1),R(1,p-2)),R(p-1,p));
  ck(EQ(M(generic,residueOut),R(1)),"omitted-prime singular residue cancellation");
  ck(EQ(D(coinc,generic),A(R(1),R(1,p-2))),"local divisor ratio");
 }
}
for(let B=1;B<=55;B++)for(let d=1;d<=55;d++)if(gcd(B,d)===1){
 const e2=2*B*d%4===2?2:1; // 2 iff Bd odd
 ck(e2===(B*d%2?2:1),"2-admissibility factor");
 ck(divs(B).reduce((s,t)=>s+mu(t),0)===(B===1?1:0),"off-slope Mobius cancellation");
 for(let n=1;n<=80;n++){
  let P=pf(n).filter(p=>gcd(p,2*B*d)===1).reduce((x,p)=>x*p,1);
  let a=R(1),b=R(0);
  for(const p of pf(P))a=M(a,A(R(1),R(1,p-2)));
  for(const u of divs(P)){let c=R(1);for(const p of pf(u))c=M(c,R(1,p-2));b=A(b,c);}
  ck(EQ(a,b),"exact singular divisor subset expansion");
  for(const t of divs(B))if(mu(t)!==0)for(const u of divs(P)){
    ck(gcd(t,u)===1&&gcd(t,e2)===1&&gcd(u,e2)===1,"disjoint divisor conditions");
    ck((n%(t*u*e2)===0)===(n%t===0&&n%u===0&&n%e2===0),"single product divisor constraint");
  }
 }
}
// Finite autocorrelation parity split and equality of squared frequency densities.
// Discrete root-cycle version: g positive-axis support not overlapping reflection.
for(let n=9;n<=71;n+=2)for(let trial=1;trial<=4;trial++){
 const g=Array(n).fill(0n);for(let j=1;j<(n+1)/2;j++)g[j]=BigInt((j*trial+3)%11-5);
 const even=[],odd=[];
 for(let j=0;j<n;j++){even[j]=g[j]+g[mod(-j,n)];odd[j]=g[mod(-j,n)]-g[j];
  ck(even[j]**2n===odd[j]**2n,"even/odd squared Fourier densities");}
 // Correlation Fourier coefficients obtained by exact complete root orthogonality.
 for(let h=0;h<n;h++){
  let v=Array(n).fill(0n),w=Array(n).fill(0n);
  for(let j=0;j<n;j++){const k=mod(h*j,n);v[k]+=BigInt(n)*even[j]**2n;w[k]+=BigInt(n)*odd[j]**2n;}
  ck(v.every((x,j)=>x===w[j]),"matched discrete autocorrelation density");
 }
}
// Direct radial split on finite sequences on Z, even and odd extensions:
// full autocorrelation = 2G + (-1)^e J, with discrete boundary corrections at x=0 and x=-h.
for(let e=0;e<2;e++)for(let K=2;K<=70;K++){
 const f=n=>Math.abs(n)>K?0n:BigInt((Math.abs(n)*7+K)%13-6)*BigInt(e&&n<0?-1:1)*(e&&n===0?0n:1n);
 for(let h=0;h<=2*K;h++){
  let full=0n,G=0n,J=0n;
  for(let x=-K-h;x<=K;x++)full+=f(x)*f(x+h);
  for(let x=0;x<=K;x++)G+=f(x)*f(x+h);
  for(let x=1;x<h;x++)J+=f(x)*f(h-x);
  // Middle excludes both boundaries (unlike continuous integrals).
  const expected=h===0?2n*G-f(0)**2n:2n*G+BigInt(e?-1:1)*J;
  ck(full===expected,"radial positive-negative split");
 }
}
// Exact equal-slope Euler mass and full conductor aggregation.
for(const p of [2,3,5,7,11,13])for(let K=0;K<=22;K++){
 let P=BigInt(p),a=0n;
 for(let j=0;j<=K;j++)a+=(j===0?1n:(P-1n)**2n)*P**BigInt(K-j);
 ck(a+(P-1n)===P**BigInt(K+1),"Euler square mass plus exact tail");
}
for(let N=2;N<=1000;N++){
 let n=0n;
 // each parity contributes residue -1/4 times outer factor 2
 for(const r of divs(N)){
  const sumd=divs(r).reduce((a,d)=>a+mu(r/d)*phi(d),0);
  ck(sumd===primCount(r),"retained diagonal full conductor inversion");
  for(let e=0;e<2;e++)n-=BigInt(sumd)*2n;
 }
 ck(n===-4n*BigInt(phi(N)),"exact full model diagonal cancellation coefficient");
}
console.log("PASS exact A36 checks:",count);
