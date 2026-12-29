// Independent Node.js audit (no imports, no submitted PR code executed).
const Q=10n**16n,ceil=(a,b)=>(a+b-1n)/b,ok=x=>{if(!x)throw Error("certificate failed")};
function log1(A,B){ // intervals in Q units for log(A/B); reduce using q in [1,2]
 let j=0n;while(A>2n*B){B*=2n;j++;}
 function e(a,b){const l=Q*(a-b)/(a+b),u=ceil(Q*(a-b),a+b),l2=l*l/Q,u2=ceil(u*u,Q);
 let ln=l,un=u,lo=0n,hi=0n;for(let k=1n;k<=29n;k+=2n){lo+=2n*ln/k;hi+=ceil(2n*un,k);ln=ln*l2/Q;un=ceil(un*u2,Q);}
 hi+=ceil(2n*un*Q,31n*(Q-u2));return [lo,hi];}
 const t=e(A,B);if(j){const z=e(2n,1n);t[0]+=j*z[0];t[1]+=j*z[1];}return t;
}
function mass3(d){const n=4000n,M=10000n*n,A=(10000n-BigInt(d))*n,step=3n*(10000n-BigInt(d))-10000n;
let x=M-2n*A,old=log1(A,M-x-A),lo=0n,hi=0n;for(let k=0n;k<n;k++){let y=x+step,z=log1(A,M-y-A);
lo+=2n*step*M*old[0]/(3n*y*(M-y));hi+=ceil(2n*step*M*z[1],3n*x*(M-x));old=z;x=y;}return [lo,hi];}
function m5(){const M=500,L=237,g=M-2*L;let n=0,S=0n;
for(let a=g;5*a<=M;a++)for(let b=a+1;4*b<=M-a;b++)for(let c=Math.max(b+1,M-L-a-b);3*c<=M-a-b;c++)
for(let d=c+1;2*d<=M-a-b-c-5;d++){const e=M-a-b-c-d;S+=BigInt(M)*Q/(BigInt(a+1)*BigInt(b+1)*BigInt(c+1)*BigInt(d+1)*BigInt(e));n++;}
return[n,S];}
function i3(){const M=1000,L=474;let mx=0n;for(let i=526;i<711;i++){let val=0n;
for(let j=Math.max(1,i-L-1);3*j<=i+1;j++)for(let k=Math.max(j,Math.ceil((i+M)/2-L-j-2));2*k<=i+1-j;k++){
const t=BigInt(j)*BigInt(k)*BigInt(Math.max(k,i-j-k-2));val+=ceil(BigInt(i+1)*Q,t);}
if(val>mx)mx=val;}return mx;}
function cap2(){const M=6000,L=2844,g=M-2*L,xmax=(4*L-M)/3;let mx=0n;
for(let i=g;i<xmax;i+=2){const u=i,w=Math.min(xmax,i+2),T0=M-w,T1=M-u,b=Math.min(L-u,xmax),
 ell=Math.max(g,T0-3*L/2,T0-3*b),S=Math.max(4*ell,T0);if(S>4*b)continue;
 let pr=0n;for(let k=0;k<=3;k++){const rem=S-k*b-(3-k)*ell;if(rem<ell||rem>b)continue;const p=BigInt(b)**BigInt(k)*BigInt(ell)**BigInt(3-k)*BigInt(rem);if(pr===0n||p<pr)pr=p;}
 ok(pr>0n);const Z=c=>BigInt(c)**3n,U=[3n*Z(w-g),Z(4*b-T0),Z(T1-4*ell)].reduce((a,b)=>a<b?a:b);
 const boost=ceil(Q*3n*26n*BigInt(T1)*U,10n*144n*pr);
 const old=log1(BigInt(L),BigInt(M-L-w))[1];const B=Q+old+boost;if(B>mx)mx=B;}
const outside=Q+log1(BigInt(L),BigInt(g))[1];return[mx,outside];}
const l=mass3(5243),h=mass3(5245),v=mass3(5260),V=m5(),I=i3(),C=cap2();const deletion=v[0]+78n*V[1]/5n;
ok(l[0]>Q&&h[1]<Q&&deletion>Q&&26n*I<10n*Q&&C.every(x=>x*10n<33n*Q));
const packetCube=16n**3n-10n*19n**3n+15n*20n**3n-6n*21n**3n;ok(packetCube===-60n);
const defect=4n*26n**3n*(Q-v[1])/1000n**3n;ok(defect*10n**8n>198n*Q);
const receipt={uniform_cubic_defect_lower_q16:defect.toString(),Q:Q.toString(),mu3_twice_D5243:l.map(String),mu3_twice_D5245:h.map(String),mu3_twice_D526:v.map(String),
contained_4cubecells_D526:V[0],mu5_lower_D526:V[1].toString(),I3_diag_upper_D526:I.toString(),deletion_lower_at_h5_2p6:deletion.toString(),rank2_upper_active_inactive:C.map(String),rank5_upper:"3.6",cubic_defect_numerator_over_million:String(packetCube)};
console.log(JSON.stringify(receipt));