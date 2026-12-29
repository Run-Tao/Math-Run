// node verify-F2.mjs. Actual divisor logs compared by exact integer products.
const pr=[];for(let n=2;n<=16000;n++){let ok=1;for(const p of pr){if(p*p>n)break;if(n%p===0){ok=0;break}}if(ok)pr.push(n)}
const gcd=(a,b)=>b?gcd(b,a%b):a;
const S={squarefree:0,tents:0,canceledOutside:0,strictlyPositiveTents:0,aggExact:0,onePrimeAbs:0,centerSigns:[0,0,0],crtPrimeCounts:0,largeSecond:0};
function requireTrue(x,msg){if(!x)throw Error(msg)}
function fac(n){let f=[];for(const p of pr){if(p*p>n)break;if(n%p===0){n/=p;if(n%p===0)return null;f.push(p)}}if(n>1)f.push(n);return f}
function ds(f){let a=[[1,1]];for(const p of f)a=[...a,...a.map(([d,m])=>[d*p,-m])];return a}
function rat(){return [1n,1n]}function times(r,n,d,s){if(s<0)[n,d]=[d,n];r[0]*=BigInt(n);r[1]*=BigInt(d)}
for(let P=6;P<=16000;P++){const f=fac(P);if(!f||f.length<2)continue;
 const p=f[0],q=f[1],m=P/p/q;const full=rat(),grouped=rat();
 for(const [d,mu] of ds(f))if(d*d<P)times(full,P,d*d,mu);
 S.squarefree++;
 for(const [d,mu] of ds(f.slice(2))){const T=rat();
  for(const [s,ms] of [[1,1],[p,-1],[q,-1],[p*q,1]])if((d*s)**2<P)times(T,P,(d*s)**2,ms);
  requireTrue(T[0]>=T[1]&&T[0]<=BigInt(p*p)*T[1],'nonnegative tent ≤ log p');S.tents++;
  if(d*d>=P||(d*p*q)**2<=P){requireTrue(T[0]===T[1],'support');S.canceledOutside++}
  if(T[0]>T[1])S.strictlyPositiveTents++;
  times(grouped,T[0],T[1],mu);
 }
 requireTrue(full[0]*grouped[1]===full[1]*grouped[0],'grouped exact identity');S.aggExact++;
 const tau=2**(f.length-1),lim=BigInt(p)**BigInt(2*tau);
 requireTrue(full[0]<=lim*full[1]&&full[1]<=lim*full[0],'one-prime absolute bound');S.onePrimeAbs++;
 S.centerSigns[full[0]===full[1]?1:full[0]<full[1]?0:2]++;if(q>100)S.largeSecond++;
}
for(let N=16;N<=100;N+=2)for(let A=1;A<=23;A++)if(gcd(A,N)===1)for(const B of [3,5,7,11,17])for(const p of pr.slice(0,10)){
 let cnt=0;for(let h=0;h<p;h++)if((N-A*h)%p===0||(p<=B&&h%p===0))cnt++;
 const want=A%p===0?(p<=B?1:0):1+(p<=B&&N%p!==0?1:0);
 requireTrue(cnt===want,'local banned residues for h and N-Ah');S.crtPrimeCounts++;
}
console.log(JSON.stringify({ok:true,checks:S,scope:'exact rational products testing real-log divisor comparisons without floating point; no asymptotic sieve or Goldbach certification'},null,2));