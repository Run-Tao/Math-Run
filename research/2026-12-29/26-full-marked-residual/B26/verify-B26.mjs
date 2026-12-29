// B26 exact local convolution and finite real high ramp checks.
function assert(v){if(!v)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function fac(n){const f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++}f.push([p,k])}if(n>1)f.push([n,1]);return f}
function mu(n){const f=fac(n);if(f.some(x=>x[1]>1))return 0;return f.length%2?-1:1}
function phi(n){return fac(n).reduce((s,[p])=>s/p*(p-1),n)}
function prod(a){return a.reduce((s,p)=>s*p,1)}
function subs(a){return Array.from({length:1<<a.length},(_,i)=>a.filter((_,j)=>i>>j&1))}
let exact=0,realHigh=0,split=0,lcm=0
for(let [N,R,K,A] of [[210,5,35,3],[2310,11,55,4],[30030,17,85,6]]){
 const E=Math.floor(N/(R*A))
 for(let P=1;P<=Math.min(N-1,400);P++){
  let direct=0,expand=0
  for(let r=R+1;r<=K;r++)if(mu(r)&&gcd(r,N)===1){
   const fs=fac(r).map(x=>x[0]),den=phi(r)
   let lhs=fs.reduce((s,p)=>s*(P%p===0?2-p:1),1),rhs=0
   for(let ds of subs(fs)){const d=prod(ds);if(P%d===0)rhs+=mu(d)*phi(d)}
   assert(lhs===rhs);exact++
   let J=0;for(let e=1;e<=E;e++)if(gcd(e,r*N)===1&&mu(e))J+=mu(e)/phi(e)*Math.max(0,Math.log(P/(r*e*A)))
   direct+=lhs/den*J
   for(let ds of subs(fs)){const d=prod(ds),q=r/d;if(P%d!==0)continue
    for(let e=1;e<=E;e++)if(gcd(e,r*N)===1&&mu(e)){
      expand+=mu(d)*mu(e)/phi(q)/phi(e)*Math.max(0,Math.log(P/(d*q*e*A)))
      for(let a of [1,11,13,17])if(P%a===0&&gcd(a,P/a)===1&&gcd(e,a)===1){
       const da=gcd(a,d),dh=d/da;assert(a%da===0&&(P/a)%dh===0&&gcd(e,da)===1)
       assert(r===da*dh*q);split++
      }
    }
   }
  }
  assert(Math.abs(direct-expand)<1e-8*(1+Math.abs(direct)));realHigh++
  for(let d=1;d<=K;d++)if(mu(d)&&P%d===0)for(let u of [1,5,7,11,13,17,35])if(mu(u)&&P%u===0){
    const l=d*u/gcd(d,u);assert(P%l===0&&mu(l)!==0)
    if(gcd(l,P/l)===1)assert(mu(P)===mu(l)*mu(P/l));else assert(mu(P)===0)
    lcm++
  }
 }
}
console.log(JSON.stringify({status:'pass',exact,realHigh,split,lcm},null,2))