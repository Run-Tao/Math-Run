// Exact finite checks for the Mellin-vanishing test and conductor normalization.
const R=(a,b=1)=>[BigInt(a),BigInt(b)],A=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]],neg=x=>[-x[0],x[1]],S=(x,y)=>A(x,neg(y)),M=(x,y)=>[x[0]*y[0],x[1]*y[1]],D=(x,y)=>[x[0]*y[1],x[1]*y[0]],eq=(x,y)=>x[0]*y[1]===y[0]*x[1],lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const pow=(x,k)=>[x[0]**BigInt(k),x[1]**BigInt(k)];let tests=0;const check=(x,msg)=>{if(!x)throw Error(msg);tests++};
// For f(u)=(1+u)^-4, g(v)=(1+v)^-5, construct V=(1-u-v)fg,
// W=-(u d_u+v d_v+1)V, and compare expanded formula.
function f(u){return D(R(1),pow(A(R(1),u),4))}
function g(v){return D(R(1),pow(A(R(1),v),5))}
function df(u){return neg(D(R(4),pow(A(R(1),u),5)))}
function dg(v){return neg(D(R(5),pow(A(R(1),v),6)))}
for(let i=1;i<=60;i++){
 const u=R(i,64),v=S(R(1),u),p=M(f(u),g(v)),b=S(R(1),A(u,v));
 const V=M(b,p),Vu=A(neg(p),M(b,M(df(u),g(v)))),Vv=A(neg(p),M(b,M(f(u),dg(v))));
 const W=neg(A(A(M(u,Vu),M(v,Vv)),V));check(eq(W,p),'selector on target');
}
for(let i=1;i<=10;i++)for(let j=1;j<=10;j++){
 const u=R(i,6),v=R(j,7),p=M(f(u),g(v)),b=S(R(1),A(u,v)),V=M(b,p),Vu=A(neg(p),M(b,M(df(u),g(v)))),Vv=A(neg(p),M(b,M(f(u),dg(v))));
 const W=neg(A(A(M(u,Vu),M(v,Vv)),V));
 const expanded=S(M(S(M(R(2),A(u,v)),R(1)),p),M(b,A(M(M(u,df(u)),g(v)),M(M(v,dg(v)),f(u)))));
 check(eq(W,expanded),'expanded radial derivative');
}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function phi(n){let z=0n;for(let i=1;i<=n;i++)if(gcd(i,n)===1)z++;return z}
const P=[0n],F=[0n],divs=n=>{let ds=[];for(let k=1;k<=n;k++)if(n%k===0)ds.push(k);return ds};
for(let n=1;n<=400;n++){
 const ds=divs(n),p=phi(n);F[n]=p;P[n]=p-ds.filter(k=>k<n).reduce((s,k)=>s+P[k],0n);
 check(P[n]>=0n && ds.reduce((s,k)=>s+P[k],0n)===p,'primitive sum normalization');
 const sig=ds.reduce((s,k)=>A(s,R(1,k)),R(0));check(!lt(R(n,p),sig),'divisor overhead');
}
// Hypothesis exponent example: q error L^-2 (loglog q)^-3
// beats the eta^-2 and (loglog q)^2 factors exactly by one loglog.
check(2-2===0&&2-3===-1,'logarithmic budget');
console.log('PASS '+tests+' exact finite comparisons; not a test of the ratios hypothesis or a Lean proof.');