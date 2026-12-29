// B27 exact finite coefficients, dominant-prime cancellation, semiprime kernel.
function assert(v,why='assert'){if(!v)throw Error(why)}
function gcdB(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
const gcd=(a,b)=>Number(gcdB(BigInt(a),BigInt(b)))
function rat(a,b=1n){a=BigInt(a);b=BigInt(b);assert(b!==0n);if(b<0n){a=-a;b=-b};let g=gcdB(a,b);return[a/g,b/g]}
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1]
function fac(n){let f=[];for(let p=2;p*p<=n;p++){let k=0;while(n%p===0){n/=p;k++}if(k)f.push([p,k])}if(n>1)f.push([n,1]);return f}
function mu(n){let f=fac(n);return f.some(x=>x[1]>1)?0:f.length%2?-1:1}
function phi(n){return fac(n).reduce((s,[p])=>s/p*(p-1),n)}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function H(Q,n){let ans=rat(1);for(let [p,k] of fac(n))if(Q%p===0){if(k!==1)return rat(0);ans=mul(ans,rat(-1,p))}else{if(k>2)return rat(0);ans=mul(ans,rat(k===1?1:-1,p*(p-1)))}return ans}
let convolutions=0,gcdProduct=0,dominant=0,semiprime=0
for(let Q of [2,6,10,30,210,30030])for(let n=1;n<=400;n++){
 let lhs=rat(0);for(let d of divs(n))lhs=add(lhs,mul(H(Q,d),rat(1,n/d)))
 let rhs=rat(gcd(n,Q)===1?Math.abs(mu(n)):0,phi(n));assert(eq(lhs,rhs));convolutions++
}
for(let h=1;h<=280;h++)if(mu(h))for(let e=1;e<=40;e++){
 let a=rat(0);for(let d of divs(h))if(gcd(d,e)===1)a=add(a,rat(mu(d)*phi(d),d))
 assert(eq(a,rat(gcd(e,h),h)));gcdProduct++
 if(fac(h).length>=2){assert(divs(h).reduce((s,d)=>s+mu(d),0)===0);for(let [p] of fac(h))assert(divs(h).filter(d=>d%p===0).reduce((s,d)=>s+mu(d),0)===0);dominant++}
}
function csum(N,R){let a=rat(0);for(let q=1;q<=R;q++)if(gcd(q,N)===1&&mu(q)){
 let x=rat(1);for(let [p] of fac(q))x=mul(x,rat(1,p-2));a=add(a,x)
 }return a}
function G(N,P,R){let a=rat(0);for(let r=1;r<=R;r++)if(gcd(r,N)===1&&mu(r)){
 let x=rat(1);for(let [p] of fac(r))x=mul(x,P%p===0?rat(-1):rat(1,p-2));a=add(a,x)
 }return a}
const ps=[3,5,7,11,13,17,19,23,29,31,37,41]
for(let p of ps)for(let q of ps)if(p<q)for(let R=1;R<q;R++){
 let P=p*q,N=2*P+2;assert(gcd(P,N)===1)
 const direct=G(N,P,R),rhs= p<=R?add(csum(N,R),mul(rat(-(p-1),p-2),csum(N*p,Math.floor(R/p)))):csum(N,R)
 assert(eq(direct,rhs));semiprime++
}
console.log(JSON.stringify({status:'pass',convolutions,gcdProduct,dominant,semiprime},null,2))