function c15verify(){
let n=192,L=512,s=Array(512).fill(0),mu=Array(512).fill(1),om=Array(512).fill(0),phi=Array.from({length:512},(_,i)=>i),cc=0;
const ck=q=>{if(!q)throw Error("C15 check "+cc);cc++};
for(let i=2;i<512;i++)if(!s[i])for(let j=i;j<512;j+=i){if(!s[j])s[j]=i;phi[j]-=phi[j]/i}
for(let i=2;i<512;i++){let p=s[i];om[i]=om[i/p]+1;mu[i]=i/p%p===0?0:-mu[i/p]}
function gcd(x,y){while(y)[x,y]=[y,x%y];return x}
for(let q=1;q<149;q++){if(!mu[q])continue;
for(let N=2;N<=180;N+=2){let r=0,im=0;for(let a=1;a<=q;a++)if(gcd(a,q)===1){let v=2*Math.PI*N*a/q;r+=Math.cos(v);im+=Math.sin(v)}
let d=gcd(q,N),c=phi[d]*mu[q/d];ck(Math.abs(r-c)<1e-8&&Math.abs(im)<1e-8);ck(Math.abs(c)<=d)}}
let loops=0;
for(let k of [1,2,3]){let pset=[],bset=[],direct=Array(L).fill(0);
for(let p=54;p<=128;p++)if(s[p]===p)pset.push(p);
for(let m=48;m<=232;m++)if(mu[m]&&om[m]===k&&s[m]>3)bset.push(m);
for(let p of pset)for(let m of bset)direct[p+m]++;
let A=Array(L),B=Array(L);
const ft=(ar,t)=>ar.reduce(([re,im],z)=>[re+Math.cos(2*Math.PI*t*z/L),im+Math.sin(2*Math.PI*t*z/L)],[0,0]);
for(let t=0;t<L;t++){A[t]=ft(pset,t);B[t]=ft(bset,t)}
for(let N=96;N<300;N++){let r=0,im=0;
for(let t=0;t<L;t++){let [a,b]=A[t],[c,d]=B[t],g=2*Math.PI*t*N/L;
r+=(a*c-b*d)*Math.cos(g)+(a*d+b*c)*Math.sin(g);im+=(a*d+b*c)*Math.cos(g)-(a*c-b*d)*Math.sin(g)}
ck(Math.abs(r/L-direct[N])<1e-8&&Math.abs(im/L)<1e-8);loops++}}
return{checks:cc,finiteConvolutions:loops,fourierGrid:L,scope:"finite arithmetic/spectral reordering; does not test asymptotic major arcs"}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c15verify(),null,2));