const M=2147483647,A=16807,K=239847392,F=4.656612875e-10;
function step(x){return x*A%M}
function prev2(x){return Number(BigInt(x)*1475608308n%2147483647n)}
function cell(x){return Math.floor(x*F*70)+70*Math.floor(step(x)*F*48)}
function allowed(k){return mask[Math.floor(k/70)][k%70]}
function recipes(s){
 let a=Math.trunc(s*.17127+1323.5903),v=step((s>>>1)+12534),o=[0,1,2,3],r=[];
 for(let j=0;j<6;j++)a=step(a);
 for(let j=3;j>0;--j){v=step(v);const k=Math.floor(v*(j+1)/M);[o[k],o[j]]=[o[j],o[k]]}
 for(let i=0;i<2;i++){
  const b=[];while(b.length<3){a=step(a);const k=Math.floor(a*30/M);if(!b.includes(k))b.push(k)}
  a=step(a);b.push(30+Math.floor(a*18/M));a=step(step(a));r.push(...o.slice(0,3).map(k=>b[k]));
 }return r
}
function invert(c){
 const x=c[0]%70,y=Math.floor(c[0]/70);
 const lo=Math.max(1,Math.floor(x/(70*F))-1),hi=Math.min(M,Math.ceil((x+1)/(70*F))+1);
 const out=[];
 for(let q=Math.floor(lo*A/M);q<=Math.floor(hi*A/M);q++){
  const l=Math.max(lo,Math.floor((q*M+y/(48*F))/A)-1);
  const h=Math.min(hi,Math.ceil((q*M+(y+1)/(48*F))/A)+1);
  outer: for(let t=l;t<h;t++){
   if(cell(t)!==c[0])continue;
   let u=t;
   for(let j=1;j<5;j++){
    let k=0,n=0;do{u=step(step(u));k=cell(u);n++;}while(!allowed(k)&&n<1000);
    if(k!==c[j])continue outer;
   }
   u=t;
   for(let n=0;n<1000;n++){u=prev2(u);const s=u^K;if(s>0&&s<M)out.push(s);if(allowed(cell(u)))break}
  }
 }
 return [...new Set(out)].sort((a,b)=>a-b)
}
function flask(s){
 const u=s^0x93262e6f,x=(u&4095)-4.5,y=((u>>>12)&4095)-4;
 let a=x*134217727>>>0,b=y*(Math.abs(x)<=1?134217727:y*3483.328+a)>>>0,c=s;
 for(let [r,t,v] of [[13,8,13],[12,16,5],[3,10,15]]){
 a=((a-b-c)^(c>>>r))>>>0;b=((b-a-c)^(a<<t))>>>0;c=((c-a-b)^(b>>>v))>>>0
 }
 const k=Math.floor(c/252645135),cuts=[0,4,6,25,12,39,52,9,21,64,78,92,104,118,18,32,44,0];
 let z=c+(c<2147483648)+(c===0)-k+(c%252645135<cuts[k]&&(c<0xc3c3c3c7||c>=0xc3c3c401));
 z=((z+(c>2147483648))>>>1)+(c===4294967295);
 for(let i=0;i<=s%4;i++)z=step(z);
 const draw=n=>Math.floor((z=step(z))*n/M);
 let r=draw(100)+1;
 if(r<=65)return Math.min(Math.floor(draw(100)/10),5);
 if(r<=70)return 6;
 if(r<=99){draw(101);return 7+draw(6)}
 const t=draw(100001);return t===666?13:t===79?14:15+draw(2)
}
