// B19 finite exact second-row normalization checks, Node.js.
function mod(x,q){return ((x%q)+q)%q}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function eg(a,b){if(b===0)return[a<0?-a:a,a<0?-1:1,0];const [g,x,y]=eg(b,a%b);return[g,y,x-Math.trunc(a/b)*y]}
function assert(x){if(!x)throw Error('assertion')}
let roots=0,nonunitRoots=0,swapRoots=0,coordinates=0,normalizations=0,phaseChecks=0
for(let n=2;n<=31;n++)for(let nu of [n,-n]){
 const normalized=new Set(),swapped=new Set()
 for(let xi=0;xi<n;xi++)if(gcd(xi,n)===1) {
 for(let u=1;u<=33;u++)for(let v=1;v<=12;v++){
   if(mod(u-xi*v,n))continue
   const z=[(xi*v-u)/nu,v];if(gcd(...z)!==1)continue
   const [,a,b]=eg(...z),w=[-b,a],w0=-nu*w[0]+xi*w[1],w1=w[1]
   // Make minus second component of complement canonical.
   const D=mod(-w1,v),k=(-D-w1)/v,C=-(w0+k*u)
   assert(u*D-v*C===nu&&gcd(u,C)===1&&gcd(v,D)===1)
   const key=[u,v,C,D].join(',');assert(!normalized.has(key));normalized.add(key);roots++;
   if(gcd(u,n)!==1)nonunitRoots++
   // Relate normalized first component: C = C_old + integer u.
   const C0=mod(C,u),j=(C-C0)/u,D0=D-j*v
   assert(u*D0-v*C0===nu);normalizations++
   // Phase equality -C/u mod1 with primitive physical complement.
   if(gcd(u,v)===1){
     const [,x,y]=eg(u,v),c=-y;
     assert(mod(-C+nu*c,u)===0);phaseChecks++
   }
   for(let i=-3;i<=3;i++)for(let l=-3;l<=3;l++)if(gcd(i,l)===1){
     const Q1=u*i-C*l,Q2=v*i-D*l
     // tau1 and tau2 relation with common denominator u*v.
     assert(v*(u*i-C*l)-u*(v*i-D*l)===nu*l)
     // Q1/u = Q2/v + nu*l/(uv)
     assert(v*Q1===u*Q2+nu*l)
     coordinates++
   }
 }
 }
 for(let v=1;v<=12;v++)for(let u=1;u<=33;u++)for(let D=0;D<v;D++){
   if((u*D-nu)%v)continue;const C=(u*D-nu)/v
   if(gcd(v,D)===1&&gcd(u,C)===1){assert(v*C-u*D===-nu);swapped.add([u,v,C,D].join(','));swapRoots++}
 }
 assert(normalized.size===swapped.size);for(let key of normalized)assert(swapped.has(key))
}
console.log(JSON.stringify({status:'pass',roots,nonunitRoots,swapRoots,coordinates,normalizations,phaseChecks},null,2))