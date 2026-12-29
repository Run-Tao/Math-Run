// B23 exact/finite algebra checks (no analytic claim).
function assert(v){if(!v)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function primes(n){let p=[];for(let j=2;j<=n;j++){let ok=true;for(let k=2;k*k<=j;k++)if(j%k===0){ok=false;break}if(ok)p.push(j)}return p}
function mu(n){let k=0;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;k++;if(n%p===0)return 0}if(n>1)k++;return k%2?-1:1}
let markers=0,additive=0,sharedE=0,muSplit=0,highMarker=0
for(let N of [102,210,1024,2310,10000,30030,70070]){
 const R=Math.floor(Math.sqrt(N)),ps=primes(R).filter(p=>gcd(p,N)===1)
 let cr=ps.reduce((s,p)=>s+1/(p-2),0)
 const A=P=>ps.filter(p=>P%p===0).reduce((s,p)=>s+1+1/(p-2),0)
 for(let P=1;P<N;P++){
   const direct=ps.reduce((s,p)=>s+(P%p===0?-1:1/(p-2)),0)
   assert(Math.abs(direct-(cr-A(P)))<1e-11);markers++
   for(let a of [1,2,3,5,6,7,11,13])if(P%a===0&&gcd(a,P/a)===1){assert(Math.abs(A(P)-A(a)-A(P/a))<1e-12);additive++}
   for(let r of ps)if(P%r===0){
     let j=P/r
     if(j%r)assert(mu(P)===-mu(j));else assert(mu(P)===0)
     muSplit++
     if((N-P)%r===0){assert(gcd(r,N)!==1);sharedE++}
   }
   const high=primes(2*R).filter(p=>p>R&&gcd(p,N)===1&&P%p===0)
   if(R**3>N){assert(high.length<=2);highMarker++}
 }
}
console.log(JSON.stringify({status:'pass',markers,additive,sharedE,muSplit,highMarker},null,2))