// A27 exact dual-equality identities and local Euler product checks.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
for(let N=2;N<=100;N++){
 const ds=[];for(let d=1;d<=N;d++)if(N%d===0&&mu(d)!==0)ds.push(d);
 for(const s of ds)for(const t of ds){
 const g=gcd(s,t),n=N/g;
 for(let a=1;a<=15;a++)for(let b=1;b<=15;b++)if(gcd(a,b)===1&&gcd(a*b,N)===1){
  const p1=s/g*a,p2=-t/g*b;
  chk(gcd(p1,-p2)===1,"primitive equality ray");
  chk((t/g*b)*p1+(s/g*a)*p2===0,"dual determinant equality");
  chk(p1*N===a*s*n&&(-p2)*N===b*t*n,"physical congruence step independent divisors");
  chk(p1*g===a*s&&(-p2)*g===b*t,"physical background step");
  for(let l=1;l<=8;l++){
   const z=(mu(a)!==0&&mu(b)!==0&&gcd(l,a*b)===1)?mu(a)*mu(b)*mu(l)**2:0;
   chk(mu(a*l)*mu(b*l)===z,"Mobius equality coefficient");
  }
 }
 }
}
function gB(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gB(n,d);return[n/g,d/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const one=R(1),two=R(2);
for(let p of [2,3,5,7,11,101])for(let a=1;a<=7;a++)for(let b=1;b<=7;b++){
 const q=R(a,b),qi=R(b,a),x=R(1,p*10),D=mul(sub(one,mul(x,q)),sub(one,mul(x,qi)));
 const direct=add(one,mul(sub(sub(one,q),qi),x));
 const E=add(one,div(mul(sub(add(q,qi),two),mul(x,x)),D));
 const Euler=div(D,sub(one,x));
 chk(eq(direct,mul(E,Euler)),"equality Dirichlet Euler factor");
}
console.log("PASS "+tests+" exact dual equality and Euler identities; no analytic/Lean verification.");
