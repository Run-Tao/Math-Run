// Node.js, exact BigInt products.
const Q=10n**16n, F19=84874121335656n, ceil=(n,d)=>(n+d-1n)/d;
// denominator 10000 for all angular coordinates. W=.5010, t0=.9958
const t=9958n,v=5010n,g=940n; // 4g * (v-t/2)/((t-v)*t/2)
const n=4n*g*(2n*v-t),d=(t-v)*t;
const charge=ceil(Q*n,d), net=F19-charge;
if(10000n*net<=33n*Q)throw Error("net not >.0033");
if(33n*1000n<=94n*341n)throw Error(".0033/(.094*341) does not exceed 1/10000");
const receipt={q_lower:".501",charge_upper:charge.toString(),net_lower:net.toString(),denominator:Q.toString(),admissible_ranks:[3,4],ramp_flat_window:[".499",".501"]};console.log(JSON.stringify(receipt));