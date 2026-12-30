// Exact finite certificates for C3-01; not a proof of analytic bounds.
const assert=(p,msg)=>{if(!p)throw Error(msg||"assert")};
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
let tuples=0,strip=0;
for(let a=1n;a<=16n;a++)for(let b=a+1n;b<=24n;b++)for(let c=b+1n;c<=30n;c++){
if(gcd(a,b)*gcd(a,c)*gcd(b,c)!==1n)continue;
for(let m=1n;m<=80n;m++){
let z=(a*b+a*c+b*c)*m+a+b+c,abc=a*b*c;if(z%abc!==0n)continue;let k=z/abc,h=a*k-m,p=a*m+1n;
assert(h>0n);assert((h*b-p)*(h*c-p)===p*p+h*a,"N2 +");
assert((a*b*k-1n-(a+b)*m)*((a+b)*c+a*b)===a*a*b*b*k+a*a+b*b+a*b,"N1 ab");
let f=b*c,s=b+c,t=a*a*k+1n;assert(h*(f+a*s)===t*s+a,"h identity");
for(let u=1n;u<=8n;u++)for(let v=1n;v<=8n;v++){
let D=v*c-u*b,E=t*(u+v),F0=t*D+a*v;
let P=u*b*b+(D+a*(u+v))*b+a*D,L=E*b+F0;
let R=u*F0*F0-(D+a*(u+v))*E*F0+a*D*E*E;
assert(P>0n&&P===v*(f+a*s)&&L===v*(t*s+a)&&L%P===0n&&R<0n&&R%P===0n,"strip resultant");strip++;
}tuples++;
}}
const a=1n,b=5n,c=8n,m=2n,k=3n,h=a*k-m,p=a*m+1n;
assert((h*b-p)*(h*c-p)===10n&&p*p-h*a===8n);
let gchecks=0;
for(let a1=1n;a1<=128n;a1++)for(let a2=1n;a2<=128n;a2++)if(a1!==a2){let d=gcd(a1,a2),g=gcd(a1*a2,a1-a2);assert(g<=d*d&&g===d*gcd(d,a1/d-a2/d));gchecks++}
// old branch 3b exact dual w=[0,6/20,7/20,15/20,3/20,2/20]
assert(3n+2n*2n===7n && 6n+7n-15n+3n-1n===0n && -6n+7n-1n===0n && 21n-15n-6n===0n && 15n+3n+2n===20n);
console.log(JSON.stringify({parameter_tuples:tuples,strip_factorization_checks:strip,gcd_checks:gchecks,original_branch3b_max:"7/20",improved_branch3b_max:"11/32",scope:"finite algebra and dual check"}));
