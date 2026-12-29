// A19 exact finite checks: only arithmetic identities, no GRH/Lean verification.
let tests=0;function chk(p,s){if(!p)throw Error(s);++tests}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function mu(n){let s=1;for(let d=2;d*d<=n;d++)if(n%d===0){n/=d;s=-s;if(n%d===0)return 0;}if(n>1)s=-s;return s}
for(let N=4;N<=120;N+=2){
  let phi=0;for(let j=1;j<N;j++)if(gcd(j,N)===1)phi++;
  chk(phi%2===0,'odd-family size integer');
  for(let n=1;n<N/2;n++)if(gcd(n,N)===1)
  for(let j=1;j<N/2;j++)if(gcd(j,N)===1)
    chk(Number(n%N===j%N)-Number((n+j)%N===0)===Number(n===j),'short-unit projection');
  for(let x=1;x<=150;x++){
    let count=0,sum=0;
    for(let n=1;n<=x;n++)if(gcd(n,N)===1)count+=mu(n)**2;
    for(let r=1;r*r<=x;r++)if(gcd(r,N)===1){
      let inner=0;for(let m=1;m*r*r<=x;m++)if(gcd(m,N)===1)inner++;
      sum+=mu(r)*inner;
    }
    chk(count===sum,'coprime-squarefree decomposition');
  }
}
console.log("PASS "+tests+" exact finite identities; no analytic estimate or Lean verification.");
