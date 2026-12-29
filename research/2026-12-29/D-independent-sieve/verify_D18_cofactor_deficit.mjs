// Independent cert. Integers on output scaled by 10^20. All quantity bounds rounded outward.
const Q=10n**20n;const ceil=(a,b)=>(a+b-1n)/b; function logIv(a,b){let z=(a-b)*Q/(a+b),zu=ceil((a-b)*Q,a+b);let z2=z*z/Q,zu2=ceil(zu*zu,Q),l=0n,h=0n;for(let k=0n;k<180n;k++){l+=2n*z/(2n*k+1n);h+=ceil(2n*zu,2n*k+1n);z=z*z2/Q;zu=ceil(zu*zu2,Q)}h+=ceil(2n*zu*Q,(Q-zu2)*361n);return [l,h]}

// Exponents in millionths, except mu3 which uses grid denomin. 600000, divisible by 3.
const m=1000000n, m3=600000n, z0=139000n, h0=554000n;
function cert(u){const init=2n*m*logIv(h0-z0,z0)[0]/h0;let loss=0n,mu=0n;
for(let a=z0;a<u;a+=10n){const b=a+10n,h=b>253000n?499000n:[b+3n*a,499400n+a/2n,889000n-3n*b/2n].reduce((x,y)=>x<y?x:y);
 if(b<=253000n){const H=h+350n,B=b+150n;
 if(h<=2n*b||2n*H-m>=a||h-b>3n*a)throw "prefix";
 // |a_shift|<x^(1+epsilon) and epsilon=10^-8; extra room .00001 for spectral t*epsilon. 
 if(7n*m+32n*(2n*H+3n*B)>=32n*1999000n || 78n*H+68n*B>=32n*1920000n || H>600000n || h+2n*b>=3n*450000n)throw "size";
 }
 loss+=ceil(2n*m*(b-a)*Q,a*(h-b));}
let j0=u*m3/m;if(u*m3!==j0*m)throw "grid";
for(let j=j0;j<m3/3n;j++)mu+=ceil(m3*logIv(m3-2n*j,j)[1],j*(m3-j));
return [init,loss,init-loss,mu,init-loss-4n*mu,init-loss-ceil(1000n*mu,277n)].map(String);}

const [i,loss,raw,T]=cert(210000n).map(BigInt),u=210000n;
const c4=ceil(Q*m*(m-4n*u)**3n,144n*u**3n*(m-3n*u)),mass=raw-ceil(1000n*(T+c4),277n);
let deficit=0n, deficit4=0n;const teeth=1000n;  // t ranges from .001 to .100 in thousandths
for(let j=1n;j<=100n;j++){const t=j<10n?10n:j;
 const width=logIv(500n+t,500n-t)[1]; // log((.5+t)/(.5-t))
 const m1=mass-ceil(1000n*width,277n),m4=mass-4n*width;
 if(m1>0n)deficit+=m1/teeth;if(m4>0n)deficit4+=m4/teeth;}
const result=[i,loss,raw,T,c4,mass,deficit,deficit4].map(String);console.log(result);
// Actual scaled integer outputs (10^20): ["394875302202168426238","201474921080911278199","193400381121257148039","34120439328838858041","830114208799016056","67225097591878541190","1464090521883002239","1305028260299560894"]