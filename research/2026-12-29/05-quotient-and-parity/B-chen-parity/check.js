/* Independent finite checks; use exact integer sieve and integer Wu weights.
Threshold comparisons use doubles away from exact exponent boundaries;
singular series product truncated for numeric normalisation. */
function sieve(n){let s=new Int32Array(n+1);for(let i=0;i<=n;i++)s[i]=i;for(let i=2;i*i<=n;i++) if(s[i]===i) for(let j=i*i;j<=n;j+=i)if(s[j]===j)s[j]=i;return s;}
function factors(n,s){let a=[];while(n>1){a.push(s[n]);n/=s[n];}return a;}
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return a;}
const k1=100/1149,k2=50/309,s1=1/3,s2=.5-3*k1;
function wSimple(N,fs,k,s){if(!fs.length||Math.log(fs[0])<k*Math.log(N))return 0;let a=fs.filter(p=>Math.log(p)<s*Math.log(N)).length,b=fs.length>=2&&BigInt(fs[0])*BigInt(fs[1])*BigInt(fs[1])<BigInt(N);return 2-a-(a===0&&b?2:0)-(a===1&&b?1:0)+Math.max(a-2,0);}
function wDirect(N,fs,k,s){
 if(!fs.length)return 0;
 const z=N**k,y=N**s;
 const rough=fs.every(p=>p>=z);
 let A=0,B=0,C=0,D=0;
 for(const p of fs)if(rough&&p>=z&&p<y)A++;
 for(let i=0;i<fs.length;i++)for(let j=i+1;j<fs.length;j++){
  let p=fs[i],q=fs[j];if(!(BigInt(p)*BigInt(q)*BigInt(q)<BigInt(N)))continue;
  if(fs.some(r=>r<q&&r!==p))continue;
  if(p>=y) B++;
  if(p>=z&&p<y&&q>=y) C++;
 }
 for(let i=0;i<fs.length;i++)for(let j=i+1;j<fs.length;j++)for(let l=j+1;l<fs.length;l++){
  let p=fs[i],q=fs[j],r=fs[l]; if(p>=z&&r<y&&!fs.some(b=>b<q&&b!==p))D++;
 }
 return 2*(rough?1:0)-A-2*B-C+D;
}
function lower_bound(a,x){let l=0,r=a.length;while(l<r){let m=(l+r)>>1;if(a[m]<x)l=m+1;else r=m}return l}
function stats(X){
 const s=sieve(2*X),P=[];for(let p=2;p<=2*X;p++)if(s[p]===p)P.push(p);
 let C2=1;for(let p of P)if(p>2)C2*=1-1/(p-1)**2;
 let M=new Int32Array(2*X+1),WM=new Int32Array(2*X+1),PP=new Int32Array(2*X+1),Lw=new Int32Array(2*X+1),W=new Int32Array(2*X+1);
 const ln=Float64Array.from({length:2*X+1},(_,n)=>Math.log(n));
 function wfast(N,r,q,k,sigma){if(ln[r]<k*ln[N])return 0;let a=(ln[r]<sigma*ln[N]?1:0)+(ln[q]<sigma*ln[N]?1:0);let b=r*q*q<N;return 2-a-(a===0&&b?2:0)-(a===1&&b?1:0)+Math.max(a-2,0)}
 for(let n=4;n<2*X;n++){
  let r=s[n],q=n/r;if(q<2||s[q]!==q||!(n%2))continue;
  let i=lower_bound(P,X+1-n),hi=lower_bound(P,2*X+1-n);
  for(;i<hi;i++){let a=P[i],N=a+n;if(N%2)continue;
   if(ln[r]>.25*ln[N])M[N]++;
   if(r!==q&&gcd(n,N)===1){let w=wfast(N,r,q,k1,s1)+wfast(N,r,q,k2,s2);WM[N]+=w;W[N]+=w;Lw[N]+=w;}
  }
 }
 let pointChecks=0;
 for(let N=X+(-X%2+2)%2;N<=2*X;N+=2){
   if(N<=X)continue;
   for(let a of P){if(a>=N)break;let n=N-a;if(n<2)continue;
     if(s[n]===n){PP[N]++; if(gcd(n,N)===1){let w=wSimple(N,[n],k1,s1)+wSimple(N,[n],k2,s2);W[N]+=w;Lw[N]-=w;}}
   }
 }
 for(let N of [X+2, Math.floor(1.37*X/2)*2,2*X]){
   let ppWeight=0;
   for(let n=2;n<N;n++){
      if(gcd(n,N)!==1)continue;let fs=factors(n,s);if(new Set(fs).size!==fs.length)continue;
      let w=0;for(let [k,sg] of [[k1,s1],[k2,s2]]){
        let x=wSimple(N,fs,k,sg),y=wDirect(N,fs,k,sg);if(x!==y)throw Error("pointwise mismatch");pointChecks++;
        if(x<0||x>2||(fs.length>=3&&x!==0))throw Error("parity violation");w+=x;
      }
      if(s[N-n]===N-n&&N-n>=2&&fs.length===1)ppWeight+=2*w;
   }
   if(W[N]-Lw[N]!==ppWeight)throw Error("signed identity mismatch");
 }
 let summ=0,sumwm=0,sumD=0,h1=0,h2=0,numb=0,pp=0;
 for(let N=X+1;N<=2*X;N++){if(N%2)continue;numb++;let S=2*C2;for(let p of new Set(factors(N,s)))if(p>2)S*=(p-1)/(p-2);let D=S*N/ln[N]**2;sumD+=D;summ+=M[N];sumwm+=WM[N];pp+=PP[N];if(M[N]>.9864*D)h1++;if(WM[N]>4.5*D)h2++}
 return {X,numb,pointChecks,M_ratio:summ/sumD,WM_ratio:sumwm/sumD,PP_ratio:pp/sumD,M_above_Chen:h1,WM_above_4_5S:h2,C2_truncation:C2};
}
const out=[stats(10000),stats(30000)];
console.log(JSON.stringify({finite:out,expected_M:Math.log(3),expected_W:Math.log(10.49)+Math.log(2)+Math.log(5.18)+Math.log(583/183)},null,2));

