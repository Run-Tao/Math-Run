// node verify-F3.mjs; exact integer products certify true-log identities.
const ps=[];for(let n=2;n<=300;n++){if(!ps.some(p=>n%p===0))ps.push(n)}
const S={products:0,groupings:0,translatedTents:0,exactReconstructions:0,supportAndHeight:0,wideConfigurations:0,localMajorants:0,maxJ:0,perOrder:{}};
function ass(x,s){if(!x)throw Error(s)}const ds=fs=>fs.reduce((acc,p)=>[...acc,...acc.map(([n,v])=>[n*p,-v])],[[1,1]]);
function mult(r,a,b,k){r[k<0?1:0]*=BigInt(a);r[k<0?0:1]*=BigInt(b)};const rat=()=>[1n,1n];
function check(f,P){S.products++;const old=rat();for(const [d,mu] of ds(f))if(d*d<P)mult(old,P,d*d,mu);
 for(let j=2;j<=f.length;j++){const group=rat(),p=f[0],q=f[1],trans=ds(f.slice(2,j)),tail=ds(f.slice(j));
  for(const [s,nu] of trans)for(const [d,mu] of tail){const T=rat();
    for(const [r,sign] of [[1,1],[p,-1],[q,-1],[p*q,1]]){let m=d*s*r;if(m*m<P)mult(T,P,m*m,sign)}
    ass(T[0]>=T[1]&&T[0]<=BigInt(p*p)*T[1],'height');if(T[0]!==T[1])ass((s*d)**2<P&&(s*d*p*q)**2>P,'translated support');
    mult(group,T[0],T[1],nu*mu);S.translatedTents++;S.supportAndHeight++;
  }
  ass(group[0]*old[1]===old[0]*group[1],'full exact regrouping');S.exactReconstructions++;S.groupings++;S.maxJ=Math.max(S.maxJ,j);S.perOrder[j]=(S.perOrder[j]||0)+1;
  if(f[j-1]>=p**3)S.wideConfigurations++;
 }}
// Covers all orders up to seven, and nonempty large-gap examples.
function visit(f,n,idx){if(f.length>=2)check(f,n);if(f.length>=7)return;
 for(let i=idx;i<ps.length;i++){const p=ps[i];if(p*n>1.1e7)break;if(f.length<2&&i>28)break;if(f.length>=2&&i>24)break;
   visit([...f,p],n*p,i+1);}}
visit([],1,0);
const gcd=(a,b)=>b?gcd(b,a%b):a;
for(let N=20;N<=80;N+=2)for(let A=1;A<32;A++)if(gcd(A,N)===1)for(const y of [3,7,19])for(const p of ps.slice(0,12)){
 const s=BigInt(p),u=s-1n,small=p<y?1n:0n;
 let banned=0;for(let h=0;h<p;h++)if((N-A*h)%p===0||(small&&h===0))banned++;
 // Actual density ≤ generic single×rough densities, times squared A-loss
 // and only ONE local N/φ(N) factor for collisions.
 const bot=1n+small,loss=BigInt(2*(A%p===0)+(N%p===0&&small===1n?1:0));
 ass(BigInt(p-banned)*s**bot*u**loss<=s*u**bot*s**loss,'uniform local ratio');S.localMajorants++;
}
console.log(JSON.stringify({ok:true,checks:S,scope:'exact finite translated-tent reconstructions and local sieve product, not asymptotics or Goldbach'},null,2));
