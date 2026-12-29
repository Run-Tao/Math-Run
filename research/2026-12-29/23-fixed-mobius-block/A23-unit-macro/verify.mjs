// A23 finite exact algebra checks only.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function mu(n){if(n<1)return 0;let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
function primes(n){let ps=[];n=Math.abs(n);for(let p=2;p*p<=n;p++)if(n%p===0){ps.push(p);while(n%p===0)n/=p;}if(n>1)ps.push(n);return ps}
for(let N=4;N<=50;N++)for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)if(gcd(a,b)===1&&gcd(a*b,N)===1)
for(let r=1;r<=60;r++)if(mu(r)!==0&&gcd(r,N)===1)for(let k=1;k<=60;k++)if(mu(k)!==0&&gcd(k,N)===1){
 const h=a*r-b*k;if(!h||h%N)continue;
 const j=h/N,C=primes(a*b*j),sr=C.filter(p=>r%p===0).reduce((s,p)=>s*p,1),sk=C.filter(p=>k%p===0).reduce((s,p)=>s*p,1);
 const n=r/sr,m=k/sk,A=a*sr,B=b*sk,g=gcd(A,B);
 chk(j%g===0,'fixed gcd divides j');
 const Ap=A/g,Bp=B/g,jp=j/g;
 chk(Ap*n-Bp*m===jp*N,'reduced linear equation');
 chk(gcd(Ap*Bp,jp*N)===1,'reduced slopes unit determinant');
 chk(mu(sr)*mu(n)===mu(r)&&mu(sk)*mu(m)===mu(k),'mobius split');
}
for(let A=1;A<=12;A++)for(let y=1;y<=15;y++)for(let n=1;n<=50;n++)for(let nu of [-30,-1,1,17])
 chk((n%y===0)===((A*n+nu-nu)%(A*y)===0),'TypeI modulus translation');
function rough(n,Z){return primes(n).every(p=>p>Z)}
function conv(f,g,n){let s=0;for(let d=1;d<=n;d++)if(n%d===0)s+=f(d)*g(n/d);return s}
for(let U of [3,7,12,20])for(let Z of [2,3,5,7]){
 const R=n=>Number(rough(n,Z)),m=n=>n<=U?mu(n)*R(n):0,t=n=>n>U?mu(n)*R(n):0;
 const e=n=>Number(n===1)-conv(k=>k<=U?mu(k):0,k=>1,n);
 for(let n=1;n<=350;n++){
   const z=2*m(n)-conv(k=>conv(m,m,k),R,n)+conv(t,k=>e(k)*R(k),n);
   chk(z===mu(n)*R(n),'rough Mobius convolution identity');
 }
}
console.log("PASS "+tests+" finite identities; no analytic correlation or Lean verification.");
