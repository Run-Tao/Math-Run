// C1 finite identities only. Does not numerically prove GRH, distribution, or the asymptotic theorem.
const ok=(v,s)=>{if(!v)throw Error(s)};
const gcd=(a,b)=>{while(b){let z=a%b;a=b;b=z;}return a};
const P=(n)=>n>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).every(d=>n%d!==0);
const prsf=n=>{let ps=[];for(let i=2;i<=n;i++)if(n%i===0&&P(i))ps.push(i);return ps};
let K=0,T=0,S=0,B=0,E=0,Z=0;
for(let q=2;q<=100;q+=2)for(let N=2;N<=180;N+=2){
 const units=Array.from({length:q},(_,i)=>i).filter(a=>gcd(a,q)===1);
 const k=units.filter(a=>gcd((N-a+q*100)%q,q)===1).length;
 let den=1n,num=BigInt(q);
 for(const p of prsf(q)){num*=BigInt(p-(N%p?2:1));den*=BigInt(p);}
 ok(BigInt(k)*den===num,'CRT split count');K++;
}
for(let N=40;N<=200;N+=4)for(let h of [2,4,6,8,12])for(let t=1;t<N;t++){
 // sample t+1/2; integer p,p' intervals can be counted by integer endpoints
 const M=N+h;
 const first=Array.from({length:h},(_,i)=>t+1+i).filter(P);
 const second=Array.from({length:h},(_,i)=>N-t+i).filter(P);
 for(let p of first)for(let v of second){ok(p+v>N&&p+v<N+2*h,'one-sided geometry');T++}
}
for(let h=2;h<=9;h++)for(let N=28;N<60;N+=2)for(let p=2;p<N;p++)if(P(p))for(let v=2;v<2*N;v++)if(P(v)){
 let ts=0;for(let t=-2*N;t<=2*N;t++)if(t+.5<p&&p<=t+.5+h&&N-(t+.5)<v&&v<=N+h-(t+.5))ts++;
 ok(ts===Math.max(0,h-Math.abs(p+v-(N+h))),'triangle identity');Z++;
}
for(let p of [2,3,5,7,11,13,17,19])for(let W=2;W<=60;W+=2)for(let M=12;M<=60;M+=2){
 for(let a=0;a<Math.min(9,W);a++)if(gcd(a,W)===1&&gcd((M-a+W*20)%W,W)===1){
  let bad=0;for(let x=0;x<p;x++)if((a+W*x)%p===0||(M-a-W*x)%p===0)bad++;
  ok(bad===(W%p===0?0:M%p===0?1:2),'sieve forbidden classes');S++;
 }
}
const choose=(n,k)=>{if(k>n||k<0)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v};
for(let N of [78,114,162,198])for(let q of [4,6,8,12])for(let jmax of [5,8]){
 const as=Array.from({length:q},(_,i)=>i).filter(a=>gcd(a,q)===1&&gcd((N-a+q*100)%q,q)===1);
 const bits=as.map(a=>{let b=0;for(let j=1;j<=jmax;j++)for(let p=2;p<=N/2;p++)if(p>=N/4&&p%q===a&&P(p)&&P(N+j*q-p)){b|=1<<(j-1);break;}return b});
 const pop=x=>x.toString(2).split('1').length-1;
 for(let k=1;k<=4;k++){let l=0n,r=0n;
  for(const b of bits)l+=choose(pop(b),k);
  for(let mask=0;mask<1<<jmax;mask++)if(pop(mask)===k)r+=BigInt(bits.filter(b=>(b&mask)===mask).length);
  ok(l===r,'biclique counting');B++;
 }
}
for(let N=6;N<=70;N+=2)for(let q of [2,4,6,10])for(let j=1;j<=12;j++){
 let m=N+q*j,ps=prsf(m).filter(p=>p>2&&q%p!==0),den=1n,full=1n;
 for(let p of ps){full*=BigInt(p-1)**2n;den*=BigInt(p-2)**2n}
 let expanded=0n;for(let mask=0;mask<1<<ps.length;mask++){let f=1n;for(let i=0;i<ps.length;i++){let p=ps[i];f*=mask>>i&1?BigInt(2*p-3):BigInt(p-2)**2n;}expanded+=f}
 ok(expanded===full,'singular square Euler expansion');E++;
}
console.log(JSON.stringify({pass:true,CRT_split:K,one_sided_incidence:T,triangle:Z,sieve_local:S,biclique:B,singular_square:E,engine:'exact integers/BigInt',scope:'finite identities only'}));
