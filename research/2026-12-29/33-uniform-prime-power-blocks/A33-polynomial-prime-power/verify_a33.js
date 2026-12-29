// A33 finite exact prime-power and conductor algebra, not analytic/Lean proof.
let count=0;
function ck(x,m){if(!x)throw Error(m);count++}
const gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return Math.abs(a)};
const mod=(a,n)=>((a%n)+n)%n;
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
function phi(n){let t=n,k=n;for(let p=2;p*p<=k;p++)if(k%p===0){t=t/p*(p-1);while(k%p===0)k/=p;}if(k>1)t=t/k*(k-1);return t}
function phiBigPrimePower(p,a){const P=BigInt(p);return a===0?1n:((P-1n)*P**BigInt(a-1))}
function chars(n){
 const U=Array.from({length:n},(_,a)=>a).filter(a=>gcd(a,n)===1),ph=U.length;
 let H=[1],cs=[new Map([[1,0]])];
 for(const u of U)if(!H.includes(u)){
  let pw=[1],uK=u,k=1;while(!H.includes(uK)){pw.push(uK);uK=uK*u%n;k++}
  const next=[];
  for(const c of cs)for(let e=0;e<ph;e++)if(k*e%ph===c.get(uK)){
   const a=new Map();for(let j=0;j<k;j++)for(const v of H)a.set(v*pw[j]%n,(c.get(v)+j*e)%ph);next.push(a);
  }
  H=[...next[0].keys()];cs=next;
 }
 ck(cs.length===ph,"character count");
 return[U,cs,ph];
}
function primitiveAt(c,U,d){return !U.filter(u=>mod(u,d)===mod(1,d)).every(u=>c.get(u)===0)}
function trim(a){while(a.length>1&&a[a.length-1]===0n)a.pop();return a}
function pdiv(a,b){a=trim(a.slice());let d=b.length-1,q=Array(Math.max(1,a.length-d)).fill(0n);
 while(a.length-1>=d&&!(a.length===1&&a[0]===0n)){
  let k=a.length-1-d,c=a[a.length-1];ck(b[d]===1n,"monic");q[k]=c;
  for(let j=0;j<=d;j++)a[k+j]-=c*b[j];trim(a);
 }return[trim(q),trim(a)]}
