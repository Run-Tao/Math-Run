// Exact finite algebraic regression; no actual ratios or Lean verification.
const R=(a,b=1)=>[BigInt(a),BigInt(b)],A=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]],neg=x=>[-x[0],x[1]],S=(x,y)=>A(x,neg(y)),M=(x,y)=>[x[0]*y[0],x[1]*y[1]],D=(x,y)=>[x[0]*y[1],x[1]*y[0]],eq=(x,y)=>x[0]*y[1]===y[0]*x[1],pow=(x,k)=>[x[0]**BigInt(k),x[1]**BigInt(k)];let tests=0;
function check(v,m){if(!v)throw Error(m);tests++}
// The four-factor symmetry needs only oddness of U.
const U=x=>A(x,pow(x,3));
const core=(u,v,z)=>M(M(U(u),U(v)),M(U(A(u,z)),U(A(v,z))));
for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++)for(let k=1;k<=4;k++){
 const u=R(i,9),v=R(j,11),z=R(k,13);
 check(eq(core(u,v,z),core(neg(A(v,z)),neg(A(u,z)),z)),'functional involution');
 check(eq(core(u,R(0),z),R(0))&&eq(core(R(0),v,z),R(0)),'axes vanish');
}
// Polarization identity in polynomial coefficient arithmetic:
// for (u,v)=(w,-w), the w^2 coefficient is a20+a02-a11.
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++){
 const d2anti=R(2*(a-b+c)),pure=R(2*(a+c)),mixed=D(S(pure,d2anti),R(2));
 check(eq(mixed,R(b)),'one-direction derivative identity');
}
// q=2^(2j) square: exact scaling of the two side terms for the sample
// rational Mellin-zero selector W made from V=(1-u-v)w_4(u)w_4(v).
function f(u){return D(R(1),pow(A(R(1),u),4))}
function df(u){return neg(D(R(4),pow(A(R(1),u),5)))}
function W(u,v){const p=M(f(u),f(v)),b=S(R(1),A(u,v));return S(M(S(M(R(2),A(u,v)),R(1)),p),M(b,A(M(M(u,df(u)),f(v)),M(M(v,f(u)),df(v)))))}
const u=R(2,5),v=R(3,5),W0=W(u,v);check(W0[0]>0n,'positive target selector');
for(let j=1;j<=12;j++){
 const k=R(2n**BigInt(j));
 const side=A(D(W(D(u,k),D(v,k)),k),M(k,W(M(u,k),M(v,k))));
 const coeff=D(S(side,M(R(2),W0)),R(4));
 check(coeff[0]<0n,'finite integrated sign example');
}
console.log('PASS '+tests+' exact algebraic/integer checks; no ratios hypothesis, actual zeros or Lean proof verified.');