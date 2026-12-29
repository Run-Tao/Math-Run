function c20verify(){const hi=4200,s=new Int16Array(hi+1),mu=new Int8Array(hi+1),om=new Int8Array(hi+1);mu[1]=1;
for(let i=2;i<=hi;i++)if(!s[i])for(let j=i;j<=hi;j+=i)if(!s[j])s[j]=i;
for(let m=2;m<=hi;m++){let r=s[m];mu[m]=m/r%r===0?0:-mu[m/r];om[m]=1+om[m/r]}
let checks=0,zero=0,cut=0,rank3=0;function ck(q){if(!q)throw Error("C20 "+checks);checks++}
for(let N=128;N<=hi;N+=4){let lo=Math.ceil(N**.25), hr=Math.floor((2*N/3)**(1/3))+2;
for(let y=lo;y<=hr;y++){let G=0,O=0,T=0;
for(let p=Math.ceil(N/3);p<=Math.floor(2*N/3);p++)if(s[p]===p){let m=N-p;if(s[m]===m)G++;
if(s[m]>y&&mu[m]===-1){O++;if(om[m]===3)T++;}}
ck(O-G===T);if(3*y**3>=2*N){ck(T===0);zero++}cut++;rank3+=T}}
for(let l of [3,5,7,11,13,17,19,23,29,31]){ck((l*(l-2))*(l*(l-2)+1)===((l-1)**2)*(l*(l-2)));}
const ds=[.001,.004,.01,.04,.1,.3];let re=0;
for(let eta of ds){let sum=0,n=10000;for(let i=0;i<n;i++){let t=eta*(i+.5)/n;sum+=t*t*Math.exp(t-eta)*eta/n}
let ideal=eta**2-2*eta+2-2*Math.exp(-eta);ck(Math.abs(sum-ideal)<1e-12+ideal*1e-7);re++}
return{checks,finiteCutoffs:cut,exactZeroOnsets:zero,actualTripleIncidences:rank3,radialCrossChecks:re,scope:"finite rank identity, cube onset and local Euler means, not sieve asymptotics"}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c20verify(),null,2));