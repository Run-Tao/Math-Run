// B16 exact finite checks. Node.js >=18. No dependencies.
function assert(x,t='failed'){if(!x)throw Error(t)}
function mod(x,q){return ((x%q)+q)%q}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
function eg(a,b){if(b===0)return[a<0?-a:a,a<0?-1:1,0];const [g,x,y]=eg(b,a%b);return[g,y,x-Math.trunc(a/b)*y]}
function inv(a,q){let [g,x]=eg(a,q);assert(g===1);return mod(x,q)}
const det=(P,Q)=>P[0]*Q[1]-P[1]*Q[0]
let roots=0,nonunit=0,phases=0,edges=0,slope=0,crt=0,crtNonunit=0,crtShared=0,moments=0
for(let n=2;n<=25;n++) for(const nu of [n,-n]){
  const ext=new Set(),direct=new Set(),byXi=new Map()
  for(let xi=0;xi<n;xi++) if(gcd(xi,n)===1){
    const points=[];byXi.set(xi,points)
    for(let u=1;u<=24;u++)for(let v=1;v<=19;v++){
      if(mod(u-xi*v,n)!==0)continue
      const z=[(xi*v-u)/nu,v];if(gcd(...z)!==1)continue
      const [,x,y]=eg(...z),w=[-y,x]
      assert(det(z,w)===1)
      const W0=-nu*w[0]+xi*w[1], W1=w[1]
      assert(det([u,v],[W0,W1])===-nu)
      const C=mod(-W0,u),k=(-C-W0)/u,D=-(W1+k*v)
      assert(Number.isInteger(k)&&u*D-v*C===nu)
      assert(gcd(u,C)===1&&gcd(v,D)===1)
      const key=[u,v,C,D].join(',');assert(!ext.has(key));ext.add(key);roots++
      if(gcd(u,n)!==1){nonunit++;assert(gcd(u,v)>1)}
      else{
        assert(gcd(u,v)===1&&gcd(v,n)===1)
        const [,a,b]=eg(u,v),c=-b
        assert(mod(-C+nu*c,u)===0);phases++
      }
      points.push([u,v,z[0],z[1]])
    }
    for(let i=0;i<points.length;i++)for(let j=0;j<points.length;j++){
      const P=points[i],Q=points[j],d=det(P,Q)
      assert(d===-nu*det(P.slice(2),Q.slice(2)));edges++
      if(d===0)assert(P[0]===Q[0]&&P[1]===Q[1])
      for(let h=j+1;h<points.length&&h<j+3;h++){
        const Q1=points[h]
        if(det(P,Q1)===d){const a=Q1[0]-Q[0],b=Q1[1]-Q[1];assert(a%P[0]===0&&b===(a/P[0])*P[1]);slope++}
      }
    }
  }
  for(let u=1;u<=24;u++)for(let v=1;v<=19;v++)for(let C=0;C<u;C++){
    if((nu+v*C)%u)continue;const D=(nu+v*C)/u
    if(gcd(u,C)===1&&gcd(v,D)===1)direct.add([u,v,C,D].join(','))
  }
  assert(ext.size===direct.size);for(const k of ext)assert(direct.has(k))
  for(let S of [1,2,3,5,6,7,10])if(gcd(S,n)===1)
    for(let u=1;u<=12;u++)for(let C0=0;C0<S;C0++)for(let d0=0;d0<S;d0++)for(let v0=0;v0<S;v0++){
      if(mod(u*d0-C0*v0-nu,S)!==0)continue
      for(let e=1;e<=n;e++)if(n%e===0){
        const w0=mod(v0*inv(e,S),S),t=u*mod(d0*inv(e,S),S)-nu/e
        let count=0
        for(let C=C0;C<u*S;C+=S)if(gcd(C,u)===1)
          for(let w=w0;w<u*S;w+=S)if(mod(C*w-t,u*S)===0)count++
        let expected=0
        for(let C=0;C<u;C++)if(gcd(C,u)===1&&mod(C-C0,gcd(u,S))===0)expected+=gcd(u,S)
        assert(count===expected);crt++
        if(gcd(nu/e,u)>1)crtNonunit++
        if(gcd(u,S)>1)crtShared++
      }
    }
}
const mul=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0n)))
const trans=A=>A[0].map((_,i)=>A.map(r=>r[i]))
const power=(A,r)=>{let B=A;for(let i=1;i<r;i++)B=mul(B,A);return B}
const trace=A=>A.reduce((s,row,i)=>s+row[i],0n)
for(let k=1;k<=100;k++){
 const A=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>BigInt(mod(k*17+i*13+j*23+i*j*k,11)-5)))
 for(let m=1;m<32;m++){const B=A.map((row,i)=>row.map((x,j)=>(m>>i&1)&&(m>>j&1)?x:0n))
  for(let r=1;r<=4;r++){assert(trace(power(mul(B,trans(B)),r))<=trace(power(mul(A,trans(A)),r)));moments++}
 }
}
// Rooted diagonal monotonicity is false: dropping a vertex removes a cancellation.
const Q=[[1n,0n,1n],[100n,0n,-100n],[0n,0n,0n]]
const B=Q.map((row,i)=>row.map((x,j)=>i<2&&j<2?x:0n))
const V=power(mul(Q,trans(Q)),2),W=power(mul(B,trans(B)),2)
const witness={matrix:Q.map(r=>r.map(Number)),retained:[0,1],root:0,full:Number(V[0][0]),compressed:Number(W[0][0])}
assert(witness.compressed>witness.full)
const result={roots,nonunit,phases,edges,slope,crt,crtNonunit,crtShared,moments,rootedDiagonalCounterexample:witness,status:'pass'}
console.log(JSON.stringify(result,null,2))