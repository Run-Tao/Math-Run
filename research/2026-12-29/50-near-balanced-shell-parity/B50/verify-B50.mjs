// Exact finite cofactor pair parity and squarefree overlap identities.
let checked=0;
for(let k=1;k<=16;k++)for(let r=1;r<=k;r++){
  let muP=k%2?-1:1, mud=r%2?-1:1, muh=(k-r)%2?-1:1;
  if(muP*mud!==muh)throw Error("cofactor sign");
  if(((1+muh)/2)+((1-muh)/2)!==1)throw Error("parity projection");
  checked+=2;
}
// Prime/auxiliary factor split uniqueness in toy polynomial-vs-small cutoff.
const primes=[2,3,5,7,11,101,103,107,109];
let products=new Map(),c=0;
for(let mask=0;mask<1<<primes.length;mask++){
  let p=1n,large=1n,small=1n;
  for(let j=0;j<primes.length;j++)if(mask>>j&1){let q=BigInt(primes[j]);p*=q;if(q>=100n)large*=q;else small*=q;}
  if(small*large!==p)throw Error("split product");
  const key=p.toString(),v=large.toString()+":"+small.toString();
  if(products.has(key)&&products.get(key)!==v)throw Error("nonunique");
  products.set(key,v);c++;
}
console.log(JSON.stringify({passed:true,exact_cofactor_parity_checks:checked,finite_split_uniqueness_checks:c,lean_run:false},null,2));
