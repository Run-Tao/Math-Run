// Exact Bonferroni bounds for finite independent CRT densities.
// This checks identities only, not root equidistribution or asymptotic error.
const ps=[2,3,5,7,11,13,17,19,23,29,31,37];
let checks=0,seed=123456789;
function rng(m){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;}
for(let t=0;t<240;t++){
 let s=ps.map(p=>rng(p+1));
 if(t%2===0)s=s.map((a,i)=>Math.min(a,ps[i]-1));
 let c=[1n];
 for(let i=0;i<ps.length;i++){
  const p=BigInt(ps[i]),a=BigInt(s[i]),d=Array(c.length+1).fill(0n);
  for(let j=0;j<c.length;j++){d[j]+=p*c[j];d[j+1]+=a*c[j];}
  c=d;
 }
 let den=ps.reduce((a,p)=>a*BigInt(p),1n),good=ps.reduce((a,p,i)=>a*BigInt(p-s[i]),1n),part=0n;
 for(let j=0;j<c.length;j++){
  part+=(j%2?-1n:1n)*c[j];
  if(j%2?part>good:part<good)throw Error("Bonferroni failure");
  if(j===ps.length&&part!==good)throw Error("full expansion failure");
  checks++;
 }
}
console.log(`PASS ${checks} exact alternating Bonferroni/CRT comparisons.`);