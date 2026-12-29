// Run with node verify-f18-richert-rank-five.mjs. All proof quantities are exact integers or rationals.
const M=20000,Q=10n**16n, H=7, P=(n,d=1)=>[BigInt(n),BigInt(d)],
 N=([n,d])=>[-n,d], add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=(a,b)=>add(a,N(b)),
 mul=([a,b],[c,d])=>[a*c,b*d], div=([a,b],[c,d])=>[a*d,b*c],lt=([a,b],[c,d])=>a*d<b*c,
 min=(a,b)=>lt(a,b)?a:b,ceil=(n,d)=>(n+d-1n)/d,up=([a,b])=>ceil(Q*a,b),
 ok=b=>{if(!b)throw Error("proof comparison failed");};
const A=5400,B=5440,G=740,S=4700,D=10600, VC=D-A, LO=M-B, HI=M-A,LA=M/2-B-20;
const U=P(1),D0=sub(P(H),P(HI,S)); // H - (1-a)/sigma >0
let pen=0n; // upper rectangles for the entire g(v) marker cost, normalized by D0
for(let j=G;j<S;j++){
 const su=LA-j-1; // s_lower=(lambda-v_right)/gamma
 let Fcap=P(2284,1000),F=Fcap;
 if(su>=G){if(su<=3*G)F=min(Fcap,P(2*G,su));
 else if(su<4*G)F=min(P(2,3),P(23*G,10*su));
 else F=P(575,1000);}
 const cell=div(mul(F,P(S-j,S*j)),D0); // integral of (1-v/sigma)/v over width 1/M
 pen+=up(cell);
}
function density(V,kmax){
 let lo=Array(HI+1).fill(Q),hi=Array(HI+1).fill(Q),d=[];
 const at=(arr,j)=>j<0?0n:arr[j];
 for(let k=1;k<=kmax;k++){
  const dn=at(hi,HI-G)-at(lo,LO-V); d.push(P((dn>0n?dn:0n)*BigInt(M),Q*BigInt(LO)));
  let low=Array(HI+1).fill(0n),high=Array(HI+1).fill(0n);
  for(let j=k*G+1;j<=HI;j++){
   let un=at(hi,j-G)-at(lo,j-1-V),ln=at(lo,j-1-G)-at(hi,j-V);
   high[j]=high[j-1]+ceil(un>0n?un:0n,BigInt(j-1));
   low[j]=low[j-1]+(ln>0n?ln:0n)/BigInt(j);
  }
  lo=low;hi=high;
 }return d;
}
const capped=density(VC,4),any=density(M,6);let bad=[];
for(let h=1;h<H;h++){
 const den=(h===1||h>=5)?any[h-1]:capped[h-1], w=min(U,div(P(H-h),D0));
 bad.push(up(mul(mul(P(4*G,M),den),w)));
}
const badQ=bad.reduce((x,y)=>x+y),net=549n*Q/1000n-pen-badQ;
ok(net*1000n>16n*Q);
const receipt={grid:M,scale:Q.toString(),parameters:{r:"[.270,.272]",gamma:".037",sigma:".235",rq:">.530",H:7},penalty_upper:pen.toString(),bad_upper_by_other_rank:bad.map(x=>x.toString()),net_lower:net.toString(),net_denominator:Q.toString(),true_total_rank_range:[3,5]};console.log(JSON.stringify(receipt));