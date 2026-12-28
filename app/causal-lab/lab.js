// SPDX-License-Identifier: Apache-2.0
'use strict';
(()=>{
const $=id=>document.getElementById(id);
const put=(id,s)=>{$(id).textContent=s};
const hide=(id,yes=true)=>{$(id).hidden=yes};
const fmt=(x,d=2)=>Math.abs(x)>1e5||(x!==0&&Math.abs(x)<.001)?x.toExponential(2):x.toLocaleString('de-CH',{maximumFractionDigits:d});
const make=(tag,s,css='')=>{const el=document.createElement(tag);el.textContent=s;el.className=css;return el};
const download=(name,data)=>{
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify({schema:'x6.causal-lab/1',version:'1.0.0',...data},null,2)],{type:'application/json'}));
  a.download='X6-'+name+'.json';document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(a.href),20000);
};
function nav(){
  const p=['signal','modell','nachweis'].includes(location.hash.slice(1))?location.hash.slice(1):'signal';
  for(const link of document.querySelectorAll('nav a')){
    const id=link.hash.slice(1);
    hide(id,id!==p);
    if(id===p)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current');
  }
  window.scrollTo(0,0);plot();
}
let report=null,lo=0,hi=0,page=0,revision=0;
const pageSize=6;
function stale(msg='Eingabe geändert. Bitte erneut prüfen.'){
  report=null;
  $('saveSignal').disabled=true;hide('plotarea');hide('alarms');
  put('message',msg);$('message').className='warn';
}
function plot(){
  const canvas=$('trace'),w=canvas.clientWidth,h=canvas.clientHeight;
  if(!report||w<5||h<5)return;
  const ratio=Math.min(3,window.devicePixelRatio||1);
  canvas.width=w*ratio;canvas.height=h*ratio;
  const g=canvas.getContext('2d');g.scale(ratio,ratio);
  const L=60,R=w-13,T=14,B=h-30;
  const {values,baseline,observation}=report;
  let min=Infinity,max=-Infinity;
  for(let j=lo;j<=hi;j++){min=Math.min(min,values[j]);max=Math.max(max,values[j]);}
  const span=max-min||1;
  const X=i=>L+(i-lo)/(hi-lo)*(R-L),Y=y=>B-((y-min)/span*.9+.05)*(B-T);
  g.fillStyle='#e7f0f1';g.fillRect(L,T,Math.max(0,X(Math.min(hi,baseline))-L),B-T);
  const events=observation?.events||[];
  for(const e of events){
    if(e.end<lo||e.start>hi||e.type==='loud')continue;
    g.fillStyle='#315bc11a';
    g.fillRect(X(Math.max(lo,e.start)),T,Math.max(2,X(Math.min(e.end,hi))-X(Math.max(lo,e.start))),B-T);
  }
  g.font='12px system-ui';g.lineWidth=1;
  g.textAlign='right';
  for(let j=0;j<=4;j++){
    const y=min+(max-min)*(j/4);
    if(max===min&&j)continue;
    g.fillStyle='#465c69';g.fillText(fmt(y),L-6,Y(y)+4,L-8);
    g.strokeStyle='#d7e0e2';g.beginPath();g.moveTo(L,Y(y));g.lineTo(R,Y(y));g.stroke();
  }
  const ticks=w<420?2:5;
  g.fillStyle='#465c69';
  for(let j=0;j<=ticks;j++){
    const i=Math.round(lo+(hi-lo)*j/ticks);
    g.textAlign=j===0?'left':j===ticks?'right':'center';
    g.fillText(i,X(i),h-8);
  }
  // Preserve peaks in long series by drawing each screen column's min and max.
  g.beginPath();g.strokeStyle='#4a6878';g.lineWidth=1.15;
  if(hi-lo<2*w){
    for(let i=lo;i<=hi;i++)g.lineTo(X(i),Y(values[i]));
  }else{
    let i=lo;
    while(i<=hi){
      const x=Math.floor(X(i));let a=values[i],b=a;
      while(i<=hi&&Math.floor(X(i))===x){a=Math.min(a,values[i]);b=Math.max(b,values[i]);i++}
      g.lineTo(x,Y(a));g.lineTo(x,Y(b));
    }
  }
  g.stroke();
  for(const e of events){
    if(e.peak<lo||e.peak>hi)continue;
    const x=X(e.peak),y=Y(values[e.peak]);
    if(e.type==='loud'){g.fillStyle='#bb491f';g.beginPath();g.arc(x,y,4.6,0,Math.PI*2);g.fill()}
    else{g.fillStyle='#315bc1';g.fillRect(x-4,y-4,8,8)}
  }
  put('range','Messindex '+lo+' bis '+hi+' · Amplitude');
  hide('full',lo===0&&hi===values.length-1);
}
new ResizeObserver(plot).observe($('trace'));
$('full').onclick=()=>{lo=0;hi=report.values.length-1;plot()};
function showEvents(){
  const {observation:{events},values,times}=report;
  const kinds={impulse:'Laut · Impuls',level:'Leise · Lage',spread:'Leise · Streuung'};
  $('events').replaceChildren();
  put('total',events.filter(e=>e.type==='loud').length+' laut · '+events.filter(e=>e.type==='quiet').length+' leise');
  for(const e of events.slice(page*pageSize,(page+1)*pageSize)){
    const b=make('button','');
    const lab=make('span','');lab.append(make('span','',e.type+' dot'),kinds[e.kind]+(e.direction>0?' ↑':' ↓'));
    const t=times?' · t am Maximum = '+String(times[e.peak]):'';
    b.append(lab,make('span','Index '+e.start+(e.end!==e.start?'–'+e.end:'')+t+' · Score '+fmt(e.score)+' · Fenster '+e.window,'hint'));
    b.onclick=()=>{
      const pad=Math.max(36,e.window);
      lo=Math.max(0,e.start-pad);hi=Math.min(values.length-1,e.end+pad);plot();
      put('guidance','Spitzenwert des Scores bei Index '+e.peak+'. '+({impulse:'Einzelwert mit der Rohaufzeichnung und dem Messbereich vergleichen.',level:'Den längerfristigen Mittelwert mit einer zweiten stabilen Referenz vergleichen.',spread:'Rauschpegel, Verstärkung und zeitliche Abhängigkeit separat prüfen.'})[e.kind]);
      $('plotarea').scrollIntoView({block:'center'});
    };
    $('events').append(b);
  }
  put('page',(page+1)+' / '+Math.ceil(events.length/pageSize));
  $('prev').disabled=!page;$('next').disabled=(page+1)*pageSize>=events.length;
  hide('pager',events.length<=pageSize);
  hide('alarms',false);
}
$('prev').onclick=()=>{page--;showEvents()};$('next').onclick=()=>{page++;showEvents()};
function analyse(){
  stale('');put('guidance','');page=0;
  try{
    const source=$('source').value, own=source==='own',baseline=Number($('baseline').value);
    const {values,times}=own?X6IO.parse($('samples').value,$('format').value):{values:X6IO.demo(source),times:null};
    if(!Number.isInteger(baseline)||baseline<128||baseline>=values.length)throw Error('Mindestens 128 Referenzwerte und ein nachfolgender Messwert sind nötig.');
    let mn=values[0],mx=mn;
    for(const x of values){mn=Math.min(x,mn);mx=Math.max(x,mx)}
    if(!Number.isFinite(mx-mn))throw Error('Bitte die Messwerte umskalieren.');
    const guard=X6Guard.check(values,baseline);
    const accepted=!own||$('independent').checked;
    const reasons=guard.reasons.slice();
    if(!accepted)reasons.push('Stabile Bedingungen und annähernd unabhängiges Rauschen sind ungeklärt.');
    const observation=!reasons.length?X6Signal.detect(values,baseline):null;
    report={area:'signal',source,baseline,values,times,conditionsConfirmed:own?accepted:null,guard,reasons,observation,
      thresholds:X6Signal.thresholds,windows:X6Signal.windows,scope:'Exploratory only. Indices start at 0. No causal attribution.'};
    const n=observation?.events.length;
    $('message').className=observation?.quietReady?'':'warn';
    put('message',observation?(n?n+(n===1?' Abschnitt gemeldet.':' Abschnitte gemeldet.'):'Keine Meldung im Prüfbereich.')+
      (observation.quietReady?'':' Leise Veränderungen erfordern mindestens 24 Werte nach der Referenz. Nur Impulstest verfügbar.'):'Enthaltung · '+reasons.join(' '));
    put('caption',(own?'Eigene Messreihe':'Synthetisches Beispiel')+' · '+values.length+' Werte');
    put('stats',observation?'Median '+fmt(observation.center,3)+' · Robuste Streuung '+fmt(observation.scale,3):'Keine Detektion');
    if(n)showEvents();
    $('saveSignal').disabled=false;
    lo=0;hi=values.length-1;hide('plotarea',false);plot();
  }catch(e){stale(e.message)}
}
$('analyse').onclick=analyse;
$('source').onchange=()=>{
  revision++;
  const own=$('source').value==='own';hide('ownRow',!own);
  $('baseline').value=128;$('independent').checked=false;
  if(own)stale('Bitte das Format wählen und Messwerte einlesen.');else analyse();
};
for(const id of ['format','samples','baseline','independent']){
  $(id).oninput=()=>{revision++;if(id!=='independent')$('independent').checked=false;stale()};
}
$('file').onchange=async()=>{
  const file=$('file').files[0];
  if(!file)return;
  const id=++revision;$('samples').value='';$('independent').checked=false;
  stale('Datei wird gelesen …');
  try{
    if(file.size>8*1024*1024)throw Error('Datei ist grösser als 8 MiB.');
    const text=await file.text();if(id!==revision)return;
    $('samples').value=text;stale('Datei eingelesen. Format und Referenz prüfen.');
  }catch(e){if(id===revision)stale(e.message)}
  finally{$('file').value=''}
};
$('saveSignal').onclick=()=>{if(report)download('Signal',report)};
// Bridge model. Each observation changes the candidate set, never the assumptions.
const M=X6Model, edge=i=>M.edges[i].split('').join('–');
const label={'1':'Ja','0':'Nein','?':'Offen'};
const verdict={pass:'Grenze eingehalten',fail:'Grenze verletzt',open:'Urteil offen',conflict:'Widerspruch',invalid:'Nicht überall zulässig'};
let state='1??1??',proposal=null,origin=null,history=[],result,change;
const selectors=M.edges.map((id,i)=>{
  const l=make('label',edge(i));const s=make('select','');s.id='edge'+id;
  for(const v of ['?','1','0'])s.add(new Option(label[v],v));
  s.onchange=()=>answer(i,s.value);
  l.append(s);$('edges').append(l);
  for(const key of ['remove','add'])$(key).add(new Option(edge(i),i));
  return s;
});
const list=t=>M.edges.flatMap((_,i)=>t[i]==='1'?[edge(i)]:[]).join(', ');
function sample(tree){
  const fig=make('figure',''),p=M.peak(tree),pass=p<25000;
  const pts={A:[29,81],B:[114,26],C:[199,81],D:[114,136]};
  const color=pass?'#00736b':'#a84016';
  const vertices=Object.keys(pts);
  let svg='<svg role="img" viewBox="0 0 228 162" aria-label="'+list(tree)+'">';
  M.edges.forEach(([a,b],i)=>{
    if(tree[i]!=='1')return;
    svg+='<line x1="'+pts[a][0]+'" y1="'+pts[a][1]+'" x2="'+pts[b][0]+'" y2="'+pts[b][1]+'" stroke="'+color+'" stroke-width="3"/>';
  });
  for(const v of vertices){
    const [x,y]=pts[v];
    svg+='<circle cx="'+x+'" cy="'+y+'" r="20" fill="#f1f6f6" stroke="'+color+'"/><text x="'+x+'" y="'+(y+6)+'" fill="#143342" text-anchor="middle" font-size="19">'+v+'</text>';
  }
  // Only fixed labels and precomputed coordinates enter this markup.
  fig.innerHTML=svg+'</svg>';fig.append(make('figcaption',(pass?'Pfad':'Stern')+' · '+fmt(p)));
  $('worlds').append(fig);
}
function answer(i,v){
  history.push({edge:M.edges[i],from:state[i],to:v});
  state=state.slice(0,i)+v+state.slice(i+1);
  $('example').value='user';render();
}
function render(){
  selectors.forEach((s,i)=>s.value=state[i]);
  result=M.solve(state);
  const {status,paths,stars,depth,next,conflict}=result;
  put('verdict',verdict[status]);
  put('counts',paths.length+(paths.length===1?' Pfad':' Pfade')+' · '+stars.length+(stars.length===1?' Stern':' Sterne'));
  $('worlds').replaceChildren();$('compatible').replaceChildren();
  for(const t of [...paths,...stars])$('compatible').append(make('li',list(t)+' · '+fmt(M.peak(t))));
  if(paths.length)sample(paths[0]);if(stars.length)sample(stars[0]);
  const q=$('question');q.replaceChildren();q.className=status==='conflict'?'warn':'';
  hide('fullset',status==='conflict');hide('changes',status==='conflict');put('repair','');
  if(status==='conflict'){
    q.textContent='Kleinster Widerspruch unter der Baumannahme · '+conflict.map(i=>edge(i)+' '+label[state[i]]).join(', ')+'. Bitte die Angaben kontrollieren.';
    change=null;return;
  }
  if(depth){
    q.append(make('strong','Gibt es '+edge(next[0])+'? '));
    for(const v of ['1','0']){
      const b=make('button',label[v],v==='0'?'secondary':'');b.onclick=()=>answer(next[0],v);q.append(b);
    }
    q.append(make('div',depth===1?'Diese Frage entscheidet das Urteil.':'Höchstens '+depth+' gezielte Fragen bis zum Urteil.','hint'));
  }else q.textContent='Alle passenden Bäume liefern dasselbe Lasturteil.';
  const choices=state==='001?1?'?[2,1]:[4,2];
  $('remove').value=choices[0];$('add').value=choices[1];effect();
}
function effect(){
  const i=Number($('remove').value),j=Number($('add').value);
  const tx=M.intervene(state,i,j);change={remove:M.edges[i],add:M.edges[j],...tx};
  $('counter').replaceChildren();
  const reasons={missing:'Ausgangsbrücke fehlt',present:'Neue Brücke bereits vorhanden',same:'Gleiche Brücke gewählt',disconnected:'Netz wäre getrennt'};
  for(const r of tx.rows){
    $('counter').append(make('li',list(r.before)+' → '+(r.after?list(r.after)+' · '+fmt(M.peak(r.before))+' → '+fmt(M.peak(r.after)):reasons[r.reason])));
  }
  const deltas=tx.rows.filter(r=>r.after).map(r=>M.peak(r.after)-M.peak(r.before));
  const summary=tx.invalid?tx.invalid+' von '+tx.rows.length+' Varianten erlauben diesen Tausch nicht.':
    'Änderung der Spitze je nach Variante · '+Array.from(new Set(deltas)).sort((a,b)=>a-b).map(x=>(x>0?'+':'')+fmt(x)).join(' oder ')+'.';
  $('effect').className=tx.invalid?'warn':'';
  put('effect',verdict[tx.status]+' · '+summary);
}
for(const k of ['remove','add'])$(k).onchange=()=>{put('repair','');effect()};
$('suggest').onclick=()=>{
  const safe=[];
  for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(M.intervene(state,i,j).status==='pass')safe.push([i,j]);
  if(!safe.length){put('repair','Kein einzelner Tausch gewährleistet die Grenze in allen Varianten.');return}
  $('remove').value=safe[0][0];$('add').value=safe[0][1];effect();
  put('repair',safe.length+' passende Tauschmöglichkeiten · '+safe.map(([i,j])=>edge(i)+' → '+edge(j)).join(' oder ')+'.');
};
$('example').onchange=()=>{state=$('example').value;origin=null;history=[];render()};
$('statement').oninput=()=>{proposal=null;hide('adopt');put('review','')};
$('translate').onclick=()=>{
  proposal=null;hide('adopt');
  try{
    proposal=X6Language.parse($('statement').value);
    $('review').className='';
    $('review').replaceChildren(make('strong','Vorschlag vor Übernahme prüfen'));
    for(const f of proposal.fields)$('review').append(make('div',f.sentence+' → '+edge(f.index)+' '+label[f.value]));
    $('review').append(make('p',Array.from(proposal.state,(v,i)=>edge(i)+' '+label[v]).join(' · ')));
    hide('adopt',false);
  }catch(e){put('review',e.message+' Bisherige Angaben bleiben bestehen.');$('review').className='warn'}
};
$('adopt').onclick=()=>{
  if(!proposal)return;
  origin=proposal;state=origin.state;history=[];$('example').value='user';
  $('dictate').open=false;hide('adopt');put('review','');render();
};
$('saveModel').onclick=()=>download('Bruecken',{area:'bridges',assumptions:'N262–N264, 4 stems, 3 edges, connected, d=4.80, max |R| < 25000',edges:M.edges,state,origin,history,result,change});
window.addEventListener('hashchange',nav);
render();analyse();nav();
})();
