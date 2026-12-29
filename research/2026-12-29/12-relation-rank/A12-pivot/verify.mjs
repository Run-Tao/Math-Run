// node verify.mjs. Exact BigInt rational comparisons only.
const R=(a,b=1)=>[BigInt(a),BigInt(b)],add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[a[0]*b[0],a[1]*b[1]];
const div=(a,b)=>[a[0]*b[1],a[1]*b[0]];
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]*b[1]===b[0]*a[1];let tests=0;
const check=(v,m)=>{if(!v)throw Error(m);tests++};
const one=R(1),x=R(139,200),q=R(2003,1000),q2=mul(q,q),q4=mul(q2,q2);
let sum=one,t=one;for(let n=1;n<=5;n++){t=div(mul(t,x),R(n));sum=add(sum,t);}
check(lt(q,sum),'exp(.695)>2.003');
check(lt(R(2),q),'q>2');
const highEarly=div(R(2),q2),lateLow=highEarly,lateHigh=div(R(2),q4);
const M_low=add(sub(q2,R(2)),div(R(2),q));
const M_no=q2;
check(lt(R(101,100),sub(M_low,mul(R(4),highEarly))),'rank<=2 one-low contradiction margin');
check(lt(R(101,100),sub(M_no,mul(R(6),highEarly))),'rank<=3 all-high contradiction margin');
check(lt(R(1),mul(q2,sub(one,add(lateLow,mul(R(2),lateHigh))))),'support<=3, low inside');
check(lt(R(1),mul(q,sub(one,mul(R(3),lateHigh)))),'support<=3, low outside');
check(lt(R(1),mul(q2,sub(one,mul(R(6),lateHigh)))),'support<=6, no low');
check(lt(R(1),sub(mul(q2,sub(one,mul(R(4),lateHigh))),mul(sub(q2,q),lateLow))),'support<=4, low outside');
// A concrete matrix of three homogeneous relations on four coordinates:
// no unit vector is in its row span, and all 3x3 pivot determinants are nonzero.
const K=[[1n,-1n,0n,0n],[0n,1n,-1n,0n],[0n,0n,1n,-1n]];
const det3=a=>a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
for(let i=0;i<4;i++){check(det3(K.map(row=>row.filter((_,j)=>j!==i)))!==0n,'pivot after deleting coordinate');}
// Verify exact rational linear solving in small two-row examples, modulo the
// circle unnecessary because any real solve K_P z = phi already suffices.
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){
 const A=R(a),B=R(b),C=R(c),D=R(d),det=sub(mul(A,D),mul(B,C));if(det[0]===0n)continue;
 const p=R(3,7),r=R(-5,11);
 // normalize rational denominator signs for div.
 const solve=(u,v)=>{if(v[0]<0n)return div(neg(u),neg(v));return div(u,v)};
 const z=solve(sub(mul(D,p),mul(B,r)),det),w=solve(sub(mul(A,r),mul(C,p)),det);
 check(eq(add(mul(A,z),mul(B,w)),p)&&eq(add(mul(C,z),mul(D,w)),r),'pivot solve');
}
// Finite illustration of exact cluster-sum identity: g=(n,n+1,2n+3),
// representatives (n,2n+3), bounded offsets (0,1,0).
for(let n of [1n,2n,100n,123456n])for(let i=-4n;i<=4n;i++)for(let j=-4n;j<=4n;j++)for(let k=-4n;k<=4n;k++){
 check(i*n+j*(n+1n)+k*(2n+3n)-(i+j)*n-k*(2n+3n)===j,'cluster identity');
}
console.log('PASS '+tests+' exact checks. Finite regression is not a Lean formalization or a test of actual zeros.');