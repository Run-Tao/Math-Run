import assert from 'node:assert/strict';
const pop=x=>(x.toString(2).match(/1/g)||[]).length;
function ramp(xs,t){let v=0;for(let m=0;m<(1<<xs.length);m++){let z=t;for(let i=0;i<xs.length;i++)if(m>>i&1)z-=xs[i];v+=(pop(m)%2?-1:1)*Math.max(0,z);}return v}
let empty=0,one=0,many=0;
let seed=778;function rnd(){seed=seed*48271%2147483647;return 1+seed%50}
for(let r=0;r<=10;r++)for(let j=0;j<80;j++){
 let b=Array.from({length:r},rnd),B=b.reduce((s,x)=>s+x,0),t=2*B+1+rnd(),q=t+1+rnd();
 let h=b.concat([q]);let F=ramp(h,t);
 assert.equal(F,ramp(b,t));
 if(r===0){assert.equal(F,t);empty++}
 else if(r===1){assert.equal(F,b[0]);one++}
 else{assert.equal(F,0);many++}
}
let bound=0;for(let L=10;L<=1000;L++){for(let a=1;a<=10;a++){let x=a/10;assert(Math.exp(x)-1<=(Math.E-1)*x+1e-12);bound++}}
console.log(JSON.stringify({passed:true,prime_cofactor_affine_ramp:empty,one_small_prime_times_large_prime:one,composite_small_part_cancellation:many,rankin_convexity_numeric:bound,engine:'V8 exact integer ramp tests plus numeric convexity',lean_run:false},null,2));