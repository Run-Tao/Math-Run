import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);return [n/g,d/g]};
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const pow=(x,k)=>BigInt(x)**BigInt(k);
function binom(n,k){let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
const sgn=(h)=>(h.toString(2).match(/1/g)||[]).length%2?-1n:1n;
let layer=0,sym=0,finiteDiff=0,low=0;
for(let k=2;k<=12;k++)for(let c=1;c<=20;c++)for(let x=0;x<=c;x++){
 // expand (c-t)^(k-2)*(t-x) with y=t-x, interval [0,c-x]
 let s=[0n,1n],h=c-x;
 for(let j=0;j<=k-2;j++){
 const coefficient=binom(k-2,j)*pow(h,k-2-j)*(j%2?-1n:1n);
 s=add(s,rat(coefficient*pow(h,j+2),BigInt(j+2)));
 }
 s=mul(s,[BigInt(k*(k-1)),1n]);assert.deepEqual(s,[pow(h,k),1n]);layer++;
}
let seed=117;function rnd(){seed=(seed*48271)%2147483647;return 1+seed%20}
for(let r=1;r<=10;r++)for(let z=0;z<100;z++){
 const x=Array.from({length:r},rnd).sort((a,b)=>a-b);
 const c=x.reduce((a,b)=>a+b,0); // exponents doubled, center c
 for(let k=1;k<=12;k++){
 let D=0n,T=0n;
 for(let h=0;h<(1<<r);h++){
 let t=c;for(let i=0;i<r;i++)if((h>>i)&1)t-=2*x[i];
 T+=sgn(h)*pow(t,k);D+=sgn(h)*pow(Math.max(0,t),k);
 }
 assert.equal(T,(1n+((r+k)%2?-1n:1n))*D);sym++;
 if(k<r)assert.equal(T,0n);
 if(k===r){let fact=1n;for(let i=1;i<=r;i++)fact*=BigInt(i);assert.equal(T,x.reduce((a,b)=>a*BigInt(2*b),fact));}
 if(k>=r){assert(D>=0n);finiteDiff++;}
 if(r<=3&&k>=r){
 let ub=[pow(c,k),1n];
 for(let i=0;i<r-1;i++)if(k*2*x[i]<c)ub=mul(ub,rat(BigInt(k*2*x[i]),BigInt(c)));
 assert(D*ub[1]<=ub[0]);low++;
 }
 }
}
console.log(JSON.stringify({passed:true,layercake_rational:layer,center_parity_and_full_polynomial:sym,finite_difference_nonnegative:finiteDiff,low_factor_product_bound:low,engine:'V8 BigInt rational/int finite checks',lean_run:false},null,2));