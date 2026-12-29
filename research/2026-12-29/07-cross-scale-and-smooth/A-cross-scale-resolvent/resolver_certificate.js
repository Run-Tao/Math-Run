// Exact integer-grid certificate + floating diagnostics for synthetic stationary packets.
// Run: node resolver_certificate.js (JSON on stdout).
const fadd=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]], lt=(a,b)=>a[0]*b[1]<b[0]*a[1], le=(a,b)=>a[0]*b[1]<=b[0]*a[1], sum=ar=>ar.reduce(fadd,[0n,1n]);
function rationalCertificate(){
 let cells=0,worst=-Infinity,fail=0;
 for(let a0=450;a0<24000;a0+=100)for(let b0=0;b0<29000;b0+=100){
  let a1=Math.min(24000,a0+100),b1=Math.min(29000,b0+100),x0=a0+1370,x1=a1+1390;
  let vals=[];
  for(let k of [-2,-1,1,2]){
   let l=Math.min(k*6180,k*6284),u=Math.max(k*6180,k*6284);
   let y=b0>u?b0-u:l>b1?l-b1:0,x=Math.max(x0,Math.min(x1,y));
   // x,y stored as integers in 1/1000 scale; products below are exactly reduced integer-range operations.
   vals.push([1000n*BigInt(x),BigInt(x)*BigInt(x)+BigInt(y)*BigInt(y)]);
  }
  let v=sum(vals),rhs=sum([[1000n,BigInt(a1)],[1n,8n],[-1n,400n]]);
  if(!le(v,rhs))fail++;cells++;
  const f=Number(v[0])/Number(v[1])-(1000/a1+1/8);
  if(f>worst)worst=f;
 }
 const a=7n,b=8n,xlo=8370n,xhi=8390n;
 const lower=sum([1820n,14284n,4568n,20568n].map(y=>[1000n*xlo,xhi*xhi+y*y]));
 const rhs=sum([[3n,4n*a],[a,4n*(a*a+4n*b*b)],[1n,8n]]);
 const violation=fadd(lower,[-rhs[0],rhs[1]]);
 const negLower=sum([[350n,1619n],[350n,3619n]]);
 const negDiff=fadd(negLower,[-7n,24n]);
 const r={cells,fail,compact_margin_proven:"1/400",worst_float_upper_minus_rhs:worst,positive_strong_lower:Number(lower[0])/Number(lower[1]),positive_strong_rhs:Number(rhs[0])/Number(rhs[1]),positive_strong_violation:Number(violation[0])/Number(violation[1]),positive_violation_gt_1_over_100:lt([1n,100n],violation),negative_simple_lower:Number(negLower[0])/Number(negLower[1]),negative_simple_diff:Number(negDiff[0])/Number(negDiff[1]),negative_diff_gt_1_over_75:lt([1n,75n],negDiff)};
 if(fail||!r.positive_violation_gt_1_over_100||!r.negative_diff_gt_1_over_75)throw Error("rational certificate failed");
 return r;
}
function solve(kind){let lo=0,hi=.1;for(let i=0;i<100;i++){let p=(lo+hi)/2,g=(kind==="neg"?Math.PI:2*Math.PI)-p,d=kind==="neg"?Math.log(4*Math.cos(p)*Math.cos(2*p)):Math.log(2*(Math.cos(p)+Math.cos(2*p))),F=kind==="neg"?g*(Math.tan(p)+2*Math.tan(2*p))-d:g*(Math.sin(p)+2*Math.sin(2*p))/(Math.cos(p)+Math.cos(2*p))-d;if(F>0)hi=p;else lo=p;}let p=(lo+hi)/2,g=(kind==="neg"?Math.PI:2*Math.PI)-p,d=kind==="neg"?Math.log(4*Math.cos(p)*Math.cos(2*p)):Math.log(2*(Math.cos(p)+Math.cos(2*p)));return {kind,p,g,d,gs:[-((kind==="neg"?3:2)*g),-g,g,(kind==="neg"?3:2)*g]};}
function packetDiagnostics(kind){
 const x=solve(kind), k=kind==="neg"?3:2, {d,g}=x;
 const C=t=>2*Math.exp(-d*t)*(Math.cos(g*t)+Math.cos(k*g*t));
 const Cp=t=>-d*C(t)-2*Math.exp(-d*t)*(g*Math.sin(g*t)+k*g*Math.sin(k*g*t));
 let maxdev=-Infinity,maxab=0;
 for(let j=0;j<=50000;j++){let t=.5+4.5*j/50000;maxab=Math.max(maxab,Math.abs(C(t)));maxdev=Math.max(maxdev,Math.abs(C(t))-1);}
 function R(a,b){return x.gs.reduce((s,g0)=>s+(a+d)/((a+d)**2+(b-g0)**2),0);}
 // multiplicative smoothing diagnostic at t=1, u on [αn,(1−α)n]
 const alpha=.25,n=1.5,delta=.1,results=[];
 const sN=200;
 const sim=(n,a,b)=>{let h=(b-a)/n;return Array.from({length:n+1},(_,j)=>[a+j*h,h/3*((j===0||j===n)?1:(j%2?4:2))]);}
 let K=sim(sN,1-delta,1+delta).map(([v,w],i)=>[v,i===0||i===sN?0:w*Math.exp(-1/(1-((v-1)/delta)**2))]);let mass=K.reduce((s,v)=>s+v[1],0);K.forEach(v=>v[1]/=mass);
 for(let L of [10,25,100,1000]){
   const Cx=u=>K.reduce((sum,[v,w])=>sum+w*C(1+Math.log(u*v)/L),0);
   let vals=sim(sN,alpha*n,(1-alpha)*n);
   let O=vals.reduce((s,[u,w])=>s+w*(1-Cx(u)*Cx(n-u))/(n*(1-2*alpha)),0);
   results.push({logX:L,smoothed_overlap:O,scaled_d:d,scaled_g:g});
 }
 return {...x,C1:C(1),derivative_at_1:Cp(1),sampled_max_abs_t_half_to_5:maxab,maxdev,a6b0:R(6,0)-1/6-1/8,a7b8_real:R(7,8)-3/28-7/1220-1/8,smoothed:results};
}
const out={rational:rationalCertificate(),packets:[packetDiagnostics("neg"),packetDiagnostics("pos")]};
console.log(JSON.stringify(out,null,2));
