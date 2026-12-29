// C4: exact cyclic cubes, marker domination, collision geometry and CRT sizes. No asymptotic or GRH test.
const P=n=>{if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true};
const ok=b=>{if(!b)throw Error('C4 identity failed')},mod=(a,b)=>(a%b+b)%b;
const loop=(A,d,fn,p=[])=>d?A.forEach(v=>loop(A,d-1,fn,[...p,v])):fn(p);
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let kill=0,cubes=0,means=0,wraps=0,local=0,loss=0;
for(const X of [48,60,78,90,102,120])for(const shifts of [[0],[0,2],[0,2,4]]) {
 const Q=4*X+1,F=shifts.map(q=>X+q);
 const f=Array.from({length:Q},(_,i)=>+(i>=X/3&&i<=2*X/3&&P(i)));
 const E=n=>F.filter(m=>P(m-n)),D=f.map((a,n)=>a?+(E(n).length>0):0),A=[];
 for(let x=0;x<Q;x++)if(D[x])A.push(x);
 for(let m of F)for(let x=0;x<Q;x++){const y=mod(m-x,Q);ok(!(f[x]&&!D[x]&&f[y]&&!D[y]));kill++}
 for(let d of [1,2,3]) {
  let n=0n;const K=1<<d;
  for(let x of A)loop(A,d,others=>{
   const h=others.map(y=>mod(y-x,Q)),ys=[];
   for(let w=0;w<K;w++){let t=0;for(let i=0;i<d;i++)if(w>>i&1)t+=h[i];let raw=x+t,c=Math.floor(raw/Q),y=raw-c*Q;ok(y===mod(raw,Q)&&c>=0&&c<=d);wraps++;ys.push(y);}
   let full=ys.every(y=>D[y]); const mult=ys.reduce((v,y)=>v*BigInt(f[y]?E(y).length:0),1n);ok(BigInt(+full)<=mult);loss++;if(full){n++;cubes++}
  });
  ok(n*BigInt(Q)**BigInt(K)>=BigInt(A.length)**BigInt(K)*BigInt(Q)**BigInt(d+1));means++;
 }
}
for(let p of [5,7,11,13,17,19])for(let b=0;b<=12;b++)for(let c=1;c<=12;c++){
 let r=[0,60,b,b+c],nu=new Set(r.map(x=>x%p)).size,s=0;
 for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++)if((r[i]-r[j])%p===0)s++;
 ok(r.length-nu<=s);
 ok(BigInt(p-nu)*BigInt(p)**BigInt(r.length-1)<=BigInt(p-1)**BigInt(nu)*BigInt(p)**BigInt(r.length-nu));local++;
}
console.log(JSON.stringify({pass:true,target_absences:kill,positive_cubes:cubes,mean_lower_tests:means,wrap_tests:wraps,marker_domination_tests:loss,local_collision_bounds:local,scope:'finite identities only; cubes unweighted'}));
