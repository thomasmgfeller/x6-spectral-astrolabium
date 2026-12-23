'use strict';
const by=id=>document.getElementById(id);
const control=document.querySelector('#calc');
const inputs=[...control.querySelectorAll('input')];
const fmt=(x,n=3)=>x.toFixed(n).replace('.',',');
function render(){
 const [D,A,S,B,V,T,O]=inputs.map(e=>{by(e.id+'Val').textContent=e.value.replace('.',',');return Number(e.value)});
 const d=D/1000,a=A/1e6,s=S/1000,b=B/1e6,k=7800,c=(k*.35/2)**2;
 const u=k*(a*s+b*d)/2,phi=.002748755384+V*.0506;
 const l=d*s/.27**2+c*a*b-.5*Math.log1p(-.000992);
 const H=(s*s+d*d/4)/.27**2+c*(b*b+a*a/4)-Math.log1p(-.000992);
 const ep=Math.expm1(l)+Math.sin((phi+u)/2);
 const total=100*(ep/(1-2*ep)+Math.tanh(H/4)+.002967/2+.00168731);
 by('resultPhase').textContent=fmt(1000*(phi+u),4)+' mrad';
 by('resultP').textContent=fmt(total,4)+' Prozentpunkte';
 by('crit').textContent=1000*(phi+u)>5||total>1?'Mindestens ein Ziel überschritten':'Beide Teilziele im Szenario eingehalten';
 by('motion').textContent=T<1.993574283?'Streng kleinere Bewegung':'Einzelfleck durch Bewegung nicht ausgeschlossen';
 by('width').textContent=fmt((O-9.66898521)/2,4)+' mm je Seite';
}
control.addEventListener('input',render);
by('reset').addEventListener('click',()=>{inputs.forEach(e=>e.value=e.defaultValue);render()});
control.style.display='block';
render();
