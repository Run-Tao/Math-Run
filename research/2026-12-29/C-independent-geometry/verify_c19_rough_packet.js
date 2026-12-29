function c19proofcheck(){
const n=24000,S=200000000000,A=n*S;let sum=0,tiles=0,checks=0,packets=0;
function ck(q){if(!q)throw Error("C19 check "+checks);checks++}
// All integers below 2^53; correct the quotient only using exact products.
for(let i=1152;i<=Math.floor(n/3);i++){
 let l=Math.max(i,12576-i-2),r=Math.floor((n-i)/2);
 for(let j=l;j<=r;j++){
 let d=i*j*(n-i-j-2),z=Math.floor(A/d);
 while(z*d<A)z++;while((z-1)*d>=A)z--;
 if(!(Number.isSafeInteger(z*d)&&Number.isSafeInteger(d)&&z*d>=A&&(z-1)*d<A))throw Error("inexact upper step");
 sum+=z;tiles++;}}
ck(Number.isSafeInteger(sum)&&sum<101* S/200); // M<.505
// Model odd prob at gamma=.3 < [1-.5/.505] * [.1^2/(12*.3^3)] = 5/16362 < 1/3200.
ck(5*3200<16362);
for(let d=500,i=24;i<=166;i+=2)for(let j=i;j<=Math.floor((d-i)/2);j+=2){let x=[i,j,d-i-j];if(x[2]>238)continue;
for(let h=0;h<=131;h++){let c=x.filter(t=>t>h).length,a=+(c===3);
ck(c-a-2===0);ck(c-2===a);ck(2+c+a===(a?6:4));packets++;}}
return{checks,packetCutTests:packets,upperCells:tiles,upperNumerator:sum,upperDenominator:S,upperMass:sum/S,oddThresholdAtGammaPoint3:"<1/3200 (model only)",scope:"integer certified model comparison and chamber integral bound, not arithmetic lower bound"}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(c19proofcheck(),null,2));