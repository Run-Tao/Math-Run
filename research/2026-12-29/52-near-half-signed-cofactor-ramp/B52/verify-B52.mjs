// Exact centered decomposition including prime cofactor on synthetic integer logs.
function F(t,w){ // inputs integer cutoff t; twice? use scaled integer logs
 let s=0;for(let m=0;m<1<<w.length;m++){let x=0,k=0;for(let j=0;j<w.length;j++)if(m>>j&1){x+=w[j];k++}s+=(k%2?-1:1)*Math.max(0,t-x)}
 return s
}
let checks=0,ddup=0;
for(let k=1;k<=8;k++)for(let g=1;g<=16;g++)for(let j=0;j<16;j++){
  let h=Array.from({length:k},(_,i)=>8*g+1+((i*13+j*7)%31));
  let B=h.reduce((a,b)=>a+b,0),p=B-2*g,c=B-g;
  if(p<=0||2*c!==p+B)throw Error("geometry");
  let R=F(c,[p,...h]),mu=k%2?-1:1;
  let rhs=(mu-1)*F(g,h)+(k===1?B:0);
  if(R!==rhs)throw Error("cofactor identity");
  checks++;
}
for(let g=1;g<=50;g++)for(let j=0;j<20;j++){
  let w=[2*g+j+1,3*g+j+2],p1=100*g+100,p2=p1+j;
  if(F(g,[p2,...w])!==F(g,w))throw Error("large marker invisible below gap");
  ddup++;
}
console.log(JSON.stringify({passed:true,exact_centered_cofactor_including_prime_identity:checks,exact_duplicate_marker_small_ramp_identity:ddup,lean_run:false},null,2));
