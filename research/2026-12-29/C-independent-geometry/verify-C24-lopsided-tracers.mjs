function verify(){
let dims=[0,0,0],big=[0,0,0],full4=0,otherEven=0;
let margins={lo4H:1e10,hi35H:-1e10,hi4J:-1e10,lo35J:1e10,hi4K:-1e10};
function polys(x,t){let B=[[0,1]];for(const u of x){let n=B.length;for(let i=0;i<n;i++)B.push([u+B[i][0],-B[i][1]]);}
let v=0,w=0;for(const [u,j] of B){let y=Math.max(t-u,0);v+=j*y;w+=j*y*y;}return [v,w];}
function check(r,q,s){if(q+r<=530||new Set([r,q,...s]).size!==s.length+2)return;
let x=[r,q,...s],k=x.length,T=s.reduce((i,j)=>i+j,0);if(T>=470||T<=37)return;
if(k<=5)dims[k-3]++;
if(k===4){let a=polys(x,499.9999)[0]+.001*polys(x,290)[0];if(!(a<=-.010))throw Error('global K');margins.hi4K=Math.max(margins.hi4K,a/1000);full4++;}
if(q<=490)return;
let [f,b]=polys(x,225),fs=polys(x,205)[0],H=b-900*f+450*fs;
if(k<=5){big[k-3]++;if(k===4){if(H<2738)throw Error('quartic H');margins.lo4H=Math.min(margins.lo4H,H/1e6);}
else {if(H>0)throw Error('odd H');margins.hi35H=Math.max(margins.hi35H,H/1e6);}}
if(k>=4){let dx=Math.max(T-225,0),dy=Math.max(T-205,0);
let kk=450*dy-900*dx-dx*dx, val=(k===4?2*s[0]*s[1]:0)+(k%2?-kk:kk);
if(H!==val||kk<0)throw Error('full sign'); if(k>5)otherEven++;}
let J=(polys(x,489)[1]-polys(x,250)[1])/2;
if(k===4){margins.hi4J=Math.max(margins.hi4J,J/1e6);if(J>-1148.5)throw Error('J4');}
if(k===3||k===5){margins.lo35J=Math.min(margins.lo35J,J/1e6);if(J< -220.5)throw Error('Jodd');}
}
for(let r of [271,272])for(let q=259;q<695;q+=7){let t=1000-q-r;if(t<=37)continue;check(r,q,[t]);
for(let a=38;a<t/2;a+=9)check(r,q,[a,t-a]);for(let a=38;a<t/3;a+=11)for(let b=a+1;b<(t-a)/2;b+=13)check(r,q,[a,b,t-a-b]);
if(q>490)for(let a=38;a<t/4;a+=13)for(let b=a+1;b<(t-a)/3;b+=13)for(let c=b+1;c<(t-a-b)/2;c+=13)check(r,q,[a,b,c,t-a-b-c]);}
return{ranksAll:dims,ranksLargeQ:big,fullQuartics:full4,additionalRank6Tests:otherEven,margins,integerScale:1000};
}
console.log(JSON.stringify(verify(),null,2));
