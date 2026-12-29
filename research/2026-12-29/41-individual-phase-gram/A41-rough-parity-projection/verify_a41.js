// Exact finite tests for A41 matching Gram. No asymptotics are tested.
let count=0;
const ck=(p,s)=>{if(!p)throw Error(s);count++};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let c=a%b;a=b;b=c}return a};
const bg=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c}return a};
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=bg(a,b);return [a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+a[1]*b[0],a[1]*b[1]), neg=a=>R(-a[0],a[1]), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]), div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
const zero=R(0),one=R(1),alpha=R(1,3);
let seed=8131;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function factors(n){let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++}f.push([p,e])};if(n>1)f.push([n,1]);return f}
function mu(n){let f=factors(n);return f.some(x=>x[1]>1)?0:(f.length%2?-1:1)}
// Exact unit matching and character-ratio facts over even N.
for(let N=4;N<=300;N+=2){
 const us=[];for(let n=1;n<N;n++)if(gcd(n,N)===1)us.push(n);
 for(let n of us){let m=N-n;ck(n!==m&&gcd(m,N)===1,"unit involution");let mi=1;while((m*mi)%N!==1)mi++;ck((n*mi)%N===N-1,"target ratio equals -1")}
 for(let trial=0;trial<6;trial++){
   const d={},w={},a={},c={},isC={},g={};for(let n of us){let x=1+rand(7);g[n]=x;d[n]=R(x*x);a[n]=R(rand(15)-7,1+rand(5));c[n]=zero;isC[n]=rand(3)===0;if(isC[n])a[n]=zero}
   for(let n of us)if(n<N-n){let k=R(rand(5),12);w[n]=w[N-n]=mul(k,R(g[n]*g[N-n]));ck(le(k,alpha),"block normalized bound")}
   function Gram(x,y){let out=zero;for(let n of us)out=add(out,add(mul(d[n],mul(x[n],y[n])),mul(w[n],mul(x[n],y[N-n]))));return out}
   let D=zero;for(let n of us)D=add(D,mul(d[n],mul(a[n],a[n])));
   let G=Gram(a,a);ck(le(mul(sub(one,alpha),D),G)&&le(G,mul(add(one,alpha),D)),"Gram uniform norm equivalence");
   let total=zero,residual=zero,projection=zero;for(let n of us)if(!isC[n]){let term=div(mul(mul(w[n],w[n]),mul(a[n],a[n])),d[N-n]);total=add(total,term);if(isC[N-n]){projection=add(projection,term);c[N-n]=div(mul(w[n],a[n]),d[N-n])}else residual=add(residual,term)}
   let diff={};for(let n of us)diff[n]=sub(a[n],c[n]);
   for(let n of us)if(isC[n])ck(eq(add(mul(d[n],diff[n]),mul(w[n],diff[N-n])),zero),"exact projection orthogonality");
   ck(eq(Gram(c,c),projection),"exact composite projection mass");
   ck(eq(sub(total,projection),residual),"residual target mass");
   // Strictly lower-half disjoint vectors (arbitrary signed entries) orthogonal.
   const x={},y={};for(let n of us){x[n]=zero;y[n]=zero;if(n<N/2){if(rand(2))x[n]=R(rand(7));else y[n]=R(rand(7))}}
   ck(eq(Gram(x,y),zero),"disjoint lower-half parity channels orthogonal");
 }
}
for(let m=2;m<3000;m++)if(mu(m)!==0){for(let [p,e] of factors(m))ck(e===1&&mu(m/p)===-mu(m),"one marker flips squarefree parity")}
console.log("PASS exact A41 checks:",count);
