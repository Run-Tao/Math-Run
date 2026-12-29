// A46 all numerical margins checked with exact rational arithmetic only.
let count=0;const ck=(v,m)=>{if(!v)throw Error(m);count++};
const bg=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let x=a%b;a=b;b=x}return a};
const R=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=bg(a,b);return [a/d,b/d]};
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>R(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],min=(a,b)=>lt(a,b)?a:b,max=(a,b)=>lt(a,b)?b:a;
const zero=R(0),one=R(1),g=R(1,60);let factorial=1n;for(let i=2n;i<=27n;i++)factorial*=i;ck(lt(R(2,factorial),R(1,1000)),"Buchstab error using 27! <.001");
function margin(a,b,D){let lam=sub(sub(R(1,2),b),R(1,1000)),top=sub(D,a);
let cost=mul(R(575,1000),max(zero,sub(min(top,sub(lam,mul(R(4),g))),g)));
for(let K=4;K<=15;K++){let s=R(K,4),lo=sub(lam,mul(add(s,R(1,4)),g)),hi=sub(lam,mul(s,g));let width=max(zero,sub(min(top,hi),max(g,lo)));let U=K<=12?div(R(2),s):min(R(2,3),div(R(23,10),s));cost=add(cost,mul(U,width))}
cost=add(cost,mul(R(2284,1000),max(zero,sub(top,sub(lam,g)))));
let low= sub(sub(mul(sub(one,b),R(549,1000)),cost),mul(R(4),g));
ck(lt(add(R(1,2),b),D),"strict favorable sign geometry");
return low;}
function tail(T,M,J,Q){const n=Number(T[0]*BigInt(M)/T[1]),w=Array(n+1).fill(0n);
for(let m=M;m<=n;m++)w[m]=(Q+BigInt(m)-1n)/BigInt(m);
let prev=Array(n+1).fill(0n);prev[0]=Q;let out=0n;
for(let j=1;j*M<=n;j++){let now=Array(n+1).fill(0n),sum=0n,den=Q*BigInt(j);for(let k=j*M;k<=n;k++){let a=0n;for(let m=M;m<=k-(j-1)*M;m++)a+=w[m]*prev[k-m];now[k]=(a+den-1n)/den;ck(now[k]*den>=a,"upward convolution rounding");sum+=now[k]}if(j>=J)out+=sum;prev=now;}
return R(out,Q);}
const rows=[{a:R(25,1000),b:R(26,1000),D:R(527,1000),J:5,M:20,marginLo:R(8929765,100000000),tailHi:R(121805059,100000000),ret:R(8,1000),dedup:40,Hlower:R(1,26),distinct:R(1,3000)},
{a:R(48,1000),b:R(49,1000),D:R(550,1000),J:6,M:20,marginLo:R(3736365,100000000),tailHi:R(27247877,100000000),ret:R(19,1000),dedup:20,Hlower:R(1,49),distinct:R(1,1000)}];
for(const x of rows){let m=margin(x.a,x.b,x.D),T=div(sub(one,x.D),g),t=tail(T,x.M,x.J,100000000n),cost=mul(mul(R(4),g),t),net=sub(m,cost);
ck(lt(x.marginLo,m),"strict raw margin");ck(!lt(x.tailHi,t),"tail upper");ck(lt(x.ret,net),"strict remaining margin");
ck(lt(one,mul(R(x.dedup+1),x.a)),"marker count integer bound");
ck(lt(x.distinct,div(mul(mul(x.ret,R(60)),x.Hlower),R(x.dedup))),"distinct count safe");
console.log("row margin="+m.join("/")+" tail="+t.join("/")+" net="+net.join("/"))}
let a=R(5,100),b=R(51,1000),D=R(56,100),U=R(98,100),delta=R(5,1000);
let balance=sub(sub(sub(mul(R(4),sub(U,D)),R(3,2)),mul(R(4),sub(b,a))),mul(R(3),delta));
ck(!lt(balance,R(161,1000))&&!lt(R(161,1000),balance),"reverse theorem strict limiting balance");
console.log("PASS exact A46 checks:",count);
