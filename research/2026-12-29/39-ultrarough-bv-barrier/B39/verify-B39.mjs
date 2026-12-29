import assert from 'node:assert/strict';
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const mod=(a,m)=>((a%m)+m)%m;
const inv=(a,m)=>{if(m===1)return 0;for(let i=1;i<m;i++)if(a*i%m===1)return i;throw Error('inverse')};
function factors(n){let out=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0)n/=p,k++;out.push([p,k]);}if(n>1)out.push([n,1]);return out}
const mu=n=>{if(n<1)return 0;let f=factors(n);return f.some(x=>x[1]>1)?0:f.length%2?-1:1};
const phi=n=>factors(n).reduce((s,[p])=>s/p*(p-1),n);
const tau=n=>factors(n).reduce((s,[p,k])=>s*(k+1),1);
const rgcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const rat=(n,d=1n)=>{const g=rgcd(n<0n?-n:n,d<0n?-d:d);return [n/g,d/g]};
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
let crt=0,rats=0,model=0;
for(let N of [30,36,50,72,90,100,126])for(let q=1;q<=22;q++)for(let b=0;b<q;b++)if(gcd(b,q)===1)
 for(let u of [1,3,5,7,11,15,21])if(mu(u)&&gcd(u,N)===1)
 for(let e of [1,3,5,7,11,13])if(gcd(e,N*q*u)===1){
  let g=gcd(u,q),possible=(N-b)%g===0,q2=q/g,jres=0,c=1,q3=q2,kres=0;
  if(possible){jres=mod(((N-b)/g)*inv(u/g,q2),q2);c=gcd(jres,q2);q3=q2/c;kres=jres/c;
   if(!mu(c)||gcd(c,u*N)!==1)possible=false;
  }
  let eres=possible?mod(N*inv(u*c,e),e):0;
  for(let P=1;P<N;P++){
   const n=N-P;
   let lhs= n%q===b&&n%e===0&&P%u===0&&gcd(P,N)===1?mu(P):0;
   let rhs=0;
   if(possible&&P%(u*c)===0){let k=P/(u*c);
     if(k%q3===kres&&k%e===eres&&gcd(k,u*c*N)===1)rhs=mu(u*c)*mu(k);
   }
   assert.equal(lhs,rhs);crt++;
  }
 }
for(let u=1;u<=100;u++)for(let Q=1;Q<=45;Q++){
 let lhs=0,rhs=0;for(let q=1;q<=Q;q++)lhs+=gcd(q,u)/q;
 for(let d=1;d<=u;d++)if(u%d===0)for(let q=d;q<=Q;q+=d)rhs+=phi(d)/q;
 assert(Math.abs(lhs-rhs)<1e-9);
 let H=0;for(let q=1;q<=Q;q++)H+=1/q;
 assert(lhs<=tau(u)*H+1e-10);rats++;
}
for(let P=101;P<=5000;P++){
 const fs=factors(P),R=fs.every(x=>x[0]>50),m=mu(P),A=7*(1+(R?m:0));
 assert(A>=0&&A<=14);
 if(fs.length===1&&fs[0][1]===1)assert.equal(A,0);
 if(fs.some(x=>x[0]<=50))assert.equal(A,7);
 assert.equal(A*m,7*m+(R?7*m*m:0));model++;
}
console.log(JSON.stringify({passed:true,arbitrary_residue_signed_gcd_lift:crt,aggregate_gcd_identity_numeric:rats,ultrarough_model_exact:model,engine:'V8 exact integer CRT/model and numeric harmonic identity checks',lean_run:false},null,2));