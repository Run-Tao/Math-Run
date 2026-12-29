// B12 finite audit: exact domain and Möbius weights, floating log weights.
// Run node verify-B12.mjs. The actual V8 output is verification.json.
// No finite samples are used as an asymptotic proof.
function run(){
 const ln=Math.log, gcd=(a,b)=>b?gcd(b,a%b):a;
 const check=(v,msg)=>{if(!v)throw Error(msg);};
 function tab(n){
  const sp=new Int32Array(n+1),mu=new Int8Array(n+1),phi=new Int32Array(n+1),lam=new Float64Array(n+1);
  mu[1]=phi[1]=1;
  for(let p=2;p<=n;p++)if(!sp[p]){
   for(let k=p;k<=n;k+=p)if(!sp[k])sp[k]=p;
   for(let k=p;k<=n;k*=p)lam[k]=ln(p);
  }
  for(let a=2;a<=n;a++){let p=sp[a],b=a/p;mu[a]=b%p? -mu[b]:0;phi[a]=phi[b]*(b%p?p-1:p);}
  return {sp,mu,phi,lam};
 }
 function dyadic(lo,hi,a,b){
   // Inclusive integer target [a,b]. Full tree padded up to a power of two.
   if(a>b)return [];
   check(a>=lo&&b<=hi,"target outside ambient");
   let M=1;while(M<hi-lo+1)M*=2;const out=[];
   function visit(l,h){
    if(h<a||l>b)return;
    if(a<=l&&h<=b){out.push([l,h]);return;}
    let m=(l+h)>>1;visit(l,m);visit(m+1,h);
   }
   visit(lo,lo+M-1);
   let count=0,prev=a-1;for(let [l,h] of out){check(l===prev+1&&l>=a&&h<=b,"disjoint cover");count+=h-l+1;prev=h;}
   check(count===b-a+1,"wrong interval count");
   return out;
 }
 function domains(X,B,D){
  const L=ln(X),R0=Math.sqrt(X)/L**B,J0=X/R0,Y=Math.floor(2*L**(B+D));
  const ra=[Math.floor(R0)+1,Math.floor(3*R0)];
  const ma=[Math.ceil(X/3),Math.floor(4*X/3)];
  const ja=[Math.ceil(J0/10),Math.floor(2*J0)];
  const calc=N=>{let R=Math.sqrt(N)/ln(N)**B,J=N/R,alpha=Math.sqrt(N)/ln(N)**D;
   return {r:[Math.floor(R)+1,Math.floor(2*R)],m:[Math.ceil(N/3),Math.floor(2*N/3)],J,alpha,R};
  };
  return {R0,J0,Y,ra,ma,ja,calc};
 }
 function comparison(){
  const X=16384,B=.7,D=.05,dom=domains(X,B,D),{sp,mu,phi,lam}=tab(2*X);
  const {J0,Y,ra,ma,ja,calc}=dom;
  check(ra[0]>Y,"finite input must ensure r exceeds Euler cutoff");
  let pairs=0,boxCount=0,thresholdChecks=0,correctionChecks=0,powerCheck=0,errM0=0,errM1=0,errE=0,errMask=0;
  const Ns=Array.from({length:25},(_,i)=>X+1+Math.floor(i*(X-1)/24)).concat([30030,24570,27300,32760]);
  for(let N of Ns){
   let {r,m,J,alpha}=calc(N),M0=0,M1=0,E=0;
   for(let p=r[0];p<=r[1];p++)if(sp[p]===p)for(let j=Math.ceil(m[0]/p);j<=Math.floor(m[1]/p);j++){
     const n=N-p*j,head=lam[n];if(!head)continue;
     if(N%p===0){powerCheck++;check(false,"finite prime-power nonunit example invalidates unrestricted E test");}
     if(j%p===0)continue;
     const w=head*mu[j];if(!w)continue;
     pairs++;M0+=w;M1+=w*ln(j/J);
     const x=j/alpha;let T=0;
     for(let d=1;d<=x;d++)if(gcd(d,p*N)===1)T+=mu[d]/phi[d]*ln(x/d);
     E-=w*(p-2)/(p-1)*T;
   }
   // For a rectangular box, compute the convolution coefficient at N using fixed signed polynomial h_{r,m,j}.
   // Compute both without and with r|j correction, then subtract.
   function coeff(d,a,wt){
    const low=d?Math.max(ja[0],Math.ceil(d*alpha)):ja[0];
    if(low>ja[1])return 0;
    const rd=dyadic(...ra,...r),md=dyadic(...ma,...m),jd=dyadic(...ja,low,ja[1]);
    let unrestricted=0,bad=0,filtered=0;
    for(let [r1,r2] of rd)for(let [m1,m2] of md)for(let [j1,j2] of jd){
     boxCount++;
     for(let p=r1;p<=r2;p++)if(sp[p]===p){
      for(let j=Math.max(j1,Math.ceil(m1/p));j<=Math.min(j2,Math.floor(m2/p));j++){
       const n=N-p*j;if(!lam[n])continue;
       const term=a(p)*mu[j]*wt(j)*lam[n];unrestricted+=term;
       if(j%p===0)bad+=term;else filtered+=term;
      }
     }
    }
    check(Math.abs(unrestricted-bad-filtered)<1e-7,"correction failed");
    if(bad!==0)correctionChecks++;
    return unrestricted-bad;
   }
   const w0=()=>1,w1=j=>ln(j/J0),a1=()=>1,ar=p=>(p-2)/(p-1);
   const c0=coeff(0,a1,w0),c1=coeff(0,a1,w1)-ln(J/J0)*c0;
   errM0=Math.max(errM0,Math.abs(M0-c0));errM1=Math.max(errM1,Math.abs(M1-c1));
   let Estar=0,Eunmasked=0;
   for(let d=1;d<=Y;d++)if(mu[d]){
    thresholdChecks++;
    const term=-(mu[d]/phi[d])*(coeff(d,ar,w1)+ln(J0/(d*alpha))*coeff(d,ar,w0));
    Eunmasked+=term;if(gcd(d,N)===1)Estar+=term;
   }
   errE=Math.max(errE,Math.abs(E-Estar));errMask=Math.max(errMask,Math.abs(E-Eunmasked));
  }
  check(errM0<1e-8&&errM1<1e-8&&errE<1e-8&&errMask>0.01,"finite identity or mask failed");
  return {X,B,D,Y,fixedRrange:ra,fixedMrange:ma,fixedJrange:ja,sampleN:Ns,acceptedPairs:pairs,nonunitExceptionPairs:powerCheck,nonzeroCoprimalityCorrections:correctionChecks,boxesTraversed:boxCount,cutoffTerms:thresholdChecks,maxErrM0:errM0,maxErrM1:errM1,maxErrE:errE,maxErrorIfGcdDNMaskDiscarded:errMask};
 }
 function finiteParseval(){
   const {mu,lam,sp}=tab(256),K=512;const h=new Float64Array(K),f=new Float64Array(K);
   for(let r=11;r<=17;r++)if(sp[r]===r)for(let j=7;j<=16;j++)if(r*j<=250&&j%r)h[r*j]+=mu[j]*ln(j/12);
   for(let n=1;n<=180;n++)f[n]=lam[n];
   // Degrees 250+180<K, so circular and ordinary convolutions coincide on all coefficients.
   const c=new Float64Array(K);for(let m=0;m<=250;m++)if(h[m])for(let n=1;n<=180;n++)if(f[n])c[m+n]+=h[m]*f[n];
   let lhs=0,F2=0;for(let k=0;k<K;k++){lhs+=c[k]**2;F2+=f[k]**2;}
   let rhs=0,normH=0,normF=0;
   for(let l=0;l<K;l++){
     let hr=0,hi=0,fr=0,fi=0;
     for(let m=0;m<K;m++){
      const t=2*Math.PI*l*m/K,u=Math.cos(t),v=Math.sin(t);hr+=h[m]*u;hi+=h[m]*v;fr+=f[m]*u;fi+=f[m]*v;
     }
     const a=hr*hr+hi*hi,b=fr*fr+fi*fi;rhs+=a*b/K;normF+=b/K;normH=Math.max(normH,a);
   }
   check(Math.abs(lhs-rhs)<1e-7&&Math.abs(F2-normF)<1e-7&&lhs<=normH*F2+1e-7,"Parseval");
   return {K,convL2Squared:lhs,frequencyProductMean:rhs,absoluteResidual:Math.abs(lhs-rhs),F2,F2ViaDFT:normF,maxGridHSquared:normH,gridUpperBudget:normH*F2,note:"Discrete grid validates Parseval only, not the continuous supremum bound."};
 }
 return {finiteDomainAndEulerExpansion:comparison(),sampledParseval:finiteParseval(),status:"Verified finite algebra/partition independently in V8; no numerical bound claimed for asymptotic exceptions."};
}
console.log(JSON.stringify(run(),null,2));
