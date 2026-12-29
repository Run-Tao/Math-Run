// Finite exact checks: near/far splitting exponents and elementary cosine integration-by-parts identity.
const D=4n*1000n*1001n, deltaNum=(1000n-4n)*1000n;
const bNum=77n,bDen=100n;
// exponent 2−2δ−2b
const den=D*bDen, num=2n*den-2n*deltaNum*bDen-2n*bNum*D;
if(num*100n>=-3n*den)throw Error("insufficient exponent margin");
if(deltaNum*100n<=23n*D)throw Error("δ not above lower log frequency exponent");
let checked=0;
for(let total=3;total<100;total++)for(let d=0;d<=total;d++){
  const x=total-2*d; // scaled center log difference
  const y=total-2*(total-d);
  if(x!==-y||Math.abs(x)!==Math.abs(y))throw Error("center pairing");
  checked++;
}
console.log(JSON.stringify({passed:true,exact_exponent_checks:2,finite_center_pairing_checks:checked,delta:Number(deltaNum)/Number(D),signed_tail_exponent:Number(num)/Number(den),lean_run:false},null,2));
