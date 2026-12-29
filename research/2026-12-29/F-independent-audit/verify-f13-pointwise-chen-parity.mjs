// Node.js >=18. Exact finite tests, not an asymptotic Chen certificate.
let ng=0,nt=0,sets=0,minCover=Infinity,maxCover=-1;
const nmax=12000,is=Array(nmax+1).fill(true);is[0]=is[1]=false;
for(let i=2;i*i<=nmax;i++)if(is[i])for(let j=i*i;j<=nmax;j+=i)is[j]=false;
const p=[];for(let i=2;i<=nmax;i++)if(is[i])p.push(i);
for(let N=2400;N<=12000;N+=24){
 let g=0,t=0;
 for(const n of p){if(n>=N)break;const m=N-n;if(n**3<N||m**3<N||N%n===0)continue;
 if(is[m]){g++;continue;}
 for(const q of p){if(q*q>=m)break;if(m%q===0){
 if(is[m/q]&&q**8>=N){if(q**8<m)throw Error("rough angle");t++}break;}}
 }
 if(!g && !t)throw Error("no witness in tested example");ng+=g;nt+=t;sets++;minCover=Math.min(minCover,g+t);maxCover=Math.max(maxCover,g+t);
}
let cells=0;
for(let m=100;m<=800;m+=8)for(let x=Math.ceil(m/8);2*x<=m;x++){
 // With a=1/2,d=1/25, take scaled v = max(2m,25m-50x)/(50).
 const v=Math.max(2*m,25*m-50*x), w=50*(m-x)-v;
 if(3*w<4*v)throw Error("ratio <4/3");cells++;
}
let factor=0;
for(let x=1;x<=75;x++)for(let y=x;y<=125;y++){
 let t=x+y, B=t+Math.max(x,y-x);
 for(let q=t;q<=B+2;q++){
   // test all real cuts using half steps since breakpoints integral
   const div=[0,x,y,t];let dense=true;
   for(let cut=0;cut<=2*q;cut++){
      if(!div.some(e=>2*e<=cut&&2*(t-e)<=2*q-cut)){dense=false;break;}
   }
   if(dense!==(q>=B))throw Error("well-factorability support");
   factor++;
 }
}
const receipt={even_centers:sets,pair_witnesses:ng,rough_distinct_semiprime_witnesses:nt,min_witnesses:minCover,max_witnesses:maxCover,angular_ratio_cells:cells,semiprime_cut_tests:factor};
console.log(JSON.stringify(receipt));
