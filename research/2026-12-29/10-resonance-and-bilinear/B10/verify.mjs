// Reproduce with Node: node verify.mjs. All inputs synthetic/small exact instances of the block.
// The runtime used for the archived receipt was hosted V8, not a Lean kernel.
function run(){
 const log=Math.log;
 function table(n){
  const sp=new Int32Array(n+1),mu=new Int8Array(n+1),om=new Uint8Array(n+1),phi=new Int32Array(n+1),lam=new Float64Array(n+1);mu[1]=1;phi[1]=1;
  for(let p=2;p<=n;p++)if(!sp[p]){
    for(let k=p;k<=n;k+=p)if(!sp[k])sp[k]=p;
    for(let k=p;k<=n;k*=p)lam[k]=log(p);
  }
  for(let i=2;i<=n;i++){let p=sp[i],a=i/p;mu[i]=a%p===0?0:-mu[a];om[i]=om[a]+1;phi[i]=phi[a]*(a%p===0?p:p-1);}
  return {sp,mu,om,phi,lam};
 }
 const gcd=(a,b)=>b?gcd(b,a%b):a,alt=a=>a.reduce((s,x,k)=>s+((k%2)?-x:x),0);
 const check=(x,msg)=>{if(!x)throw Error(msg);};
 function layer(N){
 const {sp,mu,om,phi,lam}=table(N);const R=Math.sqrt(N)/8,J=N/R,alpha=Math.sqrt(N)/4;
 const sums=[],weighted=[],integer=[],keys={};
 let direct=0,directM=0,logM=0,abs=0,pp=0, primeCount=0, primeHeads=0, diff=0;
 for(let r=Math.floor(R)+1;r<=2*R;r++){
 if(sp[r]!==r||N%r===0)continue;primeCount++;
 for(let j=Math.ceil(N/(3*r));j<=Math.floor(2*N/(3*r));j++){
 const m=r*j,n=N-m;if(!lam[n]||!mu[m])continue;
 const x=j/alpha;let t=0;
 for(let d=1;d<=x;d++)if(gcd(d,N*r)===1)t+=mu[d]*log(x/d)/phi[d];
 const w=lam[n]*(r-2)/(r-1)*t,k=om[j],xi=log(j/J);
 check(mu[m]===-mu[j]&&gcd(j,r)===1,"coprime Möbius sign");
 direct+=mu[m]*w;directM+=lam[n]*mu[j];logM+=lam[n]*mu[j]*xi;abs+=Math.abs(w);
 sums[k]=(sums[k]||0)+lam[n];weighted[k]=(weighted[k]||0)+w;
 if(sp[n]!==n)pp++;else{primeHeads++; integer[k]=(integer[k]||0)+1;}
 keys[r]=(keys[r]||0)+1;
 }}
 const solid=a=>Array.from({length:a.length},(_,i)=>a[i]||0);
 const tot=solid(sums),wh=solid(weighted);let ints=solid(integer);
 check(Math.abs(alt(tot)-directM)<1e-7,"ungrouped/grouped Möbius");
 check(Math.abs(alt(wh)+direct)<1e-7,"ungrouped/grouped exact kernel");
 const a0=alt(ints),fd=[];
 for(let s=1;s<=4;s++){ints=Array.from({length:ints.length+1},(_,i)=>(ints[i]||0)-(ints[i-1]||0));fd.push(alt(ints)/2**s);check(fd.at(-1)===a0,"boundary finite difference");}
 return {N,R,J,alpha,primeConductors:primeCount,acceptedPrimeHeads:primeHeads,properPowerPairs:pp,integerHistogram:solid(integer),LambdaHistogram:tot,M0:directM,M1:logM,exactE:direct,absoluteMass:abs,absGroupedResidual:Math.abs(alt(wh)+direct),integerParity:a0,finiteDifferenceParity:fd};
 }
 // u0=2, xi=-log2: only d=1 and individual p>y occur. Compute exact Euler ramp directly from its defining finite sums.
 function kernel(y){const xi=-log(2),x=y*y/2,{sp}=table(Math.floor(x));let t=log(x);
 for(let p=y+1;p<=x;p++)if(sp[p]===p)t-=log(x/p)/(p-1);
 const h=3-2*log(2),rho=1-log(2);
 return {y,xi,actualT:t,leadingError:t-log(y)*h,twoTermError:t-log(y)*h-rho*xi};
 }
 // Algebraic countermodel: two integer measures, parity-conditioned binomial; check factorial moments exactly.
 function moments(n){let coeff=1n;const a=[],b=[];for(let k=0;k<=n;k++){a[k]=k%2?0n:coeff;b[k]=k%2?coeff:0n;coeff=coeff*BigInt(n-k)/BigInt(k+1);}
 function falling(k,j){let p=1n;for(let u=0;u<j;u++)p*=BigInt(k-u);return p;}
 for(let j=0;j<n;j++){let d=0n;for(let k=0;k<=n;k++)d+=(a[k]-b[k])*falling(k,j);check(d===0n,"factorial-moment parity");}
 return {n,equalOrders:n,evenMass:a.reduce((s,x)=>s+x,0n).toString(),oddMass:b.reduce((s,x)=>s+x,0n).toString()};
 }
 return {note:"Finite examples, not an asymptotic proof. Shell R=sqrt(N)/8, alpha=sqrt(N)/4 diagnostic, NOT large B in B9.",layers:[30030,510510].map(layer),kernel:[25,50,100,200,400,800].map(kernel),momentBarriers:[8,16,24].map(moments)};
}
console.log(JSON.stringify(run(),null,2));
