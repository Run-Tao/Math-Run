// Finite exact checks of centered Fourier coefficient algebra, not analytic proof.
function check(w) {
  const k=w.length, total=w.reduce((a,b)=>a+b,0);
  let direct=0, lin=0, constSum=0; const coeff=new Map();
  for(let s=0;s<1<<k;s++){
    let b=0,r=0;
    for(let j=0;j<k;j++)if(s>>j&1){b+=w[j];r++;}
    let sign=r%2?-1:1, x=total-2*b;
    direct+=sign*Math.max(0,x); lin+=sign*x;constSum+=sign;
    coeff.set(x,(coeff.get(x)||0)+sign);
  }
  if(lin!==0||constSum!==0)throw Error("vanishing affine");
  // Product expansion in e^{it*w/2}, independent polynomial dynamic programming.
  let prod=new Map([[0,1]]);
  for(let x of w){
    let next=new Map();
    for(let [v,c] of prod){next.set(v+x,(next.get(v+x)||0)+c);next.set(v-x,(next.get(v-x)||0)-c);}
    prod=next;
  }
  for(let x of new Set([...prod.keys(),...coeff.keys()]))if((prod.get(x)||0)!==(coeff.get(x)||0))throw Error("coeff mismatch");
  let integ=0;
  for(let [x,c] of prod)integ+=c*Math.abs(x);
  // D1 = (1/2) sum μ |half-logd|; doubled D1=direct.
  if(2*direct!==integ)throw Error("Fourier identity");
  if(k%2 && direct!==0)throw Error("odd parity");
}
let checks=0, odd=0;
for(let k=2;k<=9;k++)for(let n=0;n<64;n++){
  let w=Array.from({length:k},(_,j)=>1+((n*7+j*j*11+n*j*3+j*17)%43));
  check(w);checks++;if(k%2)odd++;
}
// Exact rational m_upper=637/500>4/pi from pi>3.1415.
// κ=1/1000, theta=1/4, r=1000/1001, δ=(theta−κ)r.
const D=4n*1000n*1001n, deltaNum=(1000n-4n)*1000n; // δ=deltaNum/D
const BDen=500n*D;
const BNum=2n*(D/1000n)*500n+637n*(D-D/1000n-deltaNum);
if(BNum*1000n>=958n*BDen)throw Error("exponent B>=.958");
if(BNum*100n+3n*BDen>=99n*BDen)throw Error("tail no 1/100 reserve");
console.log(JSON.stringify({passed:true,exact_centered_fourier_polynomial:checks,odd_zero:odd,exact_exponent_checks:2,upper_B:Number(BNum)/Number(BDen),strict_remaining_exponent:1-0.03-Number(BNum)/Number(BDen),lean_run:false},null,2));
