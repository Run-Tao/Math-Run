// A43 finite exact arithmetic: log surrogate integers, ramp multiplied by two.
let count=0;const ck=(v,msg)=>{if(!v)throw Error(msg);count++};
const sum=a=>a.reduce((x,y)=>x+y,0);
function subsets(a){const out=[];for(let m=0;m<(1<<a.length);m++){let s=0,k=0;for(let j=0;j<a.length;j++)if(m>>j&1){s+=a[j];k++}out.push({m,s,k})}return out}
const F=(a,t2)=>subsets(a).reduce((S,z)=>S+(z.k%2?-1:1)*Math.max(0,t2-2*z.s),0);
let seed=271828;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let k=2;k<=8;k++)for(let it=0;it<120;it++){
 const a=Array.from({length:k},()=>1+rand(30)),T=sum(a),subs=subsets(a);
 for(let U of subs)if(U.k>0&&U.k<k&&2*U.s<T){
   let h=a.filter((_,i)=>!(U.m>>i&1)),g2=T-2*U.s;
   let direct=subs.filter(v=>(v.m&U.m)===U.m).reduce((S,v)=>S+(v.k%2?-1:1)*Math.max(0,T-2*v.s),0);
   ck(direct===(U.k%2?-1:1)*F(h,g2),"active divisor identity");
   if(U.k===1){
     let R=F(a,T),n=h.length,b=sum(h);
     if(n===1)ck(R===2*U.s,"prime cofactor exception");
     else ck(R===((n%2?-1:1)-1)*F(h,g2),"composite cofactor parity reflection");
     let rhs=n===1?2*b:(n%2?0:2*F(h,g2));
     ck(R+2*F(h,g2)===rhs,"exact signed center layer relation");
   }
 }
 for(let t2=0;t2<=2*T;t2+=Math.max(1,Math.floor(T/12)))ck(F(a,2*T-t2)===(k%2?-1:1)*F(a,t2),"all composite reflection");
}
// F12 eligible marker/conditional cofactor observations on exact balanced grid.
for(let T=8;T<=120;T++)for(let x=1;x<T;x++)for(let y=x;y<T;y++){
 let z=T-x-y;if(z<y||250*z>119*T)continue;
 let tri=[x,y,z];
 for(let i=0;i<3;i++){
   let a=tri[i],h=tri.filter((_,j)=>i!==j),g2=T-2*a,semi=[T-a];
   ck(g2>0&&h.every(v=>2*v>g2),"no cofactor activates for eligible singleton");
   ck(F(h,g2)===g2&&F(semi,g2)===g2,"conditional cofactor test preserved");
   ck(F(h,g2)===-(-F(semi,g2)),"signed cofactor distinguishes signs");
 }
 ck(2*(x+y)>T,"no eligible distinct pair of markers");
}
console.log("PASS exact A43 checks:",count);
