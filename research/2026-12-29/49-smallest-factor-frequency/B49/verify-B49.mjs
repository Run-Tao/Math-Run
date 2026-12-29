// Exact rational exponent margins from 4/pi < 637/500 (B43).
// small-min tail exponent m−13/10
let smallNum=637n-650n,smallDen=500n;
if(smallNum*100n>=-2n*smallDen)throw Error("small min exponent");
// large-min tail exponent 3m/4−1
let largeNum=3n*637n-2000n,largeDen=2000n;
if(largeNum*100n>=-4n*largeDen)throw Error("large min exponent");
console.log(JSON.stringify({passed:true,exact_exponent_checks:2,small_min_upper:Number(smallNum)/Number(smallDen),large_min_upper:Number(largeNum)/Number(largeDen),lean_run:false},null,2));
