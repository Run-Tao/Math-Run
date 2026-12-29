import assert from 'node:assert/strict';
const sgn=n=>(n.toString(2).match(/1/g)||[]).length%2?-1:1;
function center(xs){const total=xs.reduce((a,b)=>a+b,0);assert(total%2===0);const c=total/2;let D=0;for(let m=0;m<(1<<xs.length);m++){let t=c;for(let i=0;i<xs.length;i++)if(m>>i&1)t-=xs[i];D+=sgn(m)*Math.max(t,0);}return D}
let seed=23;function rnd(){seed=seed*48271%2147483647;return seed%1000}
let fav=0,unfav=0,small=0;
for(const K of [3,5,7,9])for(let j=0;j<60;j++){
 const xs=Array.from({length:K},()=>1000+rnd());
 const A=xs.reduce((a,b)=>a+b,0),t=1+rnd()%90; // t < min xs
 const p=100*A,c=p+t,qr=c+t-A;
 const q=Math.floor(qr*.49),r=qr-q;
 assert.equal(center(xs.concat([p,q,r])),-2*t);fav++;
 let D=0,E=0;for(let m=0;m<(1<<K);m++){let u=0;for(let i=0;i<K;i++)if(m>>i&1)u+=xs[i];D+=sgn(m)*Math.max(t-u,0);E+=sgn(m)*Math.max(A-t-u,0);}
 assert.equal(D,t);assert.equal(E,-t);small++;
}
for(const K of [2,4,6,8])for(let j=0;j<60;j++){
 const xs=Array.from({length:K},()=>1000+rnd());
 const A=xs.reduce((a,b)=>a+b,0),t=1+rnd()%90,c=100*A;
 const p1=30*A,p2=c-t-p1,p3=40*A,p4=c+t-A-p3;
 assert.equal(center(xs.concat([p1,p2,p3,p4])),2*t);unfav++;
}
console.log(JSON.stringify({passed:true,favorable_exact_center: fav,unfavorable_exact_center:unfav,small_spline_complement:small,engine:'V8 exact integer subset-sum tests',lean_run:false},null,2));