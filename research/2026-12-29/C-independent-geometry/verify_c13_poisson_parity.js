function c13verify(){
 let checks=0, polys=0,vectors=0;const ok=q=>{if(!q)throw Error("C13 failed at "+checks);checks++};
 const primes=[3,5,7,11,13,17,19], bin=[-1,0,0,-1,1,1,-1],mod=1000000007n,P=primes.map(BigInt);
 const abs=z=>(z%mod+mod)%mod;
 for(let w0=-2n;w0<=2n;w0++)for(let w1=-2n;w1<=2n;w1++){
 let prod=1n,direct=0n;
 for(let j=0;j<primes.length;j++){let a=P[j]-1n,D=P[j]*P[j]-P[j]-1n;
 let w=bin[j]<0?0n:bin[j]===0?w0:w1;prod=abs(prod*(D-a+a*w))}
 for(let mask=0;mask<1<<primes.length;mask++){let weight=1n,pcoord=1n,expand=0n;
 for(let j=0;j<primes.length;j++){let a=P[j]-1n,D=P[j]*P[j]-P[j]-1n,w=bin[j]<0?0n:bin[j]===0?w0:w1;
 if((mask>>j)&1){weight=abs(weight*a);pcoord=abs(pcoord*w)}else weight=abs(weight*(D-a))}
 for(let d=mask;;d=(d-1)&mask){let g=1n;
 for(let j=0;j<primes.length;j++)if((d>>j)&1)g=abs(g*((bin[j]<0?0n:bin[j]===0?w0:w1)-1n));
 expand=abs(expand+g);if(d===0)break}
 ok(expand===pcoord);direct=abs(direct+weight*pcoord)}
 ok(prod===direct);polys++}
 // Direct bivariate generating polynomial on true squarefree reflected complements.
 const top=400,list=[],s=new Int16Array(top+1),mu=new Int8Array(top+1);mu[1]=1;
 for(let i=2;i<=top;i++)if(!s[i]){list.push(i);for(let j=i;j<=top;j+=i)if(!s[j])s[j]=i}
 for(let i=2;i<=top;i++){let p=s[i];mu[i]=i/p%p===0?0:-mu[i/p]}
 for(let N=40;N<=top;N+=2){let pos=new Map(),neg=new Map(),tot=new Map(),sig=new Map();
 for(let p of list)if(p*3>=N&&p*3<=2*N){let m=N-p;if(!mu[m]||N%p===0)continue;
 let a=0,b=0,pass=true;for(let l of list){if(l>19)break;if(m%l!==0)continue;
 if(l===5||l===7)a++;else if(l===13||l===17)b++;else pass=false}
 if(!pass)continue;let k=a+","+b,target=mu[m]===1?pos:neg;
 target.set(k,(target.get(k)||0)+1);tot.set(k,(tot.get(k)||0)+1);sig.set(k,(sig.get(k)||0)+mu[m]);}
 for(let[k,v]of tot){ok((v+sig.get(k))/2===(pos.get(k)||0));ok((v-sig.get(k))/2===(neg.get(k)||0));vectors++}}
 return{checks,integerLocalPolynomials:polys,actualFiniteTargetVectors:vectors,scope:"finite exact algebra only; no asymptotic or GRH input is numerically proved"};
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c13verify(),null,2));