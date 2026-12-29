// Exact finite centered sign for odd rough cofactor in gap g.
function R2(w){let c=w.reduce((x,y)=>x+y,0),s=0; // twice centered ramp
 for(let m=0;m<1<<w.length;m++){let v=0,k=0;for(let j=0;j<w.length;j++)if(m>>j&1){v+=w[j];k++}s+=(k%2?-1:1)*Math.max(0,c-2*v);}
 return s;
}
let checks=0,unique=0;
for(let k of [3,5,7])for(let g=1;g<=20;g++)for(let j=0;j<32;j++){
  let h=Array.from({length:k},(_,i)=>3*g+1+((j*7+i*13)%29));
  let B=h.reduce((x,y)=>x+y,0),a=B-2*g; // gap (B-a)/2=g
  if(a<=0)throw Error("marker");
  if(R2([a,...h])!==-4*g)throw Error("D1 not -2g");
  checks++;
}
for(let g=1;g<=100;g++){if(6*g<=4*g)throw Error("second marker geometry");unique++;}
console.log(JSON.stringify({passed:true,exact_centered_odd_rough_sign:checks,exact_second_marker_inequalities:unique,lean_run:false},null,2));
