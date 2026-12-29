// Unconditional angular separation certificate F24. Exact integer inequalities; no imports.
const ok=v=>{if(!v)throw Error("failed")}, M=1000000n, w=[108000n,189000n,229300n],eta=1n;
const rows=[[190000,229525,[1],[2],[0]],[229525,297250,[2],[1],[0]],[297250,337525,[0,1],[2],[]],[337525,380001,[0,2],[1],[]]];
const sum=a=>a.reduce((m,i)=>m+w[i]+1n,0n), out=[];
for(const [lo,hi,A,B,C] of rows){let a=sum(A),b=sum(B),c=sum(C)+eta,v=BigInt(hi);
// margins in units 1/(32 M). use t = 7/32, residue exponent = 1+eps at dyadic edges; absorb tiny slack below.
let v4=[32n*(BigInt(lo)-a),32n*(M-2n*v-b-2n*c),64n*M-7n*M-32n*(v+a+5n*b+2n*c),64n*M-46n*v-32n*a-146n*b-78n*c];
ok(v4.every(e=>e>32n*210n));out.push(v4.map(String));}
const dmax=sum([0,1,2])+eta;ok(3n*dmax<2n*(M-190001n));
const g=52000n; // 2M3 < .972; M5 <= 1/(4! 5! (g/M)^5)
ok(28n*2880n*g**5n*250000n > 1000n*6n*M**5n); // λ >1/250000
const smin=w.reduce((x,y)=>x+y-1n,0n),smax=w.reduce((x,y)=>x+y+1n,0n),u=236650n,v=236750n;
ok(smin>526000n&&M-smin<474000n&&v<M-smax-v&&M-smin-u<240000n&&w[2]+1n<u);
ok((v-u)*M*200000000n>250000n*240000n**2n); // Δ/H >1/(2e8)
console.log(JSON.stringify({margin_units:"1/32000000",rows:out,max_conductor_units_1e6:String(dmax),relative_angular_gap_lower:"1/200000000"}));