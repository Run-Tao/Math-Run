// Exact rational inequalities used for the B44 two wedges.
// π>3.1415 implies m=4/π<637/500.
// ln4<1.4, ln2>.69, ln(5/2)<.917, ln(9/5)>.587.
function compare(num,den,bnum,bden){if(BigInt(num)*BigInt(bden)>=BigInt(bnum)*BigInt(den))throw Error("incorrect claimed bound")}
const M=637/500;
// use integer exact rational exponent bounds (log inequalities elementary, see proof).
// coarse low -.5+.1*1.4 = -.36
let checked=0;compare(-36,100,-35,100);checked++;
// coarse high 3-8*.69=-2.52
compare(300-8*69,100,-250,100);checked++;
// sharp low (2/5)*(637/500)-1+(1/2)*.917
// denominator 10000
compare(2*637*4-10000+4585,10000,-300,10000);checked++;
// sharp high (9/5)*(637/500)-1-(23/10)*.587
// denominator 10000
compare(9*637*4-10000-23*587,10000,-500,10000);checked++;
console.log(JSON.stringify({passed:true,exact_exponent_checks:checked,analytic_upper:{coarse_low:-.5+.1*1.4,coarse_high:3-8*.69,sharp_low:.4*M-1+.5*.917,sharp_high:1.8*M-1-2.3*.587},note:"Elementary log bounds are analytic inputs, not established by finite JS.",lean_run:false},null,2));
