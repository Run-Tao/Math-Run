// A24 integer/rational checks for separated-support growing macro window.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function primes(n){let p=[];n=Math.abs(n);for(let i=2;i*i<=n;i++)if(n%i===0){p.push(i);while(n%i===0)n/=i;}if(n>1)p.push(n);return p}
function mu(n){let s=1;for(const p of primes(n)){if(n%(p*p)===0)return 0;s=-s}return s}
for(let N=5;N<=40;N++)for(let d=1;d<=8;d++)for(let e=1;e<=8;e++)if(gcd(d*e,N)===1){
 const g=gcd(d,e),a=d/g,b=e/g,l=d*e/g;
 for(let r=1;r<N*e;r++)if(gcd(r,N)===1&&mu(r)!==0){
   for(let k=1;k<N*d;k++)if(gcd(k,N)===1&&mu(k)!==0){
    const h=a*r-b*k;if(!h||h%N)continue;
    // separated u=r/(Ne), v=k/(Nd), |u-v| >= 1/10.
    if(10*Math.abs(d*r-e*k)<N*d*e)continue;
    const j=h/N;chk(Math.abs(j)<=l,'j scale');
    const C=primes(a*b*j),sr=C.filter(p=>r%p===0).reduce((p,q)=>p*q,1),sk=C.filter(p=>k%p===0).reduce((p,q)=>p*q,1);
    const A=a*sr,B=b*sk,g0=gcd(A,B),ap=A/g0,bp=B/g0;
    chk(j%g0===0&&g0<=Math.abs(j),'stripped gcd scale');
    const n=r/sr,m=k/sk,jp=j/g0;
    chk(ap*n-bp*m===jp*N,'macro reduced affine relation');
    chk(gcd(ap*bp,jp*N)===1,'macro unit relation');
    chk(10*Math.abs(jp)*g0>=l,'reduced macro ratio lower');
    chk(Math.abs(jp)*g0<=l,'reduced macro ratio upper');
    chk(sr*bp*d===sk*ap*e,'equal derivative u and v');
   }
 }
}
// Exact Bonferroni upper estimates for small prime sets.
for(let X=10;X<=150;X+=7)for(let len=1;len<=7;len++){
 const P=[2,3,5,7,11,13,17].slice(0,len);
 const exact=Array.from({length:X},(_,i)=>i+1).filter(n=>P.every(p=>n%p)).length;
 for(let J=0;J<=len;J+=2){let v=0;
  for(let mask=0;mask<(1<<len);mask++){let j=0,m=1;for(let i=0;i<len;i++)if(mask>>i&1){j++;m*=P[i]};if(j<=J)v+=(j%2?-1:1)*Math.floor(X/m)}
  chk(v>=exact,'even Bonferroni truncation');
 }
}
chk(14n*320n<10000n,'polylog exponent negative');
chk(14n*320n*1000n+10000n*320n<10000n*1000n,'exponent beats L^-1/1000');
console.log("PASS "+tests+" exact finite algebra and Bonferroni checks; no analytic/Lean verification.");
