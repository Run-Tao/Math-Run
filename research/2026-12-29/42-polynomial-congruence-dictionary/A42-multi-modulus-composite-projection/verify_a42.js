// A42 finite exact arithmetic checks; no analytic asymptotics tested.
let count=0;const ck=(v,msg)=>{if(!v)throw Error(msg);count++};
const gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return Math.abs(a)};
const bg=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a};
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=bg(a,b);return[a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
const Z=R(0),U=R(1);let S=(xs)=>xs.reduce(add,Z);
const ps=[2,3,5,7,11,13,17,19,23,29,31,37];
for(let n=2;n<=10;n++){
 const masks=Array.from({length:1<<n},(_,m)=>m);
 const pc=m=>{let s=0;while(m){s+=m&1;m>>=1}return s};
 for(let j=1;j<=Math.min(n,4);j++){
  let A=masks.filter(m=>pc(m)===j),counts=new Map;
  for(let m of A)for(let k of A){let h=m|k;counts.set(h,(counts.get(h)||0)+1)}
  for(let [h,c] of counts){ck(pc(h)>=j&&pc(h)<=2*j,"union size");ck(c<=3**pc(h),"three colors bound")}
 }
}
// Actual exact E_j^2 lcm bound and reciprocal factorial majorant.
for(let n=2;n<=7;n++){
 let H=S(ps.slice(0,n).map(p=>R(1,p)));
 let fac=[1n];for(let j=1;j<=2*n;j++)fac.push(fac.at(-1)*BigInt(j));
 let maskval=[];for(let m=0;m<(1<<n);m++){let a=1,h=0;for(let i=0;i<n;i++)if(m>>i&1){a*=ps[i];h++}maskval.push([a,h])}
 for(let j=1;j<=Math.min(n,4);j++){
   let A=maskval.filter(x=>x[1]===j).map(x=>x[0]);let upper=Z;
   for(let a of A)for(let b of A)upper=add(upper,R(gcd(a,b),a*b));
   let pow=U,facbound=Z;for(let h=1;h<=2*j;h++){pow=mul(pow,mul(R(3),H));if(h>=j)facbound=add(facbound,div(pow,R(fac[h])))}
   ck(le(upper,facbound),"square overlap bound");
   for(let X of [20,100,600]){let sum=0;for(let m=1;m<=X;m++){let e=A.filter(v=>m%v===0).length;sum+=e*e}ck(le(R(sum),mul(R(X),upper)),"actual E^2 below lcm sum")}
 }
}
// Reduced rational frequencies and invertible multipliers preserve exact spacing.
for(let Q=5;Q<=40;Q++){
 let qs=ps.filter(q=>q>=3&&q<=Q),omega=[[0,1]];
 for(let q of qs)for(let k=1;k<q;k++)omega.push([k,q]);
 for(let u=1;u<=20;u++)if(qs.every(q=>gcd(q,u)===1)){
  let imgs=omega.map(([k,q])=>[(u*k)%q,q]);let keys=new Set(imgs.map(([k,q])=>k+"/"+q));ck(keys.size===omega.length,"distinct multiplied frequencies");
  for(let i=0;i<imgs.length;i++)for(let j=0;j<i;j++){
    let [a,q]=imgs[i],[b,r]=imgs[j],k=Math.abs(a*r-b*q),den=q*r;let dist=Math.min(k,den-k);
    ck(dist>0&&dist*Q*Q>=den,"circular spacing");
  }
 }
}
// Principal additive Fourier coefficient exactly -1/(q-1) symbolically using
// cyclotomic polynomial 1+X+...+X^{q-1}=0 for prime q.
for(let q of ps)for(let k=1;k<q;k++){
 let c=Array(q).fill(0);for(let a=1;a<q;a++)c[(a*k)%q]++;
 ck(c[0]===0&&c.slice(1).every(v=>v===1),"prime additive sum = -1");
 ck(eq(mul(R(q-1),mul(R(-1,q-1),R(-1,q-1))),R(1,q-1)),"all nonzero harmonics main square sum");
}
for(let p of ps.slice(1))ck(eq(sub(U,R(1,p-1)),mul(sub(U,R(1,p)),sub(U,R(1,(p-1)**2)))),"exact singular local factor");
for(let z=1;z<=15;z++)for(let u=-z;u<=z;u++)for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++){
  let a=2*z,b=u,d=3*z,det=a*d-b*b;
  // Eigenvalue enclosure z <= G <= 4z by row-sum and positive diagonals.
  let proj=R(d*x*x-2*b*x*y+a*y*y,det),n=x*x+y*y;
  ck(le(R(n,4*z),proj)&&le(proj,R(n,z)),"inverse Gram projection bounds");
}
console.log("PASS exact A42 checks:",count);
