// C3 finite combinatorial mechanisms. No numerical inference of RH/GRH.
const P=n=>{if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true};
const ok=b=>{if(!b)throw Error('C3 failed')};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let ordered=0,stars=0,badcover=0,crt=0,identity=0,noRepeat=0;
for(let X of [100,140,176,204])for(let W of [2,4,6])for(let J of [1,2,3]){
const h=W*J,F=[X,X+2,X+8],S=3;
for(let i=0;i<S;i++)for(let j=0;j<S;j++)if(i<j)
 for(let v=1;v<=2*J;v++)for(let w=1;w<=2*J;w++){
 ok(F[i]+(3*i*J+v)*W<F[j]+(3*j*J+w)*W);ordered++;}
const A=Array.from({length:W},(_,i)=>i).filter(a=>gcd(a,W)===1&&F.every(f=>gcd(f-a,W)===1));
let prod=BigInt(W),den=1n;
for(let l=2;l<=W;l++)if(P(l)&&W%l===0){let nu=new Set([0,...F].map(x=>x%l)).size;prod*=BigInt(l-nu);den*=BigInt(l)}
ok(BigInt(A.length)*den===prod);crt++;
for(let a of A)for(let t=Math.ceil(.375*X);t<=.4375*X;t++){
 const left=Array.from({length:h},(_,v)=>t+1+v).filter(p=>p%W===a&&P(p));
 const rights=F.map((f,i)=>Array.from({length:h},(_,v)=>f-t+3*i*h+v).filter(q=>q%W===(f-a+W)%W&&P(q)));
 let seen=0;
 for(let p of left)for(let q of rights[0])for(let v of rights[1])for(let u of rights[2]){
 let Z=[q,v,u],jj=Z.map((x,i)=>(p+x-F[i])/W-3*i*J);ok(jj.every(j=>Number.isInteger(j)&&j>=1&&j<=2*J));stars++;
 ok(new Set([q,v,u]).size===3);noRepeat++;seen++;}
 ok(seen===left.length*rights.reduce((n,arr)=>n*arr.length,1));identity++;
 }
}
for(let X of [100,140,176,204,302])for(let h of [1,2,3,4,5,6])
 for(let f=X;f<=1.1*X;f+=2)for(let p=Math.ceil(.375*X);p<=.4375*X;p++)if(P(p)){
 let has=false;for(let u=f-p+1;u<=f-p+2*h;u++)if(P(u))has=true;
 if(has)continue;
 for(let j=p-h;j<p;j++){let t=j+.5;ok(t<p&&p<=t+h);
 for(let q=Math.ceil(f-t);q<=f-t+h;q++)ok(!P(q));badcover++;}
 }
console.log(JSON.stringify({pass:true,strictly_ordered_centers:ordered,simultaneous_star_incidences:stars,different_reflected_primes:noRepeat,CRT_channels:crt,window_product_counts:identity,thickened_bad_prime_witnesses:badcover,scope:'finite combinatorial identities only'}));
