// B17 finite exact verifications, Node.js >=18. No external dependencies.
const mod=(x,q)=>((x%q)+q)%q
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function assert(v,why='assertion'){if(!v)throw Error(why)}
let shiftCases=0,nonunitCases=0,parsevalCases=0,momentCases=0,productChecks=0
// Compare exact coefficients of rational phases e(h*j/r), not floating evaluations.
for(let n=2;n<=24;n++) for(let nu of [n,-n]) for(let r=1;r<=9;r++){
 const q=n*r
 const A=Array.from({length:q+7},(_,i)=>({U:i+1,c:(i*5+3)%9-4})).filter(a=>gcd(a.U,n)===1)
 const B=Array.from({length:q+11},(_,i)=>({U:i+3,c:(i*7+1)%11-5})).filter(a=>gcd(a.U,n)===1)
 const F=Array(q).fill(0),G=Array(q).fill(0)
 for(let a of A) F[mod(a.U,q)]+=a.c
 for(let b of B) G[mod(b.U,q)]+=b.c
 const direct=Array(r).fill(0)
 for(let a of A) for(let b of B){
   if(mod(a.U-b.U,n)===0)direct[mod((a.U-b.U)/nu,r)]+=a.c*b.c
 }
 for(let j=0;j<r;j++){
   let s=0;for(let u=0;u<q;u++)s+=F[u]*G[mod(u-nu*j,q)]
   assert(s===direct[j]);shiftCases++
 }
 // Decompose residue classes by gcd(U,q); exact norm sum.
 const decomposition=new Map()
 for(let a of A){
   const d=gcd(a.U,q);assert(r%d===0&&gcd(d,n)===1)
   const Q=q/d, u=mod(a.U/d,Q);assert(gcd(u,Q)===1)
   assert(mod(d*u,q)===mod(a.U,q))
   if(d>1)nonunitCases++
   const key=d+','+u; decomposition.set(key,(decomposition.get(key)||0)+a.c)
 }
 const lhs=F.reduce((s,x)=>s+x*x,0),rhs=[...decomposition.values()].reduce((s,x)=>s+x*x,0)
 assert(lhs===rhs);parsevalCases++
}
// Exact integer-product diagonal in sufficiently large modulus.
// Distinct ordered prime k-tuples with same product have at most k! permutations.
for(let P of [3,5,7,10,13,17,19,23,29,31]){
 const primes=[];for(let p=P;p<2*P;p++){let ok=p>=2;for(let j=2;j*j<=p;j++)if(p%j===0)ok=false;if(ok)primes.push(p)}
 for(let k=1;k<=5;k++){
   const M=new Map(),q=(2*P)**k+1
   const walk=(depth,product,weight)=>{if(depth===k){assert(product<q);M.set(product,(M.get(product)||0)+weight);return}for(let p of primes)walk(depth+1,product*p,weight*(p%3===1?-1:1))}
   walk(0,1,1)
   const diagonal=[...M.values()].reduce((s,x)=>s+x*x,0),fact=Array.from({length:k},(_,i)=>i+1).reduce((a,b)=>a*b,1)
   assert(diagonal<=fact*(primes.length**k));productChecks+=M.size;momentCases++
 }
}
console.log(JSON.stringify({status:'pass',shiftCases,nonunitCases,parsevalCases,momentCases,productChecks},null,2))