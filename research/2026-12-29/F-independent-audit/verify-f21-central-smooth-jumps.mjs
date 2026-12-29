// F21 fixed theta=.4 proof, with two marks totaling [.496,.497].
const Q=10n**16n;
const F=(a,b=1)=>[BigInt(a),BigInt(b)],add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=([a,b],[c,d])=>[a*d-b*c,b*d],mul=([a,b],[c,d])=>[a*c,b*d],div=([a,b],[c,d])=>[a*d,b*c],pow=([a,b],n)=>[a**BigInt(n),b**BigInt(n)],lt=([a,b],[c,d])=>a*d<c*b;
const z=F(13,113); // log(63/50): (63-50)/(63+50)
let u=F(0);for(const j of [1,3,5,7])u=add(u,mul(F(2,j),pow(z,j)));
u=add(u,div(mul(F(2,9),pow(z,9)),sub(F(1),pow(z,2))));
const net=sub(F(1),mul(F(4),u));
if(!lt(F(75,1000),net))throw Error("limiting budget below target");
if(!lt(F(497,1000),F(1,2))||!lt(F(496,1000),F(497,1000)))throw Error("left neighborhood");
const receipt={cap:4,theta:".40",sum_mark_exponents:[".496",".497"],limiting_net_lower_q16:(Q*net[0]/net[1]).toString(),scale:Q.toString(),retained_fraction_for_small_gamma:".06",fixed_window:[".495",".505"]};console.log(JSON.stringify(receipt));