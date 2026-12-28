// SPDX-License-Identifier: Apache-2.0
// Local analysis. Only the three public, same-origin results files are fetched.
(() => {
  'use strict';
  const $=id=>document.getElementById(id);
  const elt=(tag,text,cls)=>{
    const el=document.createElement(tag);
    if(text!=null)el.textContent=text;
    if(cls)el.className=cls;
    return el;
  };
  const fmt=(v,n=2)=>v==null?'–':v.toFixed(n).replace('.',',');
  const pct=v=>fmt(100*v,1)+' %';
  const names={sensor:'Primärsensor',cable:'Primärleitung',local:'Messort',source:'Quelle',
    converter:'Wandler',processing:'Auswertung',export:'Übertragung'};
  const list=ids=>ids.map(id=>names[id]).join(' · ');
  const cap=8*1024*1024;
  let multi=null, traces=null, single=null, values=null;
  const serial={single:0,multi:0};
  function invalidate(mode) {
    $(mode+'Error').textContent='';
    if(mode==='multi') {
      $('dataPanel').hidden=$('diagnosis').hidden=true;
      multi=traces=null;
    } else {
      $('singleResults').hidden=true;
      single=values=null;
    }
  }
  function download(name,content,type) {
    const link=elt('a');
    link.download='X6-NS30-'+name;
    link.href=URL.createObjectURL(new Blob([content],{type}));
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),60000);
  }
  function save(report) {
    if(report) download(report.input.mode+'.json',JSON.stringify(report,null,2)+'\n','application/json');
  }
  $('exportMulti').onclick=()=>save(multi);
  $('exportTrace').onclick=()=>save(single);
  $('csv').onclick=()=>{
    if(multi&&$('case').value!=='own')download('demo.csv',multi.input.text,'text/csv');
  };
  function canvas(id) {
    const el=$(id),w=el.clientWidth,h=el.clientHeight;
    if(!w||!h)return null;
    const scale=Math.min(3,window.devicePixelRatio||1);
    el.width=w*scale;el.height=h*scale;
    const pen=el.getContext('2d');
    pen.scale(scale,scale);pen.font='12px system-ui';
    return {pen,w,h};
  }
  function line(p,x,y,u,v,color,width=1) {
    p.strokeStyle=color;p.lineWidth=width;p.beginPath();p.moveTo(x,y);p.lineTo(u,v);p.stroke();
  }
  function drawMulti() {
    if(!multi||!traces||$('vergleich').hidden)return;
    const frame=canvas('traces'); if(!frame)return;
    const {pen:p,w,h}=frame, r=multi.comparison;
    const stop=r.index+(r.kind==='impulse'?1:128);
    const a=r.index-16,b=stop+16;
    const left=w<440?62:99, right=w-10;
    const x=i=>left+(right-left)*(i-a+.5)/(b-a);
    const step=(right-left)/(b-a), lane=(h-28)/5;
    const labels=w<440?['Primär','Zweiter','Quelle','Referenz','Abgriff']:['Primärspur','2. Sensor','Quelle','Referenz','Abgriff'];
    p.fillStyle='#dbf4ed';
    p.fillRect(x(r.index)-step/2,2,(stop-r.index)*step,h-31);
    const rows=r.channels.map(ch=>{
      if(!traces[ch.id])return null;
      const v=traces[ch.id],ref=v.slice(0,512),unit=Math.max(...ref.map(Math.abs));
      if(!(unit>0))return null;
      const offset=ref[0]/unit, centered=ref.map(v=>v/unit-offset);
      const m=centered.reduce((s,v)=>s+v,0)/512;
      const sd=Math.sqrt(centered.reduce((s,v)=>s+(v-m)**2,0)/511);
      const z=v.slice(a,b).map(y=>(y/unit-offset-m)/sd);
      return z.every(Number.isFinite)?z:null;
    });
    let max=1;
    for(const row of rows)if(row)for(const z of row)max=Math.max(max,Math.abs(z));
    rows.forEach((row,j)=>{
      const y=(j+.5)*lane;
      p.textAlign='left';p.fillStyle='#284654';p.fillText(labels[j],0,y+4,left-5);
      line(p,left,y,right,y,'#c8d7d9');
      if(!row){p.fillStyle='#77542a';p.fillText('Keine darstellbare Spur',left+6,y-4,right-left-10);return;}
      p.beginPath();
      row.forEach((z,k)=>p.lineTo(x(k+a),y-(z/max)*lane*.43));
      p.strokeStyle='#25475d';p.lineWidth=1.3;p.stroke();
    });
    p.fillStyle='#49616e';
    for(const [i,align] of [[a,'left'],[r.index,'center'],[b-1,'right']]){
      if(i===r.index && x(i)-x(a)<66)continue;
      p.textAlign=align;p.fillText(i,x(i),h-7);
    }
    $('clock').textContent='Index '+r.index+' · t = '+r.time+' · Skala ±'+max.toPrecision(3).replace('.',',')+' σ';
  }
  function compare() {
    invalidate('multi');
    try {
      const example=$('case').value,own=example==='own';
      const kind=$('kind').value,direction=Number($('direction').value);
      const text=own?$('multiText').value:example==='weakTap'?X6Report30.weakTap(kind,direction):X6Channels.demo(example,kind,direction);
      const input={mode:'channels',text,kind,direction,index:own?$('target').valueAsNumber:640,
        calibrated:!own||$('calibrated').checked};
      if(example==='weakTap')input.example=example;
      multi=X6Report30.create(input);
      traces=X6Channels.parse(text);
      const r=multi.comparison, box=$('outcome');
      box.dataset.status=r.status;
      const title={hold:'Enthaltung',conflict:'Widerspruch',open:'Mehrere Erklärungen',single:'Ein Modellkandidat'}[r.status];
      box.replaceChildren(elt('strong',title+(r.candidates.length?' · '+list(r.candidates):'')),
        elt('span',!input.calibrated?'Zeitabgleich oder Empfindlichkeit sind unbestätigt.':r.message));
      if(multi.counterexample) {
        box.dataset.status='counterexample';
        box.replaceChildren(elt('strong','Fehlzuordnung · '+list(r.candidates)),
          elt('span','Der simulierte Fehler sitzt im Sensor. Das Signal am Abgriff ist auf ein Achtel abgeschwächt. Für diese Gegenprobe wurde die Empfindlichkeit absichtlich falsch bestätigt.'));
      }
      $('dataPanel').hidden=$('diagnosis').hidden=false;
      $('evidence').replaceChildren();
      for(const item of r.channels) {
        const row=elt('div',null,'channel');
        const label=elt('div');label.append(elt('strong',item.title),elt('small','Prüfwert '+fmt(item.score)));
        const badge=item.value==='1'?['Ja','yes']:item.value==='0'?['Nein','no']:['Offen','unknown'];
        row.append(label,elt('span',badge[0],'badge '+badge[1]),elt('span',item.reason,'hint'));
        $('evidence').append(row);
      }
      const empty=r.status==='hold'?'Nicht gewertet':'Keine Übereinstimmung';
      $('before').textContent=list(r.before)||empty;
      $('after').textContent=list(r.candidates)||empty;
      $('next').textContent=multi.counterexample?'Die Zuordnung ist falsch. Empfindlichkeit des Abgriffs mit einem bekannten Prüfsignal kontrollieren.':r.next;
      drawMulti();
    } catch(e) {invalidate('multi');$('multiError').textContent=e.message;}
  }
  function drawSeries() {
    if(!single||!values||$('signal').hidden)return;
    const frame=canvas('series');if(!frame)return;
    const {pen:p,w,h}=frame,r=single.adaptive,n=values.length;
    let lo=values[0],hi=lo;
    for(const v of values){lo=Math.min(lo,v);hi=Math.max(hi,v);}
    const mid=hi/2+lo/2,scale=Math.max(Math.abs(hi-mid),Math.abs(lo-mid))||1;
    const x=i=>8+(w-16)*i/(n-1);
    const y=v=>16+(h-48)*(.5-.5*((v-mid)/scale));
    function band(a,b,color) {
      p.fillStyle=color;p.fillRect(x(a),9,Math.max(1,x(Math.min(n-1,b+1))-x(a)),h-34);
    }
    band(0,r.baseline-1,'#e3ecee');
    for(const m of r.masks)band(m.start,m.end,'#fce4c7');
    if(r.stopAt!==null||!r.ok)band(r.ok?r.stopAt:r.baseline,n-1,'#fce4c7');
    p.strokeStyle='#395c70';p.lineWidth=1;p.beginPath();
    values.forEach((v,i)=>p.lineTo(x(i),y(v)));p.stroke();
    for(const e of r.events) {
      const a=x(e.start),u=y(values[e.start]);
      p.fillStyle=e.kind==='impulse'?'#bb491f':'#315bc1';
      if(e.kind==='impulse'){p.beginPath();p.arc(a,u,5,0,Math.PI*2);p.fill();}
      else {p.fillRect(a-4,u-4,8,8);p.fillRect(a,h-27,Math.max(3,x(e.end)-a),3);}
    }
    p.fillStyle='#49616e';
    for(const [i,align] of [[0,'left'],[Math.floor(n/2),'center'],[n-1,'right']]){
      p.textAlign=align;p.fillText(i,x(i),h-6);
    }
    $('seriesInfo').textContent='Adaptiver Versuch · '+n+' Werte nach Index · Bereich '+lo.toPrecision(4)+' bis '+hi.toPrecision(4)+' in Eingabeeinheiten. Markiert ist die erste Meldung pro Ereignis.';
  }
  function overview(node,label,r) {
    node.replaceChildren(elt('div',label,'eyebrow'));
    if(!r.ok){node.append(elt('strong','Keine Wertung'),elt('p',r.reasons.join(' ')));return;}
    const gaps=r.masks||[], lost=gaps.reduce((s,g)=>s+g.end-g.start+1,0);
    const end=r.stopAt??values.length;
    const coverage=(end-r.baseline-lost)/(values.length-r.baseline);
    const imp=r.events.filter(e=>e.kind==='impulse').length;
    const status=r.stopAt!==null?'Stopp bei '+r.stopAt:gaps.length&&gaps.at(-1).end===values.length-1?'Pause bis zum Ende':
      gaps.length?gaps.length+(gaps.length===1?' Pause':' Pausen')+' · fortgesetzt':'Durchgehend gewertet';
    node.append(elt('strong',status),elt('p','Impulse '+imp+' · Pegel '+(r.events.length-imp)+' · Abdeckung '+pct(coverage)));
    if(r.stopAt!==null)node.append(elt('p',r.stopReason+' Frühere Meldungen bleiben unsicher.','hint'));
    if(r.diagnostics?.heavy||r.updates?.some(u=>u.heavy))
      node.append(elt('p','Die Rauschwerte enthalten grosse Ausschläge. Die Impulsschwelle ist erhöht.','hint'));
  }
  function run() {
    invalidate('single');
    try {
      const own=$('source').value==='own';
      const data={mode:'trace',text:own?$('singleText').value:X6Demo.generate($('source').value).join('\n'),
        format:own?$('format').value:'single',baseline:own?$('baseline').valueAsNumber:512};
      single=X6Report30.create(data);
      values=X6IO.parse(data.text,data.format).values;
      $('singleResults').hidden=false;
      overview($('fixed'),'NS20 · fest',single.ar);
      overview($('adaptive'),'NS23 · experimentell',single.adaptive);
      const log=$('history'),r=single.adaptive;
      log.replaceChildren();
      if(r.ok)log.append(elt('p','Anfänglicher AR-Koeffizient φ = '+fmt(r.phi,3)+'. Die ursprüngliche Mittellage bleibt fest.','hint'));
      const entries=[];
      for(const m of r.masks)entries.push([m.start,'Pause '+m.start+'–'+m.end+' · '+m.reason]);
      for(const u of r.updates)entries.push([u.at,'Neue Schätzung ab '+u.at+' · φ = '+fmt(u.phi,3)+' · Streuung der Vorhersagefehler '+u.innovationScale.toPrecision(4)]);
      for (const [label,analysis] of [['NS20',single.ar],['NS23',r]])for(const e of analysis.events)
        entries.push([e.start,label+' · '+(e.kind==='impulse'?'Impuls':'Pegel')+(e.direction===1?' ↑':' ↓')+
          ' ab Index '+e.start+' · höchster Prüfwert '+fmt(e.score)+' bei '+e.peak]);
      entries.sort((a,b)=>a[0]-b[0]);
      for(const [,line] of entries.slice(0,100))log.append(elt('div',line,'entry'));
      if(entries.length>100)log.append(elt('p','Erste 100 Einträge. Der Export enthält alle Meldungen.'));
      drawSeries();
    } catch(e){invalidate('single');$('singleError').textContent=e.message;}
  }
  function table(id,headers,rows) {
    const t=elt('table'),head=t.createTHead().insertRow(),body=t.createTBody();
    for(const text of headers){
      const th=elt('th',text);th.scope='col';head.append(th);
    }
    for(const [text,...values] of rows) {
      const tr=body.insertRow(),th=elt('th',text);th.scope='row';tr.append(th);
      for(const v of values)tr.insertCell().textContent=String(v);
    }
    $(id).replaceChildren(t);
  }
  async function read(file) {
    const r=await fetch(file);
    if(!r.ok)throw new Error();
    return r.json();
  }
  async function study() {
    if(!$('findings').hidden||$('studyState').dataset.loading)return;
    $('studyState').dataset.loading='1';
    $('studyState').textContent='Lade die drei öffentlichen Auswertungen …';
    try {
      const [blind,tests,archive]=await Promise.all(['blind.json','interventions.json','applicability.json'].map(read));
      const {checks,pass}=blind.decision;
      const count=checks.filter(c=>c.pass).length;
      $('gate').className=pass?'':'warn';
      $('gate').replaceChildren(elt('strong',count+' von '+checks.length+' Kriterien erfüllt · '+(pass?'Test bestanden':'Test nicht bestanden')),
        elt('p','Bei drei Rauschwechseln sinkt die Zahl der Fehlalarmreihen von 470 auf 22 von 768. Bei einem Anstieg der Streuung erkennt das adaptive Verfahren beide Änderungen in nur 39 von 256 Reihen. Mit fester Referenz sind es 203.'));
      $('checks').replaceChildren();
      for(const c of checks) {
        const row=elt('div',null,'criterion'),label=elt('div',c.name);
        const show=c.name.includes('Abdeckung')?pct:String;
        label.append(elt('small','Ergebnis '+show(c.observed)+' · Ziel '+(c.relation==='<='?'höchstens ':'mindestens ')+show(c.limit)));
        row.append(label,elt('span',c.pass?'Erfüllt':'Verfehlt','flag '+(c.pass?'pass':'fail')));
        $('checks').append(row);
      }
      const select=$('scenario');
      select.replaceChildren(...blind.results.map(r=>new Option(r.label,r.id)));
      select.value='jump';
      select.onchange=()=>{
        const r=blind.results.find(v=>v.id===select.value);
        const metrics=[['Referenz akzeptiert','eligible'],['Fehlalarm','nullAny'],['Stopp bei Rauschen','stopNull'],
          ['Abdeckung','coverage'],['Impuls','pulse'],['Pegel','step'],['Beide erkannt','both'],['Beide ohne Stopp','usableBoth']];
        table('metrics',['Je 256 Reihen','Fest','Adaptiv'],metrics.map(([title,key])=>[title,
          ...[r.ar,r.adaptive].map(t=>key==='coverage'?pct(t[key]):!t.eligible&&key!=='eligible'?'–':t[key])]));
      };
      select.onchange();
      table('allRows',['Rauschen','Fehlalarm fest','Fehlalarm adaptiv','Beide ohne Stopp fest','Beide ohne Stopp adaptiv'],
        blind.results.map(r=>[r.label,...['nullAny','usableBoth'].flatMap(k=>[r.ar,r.adaptive].map(t=>t.eligible?t[k]:'–'))]));
      const labels={complete:'Vollständig',withoutTap:'Ohne Abgriff',uncalibrated:'Unbestätigt',lateTwin:'Sensor verspätet',
        weakTap:'Abgriff zu schwach',common:'Gemeinsame Störung',noise:'Nur Rauschen'};
      $('testKind').onchange=()=>{
        const rows=tests.results.find(r=>r.kind===$('testKind').value).conditions;
        table('matrix',['Bedingung','Richtig','Falsch','Offen','Widerspruch','Enthaltung'],
          rows.map(({id,all:t})=>[labels[id],t.correctSingle,t.wrongSingle,t.open,t.conflict,t.hold]));
      };
      $('testKind').onchange();
      $('real').textContent='Referenz akzeptiert bei '+archive.admitted+' von '+archive.records.length+
        ' Blöcken. Damit bleibt die reale Erkennungsleistung unbekannt. Die 20 Lageraufnahmen und zwei Hanford-Fenster enthalten keine synchronen Zusatzkanäle für den hier geprüften Aufbau.';
      $('studyState').textContent='';
      $('findings').hidden=false;
    } catch {
      $('studyState').textContent='Ergebnisse konnten nicht vollständig geladen werden. Zum erneuten Laden den Bereich wechseln und zurückkehren.';
    } finally {delete $('studyState').dataset.loading;}
  }
  function bindFile(mode) {
    const file=$(mode+'File'),area=$(mode+'Text'),button=mode==='multi'?$('compare'):$('run');
    function changed() {
      ++serial[mode];invalidate(mode);button.disabled=false;
      if(mode==='multi')$('calibrated').checked=false;
    }
    area.oninput=()=>{changed();file.value='';};
    file.onchange=async()=>{
      changed();area.value='';
      const f=file.files[0],ticket=serial[mode];
      if(!f)return;
      if(f.size>cap){$(mode+'Error').textContent='Die Datei überschreitet 8 MiB.';return;}
      button.disabled=true;
      try {
        const s=await f.text();
        if(ticket===serial[mode])area.value=s;
      }catch {
        if(ticket===serial[mode])$(mode+'Error').textContent='Datei nicht lesbar.';
      }finally{if(ticket===serial[mode])button.disabled=false;}
    };
  }
  bindFile('multi');bindFile('single');
  $('compare').onclick=compare;
  $('run').onclick=run;
  $('case').onchange=()=>{
    const own=$('case').value==='own';
    $('import').hidden=!own;
    $('demoActions').hidden=own;
    ++serial.multi;$('compare').disabled=false;
    $('calibrated').checked=false;
    if(own)invalidate('multi');else compare();
  };
  for(const id of ['kind','direction','target']) $(id).oninput=()=>{
    if($('case').value==='own'){$('calibrated').checked=false;invalidate('multi');}else compare();
  };
  $('calibrated').onchange=()=>invalidate('multi');
  $('source').onchange=()=>{
    const own=$('source').value==='own';
    $('singleInput').hidden=!own;
    $('baseline').disabled=!own;
    ++serial.single;$('run').disabled=false;
    if(own)invalidate('single');else{$('baseline').value=512;run();}
  };
  for(const id of ['baseline','format'])$(id).oninput=()=>invalidate('single');
  function navigate(){
    const hash=location.hash.slice(1);
    const active=['vergleich','signal','studie'].includes(hash)?hash:'vergleich';
    for(const el of document.querySelectorAll('main section'))el.hidden=el.id!==active;
    for(const link of document.querySelectorAll('nav a')){
      if(link.hash==='#'+active)link.setAttribute('aria-current','page');
      else link.removeAttribute('aria-current');
    }
    if(active==='studie')study();
    drawMulti();drawSeries();
    window.scrollTo(0,0);
  }
  window.addEventListener('resize',()=>{drawMulti();drawSeries();});
  window.addEventListener('hashchange',navigate);
  $('case').onchange();$('source').onchange();navigate();
})();
