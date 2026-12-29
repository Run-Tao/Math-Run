// B9 finite convolution / Dickman / true prime-conductor layer checks.
// Run: node verify.mjs
// Finite checks only; they do not establish the asymptotic analytic estimates.
function finiteConvolutionAndDickman(){
const maxN=600000,spf=new Int32Array(maxN+1),phi=new Int32Array(maxN+1),mu=new Int8Array(maxN+1);
for(let n=1;n<=maxN;n++){phi[n]=n;mu[n]=1}
for(let p=2;p<=maxN;p++)if(spf[p]===0){
 for(let j=p;j<=maxN;j+=p){if(!spf[j])spf[j]=p;phi[j]-=phi[j]/p;mu[j]*=-1}
 for(let j=p*p;j<=maxN;j+=p*p)mu[j]=0;
}
function factors(n){const a=[];while(n>1){let p=spf[n];a.push(p);while(n%p===0)n/=p}return a}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const Qs=[2,6,30,70,210,2310,30030,4620,123456];
let exact=0,errs=0,maxS=0,maxT=0,logChecks=0;
for(const Q of Qs){
 for(let n=1;n<=1000;n++){
   let ps=factors(n),num=0n;
   // Common denominator n*∏_{p|n,p∤Q}(p-1).
   for(let d=1;d<=n;d++)if(n%d===0){
     if(!mu[n/d])continue;
     let s=BigInt(mu[n/d]);
     for(const p of ps)if(Q%p!==0)s*=d%p===0?-1n:BigInt(p-1);
     num+=s;
   }
   let rhs=gcd(n,Q)===1?BigInt(mu[n])*BigInt(n):0n;
   if(num!==rhs)errs++;exact++;
 }
 let X=4000,M=0,Bs=Array(X+1).fill(0),Bt=Array(X+1).fill(0),lm=0;
 for(let n=1;n<=X;n++){
  M+=mu[n]/n;lm+=mu[n]/n*Math.log(n);
  Bs[n]=M;Bt[n]=Math.log(n)*M-lm;
 }
 for(let x of [1,10,37,100,250,777,1200,3999,4000]){
   let ds=0,dt=0,cs=0,ct=0;
   for(let d=1;d<=x;d++){
     if(gcd(d,Q)===1){ds+=mu[d]/phi[d];dt+=mu[d]/phi[d]*Math.log(x/d)}
     let h=1/d;
     for(const p of factors(d))if(Q%p!==0)h*=-1/(p-1);
     const j=Math.floor(x/d);
     cs+=h*Bs[j]; // ∑ μ(n)/n
     // T1(y)=T1(floor(y))+log(y/floor(y))*M1(floor(y))
     ct+=h*(Bt[j]+Math.log(x/d/j)*Bs[j]);
   }
   maxS=Math.max(maxS,Math.abs(ds-cs));maxT=Math.max(maxT,Math.abs(dt-ct));logChecks++;
 }
}
// Fixed-u Dickman reference: trapezoidal integration of the delay equation.
const step=0.0005,UU=3,NN=Math.round(UU/step),delay=Math.round(1/step),rho=new Float64Array(NN+1),area=new Float64Array(NN+1);
rho[0]=1;
for(let i=1;i<=NN;i++){
 if(i<=delay)rho[i]=1;
 else rho[i]=rho[i-1]-step/2*(rho[i-1-delay]/((i-1)*step)+rho[i-delay]/(i*step));
 area[i]=area[i-1]+step*(rho[i-1]+rho[i])/2;
}
const rows=[];
for(let y of [20,50,100,200]){
 for(let u of [1.5,2,2.5]){
  const x=Math.floor(y**u);let s=0,t=0;
  for(let d=1;d<=x;d++)if(d===1||spf[d]>y){s+=mu[d]/phi[d];t+=mu[d]/phi[d]*Math.log(x/d)}
  rows.push({y,u,x,S:s,T_over_log_y:t/Math.log(y),rho:rho[Math.round(u/step)],rhoIntegral:area[Math.round(u/step)]});
 }
}
const out={exactConvolutionChecks:exact,exactConvolutionErrors:errs,logConvolutionChecks:logChecks,maxSError:maxS,maxTError:maxT,finiteDickmanRows:rows};
if(errs||Math.max(maxS,maxT)>1e-10)throw new Error("Convolution verification failed: "+JSON.stringify(out));
return out;
}
function finiteTrueLayers(){
const maxN=510510,phi=new Int32Array(maxN+1),mu=new Int8Array(maxN+1),spf=new Int32Array(maxN+1),lam=new Float64Array(maxN+1);
for(let n=1;n<=maxN;n++){phi[n]=n;mu[n]=1}
for(let p=2;p<=maxN;p++)if(!spf[p]){
 for(let j=p;j<=maxN;j+=p){if(!spf[j])spf[j]=p;phi[j]-=phi[j]/p;mu[j]*=-1}
 for(let j=p*p;j<=maxN;j+=p*p)mu[j]=0;
 for(let j=p;j<=maxN;j*=p)lam[j]=Math.log(p);
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
let rows=[];
for(const N of [2310,30030,510510]){
 const alpha=Math.sqrt(N)/4,lo=Math.sqrt(N)/8,hi=2*lo;
 let count=0,absMass=0,signedE=0,expectedBase=0,A=1,rs=[];
 for(let p=3;p<=maxN;p++)if(spf[p]===p&&N%p!==0)A*=1-1/(p*(p-1));
 for(let r=Math.ceil(lo);r<=hi;r++)if(spf[r]===r&&N%r!==0){
   rs.push(r);expectedBase+=N/3*A/(r*(1-1/(r*(r-1))));
   for(let m=Math.ceil(N/(3*r))*r;m<=2*N/3;m+=r){
     if(!mu[m]||!lam[N-m])continue;
     const y=m/(r*alpha);let J=0;
     for(let d=1;d<y;d++)if(gcd(d,N)===1&&d%r!==0)J+=mu[d]/phi[d]*Math.log(y/d);
     const a=lam[N-m],charFactor=-(r-2)/(r-1);
     count+=a;absMass+=a*Math.abs(charFactor*J);signedE-=a*mu[m]*charFactor*J;
   }
 }
 rows.push({N,alpha,primeConductors:rs.length,count,expectedBaseApprox:expectedBase,absMass,signedE,absMassScaled:absMass*Math.log(N)/(N*Math.log(Math.log(N)))});
}
return rows;
}
console.log(JSON.stringify({convolutionAndDickman:finiteConvolutionAndDickman(),trueLayers:finiteTrueLayers()},null,2));
