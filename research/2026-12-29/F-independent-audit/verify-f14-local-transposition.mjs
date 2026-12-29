// Exact finite identities. Node >=18. No floating logarithms, hypotheses, or asymptotic claims.
const M=9000,pr=Array(M+1).fill(true);pr[0]=pr[1]=false;
for(let i=2;i*i<=M;i++)if(pr[i])for(let j=i*i;j<=M;j+=i)pr[j]=false;
const primes=[];for(let i=2;i<=M;i++)if(pr[i])primes.push(i);
const b=Array(M+1).fill(0),k=Array(M+1).fill(0);
for(let P=3;P<=M;P+=2){
 let r=P,x=[],sq=false;
 for(const p of primes){if(p*p>r)break;if(r%p===0){r/=p;x.push(p);if(r%p===0){sq=true;break;}}}
 if(sq)continue;if(r>1)x.push(r);k[P]=x.length;
 let num=1n,den=1n;
 for(let m=0;m<1<<x.length;m++){let d=1,s=1;for(let i=0;i<x.length;i++)if(m>>i&1){d*=x[i];s=-s;}
 if(d*d>P)continue;let a=BigInt(P),c=BigInt(d*d);if(s<0){[a,c]=[c,a]};num*=a;den*=c;}
 b[P]=num>den?1:num<den?-1:0;
}
let tests=0,pos=0,neg=0;
for(const N of [1200,2400,3600,6000,7500])for(const J of [1,6,19,42,100])for(const K of [1,2,3,4,5,6]){
 let direct=0,refl=0,edge=0;
 for(let j=1;j<=J;j++)for(const n of primes){
   let P=N+2*j-n;if(P<2)break;if(k[P]!==K)continue;direct+=b[P];
 }
 for(let P=3;P<=N+2*J;P+=2)if(k[P]===K){
  let count=0;for(let j=1;j<=J;j++)if(pr[N-P+2*j])count++;
  refl+=count*b[P];if(P>N)edge+=count*b[P];
 }
 if(direct!==refl)throw Error("reflection");
 tests++;pos+=Math.max(direct,0);neg+=Math.max(-direct,0);
}
const receipt={cases:tests,aggregate_of_positive_cell_sums:pos,aggregate_of_negative_cell_sums:neg};
console.log(JSON.stringify(receipt));
