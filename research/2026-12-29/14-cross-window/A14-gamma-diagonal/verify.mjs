// Exact finite arithmetic regression, not Lean nor a numerical zero evaluation.
const R=(a,b=1)=>[BigInt(a),BigInt(b)],A=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]],S=(x,y)=>A(x,[-y[0],y[1]]),M=(x,y)=>[x[0]*y[0],x[1]*y[1]],D=(x,y)=>[x[0]*y[1],x[1]*y[0]],eq=(x,y)=>x[0]*y[1]===y[0]*x[1],lt=(x,y)=>x[0]*y[1]<y[0]*x[1],sq=x=>M(x,x);let tests=0;
const check=(ok,m)=>{if(!ok)throw Error(m);tests++};
const a=R(27,80),b=R(11,32),c=R(15,32),d=R(19,40);
check(lt(R(1,3),a)&&lt(a,b)&&lt(b,c)&&lt(c,d)&&lt(d,R(1,2)),'window support');
const K=D(b,S(sq(S(R(1),b)),sq(b)));
check(eq(M(K,sq(S(c,b))),R(11,640)),'plateau lower kappa');
for(let i=22;i<=30;i++)for(let j=34;j<=42;j++){
 const u=R(i,64),v=R(j,64),den=S(sq(v),sq(u)),ko=D(u,den),ke=D(v,den);
 check(lt(R(0),ko)&&lt(ko,ke),'kernel positivity');
 const part=M(R(1,2),S(D(R(1),S(v,u)),D(R(1),A(v,u))));
 check(eq(ko,part),'odd partial fractions');
 check(eq(S(ke,ko),D(R(1),A(v,u))),'parity difference');
 check(eq(A(ke,ko),D(R(1),S(v,u))),'parity sum');
 // geometric kernel expansions including exact tail.
 const z=D(sq(u),sq(v));let p=R(1),sum=R(0);
 for(let k=0;k<8;k++){sum=A(sum,p);p=M(p,z);}
 const geom=A(sum,D(p,S(R(1),z)));
 check(eq(ko,M(D(u,sq(v)),geom)),'odd kernel expansion');
 check(eq(ke,M(D(R(1),v),geom)),'even kernel expansion');
}
// Finite additive support sanity: disjoint strict left/right windows,
// modulo-N equality contributes nothing and negation picks exactly n+m=N.
for(let N=4;N<=100;N+=2)for(let n=1;n<N;n++)for(let m=1;m<N;m++)if(3*n>N&&2*n<N&&2*m>N&&3*m<2*N){
 check(n!==m && ((n+m)%N===0)===(n+m===N),'reflection support');
}
const eta=R(1,4),delta=R(1,3),h=R(1,16);
check(lt(eta,delta)&&lt(eta,R(1,2))&&lt(eta,M(R(8),h)),'example polynomial gap budget');
console.log('PASS '+tests+' exact rational/integer checks. Gamma contour, prime estimates and the unresolved pair bound are not machine/formally checked here.');