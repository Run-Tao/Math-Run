// B21 finite amplifier/Bonferroni and unit checks; no numerical analytic claims.
function assert(x){if(!x)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function mu(n){let k=0;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;k++;if(n%p===0)return 0}if(n>1)k++;return k%2?-1:1}
const bands=[[2,3],[5,7],[11,13],[17,19]]
function subsets(a){return Array.from({length:1<<a.length},(_,i)=>a.filter((_,j)=>i>>j&1))}
function products(lists){let a=[1];for(let b of lists)a=a.flatMap(x=>b.map(y=>x*y));return a}
const om=(n,b)=>b.filter(p=>n%p===0).length
const firstMark=(n,K)=>bands.map((b,i)=>om(n,b)>0?i:-1).filter(i=>i>=0).slice(0,K)
let amplifier=0,exceptions=0,unit=0,bonferroni=0,exactMarked=0
for(let n=1;n<=5000;n++)for(let K=1;K<=3;K++){
 let marked=firstMark(n,K),total=0
 let expected=marked.length===K?mu(n):0
 for(let T of subsets([0,1,2,3]).filter(t=>t.length===K)){
  const absent=[0,1,2,3].filter(j=>j<T[K-1]&&!T.includes(j));let part=0,absPart=0
  for(let a of products(T.map(i=>bands[i])))if(n%a===0){
    const h=n/a;let rho=absent.every(j=>om(h,bands[j])===0)?1:0
    for(let i of T)rho/=(1+om(h,bands[i]))
    part+=mu(a)*mu(h)*rho;absPart+=rho
  }
  assert(absPart<=1+1e-12);total+=part;amplifier++
 }
 let sq=bands.flat().some(p=>n%(p*p)===0)
 if(!sq){assert(Math.abs(total-expected)<1e-10);exactMarked++}
 else exceptions++
}
function bin(n,k){if(k>n||k<0)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
for(let n=0;n<=40;n++)for(let k=0;k<=n+2;k+=2){
 let hi=0n,lo=0n;for(let j=0;j<=k+1;j++){let term=(j%2?-1n:1n)*bin(n,j);lo+=term;if(j<=k)hi+=term}
 const target=n===0?1n:0n;assert(lo<=target&&target<=hi&&hi-lo===bin(n,k+1));bonferroni++
}
for(let N=2;N<=200;N++)for(let n=1;n<N;n++)if(gcd(n,N)!==1&&mu(N-n)!==0)assert(gcd(N-n,N)!==1),unit++
console.log(JSON.stringify({status:'pass',amplifier,exactMarked,exceptions,bonferroni,unit},null,2))