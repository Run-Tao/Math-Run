// Independent cert. Integers on output scaled by 10^20. All quantity bounds rounded outward.
const Q=10n**20n;const ceil=(a,b)=>(a+b-1n)/b; function logIv(a,b){let z=(a-b)*Q/(a+b),zu=ceil((a-b)*Q,a+b);let z2=z*z/Q,zu2=ceil(zu*zu,Q),l=0n,h=0n;for(let k=0n;k<180n;k++){l+=2n*z/(2n*k+1n);h+=ceil(2n*zu,2n*k+1n);z=z*z2/Q;zu=ceil(zu*zu2,Q)}h+=ceil(2n*zu*Q,(Q-zu2)*361n);return [l,h]}

// Exponents in millionths, except mu3 which uses grid denomin. 600000, divisible by 3.
const m=1000000n, m3=600000n, z0=210000n, h0=551000n;
function cert(u){const init=2n*m*logIv(h0-z0,z0)[0]/h0;let loss=0n,mu=0n;
for(let a=z0;a<u;a+=10n){const b=a+10n,h=b>253000n?499000n:(551000n<889000n-3n*b/2n?551000n:889000n-3n*b/2n);
 if(b<=253000n && (h<=2n*b || h-300n<=0n))throw "prefix";
 loss+=ceil(2n*m*(b-a)*Q,a*(h-b));}
let j0=u*m3/m;if(u*m3!==j0*m)throw "grid";
for(let j=j0;j<m3/3n;j++)mu+=ceil(m3*logIv(m3-2n*j,j)[1],j*(m3-j));
return [init,loss,init-loss,mu,init-loss-4n*mu,init-loss-ceil(1000n*mu,277n)].map(String);}
const result={U251:cert(251000n),U254:cert(254000n),U255:cert(255000n),U2553:cert(255300n)};
console.log(result);
// Golden (scale 10^20; initial lower, cumulative loss upper, raw lower, mu3 upper, net(cap4), net(cap1000/277)).
// {"U251":["175961868082050130453","115922343395325603780","60039524686724526673","14355313836683497925","2618269339990534973","8215287009166772431"],"U254":["175961868082050130453","125265280288124260600","50696587793925869853","13285329324257731720","-2444729503105057027","2735110089024311297"],"U255":["175961868082050130453","128479542790303569249","47482325291746561204","12938966294191738407","-4273539885020392424","771255637624761900"],"U2553":["175961868082050130453","129443927655129883365","46517940426920247088","12836053136914235990","-4826272120736696872","178398416399539542"]}