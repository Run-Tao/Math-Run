// node verify-f19-two-forced-chen.mjs. Proof inequalities use only BigInt.
const M=100000,Q=10n**16n, g=9400,Y=33200,t0=99580,t1=99600,la=49480;
const F=(x,y=1)=>[BigInt(x),BigInt(y)],add=([a,b],[c,d])=>[a*d+b*c,b*d],mul=([a,b],[c,d])=>[a*c,b*d],div=([a,b],[c,d])=>[a*d,b*c],pow=([a,b],j)=>[a**BigInt(j),b**BigInt(j)],sub=([a,b],[c,d])=>[a*d-b*c,b*d],lt=([a,b],[c,d])=>a*d<c*b,min=(a,b)=>lt(a,b)?a:b,up=([a,b])=>(Q*a+b-1n)/b;
const one=F(1);let medium=0n,switching=0n;
for(let j=g;j<Y;j++){
 const z=la-j-1; if(z<g)throw Error("linear upper below s=1");
 const upper=z<=3*g?F(2*g,z):z<4*g?min(F(2,3),F(23*g,10*z)):F(575,1000);
 medium+=up(mul(F(1,2*j),upper)); // 1/2  * integral of c F(s) dv/v
 const w=F(Y-j,Y),a=div(w,add(F(2),w)); // atanh ratio for log(1+w)
 let l=F(0);for(const i of [1,3,5])l=add(l,mul(F(2,i),pow(a,i)));
 l=add(l,div(mul(F(2,7),pow(a,7)),sub(one,pow(a,2))));
 switching+=up(mul(F(2*g, j*(t0-j)),l)); // 2 gamma * du/[u(T0-u)]
}
const net=549n*Q/1000n-medium-switching;
if(net*1000n<=7n*Q)throw Error("target net lower not reached");
const receipt={M,Q:Q.toString(),small_markers:["(.0010,.0011]","(.0030,.0031]"],cofactor_rough:".094",medium_cut:".332",medium_upper:medium.toString(),bad_triple_half_upper:switching.toString(),net_lower:net.toString(),net_denominator:Q.toString(),true_rank_range:[3,4]};console.log(JSON.stringify(receipt));