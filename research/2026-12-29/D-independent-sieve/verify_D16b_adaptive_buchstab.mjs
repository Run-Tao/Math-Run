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
const result={U26:cert(260000n),U262:cert(262000n),U264:cert(264000n),U2644:cert(264400n)};
console.log(result);
// Golden scale 10^20: {"U26":["394875302202168426238","344646463708106643020","50228838494061783218","11283073028554200331","5096546379844981894","9495722867512323539"],"U262":["394875302202168426238","351086114558978482563","43789187643189943675","10655626090935118079","1166683279449471359","5321223415987351332"],"U264":["394875302202168426238","357530953335473978331","37344348866694447907","10047808617722520343","-2846885604195633465","1070671546396540531"],"U2644":["394875302202168426238","358820617531848403924","36054684670320022314","9928582723710727105","-3659646224522886106","211425739956386555"]}
