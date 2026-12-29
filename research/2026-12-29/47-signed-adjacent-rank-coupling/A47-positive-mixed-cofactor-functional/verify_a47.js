// A47 exact algebra on integer surrogate log coordinates. All ramps doubled.
let count=0;const ck=(x,s)=>{if(!x)throw Error(s);count++};
const sum=a=>a.reduce((x,y)=>x+y,0);
const subs=a=>{let o=[];for(let m=0;m<(1<<a.length);m++){let s=0,k=0;for(let i=0;i<a.length;i++)if(m>>i&1){s+=a[i];k++}o.push([s,k])}return o};
const FF=(a,t)=>subs(a).reduce((S,[x,k])=>S+(k%2?-1:1)*Math.max(0,t-2*x),0);
const mu=k=>k%2?-1:1;
function vals(a,b,T){let R=a+b+sum(T),u2=R-2*(a+b);
 let vr=mu(T.length+1)*FF([b,...T],R-2*a),
     vs=mu(T.length+1)*FF([a,...T],R-2*b),
     urs=FF(T,u2),vrs=mu(T.length)*urs;
 ck(vr===-mu(T.length)*(FF(T,u2+2*b)-urs),"exact split r");
 ck(vs===-mu(T.length)*(FF(T,u2+2*a)-urs),"exact split s");
 return {R,u2,vr,vs,urs,vrs}}
let seed=478012;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let j=1;j<=8;j++)for(let i=0;i<600;i++){
 const T=Array.from({length:j},()=>10+rnd(30)),a=1+rnd(4),b=5+rnd(6),{R,u2,vr,vs,urs,vrs}=vals(a,b,T);
 if(u2<=0)continue;
 const K=vr+vs-vrs+urs;
 if(j===1)ck(K===2*sum(T),"prime cofactor detector");
 else if(j%2)ck(K===0,"odd cofactor annihilated");
 else {
   let diff=FF(T,u2)-FF(T,u2+2*a);
   ck(K===2*diff,"even difference identity");
   if(diff!==0)ck(subs(T).some(([x])=>u2<=2*x&&2*x<=R),"nonzero correction implies near-central subset wall");
 }
}
const L=100000;let cases=[0,0,0];
for(let a=100;a<=110;a++)for(let b=300;b<=310;b++){
 let residual=L-100-a-b;
 let v=vals(a,b,[residual]),Hstar=150*(v.vr+v.vs)+v.vrs;
 ck(v.vr===2*b&&v.vs===2*a&&v.vrs===-v.u2,"rank3 exact values");
 ck(100*Hstar>18*L,"rank3 uniform H>.0006L");cases[0]++;
 for(let p=9400;p<=Math.floor(residual/2);p+=137){let q=residual-p;v=vals(a,b,[p,q]);Hstar=150*(v.vr+v.vs)+v.vrs;
   if(2*q>v.R){ck(v.vr===0&&v.vs===0&&v.vrs===2*p,"large q rank4 exact");cases[1]++}
   else {ck(v.vr>=-2*a&&v.vr<=0&&v.vs>=-2*a&&v.vs<=0&&v.vrs===v.u2,"balanced rank4 tent bounds");cases[2]++}
   ck(100*Hstar>18*L,"rank4 uniform H>.0006L");
 }
}
ck(600n*7n*10n**7n > 10n**6n*94n*11n*31n,"selected weighted main >1e-7 NS");
console.log("PASS exact A47 checks:",count,"case counts",cases.join(","));
