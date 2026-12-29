// Exact finite checks of squarefree local Euler identity and cofactor parity mask.
function mupar(n){return (n&1)?-1:1}
let local=0,split=0;
for(const p of [3n,5n,7n,11n,13n,17n,19n,23n]){
 // Local density for p∤N: absent any squarefree forced divisor
 // 1−1/[p(p−1)]=(p²−p−1)/(p(p−1)).
 // If p divides forced u, density 1/(p−1)−1/[p(p−1)]=1/p.
 // a=(p−1)/(p²−p−1), product gives 1/p.
 const A_num=p*p-p-1n,A_den=p*(p-1n);
 const a_num=p-1n,a_den=A_num;
 if(A_num*a_num*p!==A_den*a_den)throw Error("local a");
 // A*(1−a) local no p after squarefree constraint should equal 1−1/(p−1).
 if(A_num*(a_den-a_num)*(p-1n)!==(p-2n)*A_den*a_den)throw Error("rough local");
 local+=2;
}
for(let k=0;k<=12;k++)for(let sz=0;sz<=k;sz++){
 if(mupar(k-sz)!==mupar(sz)*mupar(k))throw Error("cofactor parity");
 split++;
}
console.log(JSON.stringify({passed:true,exact_local_euler_checks:local,exact_cofactor_parity_checks:split,lean_run:false},null,2));
