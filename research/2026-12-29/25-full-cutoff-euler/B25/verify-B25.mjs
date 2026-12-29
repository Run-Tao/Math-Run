// B25 exact rational convolution and integer ramp counterexamples.
function assert(x){if(!x)throw Error('assert')}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
function rat(a,b=1n){a=BigInt(a);b=BigInt(b);assert(b!==0n);if(b<0n){a=-a;b=-b};let g=gcd(a,b);return[a/g,b/g]}
const add=(x,y)=>rat(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1])
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1]
function fac(n){let a=[];for(let p=2;p*p<=n;p++){let j=0;while(n%p===0){n/=p;j++}if(j)a.push([p,j])}if(n>1)a.push([n,1]);return a}
function h(Q,n){let v=rat(1);for(let [p,j] of fac(n)){
 if(Q%p===0){if(j!==1)return rat(0);v=mul(v,rat(-1,p))}
 else {if(j>2)return rat(0);v=mul(v,rat(j===1?2:-1,p*(p-2)))}
 }return v}
function coeff(Q,n){let v=rat(1);for(let [p,j] of fac(n)){
 if(j>1||Q%p===0)return rat(0);v=mul(v,rat(1,p-2))
 }return v}
let convolutions=0,derivative=0
for(let Q of [2,6,10,12,30,210,2310,30030])for(let n=1;n<=400;n++){
 let c=rat(0);for(let e=1;e<=n;e++)if(n%e===0)c=add(c,mul(h(Q,e),rat(1,n/e)))
 assert(eq(c,coeff(Q,n)));convolutions++
}
for(let p of [3,5,7,11,17,31,103]){
 // (log p)/(p-1) minus c/(1+c)*log p = 0 for included p
 const c=rat(1,p-2),b=add(rat(1),c);assert(eq(rat(1,p-1),mul(c,rat(b[1],b[0]))));derivative++
}
function ramp2(a){let A=a.reduce((s,p)=>s+p,0),v=0,below=0,above=0;
 for(let m=0;m<1<<a.length;m++){let t=A,sgn=1;for(let i=0;i<a.length;i++)if(m>>i&1){t-=2*a[i];sgn=-sgn}
 if(t>0){v+=sgn*t;below++}if(t<0)above++}
 return {a,sum:A,twoRamp:v,below,above}}
const neg=ramp2([14,9,27,43,17,91]),pos=ramp2([10,11,12,13,14,15])
assert(neg.twoRamp===-36&&pos.twoRamp===112)
assert(neg.below===32&&neg.above===32&&pos.below===32&&pos.above===32)
let odd=0,four=0
for(let a=1;a<=8;a++)for(let b=a;b<=8;b++)for(let c=b;c<=8;c++)for(let d=c;d<=8;d++){
 assert(ramp2([a,b,c,d]).twoRamp<=0);four++
 for(let e=d;e<=8;e++){assert(ramp2([a,b,c,d,e]).twoRamp===0);odd++}
}
console.log(JSON.stringify({status:'pass',convolutions,derivative,neg,pos,odd,four},null,2))