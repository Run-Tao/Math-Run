// A26 finite algebra checks: composite lattice dual, zero density, Mellin/radial polynomial identities.
let tests=0;const chk=(p,s)=>{if(!p)throw Error(s);++tests};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
function phi(n){let a=0;for(let j=1;j<=n;j++)if(gcd(j,n)===1)a++;return a}
for(let n=1;n<=35;n++)for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(gcd(gcd(u,v),n)===1){
 const actual=new Set();for(let l=0;l<n;l++)actual.add(((l*u)%n)+","+((n-(l*v)%n)%n));
 for(let h1=0;h1<n;h1++)for(let h2=0;h2<n;h2++)chk(actual.has(h1+","+h2)===((v*h1+u*h2)%n===0),"dual cyclic span");
 // Along primitive rays allowed multiples are n/gcd(n, dot).
 for(let p1=-2;p1<=2;p1++)for(let p2=-2;p2<=2;p2++)if(gcd(p1,p2)===1){
  const m=n/gcd(n,v*p1+u*p2);
  for(let k=-4;k<=4;k++)chk((k%m===0)=== (k*(v*p1+u*p2)%n===0),"ray step");
 }
}
function gcdB(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcdB(n,d);return [n/g,d/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
for(let N=2;N<=300;N++){
 let s=R(0),t=R(0);const ds=[];for(let d=1;d<=N;d++)if(N%d===0&&mu(d)!==0)ds.push(d);
 for(const d of ds){t=add(t,R(mu(d),d));for(const e of ds)s=add(s,R(mu(d)*mu(e)*gcd(d,e),d*e*N))}
 chk(eq(s,R(phi(N),N*N)),"centered zero mode gcd sum");
 chk(eq(mul(mul(t,t),R(1,phi(N))),s),"independent zero mode matches");
}
// On u+v=1, (D_rad+1)D_rad[(1-u-v)^2 fg]/2 = fg.
for(let a=0;a<=10;a++)for(let b=0;b<=10;b++){
 // D_rad on S^j u^a v^b multiplies by a+b+j; V0 coefficients 1,-2,1.
 const k=a+b;
 const out=k*(k+1)-2*(k+1)*(k+2)+(k+2)*(k+3);
 chk(out===2,"Goldbach boundary double radial operator");
}
console.log("PASS "+tests+" finite dual-lattice and double-zero identities; no analytic/Lean verification.");
