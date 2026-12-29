// Exact integer/regression checks, not a Lean proof or zero-data test.
const assert=(v,m)=>{if(!v)throw Error(m)};let count=0;
const R=(a,b=1)=>[BigInt(a),BigInt(b)];
const add=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]];
const neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>[x[0]*y[0],x[1]*y[1]];
const eq=(x,y)=>x[0]*y[1]===y[0]*x[1],lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const Q=R(1,4),d=R(1,100),Y=sub(R(1,6),d);
const a=sub(R(1),Q),b=add(Q,mul(R(1,2),add(R(1),Y))),c=add(mul(R(2),Q),mul(R(2),Y));
for(const [x,y] of [[a,R(3,4)],[b,sub(R(5,6),mul(R(1,2),d))],[c,sub(R(5,6),mul(R(2),d))]]){assert(eq(x,y)&&lt(x,R(5,6)),'first shell exponent');count++;}
assert(lt(R(3,4),R(17,21))&&lt(R(7,9),R(17,21))&&lt(R(1,2),R(17,21)),'A2 exponents');count++;
assert(eq(mul(R(3,2),R(5,9)),R(5,6)),'same-sign absolute cutoff');count++;
assert(eq(sub(Q,R(1,2)),R(-1,4)),'quotient norm exponent');count++;
// Divisor-class cardinality identity: by unique primitive induction,
// counts P(r) are determined recursively by phi(r) = sum_{s|r} P(s).
function gcd(a,b){while(b){let x=a%b;a=b;b=x}return a}
const phi=n=>{let s=0n;for(let a=1;a<=n;a++)if(gcd(a,n)===1)s++;return s};
const divs=n=>{let s=[];for(let a=1;a<=n;a++)if(n%a===0)s.push(a);return s};
const P=[0n],F=[0n];
for(let n=1;n<=400;n++){
 const ds=divs(n),p=phi(n);F[n]=p;const z=p-ds.filter(k=>k<n).reduce((s,k)=>s+P[k],0n);P[n]=z;
 assert(z>=0n,'primitive count');count++;
 assert(ds.reduce((s,k)=>s+P[k],0n)===p,'induction identity');count++;
 for(let k of ds){
  const r=n/k;
  assert(divs(r).reduce((s,d)=>s+P[d],0n)===F[r],'conductor dividing N/k count');count++;
  assert(F[r]*BigInt(k)<=BigInt(n),'union-bound factor');count++;
 }
}
console.log('PASS '+count+' exact integer/rational checks (shell exponents and conductor-count identities). No Lean/GRH/actual-zero certification.');