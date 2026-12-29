// Independent reviewer fixed rational certificate rebuilt from mathematical specification; no external PR execution.

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero");if(d<0n){n=-n;d=-d}let g=gcd(n,d);this.n=n/g;this.d=d/g}
 add(b){b=q(b);return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
 sub(b){b=q(b);return new Q(this.n*b.d-b.n*this.d,this.d*b.d)}
 mul(b){b=q(b);return new Q(this.n*b.n,this.d*b.d)}
 div(b){b=q(b);return new Q(this.n*b.d,this.d*b.n)}
 lt(b){b=q(b);return this.n*b.d<b.n*this.d}
 eq(b){b=q(b);return this.n*b.d===b.n*this.d}
 valueOf(){return Number(this.n*10n**12n/this.d)/1e12}
 toString(){return this.n+"/"+this.d}
}
const q=x=>x instanceof Q?x:new Q(x);
const Z=q(0),ONE=q(1),M=24,U=new Q(1,12),TH=new Q(14,25),H=2000n,SCALE=10n**15n;
const FLo=[0n],FHi=[0n],fLo=[0n],fHi=[0n];
for(let i=1;i<=20000;i++){
 let I=BigInt(i);
 if(i<=4000){let a=2n*H*SCALE;FLo[i]=a/I; FHi[i]=(a+I-1n)/I; fLo[i]=fHi[i]=0n;}
 else {let k=i-2000;
 FLo[i]=((I-1n)*FLo[i-1]+fLo[k-1])/I;
 FHi[i]=((I-1n)*FHi[i-1]+fHi[k]+I-1n)/I;
 fLo[i]=((I-1n)*fLo[i-1]+FLo[k])/I;
 fHi[i]=((I-1n)*fHi[i-1]+FHi[k-1]+I-1n)/I;
 }
}
function Fhi(x){if(!q(3).lt(x))return q(2).div(x);let a=x.mul(H);return new Q(FHi[Number(a.n/a.d)],SCALE)}
function flo(x){if(!q(2).lt(x))return Z;let a=x.mul(H);return new Q(fLo[Number(a.n/a.d)],SCALE)}
function fhi(x){if(!q(2).lt(x))return Z;let a=x.mul(H);return new Q(fHi[Number((a.n+a.d-1n)/a.d)],SCALE)}
function logBounds(x){let z=x.sub(1).div(x.add(1)),z2=z.mul(z),term=z,lo=Z;for(let i=0;i<16;i++){lo=lo.add(term.mul(new Q(2,2*i+1)));term=term.mul(z2)}return [lo,lo.add(term.mul(new Q(2,33)).div(ONE.sub(z2)))]}
function fact(n){let f=1;for(let i=2;i<=n;i++)f*=i;return f}
function choose(n,k){if(k>n)return 0;return fact(n)/fact(k)/fact(n-k)}
function mult(I,S){let x=1;for(let j of new Set(I)){x*=choose(S.filter(v=>v===j).length,I.filter(v=>v===j).length);if(!x)break}return x}
let boxes=[];
function enumS(start,arr,sum){let k=arr.length;if(k>=3&&k%2===1&&sum>M&&sum<M+k)boxes.push(arr); if(k===11)return;for(let j=start;j<=M&&sum+j<=M+10;j++)enumS(j,[...arr,j],sum+j)}
enumS(3,[],0);
let cnt={};for(let S of boxes)cnt[S.length]=(cnt[S.length]||0)+1;
let Ilist=[];
function enumI(start,arr,sum){if(arr.length)Ilist.push(arr);if(arr.length===5)return;for(let j=start;j<=M&&BigInt(sum+j)*TH.d<BigInt(M)*TH.n;j++)enumI(j,[...arr,j],sum+j)}
enumI(3,[],0);
let rows=[],cost=[],sign=[],meta=[];
for(let I of Ilist){let row=boxes.map(S=>mult(I,S));if(!row.some(x=>x>0))continue;let sh=new Q(I.reduce((a,b)=>a+b,0),M), x=TH.sub(sh).div(U);
 let wlo=ONE,whi=ONE;
 for(let j of I){let [l,h]=logBounds(new Q(j,j-1));wlo=wlo.mul(l);whi=whi.mul(h)}
 for(let j of new Set(I)){let f=fact(I.filter(v=>v===j).length);wlo=wlo.div(f);whi=whi.div(f)}
 rows.push(row);cost.push(Fhi(x).div(U).mul(whi));sign.push(1);meta.push(I);
 let f=flo(x);if(Z.lt(f)){rows.push(row);cost.push(f.div(U).mul(wlo).mul(-1));sign.push(-1);meta.push(I);}
}

