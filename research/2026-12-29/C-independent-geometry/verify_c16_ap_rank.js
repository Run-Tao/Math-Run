function c16verify(){
let Z=2600,s=Array(Z).fill(0),mu=Array(Z).fill(1),phi=Array.from({length:Z},(_,i)=>i),nr=0,diag=0,cell=0,br=0;
let chk=x=>{if(!x)throw Error("C16 check "+nr);nr++};function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
for(let p=2;p<Z;p++)if(!s[p])for(let n=p;n<Z;n+=p){if(!s[n])s[n]=p;phi[n]-=phi[n]/p}
for(let n=2;n<Z;n++){let p=s[n];mu[n]=n/p%p? -mu[n/p]:0}
for(let N of [160,202,252,406,810])for(let W of [2,4,6,10,12,22,30,42]){
 let J=4,H=J*W;if(N+H>=Z)continue;
 let A=0;for(let a=0;a<W;a++)if(gcd(a,W)===1&&gcd(N-a,W)===1)A++;
 let d0=0;for(let d=1;d<=W;d++)if(W%d===0&&gcd(d,N)===1)d0+=mu[d]/phi[d];
 chk(Math.abs(A/phi[W]-d0)<1e-12);
 let diagSum=0,cellSum=0;
 for(let n=Math.floor(N/3);n<Math.ceil(2*N/3);n++)if(gcd(n,W)===1){
 let g=0;for(let j=1;j<=J;j++){let p=n+j*W;if(s[p]===p)g+=1}diag++;
 diagSum+=(g*phi[W]-H)**2;
 for(let a=0;a<W;a++){let t=n+a+.5,ng=0;
 for(let p=Math.floor(t)+1;p<=Math.floor(t+H);p++)if(p%W==n%W&&s[p]===p)ng++;
 chk(ng===g);cell++;cellSum+=(ng*phi[W]-H)**2;}}
 chk(cellSum===W*diagSum);
 for(let j=1;j<=J;j++){let M=N+j*W;
 for(let m=2;m<M;m++){let p=M-m;if(s[p]!==p||!mu[m])continue;
 let lo=3*m>=N+3*H&&3*m<=2*N-3*H&&s[m]**3>N+H;
 let mid=3*m>=M&&3*m<=2*M&&s[m]**3>M;
 let hi=3*m>=N-3*H&&3*m<=2*N+3*H&&s[m]**3>N;
 chk((!lo||mid)&&(!mid||hi));br++;}}}
 return{checks:nr,diagonalSites:diag,unitCellChecks:cell,rankBrackets:br,scope:"finite exact diagonal cells, local Euler factors and moving-window inclusions only"};
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c16verify(),null,2));