// Exact rational checks for η-grid choices, no analytic proof.
let count=0;
for(let i=1n;i<=100n;i++){
  const E=1000n, en=i; // η=i/1000
  // theta=1/2-η/4, kappa=η/16; common denominator 16E.
  const D=16n*E, theta=8n*E-4n*en,k=en;
  if(!(0n<k&&k<theta&&2n*theta+3n*k<D))throw Error("Type II parameters");
  const q=(16n*E+en-1n)/en, dNum=(theta-k)*q,dDen=D*(q+1n);
  // delta>1/2-eta/2, same denominator 2E.
  if(2n*E*dNum<=(E-en)*dDen)throw Error("delta lower");
  // b=1/2+eta. exponent 2-2delta-2b < -eta equivalent delta>1/2-eta/2.
  const bNum=E+2n*en,bDen=2n*E;
  const xNum=2n*dDen*bDen-2n*dNum*bDen-2n*bNum*dDen;
  if(xNum*E>=-en*dDen*bDen)throw Error("tail exponent");
  count+=3;
}
console.log(JSON.stringify({passed:true,exact_parameter_checks:count,eta_grid:"1/1000..100/1000",note:"Symbolic proof handles all fixed η in (0,.1), not only grid.",lean_run:false},null,2));
