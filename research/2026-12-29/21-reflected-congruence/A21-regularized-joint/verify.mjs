// A21 exact finite identities: congruences, gcd parametrization, squarefree decomposition.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
for(let d=1;d<=20;d++)for(let e=1;e<=20;e++){
 const g=gcd(d,e),a=d/g,b=e/g;
 for(let l=1;l<=25;l++){
   const r=b*l,k=a*l;
   chk(d*r===e*k,"equality parametrization");
   let expected=(mu(a)!==0&&mu(b)!==0&&gcd(l,a*b)===1)?mu(a*b)*mu(l)**2:0;
   chk(mu(r)*mu(k)===expected,"mobius equality factor");
 }
 for(let N of [6,8,11,30,101])if(gcd(d*e,N)===1)
 for(let r=1;r<=20;r++)for(let k=1;k<=20;k++)if((d*r-e*k)%N===0){
   chk((a*r-b*k)%N===0,"cancel unit gcd in congruence");
   if(d*r!==e*k)chk(Math.abs(d*r-e*k)>=g*N,"nonzero congruence minimum");
 }
}
for(let a=1;a<=12;a++)for(let b=1;b<=12;b++)if(gcd(a,b)===1)
for(let r=1;r<=8;r++)for(let k=1;k<=8;k++){
 const J=a*r-b*k;
 for(let l=-1;l<=1;l++)if(r+b*l>0&&k+a*l>0)
   chk(a*(r+b*l)-b*(k+a*l)===J,"linear pair invariant");
}
// Example power exponents (hundredths): c=.02, rho=.01, eps=.1, A=40.
chk(200+8-400<-100,"smoothing error beats N^-1");
chk(-500+11<-450,"equality exponent beats N^-.45");
chk(75+1-100===-24,"low lcm exponent");
console.log("PASS "+tests+" exact finite identities; no actual analytic/Lean validation.");
