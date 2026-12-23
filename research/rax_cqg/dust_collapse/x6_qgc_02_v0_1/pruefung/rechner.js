'use strict';
const el=id=>document.getElementById(id);
const fmt=(x,n=3)=>x.toLocaleString('de-CH',{minimumFractionDigits:n,maximumFractionDigits:n}).replace('.',',');
const read=(s,n)=>'<span>'+s+' <b>'+n+'</b></span>';
function update(){
 const p=+el('f').value*Math.PI/180, [h,v]=el('arms').value.split('').map(Number);
 const q=Math.sin(+el('ret').value*Math.PI/2)**2;
 const a=(h+v)/2;
 const z={Z:h*v*Math.cos(p),Y:-h*v*Math.sin(p),X:(h-v)/2}[el('axis').value];
 el('ang').textContent=el('f').value+'°';
 el('signals').innerHTML=read('O0',fmt(q*(a+z)/2))+read('O1',fmt(q*(a-z)/2))+read('Seite',fmt(a*(1-q)))+read('Gesperrt',fmt(1-a));
 el('cond').textContent='p₀ bedingt auf die Mitte · '+(q*a>0?fmt((a+z)/(2*a)):'nicht definiert');
 const r=+el('pol').value/100,l=+el('pl').value,R=+el('rest').value/100;
 const factor=r*.98*10**(-7*l/10),T=factor*R;
 el('polv').textContent=fmt(r*100,0)+' %';el('plv').textContent=fmt(l,2)+' dB';el('restv').textContent=fmt(R*100,0)+' %';
 el('throughput').innerHTML=read('T',fmt(T*100,2)+' %')+read('Verlust',T>0?fmt(-10*Math.log10(T),2)+' dB':'∞')+read('Paare/s',fmt(60.5599125*T,2));
 el('needed').textContent=factor>=.2?'Für T ≥ 20 % braucht es R ≥ '+fmt(20/factor,2)+' %.':'T ≥ 20 % ist mit dieser Auswahl unerreichbar.';
}
const prices=[...document.querySelectorAll('.price')];
function total(){
 let open=0,cents=0;
 for(const x of prices){
  if(x.value===''||!x.validity.valid){open++;continue}
  cents+=Math.round(Number(x.value)*100)*Number(x.dataset.n);
 }
 el('subtotal').innerHTML=read('Erfasste Teilsumme',fmt(cents/100,2)+' $')+read('Offene Positionen',open);
}
el('reset').addEventListener('click',()=>{for(const i of prices)i.value=i.defaultValue;total()});
for(const i of document.querySelectorAll('input,select'))i.addEventListener('input',i.classList.contains('price')?total:update);
update();total();
for(const d of document.querySelectorAll('.live'))d.style.display='block';
