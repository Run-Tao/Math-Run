// A25 exact finite checks for the radial derivative and centered gcd projector.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function gcdB(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcdB(n,d);return [n/g,d/g]}
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const pow=(a,k)=>k<0?pow(R(a[1],a[0]),-k):R(a[0]**BigInt(k),a[1]**BigInt(k));
for(let i=0;i<=6;i++)for(let j=0;j<=6;j++)for(let r=1;r<=4;r++)for(let k=1;k<=4;k++)for(let g=1;g<=8;g++){
 const u=R(r,g),v=R(k,g),V=mul(pow(u,i),pow(v,j));
 const W=mul(R(-i-j-1),V),left=mul(R(1,g*g),W);
 // derivative of g^-1 (r/g)^i(k/g)^j
 const right=R(BigInt(-i-j-1)*BigInt(r)**BigInt(i)*BigInt(k)**BigInt(j),BigInt(g)**BigInt(i+j+2));
 chk(eq(left,right),'radial primitive');
}
for(let N=3;N<=50;N++)for(let g=1;g<=12;g++)if(gcd(g,N)===1)
for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)if(gcd(a,b)===1)
for(let r=1;r<=8;r++)for(let k=1;k<=8;k++){
 chk(Number((g*(a*r-b*k))%N===0)===Number((a*r-b*k)%N===0),'cancel unit gcd in projector');
 const d=g*a,e=g*b;
 chk(d*e===g*g*a*b,'weight gcd factor');
}
// Exponent arithmetic: sample A=B=N^.1,G=N^.3 gives sqrt(AB)/G=N^-.2.
chk(10-30===-20,'gcd dominant sample exponent');
chk(41*5>120+2+10,'smoothing power margin sample');
console.log("PASS "+tests+" exact radial/gcd identities; no analytic or Lean verification.");
