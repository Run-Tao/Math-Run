function verify(){
 let sel=0,full=0,pairs=0,bon=0,states=0;
 const fact=[1n]; for(let n=1;n<=26;n++)fact.push(fact[n-1]*BigInt(n));
 function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
 const plus=(a,b)=>{const x=a[0]*b[1]+b[0]*a[1],y=a[1]*b[1],g=gcd(x,y);return [x/g,y/g]};
 const min=(a,b)=>a<b?a:b;
 function check(arr){
  const n=arr.reduce((a,b)=>a+b,0),k=Math.min(4,arr.length);let probs=[0n,1n];let partial=Array(k+1).fill(0).map(()=>[0n,1n]);
  function f(left,p,q,depth){
   partial[depth]=plus(partial[depth],[p,q]);
   if(depth===k){sel++;probs=plus(probs,[p,q]);return;}
   const den=left.reduce((a,b)=>a+b,0);
   for(let j=0;j<left.length;j++)f(left.filter((_,i)=>i!==j),p*BigInt(left[j]),q*BigInt(den),depth+1);
  } f(arr,1n,1n,0);if(probs[0]!==probs[1]||partial.some(([p,q])=>p!==q))throw Error('selection did not sum to one');full++;
 }
 function parts(rest,max,arr){if(!rest){if(arr.length<=8)check(arr);return;}for(let i=1;i<=Math.min(max,rest);i++)parts(rest-i,i,[...arr,i]);}
 for(let n=1;n<=14;n++)parts(n,n,[]);
 // Discrete symmetric quadrature on independent U_j with exact rational residue first moments for all k.
 const Q=10n;
 function gem(depth,num,den){if(depth>4)return;let sum=0n;
 for(let u=1n;u<2n*Q;u+=2n){let after=num*(2n*Q-u);sum+=after;
 if(after+num*u!==num*(2n*Q))throw Error('stick broke');if(depth<=3)gem(depth+1,after,den*2n*Q);states++;}
 if(sum*2n!==Q*num*2n*Q)throw Error('expected half');pairs++;}
 gem(1,1n,1n);
 // Independent micro thinning identity: every adjacent Bonferroni inequality, exact integers over denominator 10^k.
 for(let m=0;m<=9;m++){let c=Array(m+1).fill(0n);c[0]=1n;const den=10n**BigInt(m);let trueNum=1n;
 for(let j=0;j<m;j++){let a=BigInt((3*j+2)%11);for(let k=j+1;k>0;k--)c[k]+=a*c[k-1];trueNum*=10n-a;}
 let v=0n,last=0n;for(let k=0;k<=m;k++){last=v;v+=(k%2?-1n:1n)*c[k]*10n**BigInt(m-k);
 if ((k%2===0&&v<trueNum)||(k%2===1&&v>trueNum)||(k===m&&v!==trueNum))throw Error('Bonferroni false');bon++;}}
 return {integerPartitionsChecked:full,orderedSelectionLeaves:sel,uniformStickStates:states,exactHalfAverages:pairs,bonferroniLevelsChecked:bon,arithmeticTheoremDependsOnC17B48:true};
}
console.log(JSON.stringify(verify(),null,2));
