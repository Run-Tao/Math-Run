// C5: exact finite CRT, first/doubled coefficient geometry and local conditional moments.
const ok=b=>{if(!b)throw Error('C5 finite identity failed')},md=(x,p)=>(x%p+p)%p;
const P=x=>{if(x<2)return false;for(let i=2;i*i<=x;i++)if(x%i===0)return false;return true};
const indep=(a,b)=>a.some((u,i)=>b.some((v,j)=>u*v!==a[j]*b[i]));
let gradients=0,rows=0,doubled=0,crt=0,obs=0,rich=0,dups=0;
for(const F of [[80,82],[96,96],[120,126,132],[148,154,164]])for(const c of [F.map((_,i)=>2*(i+1)),F.map((_,i)=>1-3*i)]) {
 const fs=[[1,0,0],[0,1,0],...c.flatMap(u=>[[-1,0,u],[0,-1,u]])];
 for(let i=0;i<fs.length;i++)for(let j=0;j<i;j++){ok(indep(fs[i],fs[j]));gradients++}
 const nr=(p,j)=>p-new Set([0,...F.map((v,i)=>md(v+c[i]*j,p))]).size;
 for(const p of [2,3,5,7,11,13]) {
  let T=0,B=0;
  for(let j=0;j<p;j++){
   const ys=Array.from({length:p},(_,n)=>n).filter(n=>n!==0&&F.every((v,i)=>md(v+c[i]*j-n,p)!==0));
   ok(ys.length===nr(p,j));rows++;
   for(let n=0;n<p;n++)for(let m=0;m<p;m++)if(ys.includes(n)&&ys.includes(m))B++;
   T+=nr(p,j)**2;
  }
  ok(T===B);doubled++;
 }
 const W=30;
 for(let j=0;j<W;j++){
 const direct=Array.from({length:W},(_,n)=>n).filter(n=>[2,3,5].every(p=>n%p!==0&&F.every((v,i)=>md(v+c[i]*j-n,p)!==0))).length;
 ok(direct===[2,3,5].reduce((a,p)=>a*nr(p,j),1));crt++;}
 for(let j=1;j<=25;j++){
  const M=F.map((v,i)=>v+c[i]*j);if(new Set(M).size!==M.length){dups++;continue;}
  if(M.some(x=>x<=0))continue;
  const actual=Array.from({length:Math.floor(F[0]*.44)-Math.ceil(F[0]*.375)+1},(_,i)=>Math.ceil(F[0]*.375)+i).filter(n=>P(n)&&M.every(m=>P(m-n)));
  if(actual.length)rich++;
  for(let p of [2,3,5])if(nr(p,j)===0){ok(actual.every(n=>n===p||M.some(m=>m-n===p)));obs++;}
 }
}
console.log(JSON.stringify({pass:true,gradient_independence:gradients,local_rows:rows,doubled_local_moments:doubled,CRT_rows:crt,vanishing_local_obstructions:obs,true_toy_stars:rich,intercept_collisions:dups,scope:'finite identities; not a test of asymptotic estimates'}));
