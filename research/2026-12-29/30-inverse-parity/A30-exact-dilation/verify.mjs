// A30 finite exact trig, polynomial-boundary, and divisor coefficient identities.
let tests=0;const chk=(p,m)=>{if(!p)throw Error(m);++tests};
function g(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const z=g(n,d);return[n/z,d/z]}
const add=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>R(-x[0],x[1]),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]),div=(x,y)=>R(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const one=R(1),half=R(1,2);
for(let a=-5;a<=5;a++)for(let b=1;b<=6;b++)for(let c=-5;c<=5;c++)for(let d=1;d<=6;d++){
 const cosA=R(b*b-a*a,b*b+a*a),sinA=R(2*a*b,b*b+a*a);
 const cosB=R(d*d-c*c,d*d+c*c),sinB=R(2*c*d,d*d+c*c);
 const cc=mul(cosA,cosB),ss=mul(sinA,sinB),sum=sub(cc,ss),diff=add(cc,ss);
 if(sum[0]===0n)continue;
 const Q=div(diff,sum);
 chk(eq(div(cc,sum),mul(half,add(one,Q))),"even trig split");
 chk(eq(div(neg(ss),sum),mul(half,sub(one,Q))),"odd trig split");
}
function fact(n){let f=1n;for(let k=2;k<=n;k++)f*=BigInt(k);return f}
for(let m=1;m<=18;m++)for(let k=0;k<=25;k++){
 // monic P of degree m, roots odd around 0; finite difference gives positive boundary.
 let comb=1n,sum=0n;
 for(let j=0;j<=m;j++){
  let x=BigInt(-k-j),p=1n;for(let l=0;l<m;l++)p*=x-BigInt(2*l-m+1);
  sum+=(j%2?-comb:comb)*p;if(j<m)comb=comb*BigInt(m-j)/BigInt(j+1);
 }
 chk(sum===fact(m),"higher Mellin-zero detector retains boundary sign");
}
function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}if(n>1)s=-s;return s}
for(let n=1;n<=200;n++){let b=0n,a=0n;
 for(let d=1;d<=n;d++)if(n%d===0){b+=BigInt(mu(d))*BigInt(n/d);a+=BigInt(mu(n/d))*BigInt(d)}
 chk(a===b,"b_w(n)n^w reindexes to a_-w(n)");
}
console.log("PASS "+tests+" exact algebra checks; no analytic/Lean verification.");
