// Independent cert. Integers on output scaled by 10^20. All quantity bounds rounded outward.
const Q=10n**20n;const ceil=(a,b)=>(a+b-1n)/b; function logIv(a,b){let z=(a-b)*Q/(a+b),zu=ceil((a-b)*Q,a+b);let z2=z*z/Q,zu2=ceil(zu*zu,Q),l=0n,h=0n;for(let k=0n;k<180n;k++){l+=2n*z/(2n*k+1n);h+=ceil(2n*zu,2n*k+1n);z=z*z2/Q;zu=ceil(zu*zu2,Q)}h+=ceil(2n*zu*Q,(Q-zu2)*361n);return [l,h]}
function cert(u,h){let m=60000n,Q4=0n,F=2n*m*logIv(h-u,u)[0]/h,T=0n;for(let j=u;j<m/3n;j++)T+=ceil(m*logIv(m-2n*j,j)[1],j*(m-j));let C4=ceil(Q*m*(m-4n*u)**3n,144n*u**3n*(m-3n*u));return [F,T,C4,F-4n*(T+C4)].map(String)};
console.log({U21:cert(12600n,32880n),U23:cert(13800n,32520n),U237:cert(14220n,31920n)});
