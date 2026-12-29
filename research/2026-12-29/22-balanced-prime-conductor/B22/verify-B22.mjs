// B22 finite exact tests (only algebra, not analytic estimates)
function assert(v){if(!v)throw Error('assert')}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function mu(n){let k=0;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;k++;if(n%p===0)return 0}if(n>1)k++;return k%2?-1:1}
const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
let marker=0,logMarker=0,split=0,rSquared=0,local=0,residue=0,degenerate=0,divisorBound=0
for(let N of [30030,510510,31000,70000]) {
 let R=Math.floor(Math.sqrt(N)/4),J=N/R,rs=[]
 for(let r=R+1;r<=2*R;r++)if(prime(r)&&gcd(r,N)===1)rs.push(r)
 for(let P=Math.ceil(N/3);P<=Math.floor(2*N/3);P++){
  let a0=0,a1=0,m0=0,m1=0
  for(let r of rs)if(P%r===0){
    a0++;a1+=Math.log(r/R)
    const j=P/r
    if(j%r===0){assert(mu(P)===0);rSquared++}
    else{assert(mu(P)===-mu(j));m0+=mu(j);m1+=mu(j)*Math.log(j/J)}
    const delta=Math.log(j/J)-(Math.log(P/N)-Math.log(r/R))
    assert(Math.abs(delta)<1e-12);split++
  }
  assert(m0===-mu(P)*a0);marker++
  assert(Math.abs(m1+mu(P)*(Math.log(P/N)*a0-a1))<1e-12);logMarker++
  if(R**3>N){assert(a0<=2);divisorBound++}
 }
 for(let r of rs){
   for(let p=2;p<=37;p++)if(prime(p)&&p!==r){
    let forbidden=0,combined=0
    for(let j=0;j<p;j++){
     if((N-r*j)%p===0)forbidden++
     if(j===0||(N-r*j)%p===0)combined++
    }
    assert(forbidden===1);local++
    assert(combined===(N%p===0?1:2));if(N%p===0)degenerate++
   }
   for(let e=1;e<=20;e++)if(gcd(e,r*N)===1){
    let count=0;for(let j=0;j<e;j++)if((N-r*j)%e===0){assert(gcd(j,e)===1);count++}
    assert(count===1);residue++
   }
 }
}
console.log(JSON.stringify({status:'pass',marker,logMarker,split,rSquared,local,degenerate,residue,divisorBound},null,2))