function c17verify(){let c=0,nc=0,jc=0,el=0,d={};const ck=x=>{if(!x)throw Error("C17 "+c);c++};
const primes=[2,3,5,7,11],w=5,z=11,mod=primes.reduce((a,b)=>a*b,1);for(let N of [78,90,154,210,330])for(let u of [13,17,19,13*17]){
 let direct=0;for(let t=0;t<mod;t++){let pass=!primes.some(l=>t%l===0||(l<=w&&(N-u*t)%l===0));
 if(pass)direct++;nc++}let prod=1;for(let l of primes){let forbidden=1+(l<=w&&N%l!==0?1:0);prod*=l-forbidden;}ck(prod===direct);jc++;}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
for(let e of [1,2,3,5,7,15,35])for(let uv of [13,17,13*7,13*17])for(let N of [110,144,164])if(gcd(uv,N)===1&&gcd(e,N)===1){
 for(let j=1;j<=80;j++){let a=(N-uv*j)%e===0;if(gcd(e,uv)>1){ck(!a);continue}
 let x=0;while(x<e&&(uv*x-N)%e!==0)x++;ck(a===(j%e===x%e));el++}}
return{checks:c,crtSampleSites:nc,jointSievePeriods:jc,reducedMobiusProgressions:el,scope:"finite arithmetic only, not the GRH/Cramér comparison"}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c17verify(),null,2));