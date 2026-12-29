// Finite exact algebra checks for A20 (not actual ratio or Lean proof).
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const pow=(a,k)=>k<0?pow(R(a[1],a[0]),-k):R(a[0]**BigInt(k),a[1]**BigInt(k));
const one=R(1),two=R(2),zero=R(0);
for(let num=1;num<=7;num++)for(let den=1;den<=7;den++){
 const r=R(num,den),ri=div(one,r),d=sub(sub(two,r),ri);
 for(let k=1;k<=8;k++){
   const aw=sub(pow(r,k),pow(r,k-1)),am=sub(pow(ri,k),pow(ri,k-1));
   chk(eq(mul(aw,am),d),"prime-power coefficient");
 }
 for(let j=1;j<=12;j++){
   const x=R(1,j+10),A=div(add(one,mul(sub(d,one),x)),sub(one,x));
   const e=add(one,div(mul(sub(add(r,ri),two),pow(x,2)),
                       mul(sub(one,mul(x,r)),sub(one,mul(x,ri)))));
   const z=div(mul(sub(one,mul(x,r)),sub(one,mul(x,ri))),pow(sub(one,x),2));
   chk(eq(A,mul(e,z)),"Euler factor quotient");
 }
}
// V(u,u)=u^r(1-u)^k; h=-(u d/du+1)V. Exact Mellin-zero and first derivative.
for(let r=0;r<=12;r++)for(let k=1;k<=10;k++){
 let b=1n,I=zero,J=zero,H=zero;
 for(let l=0;l<=k;l++){
   let d=BigInt(r+l+1),c=(l%2?-b:b),hc=-c*d;
   I=add(I,R(c,d));H=add(H,R(hc,d));J=add(J,R(-hc,d*d));
   if(l<k)b=b*BigInt(k-l)/BigInt(l+1);
 }
 chk(eq(H,zero),"Mellin zero");
 chk(eq(J,I),"diagonal Mellin first derivative");
}
function ugcd(a,b){while(b)[a,b]=[b,a%b];return a}
for(const N of [6,8,10,12,17,30,60,101,120])for(let n=1;n<N;n++)if(ugcd(n,N)===1)
 for(let m=1;m<N;m++)if(ugcd(m,N)===1){
   chk(Number((n-m)%N===0)===Number(n===m),"positive congruence below modulus");
   chk(Number((n+m)%N===0)===Number(n+m===N),"negative congruence below modulus");
 }
// The reflected local factor equals 1 at z=1 and principal normalizations differ exactly.
for(let p of [2,3,5,7,11,31])for(let n=1;n<=5;n++)for(let d=1;d<=5;d++){
 const r=R(n,d),x=R(1,p),u=mul(x,r),v=div(x,r);
 const den=mul(sub(one,u),sub(one,v));
 if(den[0]!==0n)chk(eq(div(add(sub(sub(one,u),v),pow(x,2)),den),one),"reflected Euler factor at z=1");
}
for(const q of [3,5,7,11,101]){
 const Q=BigInt(q);
 chk(eq(sub(R(Q-1n,Q),R(Q-2n,Q-1n)),R(1n,Q*(Q-1n))),"principal normalization");
}
console.log("PASS "+tests+" exact finite identities; no actual L-value or Lean verification.");
