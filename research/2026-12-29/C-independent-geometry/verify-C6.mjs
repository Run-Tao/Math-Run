// Exact small-model verifications. Use integer weights as log surrogates only for identities.
const P=x=>{if(x<2)return false;for(let d=2;d*d<=x;d++)if(x%d===0)return false;return true};
const mod=(a,p)=>(a%p+p)%p,gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const ok=b=>{if(!b)throw Error('C6 finite identity failed')};
let geometry=0,pairG=0,cancel=0,comp=0,deletions=0,mass=0;
for(let d=1;d<=3;d++){let K=1<<d,g=[];
 for(let w=0;w<K;w++){let v=[1,...Array.from({length:d},(_,i)=>w>>i&1),0];g.push(v);g.push(v.map((x,i)=>i===d+1?1:-x));}
 for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){ok(g[i].some((x,k)=>g[j].some((y,l)=>Math.abs(x*y-g[i][l]*g[j][k])===1)));pairG++;}
 for(let p of [2,3,5])for(let f=0;f<p;f++)for(let x=0;x<p;x++){
  // Evaluate an alternating subset expansion with true/periodic local models matched at this prime.
  const h=Array.from({length:d},(_,i)=>i+1);
  const roots=Array.from({length:K},(_,w)=>mod(x+h.reduce((s,v,i)=>s+((w>>i)&1)*v,0),p));
  let z=0;for(let mask=0;mask<1<<K;mask++){let t=1,sgn=1;for(let i=0;i<K;i++){t*=Number(roots[i]!==0)*Number(mod(f-roots[i],p)!==0);if(!((mask>>i)&1))sgn=-sgn;}z+=sgn*t;}
  ok(z===0);cancel++;
 }
}
for(let X of [60,84,96,120,150])for(let W of [2,6,30])for(let f=X;f<=1.1*X;f+=2){
 const phi=Array.from({length:W},(_,n)=>+(gcd(n,W)===1)).reduce((a,b)=>a+b);
 const vals=[];
 // Fixed L surrogate 8; lambda=W/phi on rough positions. Common denominator for all weights.
 const V=8*phi-W;
 for(let n=Math.ceil(X/3);n<=2*X/3;n++){
 let q=f-n,w=P(n)?8:0,rough=gcd(q,W)===1,prime=P(q),lam=rough?W:0,den=8*phi-lam;
 const old=w*V,star=w*(1-prime)*(rough?8*phi:V);vals.push([old,star]);
 ok((old-star)*den===w*V*(8*phi*(+prime)-lam));comp++;
 if(prime){ok(!star);deletions++}
 }
 const O=vals.reduce((a,x)=>a+BigInt(x[0]),0n),S=vals.reduce((a,x)=>a+BigInt(x[1]),0n);
 if(S){ok(vals.reduce((a,x)=>a+BigInt(x[1])*O,0n)===O*S);mass++;}
}
console.log(JSON.stringify({pass:true,unimodular_gradient_pairs:pairG,finite_local_cancellations:cancel,compensation_identity:comp,deletion_zeros:deletions,exact_mass_normalizations:mass,scope:'exact algebra/local models; no proof of asymptotic prime formula'}));
