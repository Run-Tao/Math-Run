// Exact finite integer/rational checks for the combinatorial portions.
const assert=(v,m)=>{if(!v)throw Error(m)};let checks=0;
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;while(n%p===0)n/=p;}if(n>1)s=-s;return s}
for(let n=1;n<=20000;n++){
 let t=0;for(let d=1;d*d<=n;d++)if(n%(d*d)===0)t+=mu(d);
 assert(t===mu(n)**2,'squarefree identity');checks++;
}
// For unit n,m below q/2, the odd projection is exactly the diagonal,
// whereas averaging all primitive prime-modulus chars has -1 off-diagonal.
// These formulas derive from character orthogonality, not enumeration of L zeros.
for(let q of [7,11,17,31,101]){
 for(let n=1;n<q/2;n++)for(let m=1;m<q/2;m++){
  const odd=Number(n%q===m%q)-Number((n+m)%q===0);
  const allPrimitive=(q-1)*Number(n%q===m%q)-1;
  assert(odd===Number(n===m),'odd projection short indices');checks++;
  assert(allPrimitive===(n===m?q-2:-1),'primitive subtraction');checks++;
 }
}
// Exact counting of ordered n != m in the same residue in a block of length kq.
for(let q of [5,7,11,19,101])for(let k=2;k<=12;k++){
 let n=q*k,counts=Array(q).fill(0n);for(let j=1;j<=n;j++)counts[j%q]++;
 let got=counts.reduce((s,x)=>s+x*(x-1n),0n);
 assert(got===BigInt(q*k*(k-1)),'off-diagonal count');checks++;
}
// Bernoulli lower bound (1-1/(6m))^(2m)>=2/3 used to normalize sinc power.
for(let m=1;m<=100;m++){
 const d=6n*BigInt(m),p=2n*BigInt(m);
 assert(3n*(d-1n)**p>=2n*d**p,'sinc normalization lower bound');checks++;
}
console.log('PASS '+checks+' exact finite identities; no actual-zero or Lean verification, and no proof of a ratios hypothesis.');