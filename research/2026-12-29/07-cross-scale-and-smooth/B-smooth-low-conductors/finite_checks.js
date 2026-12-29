// Exact finite arithmetic checks reproduced from the independent B7 research.
// Tests character induction/nonunit identity and squarefree local lattice product.
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function primesOf(k){let ps=[];for(let p=2;p*p<=k;p++){if(k%p===0){ps.push(p);while(k%p===0)k/=p;}}if(k>1)ps.push(k);return ps;}
function divisors(k){let ds=[];for(let d=1;d<=k;d++)if(k%d===0)ds.push(d);return ds;}
function sf(k){return primesOf(k).every(p=>k%(p*p)!==0);}
function phi(k){for(const p of primesOf(k))k=k/p*(p-1);return k;}
function mu(k){return sf(k)?(-1)**primesOf(k).length:0;}
function B(r,n,N){let v=1;for(const p of primesOf(r)){if(n%p===0)return 0;v*=((N-n)%p===0?p-2:-1);}return v;}
let checks=0,local=0;
for(let N=4;N<=160;N+=2)
for(let n=1;n<N;n++)
for(let k=1;k<N;k++){
 if(!sf(k)||gcd(k,N)!==1)continue;
 const m=N-n;let lhs=phi(k)*(m%k===0?1:0)-1;
 let rhs=-(gcd(n,k)>1?1:0);
 for(const r of divisors(k))if(r>1&&gcd(n,k/r)===1)rhs+=B(r,n,N);
 if(lhs!==rhs)throw Error("induction identity");
 checks++;
 if(gcd(n,k)===1){let u=mu(k)*B(k,n,N),v=1;for(const p of primesOf(k))v*=m%p===0?-(p-2):1;if(u!==v)throw Error("local identity");local++;}
}
let lattice=0;
for(const ps of [[3],[3,5],[3,5,7],[3,5,7,11],[3,5,7,11,13]])for(let m=1;m<=1000;m++){
 let sum=0;
 for(let mask=0;mask<(1<<ps.length);mask++){
  let v=1;for(let j=0;j<ps.length;j++){const p=ps[j];v*=mask&(1<<j)?(m%p===0?-(p-2):1):(p-2);}sum+=v;
 }
 const rhs=ps.some(p=>m%p===0)?0:ps.reduce((a,p)=>a*(p-1),1);
 if(sum!==rhs)throw Error("lattice product");
 lattice++;
}
// Independent finite layer-cake identity checks with actual Lambda/Mobius over even targets.
function Lambda(n){const p=primesOf(n);return p.length===1?Math.log(p[0]):0;}
let layer=0,maxLayer=0;
for(let N=4;N<=160;N+=2)for(const alpha of [1.5,2,3,Math.sqrt(N)]){
 let E=0,U=0,R=0;
 for(let m=1;m<N;m++){const am=Lambda(N-m)*mu(m);
  if(!am)continue;
  for(let k=1;k<N;k++){if(gcd(k,N)!==1)continue;
   const s=m/k;if(s<=alpha)continue;
   const c=am*mu(k)*((m%k===0?1:0)-1/phi(k));
   E-=c*Math.log(s);U+=c;R+=c*Math.log(s/alpha);
 }}
 const err=Math.abs(E+Math.log(alpha)*U+R);maxLayer=Math.max(maxLayer,err);layer++;
}
if(maxLayer>1e-8)throw Error("layer-cake");
// Independent rational discrete smoothing identity: triangular left branch and ramp convolution.
let smoothing=0,maxSmooth=0;
const rho=[[-1,1/9],[-.5,2/9],[0,3/9],[.5,2/9],[1,1/9]];
for(let a=-3;a<=3;a+=.125)for(let b=6;b<=9;b+=.125)for(let s=-4;s<=4;s+=.0625){
 const h=b-a;
 const t=rho.reduce((v,[u,w])=>v+w*Math.max(0,h-Math.abs(s-b-u)),0);
 const r=rho.reduce((v,[u,w])=>v+w*Math.max(0,s-a-u),0);
 maxSmooth=Math.max(maxSmooth,Math.abs(t-r));smoothing++;
}
if(maxSmooth>1e-12)throw Error("smoothing");
console.log(JSON.stringify({checks,local,lattice,layer,max_layer_abs_error:maxLayer,smoothing,max_smoothing_abs_error:maxSmooth,scope:"Integer local identities, numerical finite layer-cake and smoothing checks. No analytic theorem proved by computation; no Lean run."},null,2));
