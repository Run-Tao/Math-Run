// Exact finite selective-deletion checks, not a test of asymptotic sieve constants.
const P=n=>{if(n<2||n%1)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
const ok=v=>{if(!v)throw Error('C2 failed')},gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let kills=0,pairs=0,triples=0,stars=0,locals=0;
const primes=Array.from({length:150},(_,n)=>n).filter(P);
for(let X of [60,84,100,120])for(let offsets of [[0],[2,4],[0,6,10]]) {
 const F=offsets.map(t=>X+t),live=n=>P(n)&&F.every(f=>!P(f-n));
 for(let f of F)for(let p of primes) {ok(!(live(p)&&live(f-p)));kills++}
 for(let M=X;M<=X+16;M+=2)if(!F.includes(M))for(let W of [2,3,4,6,10,12])for(let a=0;a<W;a++){
  let d=0,v=0;
  for(let n=Math.ceil(X/3);n<=2*X/3;n++){let q=M-n;if(q<X/3||q>2*X/3||n%W!==a||!P(n)||!P(q))continue;
   let killed=!(live(n)&&live(q)),w=F.reduce((s,f)=>s+Number(P(f-n))+Number(P(f-q)),0);ok(!killed||w>0);d+=Number(killed);v+=w;triples++;}
  ok(d<=v);pairs++;
 }
 for(let sigma of [[1,1,-1],[1,-1],[1,1,1],[-1]])for(let d of [2,4,6,10]){
  let b=sigma.map((s,i)=>s===1?i*d:X+i*d),root=sigma.map((s,i)=>-s*b[i]);
  for(let n=Math.ceil(X/3);n<=2*X/3;n++){let xs=sigma.map((s,i)=>s*n+b[i]);
   if(xs.some(x=>x<X/3||x>2*X/3||!P(x)))continue;
   const lost=xs.some(x=>!live(x)), witnesses=xs.flatMap(x=>F.map(f=>P(f-x))).filter(Boolean).length;
   ok(!lost||witnesses>0);stars++;
  }
  for(let f of F)for(let i=0;i<sigma.length;i++){
    let rr=[...root,root[i]+sigma[i]*f];
    if(new Set(rr).size!==rr.length)continue;
    const diff=rr.flatMap((x,j)=>rr.slice(j+1).map(y=>Math.abs(x-y)));
    for(let W of [2,4,9,12])for(let p of [2,3,5,7,11,13,17,19])if(W%p&&diff.every(v=>v%p)){
      const count=Array.from({length:p},(_,t)=>t).filter(t=>rr.some(r=>(1+W*t-r)%p===0)).length;
      ok(count===rr.length);locals++;
    }
  }
 }
}
console.log(JSON.stringify({pass:true,all_target_absences:kills,off_target_residue_bounds:pairs,triple_witnesses:triples,star_witnesses:stars,local_root_counts:locals,scope:'finite exact identities only'}));
