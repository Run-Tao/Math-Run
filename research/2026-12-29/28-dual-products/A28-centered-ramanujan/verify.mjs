// A28 exact arithmetic checks: composite reparametrization, centered coefficients, axes.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
function phi(N){let c=0;for(let k=1;k<=N;k++)if(gcd(k,N)===1)c++;return c}
function ram(N,h){let z=0;for(let d=1;d<=N;d++)if(N%d===0&&h%d===0)z+=d*mu(N/d);return z}
function gb(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gb(n,d);return[n/g,d/g]}
const add=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);const mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]);const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
for(let N=2;N<=60;N++){
 const ds=[];for(let d=1;d<=N;d++)if(N%d===0&&mu(d)!==0)ds.push(d);
 for(const s of ds)for(const t of ds){const g=gcd(s,t),a=s/g,b=t/g,n=N/g,q=n/(a*b);
  chk(Number.isInteger(q)&&q===N/(s*t/g),"effective q integer");
  for(let r=1;r<=12;r++)if(gcd(r,N)===1)for(let k=1;k<=12;k++)if(gcd(k,N)===1)
  for(let h1=-5;h1<=5;h1++)for(let h2=-5;h2<=5;h2++){
   const lhs=(b*k*h1+a*r*h2)%n===0;
   const rhs=h1%a===0&&h2%b===0&& (k*h1/a+r*h2/b)%q===0;
   chk(lhs===rhs,"composite dual reparam");
  }
 }
 for(let z1=-15;z1<=15;z1++)for(let z2=-15;z2<=15;z2++){
  let c=R(0),u=R(0),v=R(0);
  for(const s of ds){if(z1%(N/s)===0)u=add(u,R(mu(s),s));if(z2%(N/s)===0)v=add(v,R(mu(s),s));
   for(const t of ds){const l=s*t/gcd(s,t);if((z1+z2)%(N/l)===0)c=add(c,R(mu(s)*mu(t),l));}
  }
  chk(eq(c,R(ram(N,z1+z2),N)),"congruence Ramanujan coefficient");
  chk(eq(u,R(ram(N,z1),N))&&eq(v,R(ram(N,z2),N)),"background factor");
  if(z1===0||z2===0)chk(ram(N,z1+z2)*phi(N)===ram(N,z1)*ram(N,z2),"axis cancellation");
 }
}
console.log("PASS "+tests+" exact composite reparametrization and centered Ramanujan checks; no analytic/Lean verification.");
