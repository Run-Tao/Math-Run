// A37 finite exact CRT, sieve quadratic, and shifted-product bounds.
// Not a prime-pair asymptotic, GRH, or Lean proof.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return Math.abs(a)}
const mod=(a,n)=>((a%n)+n)%n;
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function phi(n){let v=n;for(const p of pf(n))v=v/p*(p-1);return v}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=bgcd(a,b);return[a/g,b/g]}
const A=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const M=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const D=(x,y)=>R(x[0]*y[1],x[1]*y[0]);
const EQ=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const LE=(x,y)=>x[0]*y[1]<=y[0]*x[1];
const ABS=x=>R(x[0]<0n?-x[0]:x[0],x[1]);
function product(ps,s){let v=R(1);for(const p of ps)v=M(v,s(p));return v}
function h(d){return product(pf(d),p=>R(2,p-2))}
function g0(d){return R(2**pf(d).length,d)}
// Selberg quadratic diagonalization on small good-prime squarefree sets.
for(let bad=1;bad<=14;bad++)for(let z=3;z<=40;z+=2){
 const ds=Array.from({length:z},(_,i)=>i+1).filter(d=>mu(d)!==0&&gcd(d,2*bad)===1);
 let G=R(0);for(const d of ds)G=A(G,h(d));
 const lam=new Map(),ys=new Map();
 for(const d of ds){
   let Gd=R(0);
   for(const u of ds)if(u*d<=z&&gcd(d,u)===1)Gd=A(Gd,h(u));
   const l=M(R(mu(d)),M(D(h(d),g0(d)),D(Gd,G)));
   lam.set(d,l);ys.set(d,D(M(R(mu(d)),h(d)),G));
   ck(LE(ABS(l),R(3**pf(d).length)),"Selberg weight modulus");
 }
 ck(EQ(lam.get(1),R(1)),"Selberg lambda1");
 for(const l of ds){
  let y=R(0);for(const d of ds)if(d%l===0)y=A(y,M(g0(d),lam.get(d)));
  ck(EQ(y,ys.get(l)),"Selberg invert diagonal coordinates");
 }
 let main=R(0),diag=R(0),constraint=R(0);
 for(const l of ds){
  const y=ys.get(l);diag=A(diag,D(M(y,y),h(l)));constraint=A(constraint,M(R(mu(l)),y));
 }
 for(const d of ds)for(const e of ds)main=A(main,M(M(lam.get(d),lam.get(e)),g0(d*e/gcd(d,e))));
 ck(EQ(constraint,R(1)),"Möbius normalization");
 ck(EQ(main,diag)&&EQ(diag,D(R(1),G)),"exact sieve main 1/G");
}
// Bad-prime product expansion and finite first moment inequality.
function J(n){return product(pf(n).filter(p=>p>2),p=>R(p,p-2))}
for(let K=1;K<=100;K++){
 let sum=R(0),bound=R(0);
 for(let k=1;k<=K;k++){
  let ex=R(0);
  for(const u of divs(k))if(u%2===1&&mu(u)!==0)ex=A(ex,h(u));
  ck(EQ(J(k),ex),"bad-prime product expansion");sum=A(sum,J(k));
 }
 for(let u=1;u<=K;u++)if(u%2===1&&mu(u)!==0)bound=A(bound,D(h(u),R(u)));
 ck(LE(sum,M(R(K),bound)),"bad-prime first moment bound");
}
// Fixed cofactor CRT and smooth multiplier support for p≠q.
const inv=(a,n)=>{if(n===1)return 0;for(let x=1;x<n;x++)if(a*x%n===1)return x;throw Error("not unit")};
for(let m=2;m<=20;m++)for(const q of [3,5,7,11,13,17])if(gcd(m,q)===1){
 const N=m*q,iq=inv(q,m),im=inv(m,q);
 for(let a=0;a<N;a++)for(const v of [1,2,3,5,q,N-1])
  ck(mod(v*a,N)===mod(q*v*iq*(a%m)+m*v*im*(a%q),N),"CRT Gauss exponent");
}
// Congruence parameter length, determinant root logic at good primes, actual grid count.
for(let m=1;m<=9;m++)for(const q of [11,13,17,19])if(gcd(m,q)===1){
 const vs=Array.from({length:12},(_,i)=>i+1).filter(v=>pf(v).every(p=>m%p===0));
 // small v,w where 2*max slope <q, so unit same-external-prime exclusion.
 for(const v of vs)for(const w of vs)if(2*Math.max(v,w)<q){
  const g=gcd(v,w),a=v/g,b=w/g,L0=v*w/g;
  for(let ext=2;ext<q;ext++)if(gcd(ext,m*q)===1){
   ck((mod(v*ext-w*ext,q)===0)===(v===w),"same prime positive only diagonal");
   ck(mod(v*ext+w*ext,q)!==0,"same prime negative impossible");
  }
  for(let k=1;k<=5;k++)if(k%g===0){
   const h=k*q/g,l0=mod(h*inv(a,b),b);
   for(const sig of [-1,1]){
    const lp0=sig*(h-a*l0)/b;
    ck(Number.isInteger(lp0),"linear form intercept");
    for(let t=0;t<8;t++){
     const l=l0+b*t,lp=lp0-sig*a*t;
     ck(v*l+sig*w*lp===k*q,"shifted product equation");
     ck(v*(l0+b*(t+1))-v*l===L0,"product lattice step lcm");
    }
    for(const p of [3,5,7,11,13,17])if(gcd(p,2*m*k*q)===1){
      let roots=0;for(let t=0;t<p;t++)if(mod(l0+b*t,p)===0||mod(lp0-sig*a*t,p)===0)roots++;
      ck(roots===2,"good prime exactly two distinct roots");
    }
   }
  }
 }
}
console.log("PASS exact A37 checks:",count);
