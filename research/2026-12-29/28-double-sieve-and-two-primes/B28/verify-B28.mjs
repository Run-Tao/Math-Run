// B28 finite integer/rational verification of exact two-prime pairing and residue degeneracies.
function assert(x){if(!x)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function fac(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;a.push(p);if(n%p===0)return null}if(n>1)a.push(n);return a}
function phi(n){let s=n;for(let p=2;p*p<=n;p++)if(n%p===0){s=s/p*(p-1);while(n%p===0)n/=p}if(n>1)s=s/n*(n-1);return s}
function mu(n){const f=fac(n);return f===null?0:f.length%2?-1:1}
let pairs=0,slopes=0,local=0,degenerate=0
for(let [N,R] of [[1024,100],[30030,150],[210,60]]){
 let primes=[];for(let p=3;p<=R;p++)if(fac(p)?.length===1&&fac(p)[0]===p&&gcd(p,N)===1)primes.push(p)
 const den=primes.reduce((s,p)=>s*BigInt(p-2),1n)
 function sum(P,X,exclude){let s=0n;for(let r=1;r<=X;r++){
  const fs=fac(r);if(!fs||gcd(r,N*exclude)!==1)continue
  let z=den;for(let p of fs)z=z/BigInt(p-2);for(let p of fs)if(P%p===0)z*=BigInt(2-p)
  s+=z
 }return s}
 for(let p of primes.slice(0,5))for(let q of primes.slice(5,12))if(p!==q){
  const b=p*q;
  for(let h=1;h<=10;h++)if(mu(h)&&gcd(h,b*N)===1){
   const P=b*h;if(mu(P)===0)continue
   assert(sum(P,R,1)===sum(P,R,b)-sum(P,Math.floor(R/p),b)-sum(P,Math.floor(R/q),b)+sum(P,Math.floor(R/b),b))
   pairs++
  }
  for(let e=1;e<=40;e++){
   // denominator b; sum of μ(da)*φ(da)/da over da|b, gcd(da,e)=1.
   let z=0;for(let da of [1,p,q,b])if(gcd(da,e)===1)z+=mu(da)*phi(da)*(b/da)
   assert(z===gcd(e,b));slopes++
  }
 }
 for(let A=1;A<=80;A++)if(gcd(A,N)===1)for(let p of [2,3,5,7,11,13,17,19]) {
  let nzero=0,both=0;for(let h=0;h<p;h++){
   if((N-A*h)%p===0)nzero++
   if(h===0||(N-A*h)%p===0)both++
  }
  if(A%p===0){assert(nzero===0);degenerate++}
  else {assert(nzero===1);assert(both===(N%p===0?1:2));local++}
 }
}

let selberg=0
function fn(d,allowed,nus){let ans=1;for(let p of allowed)if(d%p===0)ans*=nus[p]/p;return ans}
function gn(d,allowed,nus){let ans=1;for(let p of allowed)if(d%p===0){let f=nus[p]/p;ans*=f/(1-f)}return ans}
for(let z of [8,15,30,45,60])for(let nus of [{2:1,3:1,5:2,7:1},{3:2,5:1,7:2},{2:1,5:2,11:1}]){
 const ps=Object.keys(nus).map(Number),prod0=ps.reduce((a,b)=>a*b,1)
 const ds=[];for(let d=1;d<=z;d++)if(prod0%d===0)ds.push(d)
 const G=ds.reduce((s,d)=>s+gn(d,ps,nus),0)
 let lam={}
 for(let d of ds){
   let ss=0;for(let k of ds)if(k*d<=z&&gcd(k,d)===1)ss+=gn(k,ps,nus)
   lam[d]=mu(d)*gn(d,ps,nus)/(fn(d,ps,nus)*G)*ss
 }
 assert(Math.abs(lam[1]-1)<1e-12)
 let quadratic=0
 for(let d of ds)for(let e of ds)quadratic+=lam[d]*lam[e]*fn(d*e/gcd(d,e),ps,nus)
 assert(Math.abs(quadratic-1/G)<1e-11);selberg++
}
console.log(JSON.stringify({status:'pass',pairs,slopes,local,degenerate,selberg},null,2))