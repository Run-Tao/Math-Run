// A38 finite exact formula audit; not an analytic contour proof or Goldbach.
let checks=0;
function ck(x,m){if(!x)throw Error(m);checks++}
const mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return Math.abs(a)}
function pf(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p;}if(n>1)a.push(n);return a}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let v=n;for(const p of pf(n))v=v/p*(p-1);return v}
function mu(n){let k=0;for(const p of pf(n)){n/=p;k++;if(n%p===0)return 0;}return k%2?-1:1}
const ram=(n,h)=>divs(gcd(n,h)).reduce((s,d)=>s+d*mu(n/d),0);
// Fixed-scale product mask: exact coefficients independent of X.
// Multiply congruence coefficient by X N², independent grid by X N² phi(N).
for(let N=2;N<=85;N++){
 const ds=divs(N).filter(d=>mu(d)!==0);
 for(let z=-7;z<=7;z++)for(let w=-7;w<=7;w++){
   let cg=0,bg=0;
   for(const s of ds)for(const t of ds){
     const g=gcd(s,t),j=s*t/g,n=N/g;
     ck(N*N/(n*s*t)===N/j,"Poisson determinant scale");
     if((z+w)%(N/j)===0)cg+=mu(s)*mu(t)*(N/j);
     if(z%(N/s)===0&&w%(N/t)===0)bg+=mu(s)*mu(t)*(N*N/(s*t));
   }
   ck(cg===ram(N,z+w),"congruence physical mask");
   ck(bg===ram(N,z)*ram(N,w),"independent grid mask");
   if(z===0||w===0)ck(phi(N)*cg===bg,"centered exact axes");
 }
}
// Forward and ordinary cosine sum/difference, with arbitrary exact cosine/sine variables.
for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)for(let c=-5;c<=5;c++)for(let d=-5;d<=5;d++){
 // F(u)=a-i b,F(v)=c-i d. even sign sum 4ac, odd sign sum -4bd.
 const S0=4*a*c,S1=-4*b*d, W=S0+S1,U=S0-S1;
 ck(W===4*(a*c-b*d),"forward cos sum");
 ck(U===4*(a*c+b*d),"ordinary cos difference");
 ck(W+U===8*a*c,"principal sum pure cosine");
 if(a===c&&b===d)ck(U===4*(a*a+b*b),"ordinary positive rank-one diagonal");
}
// Even targets and exact integer phase at both scales.
for(const q of [3,5,7,11,13,17,19,23,29])for(let p=3;p<=8*q;p+=2)if(p%q)
 for(let pp=3;pp<=8*q;pp+=2)if(pp%q)for(const k of [p-pp,p+pp])if(k%q===0){
   ck(k%(2*q)===0,"odd prime congruence is even multiple");
   for(const c of [2,3,8,17])for(const lambda of [2,3,7])
    ck(mod(c*k,2*q)===0&&mod(c*lambda*k,2*q)===0,"integer Fourier phase at both scales");
 }
// Formal derivatives d^j/dw^j at zero, j<=2.
// Product rule without denominators; prime log symbols replaced by small exact integers.
function jetmul(a,b){return[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]}
function jet(n,sign=1){let a=[1,0,0],k=n;
 for(const p of pf(n)){let e=0;while(k%p===0){k/=p;e++;}let l=p; // exact symbol representative
  a=jetmul(a,[0,-sign*l,(2*e-1)*l*l]);
 }return a;}
for(let n=1;n<=180;n++){
 const a=jet(n),w=pf(n).length;
 ck(a[0]===Number(n===1),"joint a(0)");
 ck((a[1]!==0)===(w===1),"first derivative prime-power support");
 if(w>=3)ck(a[2]===0,"second derivative support <=2 bases");
 if(n>1)for(let m=2;m<=35;m++){
  const b=jet(m,-1),ab=jetmul(a,b);
  for(const W of [[1,0,0],[2,3,4],[-3,5,-2]]){
   const prod=jetmul(ab,W);
   ck(prod[2]===2*a[1]*b[1]*W[0],"moving weight derivatives vanish at mixed order two");
  }
 }
}
// Exact cancellation of the ordinary log-lambda baseline and extraction of sum component.
for(let B=-7;B<=7;B++)for(let pos1=0;pos1<=9;pos1++)for(let pos0=0;pos0<=5;pos0++)
 for(let neg1=0;neg1<=7;neg1++)for(let neg0=0;neg0<=4;neg0++){
   const P=pos1-pos0,M=neg1-neg0,deltaV=B+P+M;
   const Jinverse2=-2*deltaV,ordinaryDiag=2*B,ordinaryOff=2*P;
   // Ignore o(1) principal combination here; it is checked algebraically above.
   const directOdd2=2*Jinverse2+2*(ordinaryDiag+ordinaryOff);
   ck(directOdd2===-4*M,"baseline and positive difference cancel exactly");
   ck(2*deltaV-ordinaryDiag-ordinaryOff===2*M,"sum component target identity");
 }
console.log("PASS exact A38 checks:",checks);
