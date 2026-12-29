function verify(){
 const tau=.225,K=120,gamma=.037,kappa=.022,base=Math.exp(-K*tau);
 const phi=y=>{let t=K*Math.min(y,tau);return base*(Math.expm1(t)-t);};
 const c=Math.min(phi(gamma), Math.exp(K*(gamma-tau))*(1-Math.exp(-K*gamma))**6,.5);
 const n=[0,0,0,0,0,0,0];let tops=0,tot=0,worst=1e12,errmax=0;
 function check(xs){const T=xs.reduce((s,a)=>s+a,0)/1000;if(T>.240+1e-12)return;let terms=[[0,1]];for(const v of xs){let n=terms.length;for(let j=0;j<n;j++)terms.push([terms[j][0]+v,-terms[j][1]]);}
 let truncated=terms.reduce((s,[a,mu])=>s+(a<=225?mu*(phi(a/1000)-phi(tau)):0),0);
 const sign=xs.length%2?-1:1,prod=xs.reduce((s,a)=>s*(-Math.expm1(-K*a/1000)),1);
 let exact=xs.length===1?phi(T):T<=tau?Math.exp(K*(T-tau))*prod:1-Math.exp(K*(T-tau))*(1-prod)+base*K*(T-tau);
 let err=Math.abs(sign*truncated-exact);if(err>3e-13||sign*truncated<c-1e-14)throw Error('sign/kernel mismatch');
 if(T>tau)tops++;n[xs.length]++;tot++;worst=Math.min(worst,sign*truncated);errmax=Math.max(errmax,err);
 }
 function enumerate(a,rem,start){if(a.length)check(a);for(let v=start;v<=rem;v+=3)enumerate([...a,v],rem-v,v+1);}
 enumerate([],240,38);for(let j=0;j<36;j++)check([37.1,37.2,37.3,37.4,37.5,37.6].map(x=>x+j*.07));return {grid:1000,K,kappa,countsByCofactorRank:n.slice(1),total:tot,topClips:tops,lowerBound:c,minObserved:worst,maxResidual:errmax};}

console.log(JSON.stringify(verify(),null,2))