const CY=new Map([[1,[-1n,1n]]]);
function cyclo(n){if(CY.has(n))return CY.get(n);let a=Array(n+1).fill(0n);a[0]=-1n;a[n]=1n;
 for(const d of divs(n))if(d<n){const[q,r]=pdiv(a,cyclo(d));ck(r.length===1&&r[0]===0n,"cyclotomic exact division");a=q;}
 CY.set(n,a);return a;
}
function zeroAtPrimitiveRoot(a,L,msg){const[,r]=pdiv(a,cyclo(L));ck(r.length===1&&r[0]===0n,msg)}
// Exact finite conductor distribution and expected logarithmic power difference.
for(const p of [2,3,5,7,11,13,17,19,23,29])for(let a=1;a<=22;a++){
 const f=phiBigPrimePower(p,a),W=[1n];
 for(let b=1;b<=a;b++)W.push(phiBigPrimePower(p,b)-phiBigPrimePower(p,b-1));
 ck(W.reduce((s,c)=>s+c,0n)===f,"primitive counts telescope");
 const logIndex=W.reduce((s,c,b)=>s+BigInt(a-b)*c,0n);
 ck(logIndex*BigInt(p-1)===f,"exact conductor log moment");
 let tail=0n;
 for(let b=0;b<=a;b++){
  tail+=W[b];ck(tail===phiBigPrimePower(p,b),"low strata exact mass");
 }
 for(let b0=1;b0<=a;b0++)
  ck(W.slice(0,b0).reduce((s,c)=>s+c,0n)===phiBigPrimePower(p,b0-1),"discarded group weight");
 ck(phiBigPrimePower(p,1)-W[1]===1n,"b=1 principal coefficient difference");
}
// Halfblock congruence for d=p^(b-1)>2, all unit z modulo p.
for(const p of [2,3,5,7,11,13])for(let b=2;b<=5;b++){
 const d=p**(b-1),q=d*p;if(d<=2||d>1000)continue;
 for(let j=0;j<8;j++){
  let U=[];for(let z=Math.max(1,Math.ceil(j*d/2));2*z<(j+1)*d;z++)if(z%p!==0)U.push(z);
  for(const z of U)for(const w of U){
   ck((mod(z-w,d)===0)===(z===w),"lower positive diagonal");
   ck((mod(z-w,q)===0)===(z===w),"upper positive diagonal");
   ck(mod(z+w,d)!==0&&mod(z+w,q)!==0,"both negative congruences absent");
  }
  if(p===2)ck(d/2%2===0,"2-power half endpoint nonunit");
 }
}
// Verify the primitive parity projector exactly in cyclotomic ring on small actual groups.
for(const p of [2,3,5,7])for(let b=2;b<=4;b++){
 const q=p**b,d=q/p;if(d<=2||q>49)continue;
 const[U,cs,ph]=chars(q),pr=cs.filter(c=>primitiveAt(c,U,d)),num=ph-phi(d);
 ck(pr.length===num,"primitive count");
 for(let e=0;e<2;e++){
   const P=pr.filter(c=>c.get(q-1)===e*ph/2);
   ck(P.length===num/2,"primitive parity count");
   for(const z of U)for(const w of U){
     const target=(ph*(Number(z===w)+(e?-1:1)*Number(mod(z+w,q)===0))
                 -phi(d)*(Number(mod(z-w,d)===0)+(e?-1:1)*Number(mod(z+w,d)===0)))/2;
     const poly=Array(ph).fill(0n);
     for(const c of P)poly[mod(c.get(z)-c.get(w),ph)]++;
     poly[0]-=BigInt(target);zeroAtPrimitiveRoot(poly,ph,"primitive parity subtraction");
   }
 }
}
// Verify the actual Gauss lift on induced primitive characters by exact exponents
// in Z[x]/Phi_L and primitive nonunit vanishing.
for(const p of [2,3,5])for(let a=1;a<=4;a++){
 const Q=p**a;if(Q>81)continue;
 for(let b=1;b<=a;b++){
  const q=p**b,R=p**(a-b),[U,cs,ph]=chars(q),pr=cs.filter(c=>primitiveAt(c,U,q/p));
  const L=Q*ph/gcd(Q,ph);
  for(const c of pr)for(let M=0;M<Q;M++){
   const poly=Array(L).fill(0n);
   for(let x=1;x<=Q;x++)if(x%p!==0)
      poly[mod((L/Q)*M*x-(L/ph)*c.get(x%q),L)]++;
   if(M%R===0){
    for(const x of U)poly[mod((L/q)*(M/R)*x-(L/ph)*c.get(x),L)]-=BigInt(R);
   }
   zeroAtPrimitiveRoot(poly,L,"imprimitive Gauss lift");
   if(M%R!==0||M/R%p===0){
    const raw=Array(L).fill(0n);
    for(let x=1;x<=Q;x++)if(x%p!==0)raw[mod((L/Q)*M*x-(L/ph)*c.get(x%q),L)]++;
    zeroAtPrimitiveRoot(raw,L,"zero off exact multiplier valuation");
   }
  }
 }
}
// CRT cofactor simplification M*Q^-1 = M0*(p^b)^-1 mod m when M=p^(a-b)M0.
function inv(a,n){for(let x=1;x<n;x++)if(a*x%n===1)return x;throw Error("nonunit")}
for(const p of [2,3,5,7])for(let a=1;a<=5;a++)for(let b=1;b<=a;b++)
 for(let m=2;m<=38;m++)if(m%p!==0){
  const Q=p**a,q=p**b,R=p**(a-b),u=inv(Q,m),v=inv(q,m);
  for(let M=0;M<=m;M++)ck(mod(R*M*u,m)===mod(M*v,m),"CRT lifted cofactor phase");
 }
console.log("PASS exact A33 checks:",count);
