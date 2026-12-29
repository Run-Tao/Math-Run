// Node.js >=18; no dependencies. Integer/angular checks, not a test of Goldbach.
const D=10n**18n,m=4000n,A=1904n;
let Mlo=0n,cells=0;
for(let i=m-2n*A;i<A;i++){
  const d=m-A-i,p=A-d,q=A+d;
  let P=p,Q=q,loglo=0n;
  for(let j=0n;j<18n;j++){
    loglo+=2n*D*P/(Q*(2n*j+1n));
    P*=p*p; Q*=q*q;
  }
  Mlo+=loglo*m/(3n*(i+1n)*(m-i-1n));
  cells++;
}
if(Mlo!==503003161073409081n||2n*Mlo<=D)throw Error("area certificate");
function ramp(xs,s){
 let r=0;
 for(let mask=0;mask<(1<<xs.length);mask++){
   let u=0,sign=1;
   for(let j=0;j<xs.length;j++)if(mask>>j&1){u+=xs[j];sign*=-1;}
   r+=sign*Math.max(s-u,0);
 }
 return r;
}
const sum=a=>a.reduce((x,y)=>x+y,0),prod=a=>a.reduce((x,y)=>x*y,1);
let state=137, rnd=m=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state%m};
let pairs=0,marked=0,high=0,center=0,paths=0,divObs=0;
for(const L of [25,40,50,65,80]){
 const H=Math.floor(131*L/250),U=Math.floor(119*L/250);
 for(let x=1;x*3<=L;x++)for(let y=x;y*2<=L-x;y++){
  const z=L-x-y;if(z>U)continue;
  const X=[x,y,z],S=X.map(v=>[v,L-v]);
  if(sum(S.map(v=>ramp(v,L/2)))-ramp(X,L/2)!==L)throw Error("center");center++;
  for(let s=0;s<=H;s++)for(let t=0;t<=H-s;t++){
   if(sum(S.map(v=>ramp(v,s)*ramp(v,t)))-ramp(X,s)*ramp(X,t)!==2*s*t)throw Error("triangle");
   pairs++;
   for(let j=0;j<3;j++)if(X[j]+Math.max(s,t)<131*L/250){
    if(ramp(S[j],s)!==ramp(X,s)||ramp(S[j],t)!==ramp(X,t))throw Error("marker");marked++;
   }
  }
  for(let it=0;it<40;it++){
   const ss=Array.from({length:2+rnd(5)},()=>rnd(H+1)).sort((a,b)=>b-a);
   if(ss[0]+ss[1]>H)continue;
   if(sum(S.map(v=>prod(ss.map(s=>ramp(v,s)))))-prod(ss.map(s=>ramp(X,s)))!==2*prod(ss))throw Error("mixed");high++;
  }
  const path=v=>JSON.stringify(Array.from({length:Math.floor(H/2)+1},(_,s)=>ramp(v,s)));
  if(JSON.stringify(S.map(path).sort())!==JSON.stringify([path(X),path([L]),path([L])].sort()))throw Error("complete paths");
  paths++;
  const data=v=>JSON.stringify([0,...v.filter(q=>q<131*L/250)].sort((a,b)=>a-b));
  for(let t=1;t<131*L/250;t++) {
    const f=i=>i*i+3*i-7, obs=v=>{let n=f(0);for(let mask=1;mask<1<<v.length;mask++){
      let l=0,s=1;for(let j=0;j<v.length;j++)if(mask>>j&1){l+=v[j];s=-s;}
      if(l<t)n+=s*f(l);
    }return n;};
    if(sum(S.map(obs))-obs(X)!==2*obs([L]))throw Error("short divisor");divObs++;
  }
 }
}
const receipt={M_lower_numerator:Mlo.toString(),denominator:D.toString(),cells,pairs,marked,high,center,paths,divObs};
console.log(JSON.stringify(receipt));
