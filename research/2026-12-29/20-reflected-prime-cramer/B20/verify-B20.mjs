// B20 exact finite algebra checks; Node.js >=18.
const assert=(x,m='assertion')=>{if(!x)throw Error(m)}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function factor(n){const f={};for(let p=2;p*p<=n;p++)while(n%p===0){f[p]=(f[p]||0)+1;n/=p}if(n>1)f[n]=1;return f}
function mu(n){const v=Object.values(factor(n));return v.some(e=>e>1)?0:(v.length%2?-1:1)}
function divs(n){const d=[];for(let j=1;j<=n;j++)if(n%j===0)d.push(j);return d}
function phi(n){return Object.keys(factor(n)).reduce((s,p)=>s/Number(p)*(Number(p)-1),n)}
function pp(n){const ks=Object.keys(factor(n));return ks.length===1?Number(ks[0]):0}
function rough(n,z){return Object.keys(factor(n)).every(p=>Number(p)>z)}
function addLog(out,n,c){for(let [p,a] of Object.entries(factor(n)))out[p]=(out[p]||0)+a*c}
function addLambda(out,n,c){const p=pp(n);if(p)out[p]=(out[p]||0)+c}
let vaughan=0,roughVaughan=0,unit=0,cramer=0,local=0,zero=0,totient=0
// Verify Vaughan exactly, with formal symbols log(p), not floating approximations.
for(let U=2;U<=12;U++)for(let n=U+1;n<=280;n++){
 const T={}
 for(let d of divs(n))if(d<=U)addLog(T,n/d,mu(d))
 for(let d of divs(n))if(d<=U)for(let l of divs(n/d))if(l<=U)addLambda(T,l,-mu(d))
 for(let d of divs(n))if(d>U&&n/d>U)for(let l of divs(n/d))if(l>U)addLambda(T,l,mu(d))
 const desired={};addLambda(desired,n,1)
 for(let p of new Set([...Object.keys(T),...Object.keys(desired)]))assert((T[p]||0)===(desired[p]||0));vaughan++
 if(rough(n,7))roughVaughan++
}
const primes=[2,3,5,7,11,13,17,19]
for(let N=4;N<=110;N++)for(let n=1;n<N;n++){
 const P=N-n;assert((gcd(n,N)===1)===(gcd(P,N)===1));unit++
 if(gcd(n,N)!==1)continue
 for(let a of divs(P))if(gcd(a,N)===1)assert(gcd(P/a,N)===1)
 for(let z of [3,7,11,17]){
   const ps=primes.filter(p=>p<=z&&N%p!==0),Pi=ps.reduce((s,p)=>s*p,1)
   let sum=0;for(let e of divs(gcd(n,Pi)))sum+=mu(e)
   assert(sum===Number(rough(n,z)));cramer++
 }
}
for(let N=4;N<=42;N++)for(let P=1;P<N;P++)if(gcd(P,N)===1)
for(let z of [5,7,11,13]){
 const ps=primes.filter(p=>p<=z&&N%p!==0&&P%p!==0)
 const Pi=ps.reduce((a,b)=>a*b,1),F=ps.reduce((s,p)=>s*BigInt(p-1),1n)
 for(let r of divs(Pi)){
  let lhs=0n;for(let e of divs(Pi))if(e%r===0)lhs+=BigInt(mu(e))*(F/BigInt(phi(e)))
  let rhs=BigInt(mu(r));for(let p of ps)if(r%p!==0)rhs*=BigInt(p-2)
  assert(lhs===rhs);local++;if(rhs===0n)zero++
 }
}
for(let p of primes)for(let j=1;j<=3;j++)for(let d=1;d<=60;d++)if(mu(d)!==0&&d%p===0){
 const l=p**j;assert(phi(d*l)*(p-1)===phi(d)*phi(l)*p);totient++
}
console.log(JSON.stringify({status:'pass',vaughan,roughVaughan,unit,cramer,local,zero,totient},null,2))