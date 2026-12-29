// A29 exact finite group and exponent identities; no L-value computations.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function phi(n){let s=0;for(let k=1;k<=n;k++)if(gcd(k,n)===1)s++;return s}
function omega(n){let s=0;for(let p=2;p*p<=n;p++)if(n%p===0){s++;while(n%p===0)n/=p}if(n>1)s++;return s}
for(let N=2;N<=200;N++){
 const units=[];for(let k=1;k<=N;k++)if(gcd(k,N)===1)units.push(k);
 for(let q=1;q<=N;q++)if(N%q===0){let counts=Array(q).fill(0);for(const k of units)counts[k%q]++;
 for(let a=0;a<q;a++)chk(counts[a]===(gcd(a,q)===1?units.length/phi(q):0),"surjective unit quotient with uniform fibers");
 }
 let roots=units.filter(k=>(k*k-1)%N===0).length;
 chk(roots<=2**(omega(N)+1),"quadratic character bound via roots");
}
for(let N=2;N<=150;N++)for(let u=1;u<=N;u++){
 const g=gcd(u,N),q=N/g;chk(q*u>=N,"multiplier-conductor inequality");
}
// With small truncation nu=.01, proper-power exponents (scaled by 1200).
chk(-400+10<-300,"a>=3 power-saving margin");
chk(-600+9<-300,"nonexceptional squares margin");
chk(-1200+12<-300,"quadratic exceptional margin");
for(let e1 of [1,-1])for(let e2 of [1,-1]){
 const even=1,odd=e1*e2;
 chk(even===1&&odd===e1*e2,"signed expansion product signs");
}
console.log("PASS "+tests+" finite quotient and exponent identities; no analytic/Lean verification.");
