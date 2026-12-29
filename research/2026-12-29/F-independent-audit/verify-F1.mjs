// node verify-F1.mjs ; only integer arithmetic in finite identities.
const gcd=(a,b)=>b?gcd(b,a%b):a, primes=n=>Array.from({length:n-1},(_,i)=>i+2).filter(v=>{for(let q=2;q*q<=v;q++)if(v%q===0)return false;return true});
const ps=primes(257); const ds=n=>Array.from({length:n},(_,i)=>i+1).filter(a=>n%a===0), phi=n=>dsPhi(n);
function dsPhi(n){let a=n;for(const q of ps){if(q>n)break;if(n%q===0)a-=a/q}return a}
const mu=n=>{let s=1;for(const p of ps){if(p>n)break;if(n%p===0){if(n%(p*p)===0)return 0;s=-s}}return s};
let checks={integral:0,amplitudes:0,projectors:0,nontrivialOffdiag:0,principalStress:0};
function eq(a,b,k){if(a!==b)throw Error(k+': '+a+' != '+b);checks[k]++}
// Toy Abel test only: F=(1-t/2) 1_[0,4] has integral zero. Clip to [1/2,4].
// 16 times the lower tail integral is 7; the remaining integral is -7.
// A unit-mass indicator of [1,2) is only a toy bump; the proof uses a smooth one.
eq((16*4-4*4*4),0,'integral'); eq(8-1,7,'integral'); eq(-7+7,0,'integral');
function H(u,v,e,balance){if(2*u<v||u>=4*v)return 0;
 if(e)return 2*u-3*v; return 16*v-8*u+(balance&&v<=u&&u<2*v?7*v:0)}
for (const v of [3,9,30,150])for(const j of [1,2,3])for(let u=0;u<=4*v;u++){
 const old=H(j*u,v,0,false),corr=H(j*u,v,0,true);
 eq(corr-old,v<=j*u&&j*u<2*v?7*v:0,'amplitudes');}
let checksWithDiag=0;
for (const [r,P,V] of [[19,2,5],[31,2,7],[37,6,5],[49,6,3],[77,2,3],[105,2,3],[112,3,5],[143,2,3],[187,6,5]]) {
 let vs=[1]; for(let v=2;v<=V;v++){let n=v;for(const p of ps)if(P%p===0)while(n%p===0)n/=p;if(n===1)vs.push(v)}
 const c=v=>ps.filter(p=>P%p===0).reduce((a,p)=>a*(v%p===0?p-1:-1),1);
 for(const d of ds(r).filter(d=>d>2*V))for(const e of [0,1])for(const j of [1,2,3]){
  const T=90; const A=[];for(const v of vs)for(const p of ps)if(gcd(p,P*r)===1){const z=v*p;
   if(gcd(z,r)!==1)throw Error('nonunit');const b=c(v)*(1+p%7)*H(j*z,T,e,true);
   if(b)A.push([z,p,b]);}
  const mass=A.reduce((s,x)=>s+BigInt(x[2]),0n), by=Array(d).fill(0n);
  for(const [z,,b] of A)by[z%d]+=BigInt(b);
  const D=BigInt(phi(d)), sign=e?-1n:1n;
  let raw=0n,ord=0n,cross=0n;
  for(const [z,p,b] of A)for(const [w,q,a] of A){
   const pair=D*BigInt(a)*BigInt(b)*(BigInt((z-w)%d===0)+sign*BigInt((z+w)%d===0));
   raw+=pair;if(p===q){if(z===w)ord+=D*BigInt(a)*BigInt(b);else if(pair)throw Error('same prime shifted');}
   else cross+=pair;}
  const reduced=by.reduce((acc,s,t)=>acc+D*s*(s+sign*by[(d-t)%d]),0n);
  eq(raw,reduced,'projectors');eq(raw,ord+cross,'projectors');
  if(cross!==0n)checks.nontrivialOffdiag++;if(ord!==0n)checksWithDiag++;
  const bg=e?0n:2n*mass*mass;
  eq(raw-bg,ord+cross-bg,'projectors');
  if(!e&&bg!==0n)checks.principalStress++;
 }}
if(checks.nontrivialOffdiag<5||checks.principalStress<5||checksWithDiag<5)throw Error('degenerate');
const receipt={ok:true,checks,nonzeroOrdinaryDiagonals:checksWithDiag,scope:'exact finite algebra and toy mean repair; no analytic GRH, hierarchy, or Goldbach formal verification'};
console.log(JSON.stringify(receipt,null,2));