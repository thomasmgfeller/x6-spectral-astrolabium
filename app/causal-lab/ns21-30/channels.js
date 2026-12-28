// SPDX-License-Identifier: Apache-2.0
// NS26–28. A single preselected event, already aligned and independently calibrated.
(function (root, make) {
  'use strict';
  if (typeof module === 'object' && module.exports) module.exports = make(require('../ns11-20/planner.js'));
  else root.X6Channels = make(root.X6Plan);
})(globalThis, function (planner) {
  'use strict';
  const ids = ['raw', 'twin', 'source', 'blank', 'tap'];
  const titles = ['Primärspur', 'Zweiter Sensor', 'Quellenmonitor', 'Referenzkanal', 'Abgriff vor der Leitung'];
  const tapPositive = ['source','local','sensor'];
  const B = 512, guard = 16, W = 128;
  const decimal = /^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$/;
  function requireThat(check, message) {
    if (!check) throw new Error(message);
  }

  function parse(text) {
    requireThat(typeof text === 'string' && text.length <= 8388608, 'CSV-Text mit höchstens 8 MiB wählen.');
    const lines = text.replace(/^\uFEFF/, '').split(/\r\n?|\n/, 100003);
    if (lines[lines.length-1] === '') lines.pop();
    requireThat(lines.length >= 3 && lines.length <= 100001, 'Kopfzeile und 2 bis 100 000 Datenzeilen erforderlich.');
    const names = lines[0].split(',').map(x => x.trim());
    requireThat(names.slice(0,3).join(',') === 'time,raw,twin' &&
      names.slice(3).every(x => ids.slice(2).includes(x)) && new Set(names).size === names.length,
      'CSV-Kopf time,raw,twin und optional source,blank,tap verwenden.');
    const data = Object.fromEntries(names.map(x => [x, []]));
    for (let i=1; i<lines.length; i++) {
      const fields = lines[i].split(',', names.length + 1);
      requireThat(fields.length === names.length, 'Falsche Spaltenzahl in Zeile ' + (i+1) + '.');
      for (let j=0; j<names.length; j++) {
        const token = fields[j].trim(), value = Number(token);
        requireThat(decimal.test(token) && Number.isFinite(value) &&
          (value !== 0 || !/[1-9]/.test(token.split(/[eE]/)[0])),
          'Fehlende oder ungültige Zahl in Zeile ' + (i+1) + ', Spalte ' + names[j] + '.');
        data[names[j]].push(value);
      }
    }
    const t = data.time, last = t.length - 1;
    const step = (t[last] - t[0]) / last;
    requireThat(step > 0 && Number.isFinite(step), 'Zeit muss gleichmässig ansteigen.');
    const tolerance = Math.min(step * 1e-3, Math.max(step * 1e-9,
      8 * Number.EPSILON * Math.max(Math.abs(t[0]), Math.abs(t[last]))));
    for (let i=1; i<t.length; i++) {
      requireThat(t[i] > t[i-1] && Math.abs(t[i]-t[i-1]-step) <= tolerance,
        'Zeitlücke oder ungleichmässiger Takt in Zeile ' + (i+2) + '.');
    }
    return data;
  }

  // The checks below can reject the model but cannot certify the acquisition.
  function reference(xs) {
    const head = xs.slice(0,B);
    const unit = Math.max(...head.map(Math.abs));
    if (!unit) return null;
    const start = head[0]/unit, shifted = head.map(x => x/unit-start);
    const mean = shifted.reduce((s,x) => s+x,0)/B;
    const sd = Math.sqrt(shifted.reduce((s,x) => s+(x-mean)**2,0)/(B-1));
    if (!(sd > 0 && sd*unit > 0 && Number.isFinite(sd*unit))) return null;
    const z = x => (x/unit-start-mean)/sd;
    const ref = head.map(z);
    if (Math.max(...ref.map(Math.abs)) > 5.5) return null;
    for (let lag=1; lag<=8; lag++) {
      let cross = 0;
      for (let j=lag; j<B; j++) cross += ref[j]*ref[j-lag];
      if (Math.abs(cross)/(B-1) > 3.5/Math.sqrt(B)) return null;
    }
    let sum=0, sumSq=0;
    for (const x of ref) {
      sum += x;
      sumSq += x*x - (B-1)/B;
      if (Math.abs(sum)>1.8*Math.sqrt(B) || Math.abs(sumSq)>2.1*Math.sqrt(2*B)) return null;
    }
    return {ref,z};
  }
  const unknown = reason => ({value:'?',score:null,reason});
  function classify(xs, model, index, impulse, direction) {
    const len = impulse ? 1 : W;
    const all = xs.slice(index-guard,index+len+guard).map(x => direction*model.z(x));
    if (!all.every(Number.isFinite)) return unknown('Numerisch nicht auswertbar.');
    const pre = all.slice(0,guard), target = all.slice(guard,guard+len), post = all.slice(guard+len);
    const sum = a => a.reduce((s,x)=>s+x,0) / Math.sqrt(a.length);
    const score = sum(target);
    if (!Number.isFinite(score)) return unknown('Numerischer Überlauf.');
    const result = (value,reason) => ({value,score,reason});
    if (impulse) {
      if (pre.concat(post).some(x=>Math.abs(x)>=4.5))
        return result('?', 'Benachbarter Impuls. Zeitversatz oder mehrere Ereignisse möglich.');
      if (score >= 5) return result('1','Passender Impuls am Zielindex.');
    } else {
      if (all.some(x=>Math.abs(x)>=5.5)) return result('?', 'Einzelner Extremwert überlagert den Vergleich.');
      if (Math.abs(sum(pre))>=3.5 || sum(post)<=-3.5 ||
          (Math.abs(score)<=2.5 && Math.abs(sum(post))>=3.5))
        return result('?', 'Auffälliger Randbereich. Zeitabgleich oder Dauer prüfen.');
      const halves = [sum(target.slice(0,W/2)),sum(target.slice(W/2))];
      if (score>=4.5 && Math.min(...halves)>=1) return result('1','Die Pegeländerung wird von beiden Hälften gestützt.');
      if (halves.some(x => Math.abs(x)>=3.5))
        return result('?', 'Gegenläufiger oder nur teilweise passender Pegel.');
    }
    if (Math.abs(score)<=2.5) return result('0','Im Zielbereich unauffällig bei vorausgesetzter Empfindlichkeit.');
    return result('?',score<0 ? 'Gegenläufiges Signal. Polung prüfen.' : 'Zwischenbereich der Prüfgrösse.');
  }

  function analyze(text, options) {
    const {index,kind,direction,calibrated=false} = options || {};
    requireThat(['impulse','level'].includes(kind) && [1,-1].includes(direction),
      'Impuls oder Pegel und Richtung +1 oder −1 wählen.');
    requireThat(typeof calibrated==='boolean', 'Die Kalibrierung muss ausdrücklich bestätigt werden.');
    const data = parse(text);
    const last = data.time.length-guard-(kind==='impulse' ? 1 : W);
    requireThat(last>=B+guard, 'Mindestens '+(B+2*guard+(kind==='impulse'?1:W))+' Messwerte erforderlich.');
    requireThat(Number.isInteger(index) && index>=B+guard && index<=last,
      'Zielindex von '+(B+guard)+' bis '+last+' wählen. Die Zählung beginnt bei 0.');
    const refs = ids.map(id => calibrated && data[id] ? reference(data[id]) : null);
    const duplicate = new Set();
    for (let i=0;i<ids.length;i++) for(let j=0;j<i;j++) {
      if (!refs[i] || !refs[j]) continue;
      const correlation = refs[i].ref.reduce((s,x,k)=>s+x*refs[j].ref[k],0)/(B-1);
      if (Math.abs(correlation)>.75) { duplicate.add(i); duplicate.add(j); }
    }
    const channels = ids.map((id,i)=>{
      const check = !data[id] ? unknown('Spalte fehlt.') :
        !calibrated ? unknown('Zeitabgleich und Empfindlichkeit unbestätigt.') :
        !refs[i] ? unknown('Die Referenz erfüllt die Modellannahmen nicht.') :
        duplicate.has(i) ? unknown('Stark gekoppelte Referenzspuren.') :
        classify(data[id],refs[i],index,kind==='impulse',direction);
      return {id,title:titles[i],...check};
    });
    const shared = {kind,direction,index,time:data.time[index],calibrated,channels};
    if (channels[0].value!=='1') return {...shared,status:'hold',before:[],candidates:[],
      message:'Die Primärspur bestätigt das Zielereignis nicht. Die Zuordnung bleibt offen.',
      next:'Kalibrierung, Zeitbezug, Polarität, Primärwerte und Referenz prüfen.'};
    const answers = Object.fromEntries(channels.slice(0,4).map(r=>[r.id,r.value]));
    const before = planner.solve(kind, answers).candidates;
    const tap = channels[4].value;
    const candidates = before.filter(id=>tap==='?' || tapPositive.includes(id)===(tap==='1'));
    let status, message, next;
    if (!candidates.length) {
      status='conflict';
      message='Keine Modellhypothese passt zu den auswertbaren Kanälen.';
      next='Zeitabgleich, gemeinsame Störungen, Mehrfachfehler und weitere Fehlerorte prüfen.';
    } else if (candidates.length===1) {
      status='single';
      message='Eine Modellhypothese ist vereinbar. Die Ursache bleibt unbewiesen.';
      next='Die Vorhersage mit einer unabhängigen Aufzeichnung gegenprüfen.';
    } else {
      status='open';
      message='Mehrere Modellhypothesen bleiben vereinbar.';
      const catalog = planner.catalog(kind).hypotheses.filter(h=>candidates.includes(h.id));
      const distinguishes = i => new Set(catalog.map(h=>i===4 ? tapPositive.includes(h.id) : h.pattern[i])).size>1;
      const nextIndex = [1,3,2,4].find(i=>channels[i].value==='?' && distinguishes(i));
      next = nextIndex===undefined ? 'Weitere unabhängige Beobachtung erforderlich.' :
        titles[nextIndex]+' unabhängig und zeitgleich prüfen.';
    }
    return {...shared,status,before,candidates,message,next};
  }

  function demo(id, kind='impulse', direction=1) {
    // Synthetic templates only. Do not estimate operating accuracy from these examples.
    const included = {
      source:['raw','twin','source','tap'],local:['raw','twin','tap'],sensor:['raw','tap'],
      cable:['raw'],converter:['raw','twin','blank'],missing:['raw'],delay:['raw','twin','tap'],
      conflict:['raw','source'],quiet:[]
    };
    requireThat(Object.prototype.hasOwnProperty.call(included,id) && ['impulse','level'].includes(kind) &&
      [1,-1].includes(direction), 'Unbekanntes Beispiel.');
    const active = included[id], fields = id==='missing'?ids.slice(0,4):ids;
    let seed = 0x4d554c56;
    function u() {
      seed ^= seed << 13; seed ^= seed >>> 17; seed ^= seed << 5;
      return ((seed>>>0)+.5) / 4294967296;
    }
    const lines = [['time',...fields].join(',')];
    for (let i=0; i<960; i++) {
      const values = ids.map(field=>{
        const z = Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u());
        const onset = id==='delay' && field==='twin' ? (kind==='impulse'?644:624) : 640;
        const signal = kind==='impulse' ? (i===onset?10:0) : (i>=onset && i<onset+W?1:0);
        return (z+(active.includes(field)?direction*signal:0)).toFixed(6);
      });
      lines.push([i,...values.slice(0,fields.length)].join(','));
    }
    return lines.join('\n')+'\n';
  }

  return Object.freeze({parse,analyze,demo});
});
