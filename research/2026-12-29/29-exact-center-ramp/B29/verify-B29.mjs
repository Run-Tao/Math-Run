// B29 exact finite all-r cancellation / step / center linearization checks.
function assert(v){if(!v)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function fac(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++}a.push([p,k])}if(n>1)a.push([n,1]);return a}
function mu(n){const a=fac(n);return a.some(x=>x[1]>1)?0:a.length%2?-1:1}
function phi(n){return fac(n).reduce((s,[p])=>s/p*(p-1),n)}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
const pos=x=>Math.max(0,x)
let pure=0,step=0,center=0,odd=0,even4=0,cancel=0
for(let N of [30,102,210,30030])for(let P=2;P<=Math.min(N-1,350);P++)if(gcd(P,N)===1)
for(let alpha of [2.3,4,7.1]){
 let K=Math.floor(N/alpha),direct=0,pureRamp=0
 for(let r=1;r<=Math.min(K,Math.floor(P/alpha));r++)if(mu(r)&&gcd(r,N)===1){
  let f=fac(r).reduce((s,[p])=>s*(1/(p-1)-Number(P%p===0)),1)
  let J=0;for(let e=1;e<=P/(r*alpha);e++)if(gcd(e,r*N)===1)J+=mu(e)/phi(e)*Math.log(P/(r*e*alpha))
  direct+=f*J
 }
 for(let d of divs(P))pureRamp+=mu(d)*pos(Math.log(P/(alpha*d)))
 assert(Math.abs(direct-pureRamp)<1e-9*(1+Math.abs(pureRamp)));pure++
 let lhs=0;for(let k of divs(P))if(k<P/alpha)lhs+=mu(P)*mu(k)
 let rhs=0;if(mu(P))for(let d of divs(P))if(d<=alpha)rhs-=mu(d)
 assert(lhs===rhs);step++
 let t=.5*Math.log(P),D=0,s=0,trans=0
 for(let d of divs(P)){
  let x=t-Math.log(d),delta=Math.log(P/alpha)-t
  let difference=pos(x+delta)-pos(x)-delta*Number(x>=0)
  if(Math.abs(x)>Math.abs(delta)+1e-10)assert(Math.abs(difference)<1e-10)
  assert(Math.abs(difference)<=Math.abs(delta)+1e-10)
  D+=mu(d)*pos(x);s+=mu(d)*Number(x>=0);trans+=mu(d)*difference
 }
 const delta=Math.log(P/alpha)-t;assert(Math.abs(pureRamp-D-delta*s-trans)<1e-8);center++
 if(mu(P)!==0&&fac(P).length%2===1&&fac(P).length>=3){assert(Math.abs(D)<1e-9);odd++}
 if(mu(P)!==0&&fac(P).length===4){assert(D<=1e-9);even4++}
}
for(let ps of [[3,5,7],[3,7,11],[3,5,7,11],[5,7,17,19],[3,5,7,11,13],[3,5,7,11,13,17]]){
 const P=ps.reduce((s,p)=>s*p,1),t=.5*Math.log(P);
 let D=0;for(let d of divs(P))D+=mu(d)*pos(t-Math.log(d))
 if(ps.length%2===1){assert(Math.abs(D)<1e-9);odd++}
 if(ps.length===4){assert(D<=1e-9);even4++}
}
for(let v=2;v<=500;v++)if(mu(v)){assert(divs(v).reduce((s,e)=>s+mu(e),0)===0);cancel++}
console.log(JSON.stringify({status:'pass',pure,step,center,odd,even4,cancel},null,2))