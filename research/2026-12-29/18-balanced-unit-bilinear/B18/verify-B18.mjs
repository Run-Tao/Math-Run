// B18 finite exact algebra checks. Node.js >= 18; no packages.
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function assert(x,label='assertion'){if(!x)throw Error(label)}
const primes=[2,3,5,7,11,13]
let rawChecks=0,negativeH=0,zeroT=0,primitive=0,endpointChecks=0,drawChecks=0
for(let nu=-31;nu<=31;nu++)if(nu!==0&&Math.abs(nu)>1)
for(let a of primes)for(let b of primes)if(a!==b && gcd(a*b,nu)===1)
for(let m=1;m<=20;m++)for(let r=1;r<=20;r++){
 if(gcd(m*r,nu)!==1)continue
 const lhs=(m+nu)%a===0&&(r+nu)%b===0&&(m+nu)/a===(r+nu)/b
 const rhs=b*m-a*r===nu*(a-b)
 assert(lhs===rhs);rawChecks++
 if(lhs && (m+nu)/a<0)negativeH++
 if(b*m===a*r){assert(m%a===0&&r%b===0&&m/a===r/b);zeroT++}
}
// D-list factor and primitive property for rough k,s in an exact finite mock.
const z=17
for(let nu of [-301,-157,-89,-43,-19,19,43,89,157,301])
for(let a of [2,3,5,7])for(let b of [2,3,5,7])if(a!==b&&gcd(a*b,nu)===1)
for(let D of [2,3,5,7,11,13])if(D!==a&&D!==b&&gcd(D,nu)===1)
for(let m=1;m<30;m++)for(let r=1;r<30;r++)for(let k of [19,23,29])for(let s of [19,23,29]){
 if(gcd(m*r*k*s,nu)!==1)continue
 const t=b*m*k-a*r*s
 if(t===0|| t%nu!==0||Math.abs(t/nu)>=z)continue
 assert(gcd(D*b*m,s)===1&&gcd(D*a*r,k)===1);primitive++
 const p=[D*b*m,s],q=[D*a*r,k]
 assert((p[0]*q[1]-p[1]*q[0])/D===t)
 const sig=x=>x%3===0?-1:1 // independent prime signs; product signs
 const sb=sig(D)*sig(b),sa=sig(D)*sig(a)
 assert(sb*sa===sig(a)*sig(b));endpointChecks++
}
// exact harmonic draw normalization, J! unordered -> ordered; collision union bound with rational weights.
function fact(k){let a=1n;for(let i=2;i<=k;i++)a*=BigInt(i);return a}
for(let ps of [[2,3,5,7],[3,7,11,13],[5,11,17,19,23]])
for(let J=1;J<=3;J++)for(let a of ps)for(let b of ps)if(a!==b){
 let L0=ps.reduce((x,p)=>x*BigInt(p),1n),w=Object.fromEntries(ps.map(p=>[p,L0/BigInt(p)])),W=ps.reduce((s,p)=>s+w[p],0n)
 let totals=new Map(),valid=0n
 function walk(list,mass){
  if(list.length===J){if(list.includes(a)||list.includes(b)||new Set(list).size!==J)return
  const key=[...list].sort((x,y)=>x-y).join(',');totals.set(key,(totals.get(key)||0n)+mass);valid+=mass;return}
  for(let p of ps)walk([...list,p],mass*w[p])
 }
 walk([],1n)
 for(let [key,mass] of totals){const prod=key.split(',').reduce((x,p)=>x*w[p],1n);assert(mass===fact(J)*prod)}
 const den=W**BigInt(J), lost=den-valid
 let unionNumer=BigInt(J)*(w[a]+w[b])*W
 if(J>=2)unionNumer+=BigInt(J*(J-1)/2)*ps.reduce((s,p)=>s+w[p]*w[p],0n)
 assert(lost*W*W<=den*unionNumer);drawChecks++
}
console.log(JSON.stringify({status:'pass',rawChecks,negativeH,zeroT,primitive,endpointChecks,drawChecks},null,2))