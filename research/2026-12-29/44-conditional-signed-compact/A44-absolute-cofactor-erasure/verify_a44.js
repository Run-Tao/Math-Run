// A44 exact finite arithmetic: log surrogates and rational parameter margins.
let count=0;const ck=(v,m)=>{if(!v)throw Error(m);count++};
const pos=x=>Math.max(0,x);
const K=(a,b,x)=>pos(x)-pos(x-a)-pos(x-b)+pos(x-a-b);
for(let a=1;a<=25;a++)for(let b=a;b<=50;b++)for(let x=-3;x<=a+b+3;x++){let v=K(a,b,x);ck(v>=0&&v<=a,"tent positivity height");if(x<=0||x>=a+b)ck(v===0,"support")}
const sum=a=>a.reduce((s,x)=>s+x,0);
const subs=a=>{let o=[];for(let m=0;m<(1<<a.length);m++){let s=0,k=0;for(let i=0;i<a.length;i++)if(m>>i&1){s+=a[i];k++}o.push([m,s,k])}return o};
const F=(a,t2)=>subs(a).reduce((S,[m,s,k])=>S+(k%2?-1:1)*pos(t2-2*s),0);
let seed=41591;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let j=2;j<=8;j++)for(let trial=0;trial<160;trial++){
 let h=Array.from({length:j},()=>1+rnd(25)).sort((a,b)=>a-b),p=h[0],q=h[1],rest=h.slice(2),U=1+rnd(sum(h)),P=U+sum(h),g2=P-2*U;
 if(g2<0)continue;
 let val=0;
 for(let [m,d,k] of subs(rest)){
  let x2=g2-2*d,v=K(2*p,2*q,x2);
  val+=(k%2?-1:1)*v;
  if(v){ck(2*(U+p+q+d)>P&&2*(U+d)<P,"critical cofactor tent total product bounds")}
 }
 ck(val===F(h,g2),"cofactor two smallest pairing exactly");
 let one=0;for(let [m,d,k] of subs(h.slice(1)))one+=(k%2?-1:1)*(pos(g2-2*d)-pos(g2-2*d-2*p));
 ck(one===F(h,g2),"cofactor single pairing");
 for(let [m,d,k] of subs(h.slice(1)))if(2*d<=sum(h)-p)ck(2*(U+p+d)<=P+U+p,"cofactor hyperbola product bound");
 // Amplifier A and entire marker U external, split all cofactor divisors.
 let A=h.slice(0,Math.ceil(j/2)),Hp=h.slice(Math.ceil(j/2)),v=0;
 for(let [m,da,ka] of subs(A))for(let [m2,db,kb] of subs(Hp)){
   let phaseA=sum(A)-2*da,phaseH=sum(Hp)-U-2*db;
   ck(phaseA+phaseH===g2-2*(da+db),"Fourier critical argument additive split");
   v+=((ka+kb)%2?-1:1)*pos(phaseA+phaseH);
 }
 ck(v===F(h,g2),"factorized cofactor ramp exactly");
}
ck(8n*69n>5n*100n,"beta b>1");
ck(3n*69n>2n*100n,"beta0 b>1");
ck((8n*2n-3n*5n)===1n,"beta-beta0=1/10");
for(let s=1;s<100;s++)ck(100+ s -2*(300+s)/4<0,"large second prime exponent");
for(let e=-10;e<=10;e++)for(let o=-10;o<=10;o++)for(let ce=0;ce<=4;ce++)for(let co=0;co<=4;co++){
 if(e>=-4*ce&&e<=4*ce&&o>=-4*co&&o<=4*co){let c=e+o;
  ck(e>=Math.max(-4*ce,c-4*co)&&e<=Math.min(4*ce,c+4*co),"conditional signed layer interval");
  ck(e-o===2*e-c,"signed and unsigned parity decomposition");
 }
}
console.log("PASS exact A44 checks:",count);
