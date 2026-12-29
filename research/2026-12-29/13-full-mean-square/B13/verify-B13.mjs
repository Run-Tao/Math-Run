// B13 independent finite audit of full E_alpha, including strict rational ratio suffix.
// Run node verify-B13.mjs. No external dependencies.
function run(){
 const ln=Math.log,gcd=(a,b)=>b?gcd(b,a%b):a;
 const check=(v,msg)=>{if(!v)throw Error(msg);};
 const X=256,U=2*X,D=.5;
 const sp=new Int32Array(U+1),mu=new Int8Array(U+1),phi=new Int32Array(U+1),lam=new Float64Array(U+1);
 mu[1]=phi[1]=1;
 for(let p=2;p<=U;p++)if(!sp[p]){
  for(let n=p;n<=U;n+=p)if(!sp[n])sp[n]=p;
  for(let n=p;n<=U;n*=p)lam[n]=ln(p);
 }
 for(let n=2;n<=U;n++){
  const p=sp[n],j=n/p;mu[n]=j%p?-mu[j]:0;phi[n]=phi[j]*(j%p?p-1:p);
 }
 const alpha=N=>Math.sqrt(N)/ln(N)**D, K=Math.floor(U/Math.min(alpha(X),7));
 function smoothSupported(s,k){
   while(s>1){const p=sp[s];if(k%p)return false;s/=p;}return true;
 }
 let conditionedTests=0;
 for(let k=1;k<=K;k++)for(let j=1;k*j<=U;j++){
   let val=0;
   for(let s=1;s<=j;s++)if(j%s===0&&smoothSupported(s,k))val+=mu[j/s];
   check(val===(gcd(j,k)===1?mu[j]:0),"gcd-conditioned convolution");conditionedTests++;
   check(mu[k]*mu[k*j]===mu[k]*mu[k]*mu[j]*(gcd(j,k)===1?1:0),"Mobius multiplication");
 }
 // Build all reduced fractions m/k; sort by exact small integer cross multiplication.
 const dict=new Map();
 for(let k=1;k<=K;k++)for(let m=1;m<=U;m++){
   const g=gcd(m,k),a=m/g,b=k/g;dict.set(a+"/"+b,[a,b]);
 }
 const ratios=[...dict.values()].sort((x,y)=>x[0]*y[1]-y[0]*x[1]);
 for(let i=1;i<ratios.length;i++)check(ratios[i-1][0]*ratios[i][1]<ratios[i][0]*ratios[i-1][1],"rank order");
 function suffix(value){
   let lo=0,hi=ratios.length;
   while(lo<hi){const u=(lo+hi)>>1,[a,b]=ratios[u];if(a<=value*b)lo=u+1;else hi=u;}
   const start=lo,out=[];let M=1;while(M<ratios.length)M*=2;
   function visit(a,b){if(b<start||a>=ratios.length)return;if(start<=a&&b<ratios.length){out.push([a,b]);return;}const m=(a+b)>>1;visit(a,m);visit(m+1,b);}
   visit(0,M-1);
   let p=start;for(let [a,b] of out){check(a===p&&b<ratios.length,"cover disjoint");p=b+1;}check(p===ratios.length,"cover incomplete");
   return out;
 }
 // Literal definition with (k,N)=1 and the strict n < N-alpha*k endpoint.
 function direct(N,a,weak=false){
   let value=0;
   for(let k=1;k<=K;k++)if(mu[k]&&gcd(k,N)===1){
     if(weak ? k>(N-1)/a:k>=(N-1)/a)continue;
     for(let m=1;m<N;m++){
       if(weak?m<a*k:m<=a*k)continue;
       value+=mu[k]*mu[m]*lam[N-m]*((m%k===0?1:0)-1/phi[k])*ln(k/m);
     }
   }
   return value;
 }
 let boxRuns=0,strictChecks=0,worstError=0,wrongWithoutMask=0,wrongWeak=0,worstCauchyRatio=0;
 // Compute the fixed d weighted kernel using its exact dyadic ratio nodes and convolution coefficients at N.
 function coeff(N,d,boxes,a){
   let A=0,C=0;
   for(let [lo,hi] of boxes){
     boxRuns++;
     let [b0,c0]=ratios[lo],[b1,c1]=ratios[hi];
     for(let k=d;k<=K;k+=d)if(mu[k]){
       const m0=Math.max(1,Math.ceil(b0*k/c0)),m1=Math.min(U,Math.floor(b1*k/c1));
       for(let j=Math.ceil(m0/k);j<=Math.floor(m1/k);j++){
         const m=k*j;
         check(m*c0>=b0*k && m*c1<=b1*k && m>a*k,"divisor domain");
         if(m>=N||gcd(k,j)!==1)continue;
         A-=mu[k]*mu[k]*mu[j]*lam[N-m]*ln(j);
       }
       for(let m=m0;m<=m1;m++){
          check(m*c0>=b0*k && m*c1<=b1*k && m>a*k,"centre domain");
          if(m>=N)continue;
          C+=(mu[k]/phi[k])*mu[m]*lam[N-m]*ln(k/m);
       }
     }
   }
   return A-C;
 }
 const Ns=[257,258,270,291,300,320,330,360,390,420,450,480,510,512];
 for(let N of Ns)for(let a of [alpha(N),7]){
   const b=suffix(a),e=direct(N,a),expanded=0;let value=0,weighted=0,divharm=0;
   for(let d=1;d<=Math.min(N,K);d++)if(N%d===0&&mu[d]){
     let v=coeff(N,d,b,a);
     if(d===1)wrongWithoutMask=Math.max(wrongWithoutMask,Math.abs(e-v));
     value+=mu[d]*v;weighted+=d*v*v;divharm+=1/d;
   }
   const bound=divharm*weighted;
   check(value*value<=bound+1e-7,"weighted Cauchy");
   if(bound>0)worstCauchyRatio=Math.max(worstCauchyRatio,value*value/bound);
   worstError=Math.max(worstError,Math.abs(e-value));
   if(a===7){strictChecks++;wrongWeak=Math.max(wrongWeak,Math.abs(e-direct(N,a,true)));}
 }
 check(worstError<1e-8&&wrongWithoutMask>.1&&wrongWeak>.1,"exact decomposition or strict/gcd counterexample");
 return {X,U,D,K,distinctRatios:ratios.length,conditionedTests,numberOfTargetsAndCutoffs:2*Ns.length,Ns,strictIntegerAlphaTests:strictChecks,boxRuns,maxAbsErrorFullE:worstError,maxErrorDiscardingGcdMask:wrongWithoutMask,maxErrorReplacingStrictByWeakEndpoint:wrongWeak,maxWeightedCauchyRatio:worstCauchyRatio,status:"Actual independent V8 finite execution. All number-theoretic weights exact integers; only logarithmic weights and final sums floating. Not an analytic proof."};
}
console.log(JSON.stringify(run(),null,2));