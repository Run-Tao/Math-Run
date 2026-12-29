function c14verify(){
 const Xs=[600,2000,6500], out=[]; let checks=0;
 const check=(q)=>{if(!q)throw new Error("C14 verification failed, check "+checks);checks++};
 for(const X of Xs){
 const Z=2*X+2,s=new Int32Array(Z),omega=new Int8Array(Z),mu=new Int8Array(Z);mu[1]=1;
 for(let i=2;i<Z;i++)if(!s[i])for(let j=i;j<Z;j+=i)if(!s[j])s[j]=i;
 const primes=[];for(let i=2;i<Z;i++){let p=s[i],t=i/p;mu[i]=t%p===0?0:-mu[t];omega[i]=omega[t]+1;if(p===i)primes.push(i)}
 for(const u of [2,3,4]){
 let rows=Array(u+2).fill(0),cols=Array(u+2).fill(0),v1=0,v2=0,abs=0,hits=0;
 for(let N=X+2;N<=2*X;N+=2){let vn=0; for(const p of primes){if(3*p<N)continue;if(3*p>2*N)break;
 const m=N-p;if(mu[m]!==0&&s[m]**u>N){rows[omega[m]]++;vn+=mu[m]*Math.log(p);abs+=Math.log(p);}}
 if(vn<0)hits++;v1+=vn;}
 for(const p of primes){if(3*p<X)continue;if(3*p>4*X)break;
 const lo=Math.ceil(Math.max(X+1-p,p/2)),hi=Math.floor(Math.min(2*X-p,2*p));let signed=0;
 for(let m=lo;m<=hi;m++){if(!mu[m]||s[m]**u<=m+p)continue;
 check((p+m)%2===0);cols[omega[m]]++;signed+=mu[m]}
 v2+=Math.log(p)*signed;}
 check(rows.every((n,j)=>n===cols[j]));check(Math.abs(v1-v2)<1e-8*(1+Math.abs(v1)));
 for(let k=u;k<rows.length;k++)check(rows[k]===0);
 out.push({X,u,rankCounts:rows.slice(1,u),negativeTargets:hits,targets:X/2,signedToUnsigned:+(v1/abs).toFixed(6)});
 }}
 const lg2=Math.log(2);check(Math.abs(1-lg2-.3068528194400547)<1e-14);
 return {checks,cases:out,scope:"actual finite double-count and factor ranks, not an asymptotic proof"};
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c14verify(),null,2));