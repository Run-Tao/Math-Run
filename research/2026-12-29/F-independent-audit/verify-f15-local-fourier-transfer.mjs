// Node >=18; exact algebra and indexing only. The analytic local restriction bound is not inferred from tests.
let residue=0,sift=0,dual=0;
const ps=[2,3,5,7,11,13];
function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
const lprod=ps.reduce((a,b)=>a*b,1);
for(let N=20;N<=180;N+=2){
 const good=ps.filter(p=>N%p!==0);let c=0;
 for(let u=1;u<=lprod;u++)if(gcd(u,lprod)===1&&gcd(N-u,lprod)===1)c++;
 const k=ps.reduce((t,p)=>t*(p-(N%p===0?1:2)),1);
 if(k!==c)throw Error("local density");residue++;
 for(let d=0;d<1<<good.length;d++){
  const r=[...good.keys()].filter(i=>d>>i&1).length;let term=1,sum=1;
  for(let m=1;m<=good.length+1;m++){
   term=term*(r-m+1)/m;sum+=m%2?-term:term;
   if(m%2?(sum>(r===0?1:0)):(sum<(r===0?1:0)))throw Error("Bonferroni");
   sift++;
  }
 }
}
// The Fourier integral is precisely the constant Laurent coefficient, with no cyclic wrap.
const F=Array.from({length:129},(_,i)=>(i*13%11)-5),
 B=Array.from({length:170},(_,i)=>(i<150?(i*3%7)-2:0));
for(const n of [0,7,39,178,240])for(const H of [1,8,31,59,90]){
 const z=j=>j>=n&&j<n+H?(j*5%13)-6:0;
 let phys=0,spec=0;
 for(let M=n;M<n+H;M++)for(let i=0;i<F.length;i++){
  const j=M-i;if(j>=0&&j<B.length)phys+=z(M)*F[i]*B[j];
 }
 for(let i=0;i<F.length;i++)for(let j=0;j<B.length;j++)spec+=F[i]*B[j]*z(i+j);
 if(phys!==spec)throw Error("dual");dual++;
}
const receipt={crt_cases:residue,bonferroni_checks:sift,finite_exact_window_dualities:dual};console.log(JSON.stringify(receipt));
