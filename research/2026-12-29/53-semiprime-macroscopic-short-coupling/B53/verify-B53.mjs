// B53 independent finite certificates; scaled angles 10^6. Analytic proof separate.
const A=1000000n, pos=x=>x>0n?x:0n, lim1=2000n,lim2=4000n;
function F(a,t){let s=0n;for(let m=0;m<(1<<a.length);m++){let v=0n,k=0;for(let j=0;j<a.length;j++)if(m>>j&1){v+=a[j];k++}s+=(k%2?-1n:1n)*pos(t-v)}return s}
function H(a){return F(a,lim1)-F(a,lim2)}
function chk(x){if(!x)throw Error("fail")}
let q=0;for(let p=1;p<=9000;p+=7){let a=[BigInt(p),261000n,700000n];chk(H(a)<=0n);q++}
let semis=0;for(let p=260000;p<=495000;p+=137){let a=[BigInt(p),A-BigInt(p)];chk(H(a)===-2000n);semis++}
let positive=0;for(let i=1;i<=4000;i+=61)for(let j=1;j<=4000;j+=67){let a=[BigInt(i),BigInt(j),300000n,A-BigInt(i+j)-300000n];if(H(a)>0n){chk(a.filter(x=>x<=lim2).length>=2);positive++}}
chk(140n**8n*69n**7n>101n**8n*100n**7n);
chk(139n**8n*69n**7n*250n**8n>251n**8n*100n**15n);
chk(2n**100n>10n**30n);
chk(3n**34n<2n*10n**16n);
 // log(101/99) <= 1/50 + 2/(3*10^6)/(1-1/10^4).
let lnN=1n*(3n*1000000n*9999n)+50n*2n*10000n,lnD=50n*3n*1000000n*9999n;
chk(1000n*lnN*100000n<7221n*277n*lnD/1n);
chk(495n+4n<500n);
console.log(JSON.stringify({passed:true,pointwise_le_one_small:q,semiprime_negative_identity:semis,positive_two_small_examples:positive,near_square_cap:"<.07221",r0:">1.01",r1:">1.004",finite_checks_only:true,lean_run:false},null,2));