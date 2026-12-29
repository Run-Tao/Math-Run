function f(k,ns,seed=1947) {
 function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}let sm=0,nm=0,p2=0,n2=0,mx=0,ne=0,bad=0;const a=new Float64Array(k),S=new Float64Array(k);
 let visit=(i,x,sg)=>{if(x<=0||x>=S[i])return 0;if(i===1){const t=Math.max(0,Math.min(1,x/a[0],(S[1]-x)/a[0]));return sg*t;}return visit(i-1,x,sg)+visit(i-1,x-a[i],-sg);};
 for(let n=0;n<ns;n++){a[k-1]=1;for(let i=k-2;i>=0;i--)a[i]=a[i+1]*rng();
 for(let i=0;i<k;i++)S[i]=a[i]+(i?S[i-1]:0);
 if(a[0]<1.e-13)bad++;
 let r=k===2?a[0]/a[0]/S[1]:2*visit(k-2,S[k-1]/2,1)/S[k-1],p=Math.max(0,r),q=Math.max(0,-r);
 sm+=p;nm+=q;p2+=p*p;n2+=q*q;mx=Math.max(mx,p);if(p>0)ne++}
 return {k,ns,seed,plus:sm/ns,minus:nm/ns,pstderr:Math.sqrt((p2/ns-(sm/ns)**2)/ns),nse:Math.sqrt((n2/ns-(nm/ns)**2)/ns),max:mx,pnonzero:ne,roundStress:bad};}
for(let k=2;k<=20;k+=2) console.log(JSON.stringify(f(k,200000,208511+k)));
