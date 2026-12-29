// B54 finite exact sign & scale certificates (angles scaled by 1000).
function chk(v){if(!v)throw Error("failure")}
function sum(a,t,step){let z=0;for(let m=0;m<(1<<a.length);m++){let s=0,k=0;for(let j=0;j<a.length;j++)if(m>>j&1){s+=a[j];k++}z+=(k%2?-1:1)*(step?(s<t?1:0):Math.max(t-s,0))}return z}
let n2=0,n3=0,ladder=0;
for(let r=190;r<=230;r++)for(let p=60;p<=90;p++){chk(sum([r,p],50,true)-sum([r,p],100,true)===1);chk(sum([r,p],50,false)-sum([r,p],100,false)<0);n2++}
for(let r=150;r<=240;r++)for(let p1=25;p1<=45;p1++)for(let p2=55;p2<=75;p2++){let a=[r,p1,p2];chk(sum(a,77,true)-sum(a,125,true)===-1);chk(sum(a,77,false)-sum(a,125,false)===p1+p2-77);n3++}
for(let k=1;k<=10;k++)for(let g=1;g<=17;g++){let a=Array.from({length:k},(_,i)=>200+g+i*2);let s=a.reduce((x,y)=>x+y,0),t1=s-Math.min(...a)+1,t2=s+1;let sign=k%2?-1:1;chk(sum(a,t1,true)-sum(a,t2,true)===-sign);chk(sum(a,t1,false)-sum(a,t2,false)===sign*(s-t1));ladder++}
chk(230+90+100===420&&240+45+75+125===485);
chk(90<100&&60>50&&190>100);chk(75<77&&25+55>77&&45+75<125&&150>125);
chk(4n*2n*1000n>76n*21n*5n); // (4/21)*(2/5)>.076
chk(96n*100n>8n*1183n); // 96/1183>.08
console.log(JSON.stringify({passed:true,two_marker_step_sign:n2,three_marker_step_sign:n3,any_fixed_k_subset_identity:ladder,strict_power_budget:[420,485],finite_checks_only:true,lean_run:false},null,2));