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
let L=kind===1?474:500,b=kind===1?52:40,maxx=kind===1?299:260, lambda=kind===1?2842n:3207n, step=4;
let best=0n,arg=null,opt=0n;
for(let x=b;x<maxx;x+=step){
 let xh=Math.min(maxx,x+step),sum=0n;
 for(let a=b;a<=L/2;a+=step)for(let d=a;d<=L/2;d+=step)for(let e=d;e<=L/2;e+=step){
 let flo=Math.max(e,1000-xh-a-d-e-3*step), fhi=1000-x-a-d-e;
 if(flo>fhi||e+flo>L||x+flo>L)continue;
 if(kind===2){let los=[x,a,d,e,flo].sort((v,w)=>v-w),his=[xh,a+step,d+step,e+step,fhi].sort((v,w)=>v-w);if(los[2]>=240||his[3]<240||his[2]<200)continue;}
 sum+=ceil(S*BigInt((1000-x)*step**3),BigInt(a*d*e*flo));
 }
 let density=S+logUpper(BigInt(L),BigInt(1000-L-xh))+ceil(3n*lambda*sum,1000n);
 if(density>best){best=density;arg=x;}
}
let outer=S+logUpper(BigInt(L),BigInt(b)); // covers min x or 0.04
if([best,outer].some(n=>n*277n>=1000n*S))throw Error("not tight enough");
return {interior:String(best),arg,outer:String(outer)};
}
const result={scale:String(S),J3_hi:rank5(),D526:semi(1),half:semi(2)};
console.log(result);