const witness=[{"I":[3],"sense":1,"y":"96169807/125000000"},{"I":[3,3],"sense":-1,"y":"538578409/1000000000"},{"I":[3,3,3],"sense":1,"y":"150974413/500000000"},{"I":[3,3,4],"sense":1,"y":"232759037/1000000000"},{"I":[3,3,5],"sense":1,"y":"181440063/1000000000"},{"I":[3,4],"sense":-1,"y":"461402789/1000000000"},{"I":[3,4,4],"sense":1,"y":"38433443/500000000"},{"I":[3,5],"sense":-1,"y":"192307553/500000000"},{"I":[3,6],"sense":-1,"y":"69510531/500000000"},{"I":[4],"sense":1,"y":"173057627/250000000"},{"I":[4,4],"sense":-1,"y":"157636837/1000000000"},{"I":[4,4,4],"sense":1,"y":"1464479/500000000"},{"I":[4,5],"sense":-1,"y":"5890873/1000000000"},{"I":[5],"sense":1,"y":"123065589/200000000"},{"I":[6],"sense":1,"y":"67305331/125000000"},{"I":[7],"sense":1,"y":"57694669/125000000"},{"I":[8],"sense":1,"y":"76934411/200000000"},{"I":[9],"sense":1,"y":"153893379/500000000"},{"I":[10],"sense":1,"y":"46176839/200000000"},{"I":[11],"sense":1,"y":"76942373/500000000"},{"I":[12],"sense":1,"y":"76885297/1000000000"}];
const keys=new Map(witness.map(x=>[x.sense+'|'+x.I.join(','),new Q(...x.y.split('/').map(BigInt))]));
const yy=meta.map((I,i)=>keys.get(sign[i]+'|'+I.join(','))||Z);
function lhs(j){let s=Z;for(let i=0;i<rows.length;i++)if(rows[i][j])s=s.add(yy[i].mul(sign[i]*rows[i][j]));return s}
let minlhs=null;for(let j=0;j<boxes.length;j++){let l=lhs(j);if(l.lt(1))throw Error("dual infeasible column "+j);if(minlhs===null||l.lt(minlhs))minlhs=l}
let val=Z;for(let i=0;i<yy.length;i++){if(yy[i].lt(0))throw Error("dual negative");val=val.add(yy[i].mul(cost[i]));}
let t1=flo(TH.div(U)).div(U),cert=t1.sub(val);
if(!Z.lt(cert))throw Error("not positive");
// independent exact Q=8 envelope for historical P3 (8,8,9).
function mn(a,b){return a.lt(b)?a:b}function mx(a,b){return a.lt(b)?b:a}
function p3(S,M,Qn){let lo=S.map(x=>new Q(x-1,M)),hi=S.map(x=>new Q(x,M));
 let a=mx(lo[0],ONE.sub(hi[1]).sub(hi[2])),b=mn(hi[0],ONE.sub(lo[1]).sub(lo[2]));
 if(!a.lt(b))return Z;let pp=[a,b];for(let c of [ONE.sub(hi[2]).sub(lo[1]),ONE.sub(lo[2]).sub(hi[1])])if(a.lt(c)&&c.lt(b))pp.push(c);
 pp=pp.filter((x,i)=>pp.findIndex(y=>y.eq(x))===i).sort((a,b)=>a.lt(b)?-1:b.lt(a)?1:0);
 let total=Z;
 for(let j=0;j<pp.length-1;j++){
  let dt=pp[j+1].sub(pp[j]).div(Qn);
  for(let k=0;k<Qn;k++){
   let x0=pp[j].add(dt.mul(k)),x1=x0.add(dt),A0=mx(lo[1],ONE.sub(x0).sub(hi[2])),A1=mx(lo[1],ONE.sub(x1).sub(hi[2])),B0=mn(hi[1],ONE.sub(x0).sub(lo[2])),B1=mn(hi[1],ONE.sub(x1).sub(lo[2]));
   let ar=dt.mul(mx(Z,B0.sub(A0)).add(mx(Z,B1.sub(A1)))).div(2);
   let min3=mx(lo[2],ONE.sub(x1).sub(mx(B0,B1)));
   if(!ar.eq(Z))total=total.add(ar.div(x0.mul(mn(A0,A1)).mul(min3)));
  }
 }
 for(let j of new Set(S))total=total.div(fact(S.filter(x=>x===j).length));
 return total;
}
const old=p3([8,8,9],24,8);
if(old.lt(new Q(3,256)))throw Error("P3 under historical lower");
const decimalFloor=(x,d=12)=>{let B=10n**BigInt(d),num=x.n*B;let v=num/x.d;if(num<0n&&num%x.d!==0n)v--;return v.toString()};
console.log(JSON.stringify({passed:true,method:"Independent exact BigInt verifier; no simplex required, hardcoded rational nonzero dual witness.",head_reviewed:"0dc134ab384838c366c2265c8090ed3f0dfc0c5d",M,U:U.toString(),theta:TH.toString(),switching:false,counts_by_k:cnt,rows:rows.length,column_checks:boxes.length,min_column_lhs:minlhs.toString(),dual_nonzero:witness,t1_lo:t1.toString(),dual_ub:val.toString(),J_exact:cert.toString(),J_lo_times_1e12:decimalFloor(cert),historical_p3_Q8_ub_exact:old.toString(),historical_p3_Q8_ub_floor_1e12:decimalFloor(old),scope:"Positive continuous LP relaxation only; requires actual row-wise remainder assumptions. Negative witnesses not nonexistence. No external PR code executed.",lean_run:false},null,2));
