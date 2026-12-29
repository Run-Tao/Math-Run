// Check the F20 explicit 0.45-support certificate using only rational arithmetic (BigInt).
const F=(a,b=1)=>[BigInt(a),BigInt(b)],A=([a,b],[c,d])=>[a*d+b*c,b*d],S=([a,b],[c,d])=>[a*d-b*c,b*d],M=([a,b],[c,d])=>[a*c,b*d],D=([a,b],[c,d])=>[a*d,b*c],P=([a,b],n)=>[a**BigInt(n),b**BigInt(n)],L=([a,b],[c,d])=>a*d<c*b;
const z=F(5,41); // log(23/18), since (23-18)/(23+18)=5/41
let ln=F(0);for(const n of [1,3,5,7])ln=A(ln,M(F(2,n),P(z,n)));
ln=A(ln,D(M(F(2,9),P(z,9)),S(F(1),P(z,2))));
const rho=F(1,10000),a=F(5,100),t=F(4497,10000),gmax=F(1,100000),theta=F(45,100),d=F(575,1000),cap=F(4001,1000);
const U=S(A(F(1),rho),M(S(F(1),rho),S(A(a,t),gmax)));
if(!L(U,F(5006,10000)))throw Error("large log upper");
const count=A(D(F(5006,10000),d),M(cap,S(ln,D(S(d,theta),d))));
const net=S(S(F(1),rho),count);
if(!L(F(17,1000),net))throw Error("explicit positive proportion");
const Q=10n**16n,down=([a,b])=>(a*Q/b).toString();const receipt={theta:".45",r_band:"[.0500,.0501]",sieve_gamma:"any sufficiently small fixed positive gamma",smooth_marked_lower_q16:down(net),scale:Q.toString(),certificate_fraction:".017",general_threshold:"1/[8(exp(1/4)-1)]"};console.log(JSON.stringify(receipt));