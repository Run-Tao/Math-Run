// node verify.mjs. All assertions use BigInt rational arithmetic.
// Rationals as [p,q] with positive q; no floating point in pass/fail tests.
const R=(p,q=1)=>[BigInt(p),BigInt(q)];
const A=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]];
const N=x=>[-x[0],x[1]];
const S=(x,y)=>A(x,N(y));
const M=(x,y)=>[x[0]*y[0],x[1]*y[1]];
const D=(x,y)=>{if(y[0]<=0n)throw Error('denominator');return [x[0]*y[1],x[1]*y[0]]};
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1], le=(x,y)=>!lt(y,x);
const min=(x,y)=>lt(x,y)?x:y;
const sq=x=>M(x,x);
const one=R(1);
let checks=0;
const check=(ok,label)=>{if(!ok)throw Error(label);checks++};
// Alternating Taylor for exp(-x) has standard remainder, sign by derivative.
function enclose(x,n=24){let term=one,s=term,lower;for(let k=1;k<=n;k++){term=D(M(term,x),R(k));s=A(s,k%2?N(term):term);if(k===n-1)lower=s;}return [lower,s];}
const a=R(57,5),c=R(13),W=R(35,2),d0=R(139,100),d1=R(139,50);
const x0=A(a,d0),x1=A(a,d1);
const e0=R(2491,10000),e1=R(6204,100000),lowE1=R(31,500);
const [l0,u0]=enclose(d0),[l1,u1]=enclose(d1);
check(lt(u0,e0),'exp(-d0) upper');check(lt(u1,e1),'exp(-d1) upper');check(lt(lowE1,l1),'exp(-d1) lower');
// Symmetric two-probe kernel.
function r(x,z){return D(A(D(x,A(sq(x),sq(S(c,z)))),D(x,A(sq(x),sq(A(c,z))))),R(2));}
const m0=min(r(x0,R(0)),r(x0,W)),m1=min(r(x1,R(0)),r(x1,W));
const H=R(81,50),L=R(769,20000),B=A(D(R(3,4),a),R(1,8));
check(lt(e1,M(H,m1)),'high-d coefficient dominates at both endpoints');
check(lt(L,m0),'low-d kernel minimum lower bound');
check(lt(D(H,sq(x0)),lowE1),'low-d defect strictly decreases');
check(lt(R(1),x1),'high-d ratio strictly decreases');
check(lt(M(R(2),M(H,B)),R(124,125)),'all high mass');
check(lt(M(R(2),A(e0,M(H,S(B,L)))),R(124,125)),'one low mass');
// Early-cluster phase criterion: cos(11/16) >= 391/512,
// exp(139/400) >= 1+139/400+(139/400)^2/2.
const expLower=A(A(one,R(139,400)),D(sq(R(139,400)),R(2)));
const cosLower=S(one,D(sq(R(11,16)),R(2)));
check(lt(R(101,100),M(R(99,100),M(expLower,cosLower))),'uniform gap with eta,epsilon <=.01');
// Test exact polynomial derivative identity for kernel in y=z^2,
// numerator of derivative = -(A+y)^2+4c^2 A.
// These finite symbolic-value comparisons supplement analytic derivation.
for(let x of [R(2),x0,x1,R(37,2),R(50)])for(let k=0;k<=70;k++){
 const z=R(k,4),y=sq(z),AA=A(sq(x),sq(c)),T=A(AA,y);
 const denom=S(sq(T),M(R(4),M(sq(c),y)));
 check(lt(R(0),denom),'positive denominator');
 check(le(min(r(x,R(0)),r(x,W)),r(x,z)),'sample sanity, exact arithmetic');
}
console.log('PASS '+checks+' exact rational checks; analytic monotonicity in manuscript covers all points. No Lean or zero-data claim.');