// node verify_window.mjs. No floats or approximate trig values in assertions.
const assert=(x,msg)=>{if(!x)throw Error(msg)};
// Twice cos(2*pi*j/6), in order. Test m-fold convolution of [-1,0,+1].
const c=[2n,1n,-1n,-2n,-1n,1n];let tests=0,mu=[1n,0n,0n,0n,0n,0n];
for(let m=1;m<=40;m++){
 mu=mu.map((_,j)=>mu[(j+5)%6]+mu[j]+mu[(j+1)%6]);
 assert(mu.reduce((a,b)=>a+b,0n)===3n**BigInt(m),'normalization');tests++;
 for(let s=0;s<6;s++)for(let k=0;k<6;k++){
  const re=mu.reduce((a,v,j)=>a+v*c[(k*(s+j))%6],0n);
  const fact=c[(s*k)%6]*(1n+c[k])**BigInt(m);
  assert(re===fact,'exact real Fourier multiplier');tests++;
  if(m%2===0){assert(re*c[(s*k)%6]>=0n,'even-power multiplier sign');tests++}
 }
}
for(let r=1;r<=160;r++){const m=BigInt(r+(r%2));assert((2n*m)**m >= m**m*2n**BigInt(r),'dyadic power cutoff');tests++}
console.log('PASS '+tests+' exact checks (cyclic convolution and dyadic cutoff); not analytic/Lean/zero-data verification.');