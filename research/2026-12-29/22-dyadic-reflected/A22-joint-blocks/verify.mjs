// A22 finite exponent checks only, not analytic/Lean validation.
let tests=0;const chk=(p,s)=>{if(!p)throw Error(s);++tests};
// d,e in thousandths; u in thousandths. Clear denominators 2e6.
for(let d=0;d<=1300;d+=10)for(let e=0;e<=1300;e+=10)for(let u=-10;u<=10;u++){
 const lhs=2*u*(e-d)-1000*(Math.max(0,d-1000)+Math.max(0,e-1000));
 const fd=-1000*d-2*u*d+1000*Math.min(d,1000);
 const fe=-1000*e+2*u*e+1000*Math.min(e,1000);
 chk(lhs===fd+fe,'piecewise block exponent');
 chk(lhs<=2000*Math.abs(u),'global exponent <= |u|');
 if(d>=1030||e>=1030)chk(lhs<0,'uniform fixed-radius tail past 1.03');
 if(u===0&&(d>1000||e>1000))chk(lhs<0,'imaginary-shift tail past 1');
}
console.log("PASS "+tests+" exact exponent checks; no reciprocal-value or Lean verification.");
