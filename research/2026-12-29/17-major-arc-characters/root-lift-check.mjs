// Independent finite lift/pairing/gcd check. Complex phase comparisons use 1e-8 tolerance.
let checks=0;
const close=(a,b,t=1e-8)=>Math.hypot(a[0]-b[0],a[1]-b[1])<t;
const c=(x)=>[Math.cos(2*Math.PI*x),Math.sin(2*Math.PI*x)];
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sc=(a,k)=>[a[0]*k,a[1]*k];
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
for(let n=2;n<=22;n++)for(let r=1;r<=8;r++)for(let h=0;h<r;h++){
 const q=n*r;
 for(let t=-2*q;t<=2*q;t++){
  let v=[0,0];for(let j=0;j<n;j++)v=plus(v,sc(c((j-h/r)*t/n),1/n));
  const target=t%n===0?c(-h*t/q):[0,0];if(!close(v,target))throw Error("lift");checks++;
 }
 const F=Array.from({length:q},(_,i)=>(i*i+3*i+h)%9-4),G=Array.from({length:q},(_,i)=>(i*i+7*i+r)%11-5);
 let a=[0,0],b=[0,0];
 for(let i=0;i<q;i++)for(let j=0;j<q;j++)if((i-j)%n===0)a=plus(a,sc(c(-h*(i-j)/q),F[i]*G[j]));
 for(let j=0;j<r;j++){let inner=0;for(let i=0;i<q;i++)inner+=F[(i+n*j)%q]*G[i];b=plus(b,sc(c(-h*j/r),inner))}
 if(!close(a,b)||Math.hypot(...b)>r*Math.sqrt(F.reduce((s,x)=>s+x*x,0)*G.reduce((s,x)=>s+x*x,0))+1e-8)throw Error("pairing");checks++;
 for(let d=1;d<=r;d++)if(r%d===0&&gcd(d,n)===1){
  const got=new Set();for(let u=0;u<q;u++)if(gcd(u,q)===d){if(u%d||gcd(u/d,q/d)!==1)throw Error("gcd split");got.add(u/d)}
  for(let z=0;z<q/d;z++)if(gcd(z,q/d)===1&&!got.has(z))throw Error("bijection");
  checks++;
 }
}
console.log(JSON.stringify({checks,note:"finite lift/residue identities and Cauchy bound; not a major arc proof"}));