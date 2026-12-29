// B30 finite exact complement and step linearization checks (floating log tolerances).
function assert(v){if(!v)throw Error('assert')}
function fac(n){let f=[];for(let p=2;p*p<=n;p++){let j=0;while(n%p===0){n/=p;j++}if(j)f.push([p,j])}if(n>1)f.push([n,1]);return f}
function mu(n){let f=fac(n);return f.some(x=>x[1]>1)?0:f.length%2?-1:1}
function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
const pos=x=>Math.max(0,x)
let complement=0,derivative=0,prime=0,nonSquarefree=0
for(let P=2;P<=500;P++)for(let alpha of [2,2.1,3,Math.sqrt(P)/2+1,P**.18,P**.41]){
 let G=0,F=0,S=0;for(let d of divs(P)){let m=mu(d);G+=m*pos(Math.log(P/(alpha*d)));F+=m*pos(Math.log(alpha/d));if(d<=alpha)S+=m}
 let M=mu(P),Lambda=fac(P).length===1?Math.log(fac(P)[0][0]):0
 assert(Math.abs(M*G-M*M*(F-Lambda))<1e-9);complement++
 if(M===0)nonSquarefree++
 if(fac(P).length===1&&M)prime++
 let delta=.19,F2=0,err=0;for(let d of divs(P)){let x=Math.log(alpha/d);F2+=mu(d)*pos(x+delta);let diff=pos(x+delta)-pos(x)-delta*Number(d<=alpha);assert(Math.abs(diff)<=delta+1e-10);if(Math.abs(x)>delta+1e-10)assert(Math.abs(diff)<1e-10);err+=mu(d)*diff}
 assert(Math.abs(F2-F-delta*S-err)<1e-9);derivative++
}
console.log(JSON.stringify({status:'pass',complement,derivative,prime,nonSquarefree},null,2))