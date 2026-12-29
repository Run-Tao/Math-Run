// Node 18+: node verify.mjs. All pass/fail decisions use integers.
const assert=(x,m)=>{if(!x)throw Error(m)};
function bin(n,r){if(r<0||r>n)return 0n; r=Math.min(r,n-r);let x=1n;for(let i=1;i<=r;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
let cases=0;for(let K=1;K<=12;K++){let p=[1n];for(let s=0;s<K;s++){const a=Array(p.length+2).fill(0n);for(let j=0;j<p.length;j++){a[j]+=p[j];a[j+1]+=2n*p[j];a[j+2]+=p[j]}p=a}for(let j=0;j<p.length;j++){assert(p[j]===bin(2*K,j),'coefficient');cases++}for(let J=1;J<=3;J++){const mass=p.reduce((s,x)=>s+x,0n)**BigInt(J), den=4n**BigInt(K*J);assert(mass===den,'mass');assert(p[K]**BigInt(J)*BigInt(2*K+1)**BigInt(J)>=den,'central lower bound');cases+=2}}
const K=160,B=bin(2*K,K),Q=4n**BigInt(K);assert(2n*321n*19n**160n<20n**160n,'scale gap');assert(4n*B<Q,'central mass less than 1/4');assert(2n*B*20n**160n>2n*Q*19n**160n,'positive deficit');cases+=3;
// For g_n=(n,n+1), evaluation of each Fourier frequency is exact;
// bounded for all n iff k1+k2=0; finite checks illustrate the identity.
for(let n of [1,12,1000,100003])for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++){assert(i*n+j*(n+1)===(i+j)*n+j,'diagonal drift');cases++}
console.log('PASS '+cases+' integer identities/inequalities; no assertion about true zeros or full conjecture.');