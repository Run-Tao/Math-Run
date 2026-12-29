// Exact finite algebra/residue checks for B15, independent Node/V8 script.
function run(){
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),mod=(a,m)=>(a%m+m)%m;
 const check=(a,s)=>{if(!a)throw Error(s);};
 function inv(a,m){if(m===1)return 0;a=mod(a,m);let r=a,s=m,u=1,v=0;while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}check(r===1,"inverse");return mod(u,m);}
 function phi(n){let r=0;for(let i=0;i<n;i++)if(gcd(i,n)===1)r++;return r;}
 function primes(n){n=Math.abs(n);let p=[];for(let d=2;d<=n;d++)if(n%d===0){p.push(d);while(n%d===0)n/=d;}return p;}
 function expectedRu(u,T){let n=u;for(let p of primes(u))if(T%p!==0)n=n/p*(p-1);return n;}
 function root(u,v,nu){
   const c=mod(-inv(v,u),u),d=(1+c*v)/u,q=Math.floor(nu*c/u),C=nu*c-u*q,D=nu*d-v*q;
   check(Number.isInteger(D)&&u*D-v*C===nu&&C>=0&&C<u&&mod(C*v+nu,u)===0,"det normalization");
   return {c,d,q,C,D};
 }
 let shearChecks=0,unitChecks=0,goodnessChecks=0,crtChecks=0,noncoprimeSPairs=0,scaledInverseChecks=0;
 const nus=[30,210,2310,-30,-210,30030];
 for(let nu of nus){
   for(let u=2;u<60;u++)if(gcd(u,nu)===1){
    for(let v=u+1;v<70;v++)if(gcd(u,v)===1&&gcd(v,nu)===1){
     const {c,d,q,C,D}=root(u,v,nu);
     for(let z1=-3;z1<=3;z1++)for(let z2=-3;z2<=3;z2++)if(gcd(z1,z2)===1){
       const a=z1-q*z2,b=z2;
       const oldx=u*z1-nu*c*z2,oldy=v*z1-nu*d*z2;
       const x=u*a-C*b,y=v*a-D*b;
       check(x===oldx&&y===oldy,"exact shear");shearChecks++;
       check((gcd(x,nu)===1)===(gcd(z1,nu)===1),"unit mask");
       check((gcd(x,nu)===1)===(gcd(y,nu)===1),"paired coordinate units");unitChecks++;
       // For x>0 and primitive Q, compare goodness phase using exact modular divisibility.
       if(x>1&&gcd(x,y)===1&&b!==0){
        let w2=mod(inv(a,Math.abs(b)),Math.abs(b)); // det(a,b;w1,w2)=1.
        let w1=(a*w2-1)/b;
        check(Number.isInteger(w1)&&a*w2-b*w1===1,"complement");
        let cx=mod(-inv(y,x),x);
        check(mod(u*w1-C*w2+nu*cx,x)===0,"normalized goodness phase");goodnessChecks++;
       }
     }
     // choose several squarefree band products S prime to nu and possibly sharing u.
     for(let S of [1,13,17,19,23,13*17])if(gcd(S,nu)===1){
       for(let Q of [1,2,3,5,6,10,30])if(Math.abs(nu)%Q===0&&gcd(Q,S)===1){
        if((u*v+S+Q)%11!==0)continue; // deterministic thinning
        const T=S*Q,m=u*T;let unitF=[1,...primes(nu).filter(p=>Q%p!==0)];
        for(let f of unitF){
         if(f>1000)continue;
         const c0=mod(C,T),v0=mod(v,T),d0=mod(D,T),finv=inv(f,m),w0=mod(finv*v0,T),target=mod(finv*(u*d0-nu),m);
         let ccount=0;
         for(let Cx=c0;Cx<m;Cx+=T)for(let W=w0;W<m;W+=T)if(mod(Cx*W-target,m)===0)ccount++;
         check(ccount===expectedRu(u,T),"CRT count");crtChecks++;if(gcd(u,S)>1)noncoprimeSPairs++;
         for(let t=0;t<Math.min(u,3);t++){
          const a=c0+T*t;if(gcd(a,u)===1) {
           check(mod(a*mod(inv(a,u)*target,u)-target,u)===0,"scaled inverse unit");
           scaledInverseChecks++;
          }
         }
        }
       }
     }
     if(shearChecks>700000)break;
    }
    if(shearChecks>700000)break;
   }
   if(shearChecks>700000)break;
 }
 check(noncoprimeSPairs>0,"missing S1 examples");
 const paths=[[[1,0],[1,1]],[[1,0],[0,1],[1,1]],[[1,0],[0,1],[1,1],[2,1]],[[1,0],[2,3],[5,7]]];
 const masks=[];
 for(let Q of [2,3,6,30,42,210])for(let z of paths){
  let expected=1,den=1;
  for(let p of primes(Q)){
   const bad=new Set();
   for(let [x,y] of z){if(mod(y,p))bad.add(mod(x*inv(y,p),p));else check(mod(x,p)!==0,"primitive path");}
   expected*= (p-1)*(p-1)*(p-bad.size);den*=p*(p-1)*(p-1);
  }
  let count=0,total=0;
  for(let u=0;u<Q;u++)if(gcd(u,Q)===1)for(let v=0;v<Q;v++)if(gcd(v,Q)===1)
   for(let C=0;C<Q;C++){total++;if(z.every(([a,b])=>gcd(u*a-C*b,Q)===1))count++;}
  check(total===den&&count===expected,"small Q path product formula");
  masks.push({Q,pathLength:z.length,accepted:count,total});
 }
 const lines=[];
 for(let p of [3,5,7,11])for(let nu of [1,2,7,19])if(gcd(p,nu)===1){
  const hist=new Uint32Array(p+1);
  for(let u=0;u<p;u++)for(let C=0;C<p;C++)if(u||C){
   const line=C===0?p:mod(u*inv(C,p),p);
   for(let v=0;v<p;v++)for(let D=0;D<p;D++)if(mod(u*D-v*C,p)===mod(nu,p))hist[line]++;
  }
  check(Array.from(hist).every(c=>c===p*(p-1)),"band line uniformity for det nu");
  lines.push({p,nu,countPerLine:p*(p-1)});
 }
 return {shearChecks,unitChecks,goodnessChecks,crtChecks,noncoprimeSPairs,scaledInverseChecks,masks,lines,note:"Exact integer identities/counts only; no finite verification of asymptotic Kloosterman/root law."};
}
console.log(JSON.stringify(run(),null,2));