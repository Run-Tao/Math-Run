// Composite Simpson quadrature of synthetic multiplicative Mellin packets.
// logX is used directly, so no floating overflow at extremely large X.
function simpsonWeights(n,a,b){ const h=(b-a)/n; return Array.from({length:n+1},(_,k)=>[a+k*h,h/3*((k===0||k===n)?1:(k%2?4:2))]);}
function run(J,logX,nq=240,nu=240){
 const alpha=0.25,delta=0.1,n=1.5,L=logX+Math.log(alpha*(1-delta));
 const h=Math.log(J)/L,gamma=2*Math.PI/L;
 const K=simpsonWeights(nq,1-delta,1+delta).map(([v,w])=>[v,w*Math.exp(-1/(1-((v-1)/delta)**2))]);
 K[0][1]=K[K.length-1][1]=0;const norm=K.reduce((s,p)=>s+p[1],0);K.forEach(p=>p[1]/=norm);
 function C(u){return K.reduce((sum,[v,w])=>{let t=logX+Math.log(u*v),osc=0;
 for(let j=1;j<=J/2;j++)osc+=Math.cos(j*gamma*t);return sum+w*2*Math.exp(-h*t)*osc;},0);}
 const pts=simpsonWeights(nu,alpha*n,(1-alpha)*n),scale=n*(1-2*alpha);
 let maxAbs=0,minD=1,O=0;
 for(const [u,w] of pts){const a=C(u),b=C(n-u);maxAbs=Math.max(maxAbs,Math.abs(a),Math.abs(b));minD=Math.min(minD,1-Math.abs(a),1-Math.abs(b));O+=w/scale*(1-a*b);}
 let fixedD=0.25;
 function A(u){return K.reduce((s,[v,w])=>s+w*Math.exp(-fixedD*(logX+Math.log(u*v))/logX),0);}
 let single=pts.reduce((s,[u,w])=>s+w/scale*(1-A(u)*A(n-u)),0);
 return {J,logX,d:h*logX,gamma_min:gamma,overlap:O,max_abs_C:maxAbs,min_nonnegative_density:minD,single_real_d025_overlap:single};
}
const results=[];
for(const J of [2,4,8])for(const L of [10,25,50,100,250,1000]){
 const a=run(J,L,240,240),b=run(J,L,480,480);
 results.push({...b,overlap_refine_delta:Math.abs(a.overlap-b.overlap)});
}
// Parity identity exact in numerators with normalized DFT denominator 4.
const C4={C:[-1,5,0,0],sum:4,reflection_product_sum:0,odd_energy_numerator:52,even_nonprincipal_numerator:36,denominator:16};
const annihilator={poly_ascending:[10,-79,-61,231],roots:[[1,3],[-2,7],[5,11]]};
// Recompute product coefficients rather than trusting typed expansion.
let poly=[1];for(const [a,b] of [[3,-1],[7,2],[11,-5]]){let q=Array(poly.length+1).fill(0);for(let j=0;j<poly.length;j++){q[j]+=poly[j]*b;q[j+1]+=poly[j]*a;}poly=q;}
annihilator.poly_ascending=poly;annihilator.scaled_evaluations=annihilator.roots.map(([n,d])=>poly.reduce((s,c,k)=>s+c*n**k*d**(poly.length-1-k),0));
const output={synthetic_results:results,C4_exact:C4,annihilator_exact:annihilator};
console.log(JSON.stringify(output,null,2));
