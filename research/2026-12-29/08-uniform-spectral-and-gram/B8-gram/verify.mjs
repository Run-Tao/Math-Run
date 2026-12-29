// B8 finite CRT / divisor-expansion verification.
// Run: node verify.mjs
// This is a finite algebra check, not a proof of the analytic asymptotics.
const ps=[3,5,7,11],P=ps.reduce((a,p)=>a*p,1),mod=P*P;
const nr=1<<ps.length, fden=[],gden=[],w=[],h=[],q=[],v=[];
function rat(n,d=1){return [BigInt(n),BigInt(d)]}
const mul=([a,b],[c,d])=>[a*c,b*d];
for(const p of ps){
 const H=p*p-p-1;
 w.push(rat(1,p-2));h.push(rat(1,H));
 q.push(rat((p-1)*(p-2)+p,(p-2)*H));
 v.push(rat(p*(p-1)**3,(p-2)*H**2));
}
for(let r=0;r<nr;r++){
 let fd=1n,gd=1n;
 for(let i=0;i<ps.length;i++)if(r>>i&1){
  const p=ps[i];fd*=BigInt(p-2);gd*=BigInt((p-2)*(p*p-p-1));
 }
 fden.push(fd);gden.push(gd);
}
let count0=0n,count1=0n;
// Enumerate all residues modulo P², then compress the p|m patterns.
const C0=Array(nr).fill(0n),C1=Array(nr).fill(0n);
for(let n=0;n<mod;n++){
 if(ps.some(p=>n%p===0))continue;
 const m=(2-n+mod)%mod;
 let mask=0;for(let i=0;i<ps.length;i++)if(m%ps[i]===0)mask|=1<<i;
 C0[mask]++;count0++;
 if(!ps.some(p=>m%(p*p)===0)){C1[mask]++;count1++}
}
const F=[],G=[];
for(let mask=0;mask<nr;mask++){
 const fs=[],gs=[];
 for(let r=0;r<nr;r++){
  let fn=1n,gn=1n;
  for(let i=0;i<ps.length;i++)if(r>>i&1){
    const p=ps[i],H=p*p-p-1, f=(mask>>i&1)?-(p-2):1;
    fn*=BigInt(f);gn*=BigInt(f*H-(p-2));
  }
  fs.push(fn);gs.push(gn);
 }
 F.push(fs);G.push(gs);
}
function prodMask(mask,arr){
 let z=rat(1);for(let i=0;i<ps.length;i++)if(mask>>i&1)z=mul(z,arr[i]);return z;
}
let checks={ordinaryGram:0,squarefreeGram:0,centeredGram:0,means:0},errs=[];
for(let r=0;r<nr;r++){
 let s1=0n;for(let u=0;u<nr;u++)s1+=C1[u]*F[u][r];
 let [hn,hd]=prodMask(r,h);if(s1*hd!==hn*count1*fden[r])errs.push(["mean",r]);
 checks.means++;
 for(let s=0;s<nr;s++){
  let t0=0n,t1=0n,t2=0n;
  for(let u=0;u<nr;u++){
   t0+=C0[u]*F[u][r]*F[u][s];t1+=C1[u]*F[u][r]*F[u][s];t2+=C1[u]*G[u][r]*G[u][s];
  }
  let [n0,d0]=r===s?prodMask(r,w):rat(0);
  let [n1,d1]=mul(prodMask(r^s,h),prodMask(r&s,q));
  let [n2,d2]=r===s?prodMask(r,v):rat(0);
  if(t0*d0!==n0*count0*fden[r]*fden[s])errs.push(["ordinary",r,s]);checks.ordinaryGram++;
  if(t1*d1!==n1*count1*fden[r]*fden[s])errs.push(["sf",r,s]);checks.squarefreeGram++;
  if(t2*d2!==n2*count1*gden[r]*gden[s])errs.push(["center",r,s]);checks.centeredGram++;
 }
}
// Finite numerical check of divisor expansions and the center-basis transform.
function fac(x){
 let pp=[];for(let p=2;p*p<=x;p++)if(x%p===0){
  pp.push(p);let e=0;while(x%p===0){x/=p;e++}if(e>1)return null;
 }
 if(x>1)pp.push(x);return pp;
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const R=80,N=202;const theta=r=>(r%5-2)/2;
let cs=Array(R+1).fill(0),cg=Array(R+1).fill(0),gamma=Array(R+1).fill(0);
const rs=[];for(let r=1;r<=R;r++)if(gcd(r,N)===1){let pp=fac(r);if(pp)rs.push([r,pp])}
for(const [r,pp] of rs){
 for(let mask=0;mask<1<<pp.length;mask++){
   let d=1,c=theta(r),z=theta(r),hh=theta(r);
   for(let i=0;i<pp.length;i++){
     const p=pp[i],H=p*p-p-1,w=1/(p-2);
     if(mask>>i&1){d*=p;c*=-(1+w);z*=-(1+w)}
     else{c*=w;z*=w-1/H;hh*=1/H}
   }
   cs[d]+=c;cg[d]+=z;gamma[d]+=hh;
 }
}
let maxF=0,maxG=0,maxChange=0,expansionChecks=0;
for(let m=1;m<N;m++){
  let ff=0,gg=0,dd=0,ee=0,conv=0;
  for(const [r,pp] of rs){
    let f=1,g=1;
    for(const p of pp){const u=m%p===0?-1:1/(p-2);f*=u;g*=u-1/(p*p-p-1)}
    ff+=theta(r)*f;gg+=theta(r)*g;conv+=gamma[r]*g;
  }
  for(let d=1;d<=R;d++)if(m%d===0){dd+=cs[d];ee+=cg[d]}
  maxF=Math.max(maxF,Math.abs(dd-ff));maxG=Math.max(maxG,Math.abs(ee-gg));maxChange=Math.max(maxChange,Math.abs(conv-ff));expansionChecks++;
}
const out={mod,countOrdinary:String(count0),countSF:String(count1),checks,errCount:errs.length,firstErrors:errs.slice(0,5),coefficientExpansionChecks:expansionChecks,maxF,maxG,maxChange};
if(errs.length||Math.max(maxF,maxG,maxChange)>1e-10)throw new Error("B8 finite verification failed: "+JSON.stringify(out));
console.log(JSON.stringify(out,null,2));
