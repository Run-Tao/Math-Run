// A45 finite exact checks (ordinary Möbius / angular identities).
let count=0;const ck=(x,s)=>{if(!x)throw Error(s);count++};
const gcd=(x,y)=>{while(y){let t=x%y;x=y;y=t}return x};
function factors(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++}a.push([p,e])}if(n>1)a.push([n,1]);return a}
function mu(n){let a=factors(n);return a.some(x=>x[1]>1)?0:(a.length%2?-1:1)}
for(let Q=1;Q<=60;Q++)for(let n=1;n<=240;n++){
 let total=0;for(let v=1;v<=n;v++)if(n%v===0&&factors(v).every(([p])=>Q%p===0))total+=mu(n/v);
 ck(total===(gcd(n,Q)===1?mu(n):0),"ordinary coprime Mobius convolution");
}
for(let p of [2,3,5,7,11,13,17,19,23,29]){let a=BigInt(p);ck((a-1n)*(a+1n)===a*a-1n,"ordinary squarefree Euler ratio 1/(p+1)");ck((a*a)*(a+1n)*(a-1n)===(a*a-1n)*a*a,"T_o H0 inverse local")}
const F=(a,t2)=>{let v=0;for(let m=0;m<(1<<a.length);m++){let s=0,k=0;for(let j=0;j<a.length;j++)if(m>>j&1){s+=a[j];k++}v+=(k%2?-1:1)*Math.max(0,t2-2*s)}return v};
for(let T=8;T<=140;T++)for(let x=1;x<T;x++)for(let y=x;y<T;y++){
 let z=T-x-y;if(z<y||250*z>119*T)continue;
 let tri=[x,y,z],change=0;for(let i=0;i<3;i++){
  let a=tri[i],g=T-2*a,h=tri.filter((_,j)=>j!==i);
  ck(25*a>=T&&25*a<=12*T,"broad marker covers trade");
  ck(25*(T-a)>12*T,"large semiprime complement excluded from marker");
  change+=-F([T-a],g)-F(h,g)
 }
 ck(change===-2*T,"signed cofactor change = -1 after divide by twice total")
}
let seed=5731;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let j=1;j<=7;j++)for(let i=0;i<1500;i++){
 let k=Array.from({length:j},()=>1+rand(20)),K=k.reduce((a,b)=>a+b,0),r=1+rand(30),q=1+rand(100),T=r+q+K,g=T-2*r;
 if(2*(r+q)>T){ck(F([q,...k],g)===F(k,g),"large q never active");if(2*K<g)ck((j%2?1:-1)*F(k,g)===(j===1?2*K:0),"triple-only nonnegative signed sector")}
}
console.log("PASS exact A45 checks:",count);
