function c18check(){
 const hi=4096,pr=[],sp=new Int32Array(hi+1),mu=new Int8Array(hi+1);mu[1]=1;
 for(let i=2;i<=hi;i++)if(!sp[i]){pr.push(i);for(let j=i;j<=hi;j+=i)if(!sp[j])sp[j]=i}
 for(let n=2;n<=hi;n++)mu[n]=n/sp[n]%sp[n]===0?0:-mu[n/sp[n]];
 function fac(n){let v=[];while(n>1){v.push(sp[n]);n/=sp[n]}return v}
 const gcd=(a,b)=>b?gcd(b,a%b):a;let tests=0,seen=0,cells=0,bb=0;
 const ck=x=>{if(!x)throw Error("C18 check "+tests);tests++};
 for(let N of [1210,1558,1922,2038,2290,3434,4010]){
 let bins=[[3,5],[7,11]].map(v=>v.filter(x=>N%x)),alist=bins[0].flatMap(r=>bins[1].map(s=>r*s));if(!alist.length)continue;
 for(let k of [1,2]){let dtrue=0,atrue=0,dmodel=0,amodel=0;
 for(let n=Math.ceil(N/3);n<=Math.floor(2*N/3);n++){let P=N-n;if(gcd(P,N)!==1)continue;
 const pp=fac(P),big=pp.filter(p=>p>=13);
 let direct=(pp.length===k+2&&new Set(pp).size===pp.length&&big.length===k&&bins.every(B=>B.filter(p=>pp.includes(p)).length===1));
 let roots=0;
 for(let a of alist){if(P%a)continue;let qq=fac(P/a);if(qq.length===k&&qq.every(q=>q>=13)&&new Set(qq).size===k){roots++;
 const l=qq.map(Math.log),ll=l.reduce((s,t)=>s+t,0);ck(Math.abs(l.reduce((s,t)=>s+t/ll,0)-1)<1e-11);cells++;
 let small=sp[a],rest=fac(P/small).map(x=>Math.log(x));
 function ramp(arr,t){let f=0;for(let mask=0;mask<1<<arr.length;mask++){let h=t,e=1;for(let i=0;i<arr.length;i++)if(mask>>i&1){h-=arr[i];e=-e}
 f+=e*Math.max(0,h)}return f}
 for(let t of [.2,.5,.8].map(s=>s*Math.log(P))){let v=ramp(pp.map(Math.log),t);ck(Math.abs(v-ramp(rest,t)+ramp(rest,t-Math.log(small)))<1e-10);ck(Math.abs(v)<=(2**rest.length)*Math.log(small)+1e-10);bb++}
 }}
 ck(roots===+direct);if(direct){seen++;if(sp[n]===n)dtrue++;if(n%2)dmodel++}
 if(sp[n]===n)atrue+=roots;amodel+=roots*(1-+(n%2===0));}
 ck(dtrue===atrue);ck(dmodel===amodel);}}
 return {checks:tests,trueFactorShapes:seen,cells,rampIdentities:bb,scope:"finite uniqueness, exact rank, modeled-vs-literal presieve indicator and actual dust-ramp identities; no test of analytic comparison"}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c18check(),null,2));