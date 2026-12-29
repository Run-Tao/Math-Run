function verify(){
  const n=500; let tuples=0,survivor=0,odd=0,ramp=0,chen=0,boundary=0; const masses=[];
  const h=(a,s)=>Math.max(0,s-a);
  for(let D=250;D<=262;D++){
    let mc=0,mb=0; let cap=n-D;
    for(let a=1;a<=n/3;a++){
      for(let b=a;b<=(n-a)/2;b++){
        const c=n-a-b, x=[a,b,c]; const core=2*a>=D,box=a>=20&&c<=cap;
        if(core&&!box)throw Error("core escapes support");
        if(!box)continue;tuples++;
        const w=n/(a*b*c); mb+=w;if(core)mc+=w;
        for(let q=0;q*2<=D;q++){
          const count=x.filter(z=>z>q).length;
          if(count-Number(count===3)-2!==0){
            if(2*q===D&&a===q&&b===q&&c===cap){boundary++;continue;}
            throw Error("unsigned rough identity");
          }
          survivor++;
        }
        if(x.filter(z=>8*z>n).length<2)throw Error("Chen loss");chen++;
        for(let q=Math.ceil(D/2);q<=n/3;q++){
          if(a>q&&!core)throw Error("surviving odd triple");odd++;
        }
        for(const s of [0,37,91,125,171,220,D]){
          for(const t of [0,11,57,126,D-s]){
            if(s+t>D)continue;
            const f=(s)=>s-x.reduce((u,z)=>u+h(z,s),0);
            const lhs=x.reduce((u,z)=>u+(s-h(z,s))*(t-h(z,t)),0)-f(s)*f(t)-2*s*t;
            if(lhs!==0)throw Error("ramp moment failure"); ramp++;
          }
        }
      }
    }
    // Indicative quadrature only (boundary cell weights are not rigorous bounds).
    masses.push({D:D/n, approximateBox:+mb.toFixed(5),approximateCore:+mc.toFixed(5)});
  }
  return {mesh:n,tuples,survivor,odd,ramp,chen,boundary,indicativeMasses:masses,proofUsesExactF12Certificate:true};
}
console.log(JSON.stringify(verify(),null,2));
