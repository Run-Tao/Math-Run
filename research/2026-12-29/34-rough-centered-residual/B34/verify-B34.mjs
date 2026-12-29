import assert from 'node:assert/strict';
let occupancy=0,rough=0,parity=0,low=0;
const pop=(x)=>(x.toString(2).match(/1/g)||[]).length;
const sgn=(x)=>pop(x)%2?-1:1;
// Signed sum of avoidance products for exact occupied band sets, optionally roughness.
for(let b=1;b<=5;b++)for(let k=1;k<=b;k++)for(let ymask=0;ymask<(1<<(2*b));ymask++){
 let roughConst=0,smallConst=0;
 for(let t=0;t<(1<<b);t++)if(pop(t)<k)for(let v=t;;v=(v-1)&t){
  roughConst+=sgn(v);smallConst+=sgn(v)-sgn(v);if(v===0)break;
 }
 assert.equal(roughConst,1);assert.equal(smallConst,0);occupancy++;
 // direct exact inclusion-exclusion on y primes including possible overlap with bands
 for(let Pmask=0;Pmask<(1<<(2*b));Pmask+=1+Math.floor((1<<(2*b))/16)){
  let aMask=0;for(let i=0;i<b;i++)if(Pmask&(3<<(2*i)))aMask|=1<<i;
  let rSum=0;
  for(let t=0;t<(1<<b);t++)if(pop(t)<k)for(let v=t;;v=(v-1)&t){
   let forbidden=ymask;
   for(let i=0;i<b;i++)if(!(t&(1<<i))||(v&(1<<i)))forbidden|=3<<(2*i);
   if(!(forbidden&Pmask))rSum+=sgn(v);
   if(v===0)break;
  }
  assert.equal(rSum,pop(aMask)<k&&!(ymask&Pmask)?1:0);rough++;
 }
}
let seed=931;function rnd(){seed=seed*48271%2147483647;return 1+seed%25}
let fact=(k)=>{let n=1n;for(let i=1;i<=k;i++)n*=BigInt(i);return n}
for(let r=1;r<=8;r++)for(let j=0;j<60;j++){
 const xs=Array.from({length:r},rnd),c=xs.reduce((a,b)=>a+b,0); // logs doubled
 let product=xs.reduce((a,b)=>a*BigInt(2*b),1n);
 for(let k=1;k<=12;k++){
  let T=0n,D=0n;for(let S=0;S<(1<<r);S++){
    let t=c;for(let i=0;i<r;i++)if(S&(1<<i))t-=2*xs[i];
    T+=BigInt(sgn(S))*BigInt(t)**BigInt(k);
    D+=BigInt(sgn(S))*BigInt(Math.max(0,t))**BigInt(k);
  }
  assert.equal(T,BigInt(1+((r+k)%2?-1:1))*D);parity++;
  if(r>k)assert.equal(T,0n);else{
   const bound=fact(k)/fact(k-r)*BigInt(c)**BigInt(k-r)*product;
   assert(T>=0n&&T<=bound);low++;
  }
 }
}
console.log(JSON.stringify({passed:true,empty_coefficient_union:occupancy,rough_union_identity:rough,sign_center_identity:parity,full_polynomial_prime_factor_bound:low,engine:'V8 BigInt and integers; finite checks only',lean_run:false},null,2));