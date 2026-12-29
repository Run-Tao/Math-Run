import assert from 'node:assert/strict';
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=gcd(n<0n?-n:n,d<0n?-d:d);let a=n/g,b=d/g;return b<0n?[-a,-b]:[a,b]};
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const inv=([a,b])=>rat(b,a);
const eq=(a,b)=>assert.deepEqual(a,b);
const ps=[3,5,7,11,13],logs=[2,3,4,6,8],R=1<<ps.length;
const pop=n=>(n.toString(2).match(/1/g)||[]).length,mu=n=>pop(n)%2?-1n:1n;
const w=n=>logs.reduce((s,x,i)=>s+((n>>i&1)?x:0),0);
const amat=Array.from({length:R},(_,n)=>ps.reduce((s,p,i)=>n>>i&1?mul(s,rat(BigInt(p-1),BigInt(p*p-p-1))):s,[1n,1n]));
const hmat=Array.from({length:R},(_,n)=>ps.reduce((s,p,i)=>n>>i&1?mul(s,rat(BigInt(p-1),BigInt(p*(p-2)))):s,[1n,1n]));
let eqs=0,locals=0;
for(let v=0;v<R;v++)for(let t=1;t<=18;t+=2)for(let s=1;s<=18;s+=3){
 let lhs=[0n,1n],rhs=[0n,1n];
 for(let d=0;d<R;d++)for(let e=0;e<R;e++){
  let x=BigInt(Math.max(t-w(d),0)),y=BigInt(Math.max(s-w(e),0));
  lhs=add(lhs,mul(amat[d|e|v],[mu(d)*mu(e)*x*y,1n]));
 }
 for(let r=0;r<R;r++)if(!(r&v)){
  let Yt=[0n,1n],Ys=[0n,1n];
  for(let d2=0;d2<R;d2++)if(!(d2&v)&&(d2&r)===r){
   let ft=0n,fs=0n;
   for(let d1=v;;d1=(d1-1)&v){ft+=mu(d1)*BigInt(Math.max(t-w(d2)-w(d1),0));fs+=mu(d1)*BigInt(Math.max(s-w(d2)-w(d1),0));if(d1===0)break;}
   Yt=add(Yt,mul(amat[d2],[mu(d2)*ft,1n]));
   Ys=add(Ys,mul(amat[d2],[mu(d2)*fs,1n]));
  }
  rhs=add(rhs,mul(inv(hmat[r]),mul(Yt,Ys)));
 }
 eq(lhs,mul(amat[v],rhs));eqs++;
}
for(let p of ps){let ap=rat(BigInt(p-1),BigInt(p*p-p-1)),hp=rat(BigInt(p-1),BigInt(p*(p-2)));
 eq(mul(ap,rat(ap[1],ap[1]-ap[0])),hp);locals++}
console.log(JSON.stringify({passed:true,exact_joint_local_selberg_with_conditioning:eqs,exact_local_h:locals,engine:'V8 exact BigInt rational using integer test log weights',lean_run:false},null,2));