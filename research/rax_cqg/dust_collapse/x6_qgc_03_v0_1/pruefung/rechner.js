(()=>{
'use strict';
const el=id=>document.getElementById(id), show=(id,t)=>el(id).textContent=t, val=id=>Number(el(id).value);
const dec=(x,j)=>x.toFixed(j).replace('.',',');
const pi=Math.PI, A=pi/3600;
function optical(){
 const R=val('phase'),j=val('stell');
 const c=Math.sin(pi/300)**2;
 const x=c+2*Math.sin(A)+1-Math.cos(6*A)+Math.sin(pi/150)*Math.sin(6*A);
 const y=1-(1-c)*Math.cos(pi/150)*Math.cos(6*A);
 const total=.3804048+.127818+.024815+50*(Math.max(x,y)+8*j*pi/180)+100*Math.sin(R/2000);
 show('rr',dec(R,1));show('jj',dec(j,3));show('gesamt',dec(total,3)+' Pp.');show('rest',dec(1-total,3)+' Pp.');
}
function stats(){
 const T=val('t0'),r=val('ratio'),C=val('coh'),q=121.11982504336015/20000;
 const b=-Math.expm1(-.00002),d=-Math.expm1(-.00004),G=q*T*((1-b)+r*(1-d))/2;
 const W=G*(C+.99*.94-1.5)-1.5*(b+d)-.000006;
 let logM=.7*.4*.000006;
 for(const [m,l,a,v] of [[0,5,1,-C],[1,4,.505,.495*.94],[2,4,.505,-.495*.94]]){
  for(const w of [1,-1]){
   const s0=q*T*(a+w*v)/2,s1=q*T*r*(a-w*v)/2,u=1-s0-s1;
   const p=[(s0+u*b)*(1-d),(s1+u*d)*(1-b),s0*d+s1*b+u*b*d];
   const k=m===0?1.5:0,z=(m===1?1:-1)*w;
   const outcomes=[z-k,-z-k,-2*k];
   logM+=l/2*Math.log1p(p.reduce((s,x,i)=>s+x*Math.expm1(-.7*Math.log1p(.4*outcomes[i]/l)),0));
  }
 }
 const miss=Math.min(0,.7*Math.log(500)+8*27000*logM);
 const floor=Math.floor(-Math.expm1(miss)*10000)/100;
 show('tt',dec(T*100,1)+' %');show('rt',dec(r,2));show('cc',dec(C,2));
 show('wout',dec(1e6*W,2));show('power',dec(Math.min(99.99,floor),2)+' %');
 show('note',(miss<=Math.log(.05)?'Die Schranke deckt das Planungsziel von 95 % ab.':'Die Schranke belegt keine 95 % Teststärke.')+' Fester Umfang von 2 808 000 Partnern. Eine Nullgrenze lässt die tatsächliche Teststärke offen. Anzeige nach unten auf höchstens 99,99 % begrenzt.');
}
document.querySelectorAll('.live').forEach(b=>b.style.display='block');
el('opt').addEventListener('input',optical);el('loss').addEventListener('input',stats);
el('reset').onclick=()=>{for(const a of document.querySelectorAll('.live input'))a.value=a.defaultValue;stats();optical()};
stats();optical();
})();
