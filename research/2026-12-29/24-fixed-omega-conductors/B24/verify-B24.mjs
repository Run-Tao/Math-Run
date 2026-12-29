// B24 finite exact integer coefficient and divisor expansion checks (Node.js).
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function factors(n){const a=[];for(let p=2;p*p<=n;p++)if(n%p===0){a.push(p);n/=p;if(n%p===0)return null}if(n>1)a.push(n);return a}
function assert(x){if(!x)throw Error('assert')}
const prod=fs=>fs.reduce((x,y)=>x*y,1)
const subsets=fs=>Array.from({length:1<<fs.length},(_,i)=>fs.filter((p,j)=>i>>j&1))
let local=0,total=0,marked=0,threshold=0,zeroShared=0
for(let [N,R] of [[210,35],[1024,35],[2310,60],[30030,80]]){
 const eligible=[];for(let i=1;i<=R;i++){let f=factors(i);if(f&&gcd(i,N)===1)eligible.push([i,f])}
 const ps=eligible.filter(([i,f])=>f.length===1).map(([i])=>i),den=ps.reduce((x,p)=>x*BigInt(p-2),1n)
 const denom=fs=>fs.reduce((x,p)=>x*BigInt(p-2),1n)
 for(let P=1;P<=Math.min(N-1,300);P++){
   const direct=Array(4).fill(0n),expand=Array(4).fill(0n)
   for(let [r,fs] of eligible)if(fs.length>0&&fs.length<=3){
     const n=fs.reduce((x,p)=>x*(P%p===0?-BigInt(p-2):1n),1n),scale=den/denom(fs)
     let z=0n
     for(let d of subsets(fs))if(P%prod(d)===0)z+=(d.length%2?-1n:1n)*d.reduce((x,p)=>x*BigInt(p-1),1n)
     assert(z===n);local++
     direct[fs.length]+=n*scale
   }
   for(let [d,ds] of eligible)if(P%d===0&&ds.length<=3){
    for(let [q,qs] of eligible)if(d*q<=R&&gcd(d,q)===1&&ds.length+qs.length>0&&ds.length+qs.length<=3){
     const v=(ds.length%2?-1n:1n)*ds.reduce((x,p)=>x*BigInt(p-1),1n)*(den/denom([...ds,...qs]))
     expand[ds.length+qs.length]+=v
     for(let a of [1,3,5,7,11,15])if(P%a===0&&gcd(a,P/a)===1){
       const da=gcd(d,a),dh=d/da,h=P/a
       assert(a%da===0&&h%dh===0);assert(d===da*dh)
       assert(gcd(q,d)===1);assert(da*dh*q<=R);marked++;threshold++
     }
     for(let e of [1,3,5,7,9,11,13])if(gcd(e,N)===1&&gcd(e,d)>1){assert((N-P)%e!==0);zeroShared++}
    }
   }
   for(let k=1;k<=3;k++){assert(direct[k]===expand[k]);total++}
 }
}
console.log(JSON.stringify({status:'pass',local,total,marked,threshold,zeroShared},null,2))