// SPDX-License-Identifier: Apache-2.0
// NS20. Local data never enter a URL, storage, or a network request.
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const create = (type,text,cls) => {
    const el = document.createElement(type);
    if (text != null) el.textContent = text;
    if (cls) el.className = cls;
    return el;
  };
  const fmt = (x,n=2) => x == null ? '–' : x.toFixed(n).replace('.',',');
  const name = e => (e.kind === 'impulse' ? 'Impuls' : 'Pegel') + (e.direction > 0 ? ' ↑' : ' ↓');
  const source = $('source'), capacity = 8*1024*1024;
  let report = null, data = null, shown = 0, revision = 0;
  function message(text, warn = false) {
    $('message').className = warn ? 'warn' : '';
    $('message').textContent = text;
  }
  function clear() {
    ++revision;
    report = data = null;
    $('run').disabled = false;
    $('display').hidden = $('findings').hidden = $('active').hidden = true;
    $('empty').hidden = false;
    $('edit').open = false;
    $('events').replaceChildren();
    $('answers').replaceChildren();
    shown = 0;
    message('');
  }
  function plot() {
    if (!data || $('reihe').hidden) return;
    const node = $('trace'), ratio = Math.min(3,devicePixelRatio || 1);
    const w = node.clientWidth, h = node.clientHeight;
    if (!w || !h) return;
    node.width = w*ratio;
    node.height = h*ratio;
    const ctx = node.getContext('2d'), a = report.analysis, v = data.values;
    ctx.scale(ratio,ratio);
    ctx.font='12px system-ui';
    let lo=v[0],hi=v[0];
    for (const x of v) {lo=Math.min(lo,x);hi=Math.max(hi,x);}
    // Plot deviations from the reference mean when a DC offset obscures structure.
    const mid = hi/2+lo/2;
    const offset = a.center!==null && Math.abs(mid)>2*(hi-lo) ? a.center : 0;
    const unit=Math.max(Math.abs(lo-offset),Math.abs(hi-offset)) || 1;
    $('trace').setAttribute('aria-label','Messwerte nach Index'+(offset?' relativ zu '+offset:'')+' mit erster Meldung je Ereignis');
    $('axis').textContent=offset?'Vertikal in Abweichung vom Referenzmittel '+offset+'.':'';
    const short=x=>x===0?'0':x.toPrecision(3).replace(/\.0+(?=e|$)/,"").replace(".",",");
    const left=Math.min(w*.35,Math.ceil(ctx.measureText(short(-unit)).width)+10);
    const X=i=>left+(w-12-left)*i/(v.length-1);
    const Y=y=>14+(h-44)*(.5-.5*(y/unit));
    ctx.fillStyle='#e5eeef';
    ctx.fillRect(left,10,X(Math.min(v.length-1,a.baseline))-left,h-35);
    if (a.stopAt!=null) {
      ctx.fillStyle='#ffebd6';
      ctx.fillRect(X(a.stopAt),10,w-12-X(a.stopAt),h-35);
    }
    for (const y of [unit,0,-unit]) {
      ctx.textAlign='right';
      ctx.fillStyle='#48616d';
      ctx.fillText(short(y),left-6,Y(y)+4,left-8);
      ctx.fillStyle='#d1dddd';
      ctx.fillRect(left,Y(y),w-left-12,1);
    }
    ctx.fillStyle='#48616d';
    for (const [i,align] of [[0,'left'],[Math.floor(v.length/2),'center'],[v.length-1,'right']]) {
      ctx.textAlign=align;
      ctx.fillText(String(i),X(i),h-6);
    }
    ctx.strokeStyle='#486875';
    ctx.lineWidth=.9;
    ctx.beginPath();
    for(let i=0;i<v.length;i++) ctx.lineTo(X(i),Y(v[i]-offset));
    ctx.stroke();
    for(const e of a.events) {
      const x=X(e.start), y=Y(v[e.start]-offset);
      ctx.fillStyle = e.kind==='impulse' ? '#bb491f' : '#315bc1';
      if(e.kind==='level') {
        ctx.fillRect(x-5,y-5,10,10);
        ctx.fillRect(x,h-26,Math.max(2,X(e.end)-x),4);
      } else {
        ctx.beginPath();ctx.arc(x,y,5,0,2*Math.PI);ctx.fill();
      }
    }
  }
  function list() {
    const a=report.analysis;
    const end=Math.min(shown+20,a.events.length);
    for(;shown<end;shown++) {
      const i=shown, e=a.events[i];
      const btn=create('button');
      const time=data.times ? ' · t = '+data.times[e.start] : '';
      const dot=create('i',null,e.kind==='impulse'?'dot loud':'dot quiet');
      const label=create('span',name(e)+' · Index '+e.start+time);
      label.prepend(dot);
      btn.append(label,create('span','Höchstwert '+fmt(e.score)+' bei '+e.peak+' · Fenster '+e.window));
      if (a.stopAt===null) {
        btn.append(create('b','Prüfplan →'));
        btn.onclick=()=>{
          if(report.selected!==i) {
            report=X6Report.create(report.input,i);
            $('edit').open=false;
          }
          plan();
          location.hash='plan';
        };
      } else {
        btn.disabled=true;
        btn.append(create('b','Vor Stopp · ungeklärt'));
      }
      $('events').append(btn);
    }
    $('more').hidden=end===a.events.length;
  }
  function run() {
    clear();
    try {
      const own=source.value==='own';
      const input={
        text:own?$('text').value:X6Demo.generate(source.value).join('\n'),
        format:own?$('format').value:'single',
        baseline:own?$('baseline').valueAsNumber:512
      };
      if (new Blob([input.text]).size>capacity) throw new Error('Maximal 8 MiB Text.');
      if (!Number.isInteger(input.baseline)||input.baseline<512||input.baseline>99872)
        throw new Error('512 bis 99 872 Referenzwerte in ganzen Schritten wählen.');
      report=X6Report.create(input);
      data=X6IO.parse(input.text,input.format);
      const {analysis:a,caution:c}=report;
      let text=!a.ok ? 'Keine Wertung. '+a.reasons.join(' ') :
        a.stopAt!==null ? 'Stopp bei Index '+a.stopAt+'. '+a.stopReason+' Frühere Meldungen sind ungesichert.' :
        a.events.length ? 'Referenz akzeptiert. Meldungen sind Hinweise, die eine Gegenprobe brauchen.' :
        'Referenz akzeptiert. Keine Meldung in dieser Reihe.';
      if(c.warnings.length) text+=' '+c.warnings.join(' ');
      message(text,!a.ok||a.stopAt!==null||c.warnings.length>0);
      $('findings').hidden=false;
      $('display').hidden=false;
      $('stats').textContent=data.values.length+' Werte nach Index · φ geschätzt '+fmt(a.phi,3)+
        ' · Kurtosis '+fmt(c.kurtosis)+(a.stopAt===null?'':' · Orange ab Stopp')+
        (own?' · Eingabeeinheit':' · synthetisch, dimensionslos');
      $('eventTitle').textContent=!a.ok?'Keine Auswertung':a.events.length+
        (a.events.length===1?' Meldung':' Meldungen')+(a.stopAt===null?'':' vor dem Stopp');
      plot(); list();
    } catch(e) {clear();message(e.message,true);}
  }
  function choose(id,value) {
    const answers={...report.answers};
    if (value==='') delete answers[id]; else answers[id]=value;
    report=X6Report.create(report.input,report.selected,answers);
    plan();
  }
  const options=[['','Noch offen'],['1','Ja'],['0','Nein'],['?','Nicht auswertbar']];
  function plan() {
    const {analysis:a,selected,plan:p,answers}=report;
    const e=a.events[selected], cat=X6Plan.catalog(e.kind);
    const test=id=>cat.tests.find(t=>t.id===id);
    $('selected').textContent=name(e)+' · Index '+e.start+(source.value==='own'?' · eigene Daten':' · Beispiel');
    $('scope').textContent=cat.scope+' '+report.caution.warnings.join(' ');
    $('active').hidden=false;
    $('empty').hidden=true;
    const box=$('question');
    box.replaceChildren();
    box.className=p.status==='conflict'?'warn':'';
    if(p.next) {
      const t=test(p.next);
      box.append(create('p',t.question),create('p',t.hint));
      for(const [value,label] of options.slice(1)) {
        const btn=create('button',label,value==='?'?'secondary':'');
        btn.onclick=()=>choose(t.id,value);
        box.append(btn);
      }
      box.append(create('p','Bei Ja bleiben '+p.branches.yes.length+', bei Nein '+p.branches.no.length+
        ' Möglichkeiten. Restaufwand einschliesslich dieses Vergleichs höchstens '+p.cost+
        ' Punkte in bis zu '+p.depth+' Schritten.','hint'));
    } else {
      box.append(create('p',p.message));
      if (p.conflict.length) box.append(create('p','Widersprüchliche Angaben zu '+p.conflict.map(id=>test(id).title).join(' und ')+'.'));
    }
    $('answers').replaceChildren();
    for(const t of cat.tests) {
      const label=create('label',t.title+' · '+t.cost+' Pkt.'), select=create('select');
      select.id='answer-'+t.id;
      for (const [v,l] of options) select.add(new Option(l,v));
      select.value=answers[t.id]||'';
      select.onchange=()=>{
        choose(t.id,select.value);
        $(select.id).focus({preventScroll:true});
      };
      label.append(select,create('small',t.question+' '+t.hint));
      $('answers').append(label);
    }
    $('remaining').textContent=p.candidates.length+' von '+cat.hypotheses.length+' Erklärungen passen';
    $('reason').textContent=p.message;
    $('hypotheses').replaceChildren();
    for (const h of cat.hypotheses.filter(h=>p.candidates.includes(h.id))) {
      const entry=create('div',null,'item');
      entry.append(create('strong',h.title),create('p',h.hint));
      $('hypotheses').append(entry);
    }
  }
  function save() {
    if(!report) return;
    const link=create('a');
    link.download='X6-NS20.json';
    link.href=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)+'\n'],{type:'application/json'}));
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),60000);
  }
  $('run').onclick=run;
  $('more').onclick=list;
  $('reset').onclick=()=>{report=X6Report.create(report.input,report.selected);plan();};
  $('save').onclick=$('savePlan').onclick=save;
  source.onchange=()=>{
    clear();
    const own=source.value==='own';
    $('ownRow').hidden=!own;
    $('baseline').disabled=!own;
    if(!own) {$('baseline').value='512';run();}
  };
  for (const id of ['baseline','text','format']) $(id).oninput=clear;
  $('text').addEventListener('input',()=>{$('file').value='';});
  $('file').onchange=async()=>{
    clear();
    const file=$('file').files[0], token=revision;
    $('text').value='';
    if(!file) return;
    if(file.size>capacity) return message('Die Datei ist grösser als 8 MiB.',true);
    $('run').disabled=true;
    try {
      const s=await file.text();
      if(token!==revision) return;
      $('text').value=s;
      message('Datei lokal gelesen. Format und Referenz vor der Analyse prüfen.');
    } catch {
      if(token===revision) message('Datei konnte nicht gelesen werden.',true);
    } finally {if(token===revision) $('run').disabled=false;}
  };
  async function read(path) {
    const response=await fetch(path);
    if (!response.ok) throw new Error('HTTP '+response.status);
    return response.json();
  }
  function spectrum(record) {
    const node=create('div',null,'record'), s=record.spectrum;
    node.append(create('strong','H1 · GPS '+record.id));
    const rows=s.controls.concat(s.target).sort((a,b)=>a.shift_s-b.shift_s);
    const max=Math.max(...rows.map(r=>r.amplitude));
    node.append(create('p','Zielmaximum '+fmt((s.ratio-1)*100,2)+' % über dem stärksten Vergleich, '+fmt(Math.abs(s.target.offset_s)*1000,2)+' ms vor Katalogzeit.'));
    for (const row of rows) {
      const div=create('div',null,row===s.target?'bar target':'bar');
      const label=row.shift_s===0?'Ziel':(row.shift_s>0?'+':'')+fmt(row.shift_s,1)+' s';
      const bar=create('progress');
      bar.value=row.amplitude/max;
      bar.setAttribute('aria-label',label);
      div.append(create('span',label),bar,create('span',fmt(row.amplitude*1e20,3),'amplitude'));
      node.append(div);
    }
    const btn=create('button','Originalspur nachrechnen','secondary');
    const result=create('p','Lädt die öffentliche H1-Datei zur lokalen Prüfung.','hint');
    result.setAttribute('role','status');
    btn.onclick=async()=>{
      btn.disabled=true;
      result.textContent='Prüfe SHA-256 und sieben Maxima …';
      try {
        const ok=await X6Spectrum.verify(record);
        if(!ok) throw new Error('Unbestätigtes Ergebnis');
        result.textContent='SHA-256 und alle sieben Maxima bestätigt.';
      } catch {
        result.textContent='Prüfung fehlgeschlagen. Sichere Verbindung, Originaldatei und Prüfsumme kontrollieren.';
      } finally {btn.disabled=false;}
    };
    node.append(result,btn);
    return node;
  }
  async function archive() {
    if ($('spectra').hasChildNodes()) return;
    $('spectra').textContent='Lade Messarchiv …';
    try {
      const a=await read('archive.json');
      $('spectra').replaceChildren(...a.hanford.map(spectrum));
      for(const r of a.bearings.concat(a.hanford)) {
        const line=create('div',null,'item');
        line.append(create('strong',r.id+' · φ = '+fmt(r.ar.phi,4)),
          create('p','AR(1) · '+r.ar.reasons.join(' ')),create('p','NS1–NS10 · '+r.v1.reasons.join(' '),'hint'));
        $('refusals').append(line);
      }
    } catch { $('spectra').textContent='Messarchiv nicht verfügbar. Seite neu laden.'; }
  }
  async function scores(id,path) {
    const node=$(id);
    if(node.hasChildNodes()) return;
    node.textContent='Lade Ergebnisse …';
    try {
      const data=await read(path), table=create('table'), head=table.createTHead().insertRow();
      const labels={switch:'0 → +0,7',oscillation:'Periodisch',laplace:'Laplace'};
      for (const label of ['Rauschen','Zugelassen','Fehlalarm','Impuls','Pegel','Beide','Stopp']) head.append(create('th',label));
      const body=table.createTBody();
      for(const {rho,candidate:t} of data.results) {
        const r=body.insertRow();
        r.append(create('th',labels[rho]||'φ = '+fmt(rho,2)));
        r.insertCell().textContent=t.eligible+' / '+data.plan.repeats;
        for (const n of [t.nullAny,t.pulse,t.step,t.both,t.stopNull]) r.insertCell().textContent=t.eligible?String(n):'–';
      }
      node.replaceChildren(table);
    } catch {node.textContent='Ergebnisse nicht verfügbar. Seite neu laden.';}
  }
  function navigate() {
    const id=['reihe','plan','archiv','bilanz'].includes(location.hash.slice(1))?location.hash.slice(1):'reihe';
    for (const link of document.querySelectorAll('nav a')) {
      if(link.hash==='#'+id) link.setAttribute('aria-current','page');
      else link.removeAttribute('aria-current');
    }
    for (const section of document.querySelectorAll('main section')) section.hidden=section.id!==id;
    if(id==='archiv') archive();
    if(id==='bilanz') {
      scores('scores','synthetic.json');
      scores('stress','stress.json');
    }
    if(id==='reihe') plot();
    window.scrollTo(0,0);
  }
  window.addEventListener('hashchange',navigate);
  window.addEventListener('resize',plot);
  source.onchange();
  navigate();
})();
