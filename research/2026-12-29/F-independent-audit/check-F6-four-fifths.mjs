function partial(M,k){
 if(k<4||k%2)throw Error("even k>=4 required");
 const D=10n**22n,tw=1n<<BigInt(M);let H=Array(M+1).fill(0n),bin=1n,C=0n,S=0n;
 for(let a=M;a>=0;a--){H[a]=S;C+=bin;S+=C;if(a)bin=bin*BigInt(a)/BigInt(M-a+1)}
 let lo=0n,neg=0n,ct=0,pt=0;
 function go(rem,l,mu,j,d,F){
   if(j===k-3){
     for(let x=l;x*3<=rem;x++){let muX=(x===l?mu+1:1);
       let d1=d*BigInt(x*muX),f=F[0]-F[x];
       for(let y=x;2*y<=rem-x;y++){let z=rem-x-y;
         let g=2n*(f-F[y]+F[x+y]);ct++;
         if(g===0n)continue;
         let muY=y===x?muX+1:1,muZ=z===y?muY+1:1;
         let dd=d1*BigInt(y*muY)*BigInt(z*muZ);
         if(g>0){lo+=g*D/(tw*dd);pt++}else neg+=(-g)*D/(tw*dd);
       }
     }return;
   }
   for(let x=l;x*(k-j)<=rem;x++){
      let G=Array(rem-x+1);for(let a=0;a<G.length;a++)G[a]=F[a]-F[a+x];
      let n=x===l?mu+1:1;go(rem-x,x,n,j+1,d*BigInt(x*n),G);
   }
 }
 go(M,1,0,0,1n,H);
 return {M,k,ct,pt,denominator:D.toString(),positiveNumerator:lo.toString(),negativeNumerator:neg.toString(),positiveDisplay:Number(lo)/Number(D),negativeDisplay:Number(neg)/Number(D)};
}
function count(M,k){
  let d=Array.from({length:k+1},()=>Array(M+1).fill(0n));d[0][0]=1n;
  for(let j=1;j<=k;j++)for(let n=j;n<=M;n++)
    d[j][n]=d[j-1][n-1]+d[j][n-j];
  return d[k][M];
}
function audit(){
 const d=10n**22n,z=d/10n**10n;
 const a=partial(448,6), b=partial(200,8);
 for(const r of [a,b])if(count(r.M,r.k)!==BigInt(r.ct))throw Error("partition count mismatch");
 if(a.negativeNumerator!=="406873731988418568686"||b.positiveNumerator!=="115285967901603188869")throw Error("receipt mismatch");
 const twice=2n*((6931471791n+516568027n)*z+BigInt(a.negativeNumerator)+BigInt(b.positiveNumerator))
     +(52343314n+6044931n+20139239n-382523n)*z;
 if(twice!==16018543996780043515110n||5n*twice<=8n*d)throw Error("exact 4/5 threshold FAIL");
 console.log(JSON.stringify({six:a,eight:b,twiceNumerator:twice.toString(),twiceDenominator:(2n*d).toString(),result:"PASS >4/5, NOT >1"},null,2));
}
audit();
