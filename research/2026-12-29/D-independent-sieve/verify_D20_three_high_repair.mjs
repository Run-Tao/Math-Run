const S=10n**15n;
const ceil=(a,b)=>(a+b-1n)/b;
function logUpper(a,b){
if(a<b||b<=0n)throw Error("log bounds");
let n=a-b,d=a+b,nn=n*n,dd=d*d,np=n,dp=d,sum=0n;
for(let j=0n;j<32n;j++){sum+=ceil(2n*S*np,(2n*j+1n)*dp);np*=nn;dp*=dd;}
return sum+ceil(2n*S*np*dd,65n*dp*(dd-nn));
}
function rank5(){
let c=5199000n, step=100n, sum=0n;
for(let lo=2000000n;lo<2400000n;lo+=step){
 let hi=lo+step, d=c-2n*hi;
 sum+=ceil(step*c*logUpper(hi,d),lo*(c-hi));
}
if(3n*sum>=S)throw Error("cap4 violation not certified");
return String(sum);
}
function semi(kind){
let L=kind===1?474:500,b=kind===1?52:40,maxx=kind===1?299:260, lambda=kind===1?2842n:2600n, step=4;
let best=0n,arg=null,opt=0n;
for(let x=b;x<maxx;x+=step){
 let xh=Math.min(maxx,x+step),sum=0n;
 for(let a=b;a<=L/2;a+=step)for(let d=a;d<=L/2;d+=step)for(let e=d;e<=L/2;e+=step){
 let flo=Math.max(e,1000-xh-a-d-e-3*step), fhi=1000-x-a-d-e;
 if(flo>fhi||e+flo>L||x+flo>L)continue;
 if(kind===2){let los=[x,a,d,e,flo].sort((v,w)=>v-w),his=[xh,a+step,d+step,e+step,fhi].sort((v,w)=>v-w);if(his[3]<240||his[2]<200)continue;}
 sum+=ceil(S*BigInt((1000-x)*step**3),BigInt(a*d*e*flo));
 }
 let density=S+logUpper(BigInt(L),BigInt(1000-L-xh))+ceil(3n*lambda*sum,1000n);
 if(density>best){best=density;arg=x;}
}
let outer=S+logUpper(BigInt(L),BigInt(b)); // covers min x or 0.04
if([best,outer].some(n=>n*277n>=1000n*S))throw Error("not tight enough");
return {interior:String(best),arg,outer:String(outer)};
}
function jgain(){
 const U=1000000n, stepc=200n, stepm=100n;
 let best=2n*S, minJ=2n*S;
 for(let c0=500000n;c0<520000n;c0+=stepc){
 let c1=c0+stepc,J=0n;
 for(let lo=200000n;lo<240000n;lo+=stepm){let hi=lo+stepm, u=c1-2n*lo>40000n?c1-2n*lo:40000n;
 let num=c0-hi-u;if(num<=u)continue;
 let log=logLo(num,u);
 J+=stepm*c1*log/(hi*(c1-lo));
 }
 minJ=J<minJ?J:minJ;
 let tot=26n*J/10n+9n*(c0-500000n)*S/U; if(tot<best)best=tot;
 }
 if(best<=S)throw Error("positive branch not certified");
 return {min:String(best),Jlo:String(minJ)};
}
function logLo(a,b){let num=a-b,den=a+b,np=num,dp=den,ret=0n;for(let j=0n;j<7n;j++){ret+=2n*S*np/(dp*(2n*j+1n));np*=num*num;dp*=den*den;}return ret;}

console.log({scale:String(S),repair:jgain(),semi:semi(2)});
