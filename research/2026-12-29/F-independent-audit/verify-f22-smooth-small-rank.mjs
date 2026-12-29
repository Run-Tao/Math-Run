// Node.js. Directed BigInt tables and rational bounds throughout.
const M=100000,Q=10n**16n,loT=55990,hiT=56000,G=1700,V=49900,ceil=(a,b)=>(a+b-1n)/b;
const F=(a,b=1)=>[BigInt(a),BigInt(b)],add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=([a,b],[c,d])=>[a*d-b*c,b*d],mul=([a,b],[c,d])=>[a*c,b*d],div=([a,b],[c,d])=>[a*d,b*c],pow=([a,b],e)=>[a**BigInt(e),b**BigInt(e)],lt=([a,b],[c,d])=>a*d<c*b,down=([a,b])=>Q*a/b;
function atanhbounds(z,m){let b=F(0);for(let i=1;i<m;i+=2)b=add(b,mul(F(2,i),pow(z,i)));return[b,add(b,div(mul(F(2,m),pow(z,m)),sub(F(1),pow(z,2))))];}
const l2=atanhbounds(F(1,3),17)[1];let Harm=0n;for(let i=1n;i<=1000n;i++)Harm+=Q/i;
const eulerLower=add(sub(F(Harm,Q),mul(F(10),l2)),F(23,1024));
if(!lt(F(5764,10000),eulerLower))throw Error("Euler lower failed");
let es=F(1),t=F(1);for(let j=1;j<=9;j++){t=div(mul(t,F(5764,10000)),F(j));es=add(es,t);}
if(!lt(F(100000,56199),es))throw Error("c upper failed");
let fact=1n;for(let j=2n;j<=32n;j++)fact*=j;if(fact<=200000n)throw Error("factorial tail");
const l251=atanhbounds(F(151,351),15)[0];const cf=div(mul(F(2),l251),F(351,100));
if(!lt(F(5243,10000),cf))throw Error("sieve lower");
let lo=Array(hiT+1).fill(Q),hi=Array(hiT+1).fill(Q),r=[];
const at=(s,j)=>j<0?0n:s[j];
for(let h=1;h<=5;h++){
 const dl=at(lo,loT-G)-at(hi,hiT-V);r.push(dl>0n?dl*BigInt(M)/BigInt(hiT):0n);
 let l=Array(hiT+1).fill(0n),a=Array(hiT+1).fill(0n);
 for(let j=h*G+1;j<=hiT;j++){
 let low=at(lo,j-1-G)-at(hi,j-V),up=at(hi,j-G)-at(lo,j-1-V);
 l[j]=l[j-1]+(low>0n?low:0n)/BigInt(j);a[j]=a[j-1]+ceil(up>0n?up:0n,BigInt(j-1));
 }lo=l;hi=a;
}
const capped=r.reduce((a,b)=>a+b,0n);
const net=down(sub(F(5243,10000),mul(F(4),sub(F(562,1000),mul(F(G,M),F(capped,Q))))));
if(net*1000n<=4n*Q)throw Error("low-rank smooth net not >.004");
const receipt={grid:M,scale:Q.toString(),density_lower_by_residual_rank:r.map(x=>x.toString()),net_lower:net.toString(),denominator:Q.toString(),smooth:".499",rough:".017",marker:"(.4400,.4401]",true_total_ranks:[3,6]};console.log(JSON.stringify(receipt));