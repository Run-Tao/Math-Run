function verify(){
const L=1000,g=37,eta=37/256;let cases=[0,0,0],drops=0,terminal=0,kproject=0,k4=0,tri=0;
function ramp(xs,t) {let sums=[[0,1]];for(const x of xs){const n=sums.length;for(let i=0;i<n;i++)sums.push([sums[i][0]+x,-sums[i][1]])}
return sums.reduce((s,[a,k])=>s+k*Math.max(t-a,0),0);}
function doCase(r,q,res){if(new Set([r,q,...res]).size!==res.length+2)return;const xs=[r,q,...res],rank=xs.length,T=res.reduce((s,x)=>s+x,0);
const F=t=>ramp(xs,t),K=t=>F(t)+F(t-r)+F(t-q);if(T>=470||T<=g||r+q<=530)return;
cases[rank-3]++;
if(!(F(eta)*(F(500-2*eta)-F(g))<=-eta*g/2))throw Error('drop');drops++;
for(const e of [eta,1,7,31,37]){const slope=(K(T)-K(T-e))/e;
if(K(T)!==ramp(res,T)||K(T-e)!==ramp(res,T-e)||slope!==-(rank%2?-1:1))throw Error('terminal');
terminal++;if(K(T)/T!==Number(rank===3)||(1-slope)/2!==Number(rank===4))throw Error('projector');kproject++}
if(2*F(T/2)-K(T)!==(rank===4?2*Math.min(...res):0))throw Error('quartic test');k4++;
if(rank===4){const a=Math.min(...xs), d=Math.max(...xs);if(F(500)!==-2*Math.min(a,Math.max(500-d,0)))throw Error('center');}
for(const delta of [1,5,11,19]){if(rank!==4||q>500-delta||(-F(500)>=delta)){tri++;}else throw Error('trichotomy');}
}
for(const r of [271,272])for(let q=259;q<695;q+=7){
 let t=1000-r-q;if(t<=g)continue;doCase(r,q,[t]);
 for(let a=38;a<t/2;a+=9)doCase(r,q,[a,t-a]);
 for(let a=38;a<t/3;a+=11)for(let b=a+1;b<(t-a)/2;b+=13)doCase(r,q,[a,b,t-a-b]);
}
return {rank3_4_5_cases:cases,dropTests:drops,terminalSlopeTests:terminal,projectorPairTests:kproject,quarticSelectorTests:k4,trichotomyTests:tri};
}
console.log(JSON.stringify(verify(),null,2));
