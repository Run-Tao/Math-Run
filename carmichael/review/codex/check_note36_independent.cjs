// Sparse odd-height centers, independent BigInt certificate. See odd-sparse-center-final-audit.md.
// node 281-over-834-independent.cjs [--full]
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;for(;b;){let t=a%b;a=b;b=t}return a}
function f(a,b=1n){a=typeof a=='bigint'?a:BigInt(a);b=typeof b=='bigint'?b:BigInt(b);if(!b)throw new Error('div0');if(b<0){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
const A=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),N=x=>[-x[0],x[1]],S=(x,y)=>A(x,N(y)),M=(x,y)=>f(x[0]*y[0],x[1]*y[1]),D=(x,y)=>f(x[0]*y[1],x[1]*y[0]),mul=(x,n)=>M(x,f(n)),div=(x,n)=>D(x,f(n)),lt=(x,y)=>x[0]*y[1]<y[0]*x[1],mi=(...a)=>a.reduce((x,y)=>lt(x,y)?x:y),ma=(...a)=>a.reduce((x,y)=>lt(x,y)?y:x),fm=x=>Number(x[0])/Number(x[1]),fmt=x=>x.join('/'),su=(...a)=>a.reduce(A,f(0)); 
function det(m){let n=m.length;if(n===1)return m[0][0];let r=0n;for(let j=0;j<n;j++)if(m[0][j])r+=BigInt(1-2*(j%2))*m[0][j]*det(m.slice(1).map(row=>row.filter((_,k)=>k!=j)));return r}
function vertices(z,region='all',parent=false){let ret={};for(let moment of [0,1])for(let form of [0,1]){
 const key=parent?(moment?"V":"U"):(moment?"V":"U")+(form?"R":"F");if(region!=='all'&&region!==key)continue;if(parent&&form)continue; const coeff=(a,k=0,c=0)=>[a.map(BigInt),A(mul(z,k),f(c))];let rows=[coeff([-1,0,0,0]),coeff([1,-1,0,0]),coeff([0,1,-1,0]),coeff([0,0,0,-1]),coeff([1,1,1,3],0,1),coeff([0,-1,0,-1],-1),coeff([-1,1,0,-2],-1),moment?coeff([-3,-1,-1,-2],-3):coeff([-6,0,0,-2],-3),form?coeff([1,-3,-2,3]):coeff([-1,3,2,-3]),form?coeff([-1,3,-4,-9],-6):coeff([0,0,-1,-1],-1)];if(parent)rows=rows.slice(0,8).concat([coeff([-1,3,-4,-9],-6)]);const den=z[1],nrows=rows.map(([w,r])=>[w,r[0]*(den/r[1])]);let l=rows.length;
 for(let i=0;i<l;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++)for(let t=0;t<k;t++){let r=[i,j,k,t].map(ix=>nrows[ix]),w=r.map(a=>a[0]),de=det(w);if(!de)continue;let u=[0,1,2,3].map(s=>det(w.map((v,h)=>v.map((vv,k)=>k===s?r[h][1]:vv))));if(de<0){de=-de;u=u.map(s=>-s)}if(nrows.every(([v,n])=>v.reduce((p,vv,k)=>p+vv*u[k],0n)<=n*de)){let v=u.map(a=>f(a,de*den));ret[v.map(fmt).join(',')]=v}}
}return Object.values(ret)}
function mkrow(v,z,pad,gcap=null){const [a,b,c,m]=v;const th=f(43,50),cx=div(su(M(th,th),th,f(1,3)),2),cf=su(cx,div(th,2),f(1,6)),D0=mul(A(a,b),2),B0=A(b,c),K=S(m,a),J=S(A(D0,K),B0),h=D(S(M(A(div(th,2),f(1,3)),J),M(A(div(th,2),f(1,6)),D0)),cf),ss=D(cx,cf),horiz=su(a,b,c),u=S(mi(S(c,f(1,10000)),D(S(S(z,horiz),mul(h,2)),S(mul(ss,2),f(1)))),pad),rs=ma(f(0),A(h,M(ss,u))),W=S(S(A(z,u),horiz),rs),d=S(c,u),dc=S(c,a),g=mi(mul(dc,4),div(mul(S(d,S(b,a)),9),10),div(mul(d,49),100),...(gcap?[gcap]:[]));return [u,B0,D0,K,J,b,c,dc,W,S(W,rs),g]}

function mknew(v,z,pad){let [u,B,D0,K,J,b,c,dc,W,Sr]=mkrow(v,z,pad);let a=S(c,dc),tau=div(S(b,K),2),omega=S(c,u);
let calG=D(S(su(mul(a,2),b,omega),su(mul(dc,9),mul(tau,6))),f(71,10));
return [u,B,D0,K,J,b,c,dc,W,Sr,tau,omega,calG]}
function bmin(...a){return a.reduce((x,y)=>x<y?x:y)}
function verify36(z,pad,region='all',parent=false){
const vs=vertices(z,region,parent),raw=vs.map(v=>mknew(v,z,pad)),lcm=(a,b)=>a/gcd(a,b)*b;
let rows=raw.map(v=>{let unit=v.reduce((p,q)=>lcm(p,q[1]),1n)*10n;return [...v.map(q=>q[0]*unit/q[1]),unit]});
let peak=null,ckeys=[],num=0,cpeak=null,fail=[],surf=null;
function record(v,key,curve){if(!peak||lt(v,peak)){peak=v;ckeys=key}if(curve&&(!cpeak||lt(v,cpeak)))cpeak=v; if(v[0]<0n)fail.push(key)}
for(let v of rows){let [u,B,D0,K,J,b,c,dc,W,Sr,tau,omega,G,unit]=v;if(u<=0n||u>=c||K<=0n||4n*(c-dc)<=b+K)throw Error("parent");record(f(Sr,unit),["surface"]);record(f(36n*W-(u>K?u:K),36n*unit),["high"]);record(f(W-(K>b?K-b:0n),unit),["graph"]);if(!surf||lt(f(Sr,unit),surf))surf=f(Sr,unit)}
for(let ii=1;ii<36;ii++)for(let jj=2;jj<36;jj++)for(let rr=1;rr<=Math.min(ii,jj);rr++)for(let sd=0;sd<=Number(rr<jj);sd++){
++num;let [i,j,r]=[ii,jj,rr].map(BigInt),l=i-r,ff=sd?r:j;
let grid=rows.map(v=>{let [u,B,D0,K,J,b,c,dc,W,Sr,tau,omega,G,unit]=v;
let lat=i*u+r*b-j*(b-(b<K?b:K))/2n;let H=[i*u,j*K+BigInt(sd)*B,ff*K+r*D0-i*(B-u),lat];
if(!sd&&ii===2*rr-1&&rr>=2){let odd=j*K+bmin(r*D0-(i-1n)*(B-u),i*u+2n*b-i*dc+omega/2n);H.push(odd,(4n*odd+lat)/5n);
if(ii===9&&jj===5&&rr===5)H.push(j*K+bmin(j*D0-8n*(B-u),i*u+10n*tau,i*u+5n*tau+G))}
if(sd&&rr>=2)H.push(j*K+bmin(2n*B,B+2n*(r-1n)*u,B+(r-1n)*D0-(2n*r-3n)*(B-u)));
return {v,H,lat}});
let check=(opts,chart=[23n,12n])=>{let [pn,pd]=chart,g=(2n*pn-pd)*pd,den=(l*pd+j*pn)**2n;let m=[];
for(let t=0;t<grid.length;t++){let q=grid[t],[u,B,D0,K,J,b,c,dc,W,Sr,tau,omega,G,unit]=q.v,vals=opts(q);for(let h=0;h<vals.length;h++){let n=W*den-((g*l+j*pn*pn)*u+pd*pd*((l+j)*J-l*D0)-g*((j-r)*B-j*K+vals[h]));if(!m[h]||n*m[h][1]<m[h][0]*unit)m[h]=[n,unit,t]}}
let best=null,key=null;for(let h=0;h<m.length;h++){let val=f(m[h][0],m[h][1]*den);if(!best||lt(best,val)){best=val;key=[ii,jj,rr,sd,h,m[h][2],String(pn)+'/'+String(pd)]}}return [best,key]};
let [margin,key]=check(q=>q.H);if(margin[0]>=0n){record(margin,key,true);continue}
if(ii!==2*rr||sd){record(margin,key,true);continue}
let cases=[
[q=>[j*q.v[3]+r*q.v[2]-(i-1n)*(q.v[1]-q.v[0])],[23n,12n]],
[q=>[j*q.v[3]+i*q.v[0]+r*(q.v[6]-q.v[0])],[23n,12n]],
[q=>{let H=j*q.v[3]+i*q.v[0]+q.v[5]-2n*r*q.v[7];return [ii===4&&jj===2&&rr===2?(4n*H+q.lat)/5n:H]},ii===4&&jj===2&&rr===2?[5n,3n]:[23n,12n]]
];
for(let idx=0;idx<cases.length;idx++){let [val,key]=check(...cases[idx]);record(val,[...key,"degree",idx],true)}
}
return {z:fmt(z),region,parent,num,vertices:vs.length,margin:fmt(peak),curveMargin:fmt(cpeak),surface:fmt(surf),key:ckeys,fail:fail.slice(0,8)}
}
function main(){let cases=[f(94,279),f(18612027353n,55242899068n)],output=[];for(let [i,z] of cases.entries()){let pad=i?f(0):f(1,1000000);for(let reg of ['all','UF','UR','VF','VR'])output.push(verify36(z,pad,reg));for(let reg of ['U','V'])output.push(verify36(z,pad,reg,true));}
for(let x of output){if(x.fail.length||x.margin.startsWith("-"))throw Error(JSON.stringify(x));}
console.log(JSON.stringify(output,null,2))}
main();

