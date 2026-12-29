// Exact exponent choices for B47 signed small ramp parity.
let checks=0;
// ε in [0.01,0.25], choose η=ε/10, s=1/2−ε.
// θ=1/2−η/4, κ=η/16, q_c≥16/η, r=q/(q+1).
for(let i=1n;i<=25n;i++){
  const E=1000n, eps=10n*i; // ε=i/100, eta=ε/10=i/1000
  const eta=i;
  const D=16n*E, th=8n*E-4n*eta, k=eta;
  const q=(16n*E+eta-1n)/eta;
  const rD=q+1n;
  let dNum=(th-k)*q,dDen=D*rD;
  const sNum=E/2n-eps,sDen=E;
  if(dNum*sDen<=sNum*dDen)throw Error("simple Cauchy no reserve");
  checks++;
  // δ_high=r(θ−s), exponent (s−δ−δ_high)/2 < − ε/2
  const dhNum=(th-sNum*(D/sDen))*q, dhDen=dDen;
  if((sNum*dDen-sDen*(dNum+dhNum))*E>=-eps*dDen*sDen)throw Error("sharp exponent not <−ε/2");
  checks++;
}
console.log(JSON.stringify({passed:true,exact_rational_parameter_checks:checks,note:"Symbolic proof supports all 0<epsilon<1/2 (with trivial larger epsilon adjustment); grid is finite arithmetic only.",lean_run:false},null,2));
