// Independent exact-arithmetic checks for PR #2 §§2.2 and 3.3.
// Run: node verify-pr2-B.mjs; no dependencies or external authors' code.
// All numbers used as proof bounds are integer multiples of 10^-12.
function verify(){
 const SCALE=10n**12n, D=54n, cells=1000n;
 const rat=(a,b)=>[BigInt(a),BigInt(b)];
 const add=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]];
 const mul=(x,y)=>[x[0]*y[0],x[1]*y[1]];
 const pow=(x,k)=>[x[0]**BigInt(k),x[1]**BigInt(k)];
 function positive([p,q]){if(p<0n||q<=0n)throw Error("invalid positive rational");}
 const up=(x)=>{positive(x);return (x[0]*SCALE+x[1]-1n)/x[1];};
 const down=(x)=>{positive(x);return x[0]*SCALE/x[1];};
 const decimal=(x)=>{if(x<0n)throw Error("negative");return (x/SCALE).toString()+"."+(x%SCALE).toString().padStart(12,"0");};
 const check=(x,msg)=>{if(!x)throw Error(msg);};

 // theta=.54, U=.11, V=.50.
 // T1=f(theta/U)/(e^gamma U) >= 2*log(theta/U-1)/theta.
 // log(theta/U-1) = 2 atanh((theta-2U)/theta); truncate positive Taylor series.
 let loglo=0n, z=rat(D-22n,D);
 for(let j=0;j<18;j++)loglo+=down(mul(rat(2n,2*j+1),pow(z,2*j+1)));
 let T1lo=loglo*200n/D;
 // F(s)/e^gamma = 2/s for 0<s<=3. For 3<s<=4,
 //   F(s)/e^gamma = (2/s)*(1+integral_0^(s-3) log(1+x)/(2+x) dx).
 // On 0<=x<=1 bound log(1+x) above by 7 Taylor terms, 1/(2+x)
 // above by the first 7 geometric terms. Both polynomials nonnegative.
 // Modulus interval endpoints t are a/(100*cells), b/(100*cells).
 // Since F is decreasing and (V-t)/t is decreasing, their product
 // in the quadrature is bounded by F evaluated at right t and (V-t)/t at left t.
 let T2hi=0n;
 for(let j=0n;j<cells;j++){
   const a=11n*cells+39n*j,b=a+39n,s=rat(D*cells-b,11n*cells);
   check(s[0]>0n&&s[0]<=4n*s[1],"s range");
   let integral=rat(0,1),q=rat(s[0]-3n*s[1],s[1]);
   if(q[0]>0n){
     for(let i=1;i<=7;i++)for(let l=0;l<=6;l++){
       const c=rat((i+l)%2?1:-1,BigInt(i)*(2n**BigInt(l+1))*BigInt(i+l+1));
       integral=add(integral,mul(c,pow(q,i+l+1)));
     }
     positive(integral);
   }
   const Fupper=mul(rat(2n*s[1],s[0]),add(rat(1,1),integral));
   // dt * (V-left)/(left*(3V-1)) * F(s_right)/(e^gamma*U)
   const term=mul(mul(rat(39n,100n*cells),rat(2n*(50n*cells-a),a)),mul(Fupper,rat(100,11)));
   T2hi+=up(term);
 }
 check(T1lo>T2hi,"theta .54 rigorous positive margin");
 
 // Missing 11-factor simplex box: M=24, bins j=3 repeated 11 times.
 // t_i=1/11 lies strictly between 2/24 and 3/24, sums to 1.
 check(2n*11n<24n && 24n<3n*11n,"nonempty box interior");
 check(24n<33n&&33n<24n+11n,"box sum range");

 // M=24, S=(8,8,9): P3 cell with triangle area 1/(2*24^2).
 // 1/(t1*t2*t3)>=27 by AM-GM. Divide area by 2! for identical first two bins.
 const P3exactLower=rat(27,4*24*24);
 let P3midHi=0n,count=0;
 for(let i=0n;i<10n;i++)for(let j=0n;j<10n;j++){
   const x=141n+2n*i,y=141n+2n*j,z=480n-x-y;
   if(z<160n||z>=180n)continue;
   count++;
   // t1=x/480, t2=y/480, t3=z/480, dt1=dt2=1/240, symmetry factor 2.
   P3midHi+=up(rat(480n**3n,x*y*z*(240n**2n)*2n));
 }
 check(count===45,"strict-endpoint midpoint cell count");
 check(P3midHi*P3exactLower[1]<SCALE*P3exactLower[0],"midpoint UNDERestimates rigorous integral lower bound");
 
 return {
   source:"independent saw no external program execution; all finite inequalities exact BigInt directed",
   thetaWitness:{theta:"27/50",U:"11/100",V:"1/2",cells:1000,T1Lower:decimal(T1lo),T2Upper:decimal(T2hi),LBLower:decimal(T1lo-T2hi)},
   missingBox:{M:24,U:"1/12",k:11,bins:Array(11).fill(3),interior:"t_i=1/11"},
   invalidP3Upper:{M:24,bins:[8,8,9],midpointCells:count,midpointUpper:decimal(P3midHi),exactIntegralLower:"27/(4*24^2) = 0.01171875"},
   note:"The theta witness is conditional on the corrected common A^- distribution hypothesis, NOT a Goldbach proof and NOT a proof of the optimal threshold."
 };
}
console.log(JSON.stringify(verify(),null,2));