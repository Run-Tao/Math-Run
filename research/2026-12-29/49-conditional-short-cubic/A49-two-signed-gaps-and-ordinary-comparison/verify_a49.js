// A49 finite algebra & rational constants only; not an analytic proof.
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
function ramp(a,t,k=1n){let z=0n,n=a.length;for(let mask=0;mask<(1<<n);mask++){let s=0n,sg=1n;for(let i=0;i<n;i++)if(mask>>i&1){s+=a[i];sg=-sg}let d=t-s;if(d>0n)z+=sg*(d**k)}return z}
const mu=a=>a.length%2?-1n:1n;
let checks=0;
for(let j=1;j<=7;j++)for(let seed=1;seed<=180;seed++){
 let a=Array.from({length:j},(_,i)=>BigInt(1+((seed*29+i*17+i*i*7)%43)));let B=a.reduce((x,y)=>x+y,0n);
 for(let t=0n;t<=B;t+=3n){
 let L=ramp(a,t)-mu(a)*ramp(a,B-t);
 let Q=ramp(a,t,2n)+mu(a)*ramp(a,B-t,2n)+(B-2n*t)*L;
 assert(L===(j===1?B:0n),"reflection L");
 assert(Q===(j===2?2n*a[0]*a[1]:0n),"reflection Q");
 assert(mu(a)*ramp(a,t)===ramp(a,B-t)-(j===1?B:0n),"signed F");
 assert(mu(a)*ramp(a,t,2n) === (j===2?2n*a[0]*a[1]:0n)+(j===1?B*(B-2n*t):0n)-ramp(a,B-t,2n),"signed G");
 checks+=4;
 }
}
let cubic=0,reflected=0;
for(let a=12;a<=119;a++)for(let b=a;b<=119;b++){
 const c=250-a-b;if(c<b||c>119)continue;
 const X=[BigInt(a),BigInt(b),BigInt(c)],U=[250n],Ys=X.map(i=>[i,250n-i]);
 for(let t=119n;t<=131n;t++){
  for(let k=1n;k<=3n;k++){
    const f=v=>ramp(v,t,k);
    assert(Ys.reduce((z,v)=>z+f(v),0n)-f(X)-2n*f(U)===0n,"single moment");
    reflected++;
  }
  const f=v=>ramp(v,t);
  assert(Ys.reduce((z,v)=>z+mu(v)*f(v),0n)-mu(X)*f(X)-2n*mu(U)*f(U)===500n,"signed F change");
  reflected++;
 }
 for(let s=0n;s<=131n;s+=17n)for(let t=0n;t<=131n-s;t+=13n)for(let v=0n;v<=131n-s-t;v+=19n){
  const f=x=>ramp(x,s)*ramp(x,t)*ramp(x,v);
  assert(Ys.reduce((z,x)=>z+f(x),0n)-f(X)-2n*f(U)===0n,"short cubic");
  cubic++;
 }
}
// e^(23/10) > 119/12 by finite positive series through k=8.
let den=10n**8n*40320n,fac=1n,num=0n;
for(let k=0n;k<=8n;k++){if(k>0n)fac*=k;num+=(23n**k)*(10n**(8n-k))*(40320n/fac)}
assert(num*12n>119n*den,"log(119/12)<2.3");
const Mlo=503003161073409081n,D=10n**18n;
assert(Mlo*2n>D,"M>1/2");
assert((20n*Mlo+23n*D)*277n <1000n*20n*Mlo,"density < C*");
// Max semiprime detector units and raw lower comparisons.
assert(1000n*8078n>277n*50n,"Q cap versus lower .005 (coarse)");
assert(9018n>8n*940n,"(b-gamma)/gamma>8");
assert(3n*1000n<2n*94n*1000n,"F19 .003/gamma<2");
console.log("PASS A49 exact reflection checks",checks,"short cubic",cubic,"single/sign",reflected);
console.log("PASS rational constants; density cap and F19 scale");