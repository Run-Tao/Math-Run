"use strict";
/* Node 18+; node verify_d1.cjs. Finite arithmetic checks, not an
   extrapolation or a numerical estimate for the proof's constants. */
const assert = require("node:assert/strict");
function gcd(a,b){ while(b){[a,b]=[b,a%b];} return Math.abs(a);}
function ceilRoot(n,k){let lo=0n,hi=1n;while(hi**BigInt(k)<n)hi*=2n;
  while(hi-lo>1n){const m=(hi+lo)/2n;if(m**BigInt(k)>=n)hi=m;else lo=m;}
  return Number(hi);}
function primeDivs(n){const ds=[];for(let a=2;a*a<=n;++a)if(n%a===0){
  ds.push(a);while(n%a===0)n/=a;}if(n>1)ds.push(n);return ds;}
function admissible(N,Q){const ds=primeDivs(Q);let phi=BigInt(Q),avail=BigInt(Q);
  for(const x of ds){let l=BigInt(x);phi=(phi/l)*(l-1n);
    avail=(avail/l)*(l-BigInt(N%x===0?1:2));}return Number(phi*avail);}
function bruteClasses(N,Q){let count=0;for(let a=0;a<Q;a++)for(let b=0;b<Q;b++)
  if(gcd(a,Q)===1&&gcd(b,Q)===1&&gcd(N-a*b,Q)===1)count++;return count;}
let checked=0;for(let N=2;N<=128;N+=2)for(let Q=1;Q<=64;Q++){
  assert.equal(admissible(N,Q),bruteClasses(N,Q));checked++;}
function test(N,Q){const z=ceilRoot(BigInt(N),8),y=ceilRoot(BigInt(N),3);
  const H=ceilRoot(BigInt(N)**2n,3), bins=[],spf=new Int32Array(N+1),pr=[];
  for(let i=2;i<=N;i++){if(!spf[i]){spf[i]=i;pr.push(i);}
    for(const p of pr){if(p>spf[i]||i*p>N)break;spf[i*p]=p;}}
  for(let j=0;;j++){const R=ceilRoot(BigInt(N)<<(8n*BigInt(j)),8);
    if(R*R>=N)break;bins.push(R);}
  const m1=new Map(),m2=new Map();
  function add(map,p,r,s){assert.ok(r<s&&gcd(p,N)===1&&gcd(r*s,N)===1);
    // For stress-test moduli above the proven range discard nonunits explicitly.
    if(gcd(p,Q)!==1||gcd(r,Q)!==1||gcd(s,Q)!==1)return;
    let j=bins.length-1;while(bins[j]>r)j--;assert.ok(j>=0);
    const k=[Math.floor(p/H),j,r%Q,s%Q].join(",");map.set(k,(map.get(k)||0)+1);}
  let G=0,T=0,weightedTwice=0,unrest=0,discardRoughSquare=0,smallFirst=0;
  for(const p of pr){const m=N-p;if(m>=2&&spf[m]===m)G++;
    if(N%p===0)continue;const ps=[];for(let v=m;v>1;v/=spf[v])ps.push(spf[v]);
    if(ps.length&&ps[0]<z)continue;
    const ks=new Set(ps.filter(x=>x>=z&&x<y));let W2=2-ks.size;
    // For p prime >= y, a triple in B with exactly one medium and two large
    // creates a matching subtraction of one unit. B can also subtract composite p:
    // deliberately ignore those extra subtractions, giving an upper envelope.
    if(ps.length===3 && ps[0]<y && ps[1]>=y && p>=y) W2--;
    weightedTwice+=W2;
    if(new Set(ps).size<ps.length)discardRoughSquare++;
    if(p<y)smallFirst++;
    if(ps.length===2&&ps[0]<ps[1]){unrest++;
      if(p>=y&&m>=y){T++;add(m1,p,ps[0],ps[1]);}}
    if(m>1&&ps.length>=3&&p>=y&&new Set(ps).size===ps.length)assert.ok(W2<=0);}
  for(const r of pr){if(r*r>=N)break;if(r<z||N%r===0)continue;
    for(const s of pr){if(s<=r)continue;const p=N-r*s;if(p<y)break;
      if(r*s>=y&&spf[p]===p&&N%p!==0)add(m2,p,r,s);}}
  assert.deepEqual([...m1].sort(),[...m2].sort());
  assert.ok(weightedTwice<=2*(G+unrest+1+discardRoughSquare+smallFirst));
  let total=0,max=0;for(const v of m1.values()){total+=v;max=Math.max(v,max);}
  const B=Math.ceil(N/H)*bins.length*admissible(N,Q);
  assert.ok(m1.size<=B&&total<=max*m1.size);
  // A finite analog of the heavy-cell implication, counting zero cells too.
  const threshold=Math.max(1,Math.floor(total/(2*B)));let heavy=0;
  for(const v of m1.values())if(v>=threshold)heavy++;
  assert.ok(total<=B*(threshold-1)+heavy*max);
  return {N,Q,modulusWithinAsymptoticRange:BigInt(Q)**16n<=BigInt(N),z,y,H,
    admissibleResiduePairs:admissible(N,Q),G,
    roughDistinctSemiprimesAfterEndpointCut:T,retainedWithUnits:total,
    allBins:B,occupied:m1.size,maxInBin:max,threshold,heavy};}
console.log(JSON.stringify({localCRTChecks:checked,checks:[
  test(100000,2),test(100002,6),test(510510,15),test(1000000,9),
  test(1048576,2),test(1048576,7)]},null,2));