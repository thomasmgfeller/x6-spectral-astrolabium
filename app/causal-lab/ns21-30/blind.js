// SPDX-License-Identifier: Apache-2.0
// NS24–NS25. Role-separated, internally concealed synthetic challenge.
// No detector is loaded by --commit or --self-test.
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const here = name => path.join(__dirname, name);
const digest = data => crypto.createHash('sha256').update(data).digest('hex');
const fileHash = name => digest(fs.readFileSync(here(name)));
const seedHash = '3050b48e8748cfc851732356b836c2370ec7fefd0c323500551395e0eee6153f';
const arHash = '4c05aebf3b4ffa3cb57bb49a6980424bc01958d1c6547a354fb7319c96dd8e32';

const rows = [
  ['white','Weiss',0], ['p30','φ = +0,3',0.3], ['m30','φ = −0,3',-0.3],
  ['p70','φ = +0,7',0.7], ['m70','φ = −0,7',-0.7],
  ['jump','Sprung der Korrelation',0], ['drift','Drift der Korrelation',0],
  ['scale','Streuung ×1,8',0.25], ['laplace','Laplace',0],
  ['student','Student t(5)',0], ['osc','Schwingung',0]
].map(([id,label,phi])=>({id,label,phi}));
const B = 512, N = 1024, R = 256, L = 192, T = B + N;
const variants = ['Null','Pulse','Step','Mix'];
const plan = {
  id:'x6.ns24/1', baseline:B, test:N, repeats:R, rows, variants,
  stepSD:0.8, stepLength:L, pulseSD:8, jumpAt:B+192, jumpTo:0.75,
  rampEnd:B+704, spreadFactor:1.8, angularPeriod:31,
  stable:['white','p30','m30','p70','m70'], moving:['jump','drift','scale'],
  limits:{falseMax:12, stableMin:0.90, stableLossMax:8, lateMin:0.70,
          movingFalseRatioMax:0.50, movingHitGainMin:64}
};

// Separate streams for design and noise. A stream is deterministic in the seed
// and tags. Complete rows are reproducible in any order.
function stream(seed,...tags) {
  const bytes = crypto.createHash('shake256',{outputLength:131072})
    .update(JSON.stringify([plan.id,seed,...tags])).digest();
  let offset = 0;
  const word = () => { const n=bytes.readUInt32LE(offset); offset+=4; return n; };
  const uniform = () => (word()+0.5)/4294967296;
  const normal = () => Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
  const integer = n => {
    const max = Math.floor(4294967296/n)*n;
    let k;
    do k = word(); while(k>=max);
    return k%n;
  };
  return {uniform,normal,integer};
}

function design(seed, id) {
  function permute(tag,values) {
    const {integer} = stream(seed,id,tag);
    for(let i=values.length-1;i>0;i--){
      const j=integer(i+1);
      [values[i],values[j]]=[values[j],values[i]];
    }
    return values;
  }
  const col = fn => Array.from({length:R},(_,i)=>fn(i));
  const {integer} = stream(seed,id,'jitter');
  const edge = i => Math.floor(i*(N-L+1)/R);
  const start = permute('start',col(i=>edge(i)+integer(edge(i+1)-edge(i))));
  const rel = permute('relative',col(i=>i%L));
  const polarity = permute('polarity',col(i=>i%4));
  const units = permute('scale',col(i=>[1e-8,1,1e4,1][i%4]));
  assert.equal(new Set(start).size,R);
  return col(i=>({
    start:B+start[i], pulse:B+start[i]+rel[i],
    stepSign:(polarity[i]&1)?1:-1, pulseSign:(polarity[i]&2)?1:-1, unit:units[i]
  }));
}

function noise(seed,row,index) {
  const {uniform,normal} = stream(seed,row.id,'noise',index);
  let prev=normal();
  const phase=2*Math.PI*uniform();
  return Array.from({length:T},(_,i)=>{
    if(row.id==='laplace') return (Math.log(uniform())-Math.log(uniform()))/Math.SQRT2;
    if(row.id==='student'){
      const z=normal();
      let sum=0;
      for(let k=0;k<5;k++) sum+=normal()**2;
      return z*Math.sqrt(3/sum);
    }
    if(row.id==='osc') return 0.5*normal()+Math.sqrt(1.5)*Math.sin(2*Math.PI*i/plan.angularPeriod+phase);
    let phi=row.phi;
    if(row.id==='jump' && i>=plan.jumpAt) phi=plan.jumpTo;
    if(row.id==='drift') phi=plan.jumpTo*Math.min(1,Math.max(0,(i-plan.jumpAt)/(plan.rampEnd-plan.jumpAt)));
    prev=phi*prev+Math.sqrt(1-phi*phi)*normal();
    return row.id==='scale' && i>=plan.jumpAt ? prev*plan.spreadFactor : prev;
  });
}

function quartet(seed,row,k,d) {
  const xs=noise(seed,row,k);
  return variants.map((_,v)=>xs.map((x,i)=>d.unit*(x+
    ((v&1) && i===d.pulse?plan.pulseSD*d.pulseSign:0)+
    ((v&2) && i>=d.start && i<d.start+L?plan.stepSD*d.stepSign:0))));
}

function commitment(seed) {
  assert.match(seed,/^[a-f0-9]{64}$/);
  assert.equal(digest(Buffer.from(seed,'hex')),seedHash,'Unknown seed');
  const corpus=crypto.createHash('sha256');
  const buf=Buffer.alloc(T*8);
  for(const row of rows) {
    for(const [k,d] of design(seed,row.id).entries()) {
      corpus.update(JSON.stringify([row.id,k,d])+'\n');
      const seq=quartet(seed,row,k,d);
      for(const v of seq) {
        for(let j=0;j<T;j++){
          assert.ok(Number.isFinite(v[j]));
          buf.writeDoubleLE(v[j],8*j);
          if(j<B) assert.equal(v[j],seq[0][j]);
        }
        corpus.update(buf);
      }
    }
  }
  return {seed:seedHash,plan:digest(JSON.stringify(plan)),corpus:corpus.digest('hex'),
    script:fileHash('blind.js'),protocol:fileHash('BLIND.md'),reference:arHash};
}

function tally(){
  const t={eligible:0, hold:0, nullAny:0, nullBeforeStop:0, usableNull:0, nullEvents:0,
    nullImpulse:0, nullLevel:0, pulse:0, step:0, both:0, usableBoth:0, mixedClean:0,
    pulseInMix:0, stepInMix:0, mixMaskAtPulse:0, mixMaskInStep:0,
    lateObserved:0, observed:0, usablePulse:0, usableStep:0};
  for(const v of variants) for(const field of ['stop','mask','masked','active']) t[field+v]=0;
  return t;
}

function windowOf(r){
  assert.equal(typeof r.ok,'boolean');
  assert.ok(Array.isArray(r.events));
  const end=r.stopAt??T;
  assert.ok(Number.isInteger(end) && end>=B && end<=T);
  const active=new Uint8Array(T);
  if(r.ok) active.fill(1,B,end);
  const masked=new Uint8Array(T);
  for(const m of r.masks||[]){
    assert.ok(Number.isInteger(m.start) && Number.isInteger(m.end) &&
      m.start>=B && m.start<=m.end && m.end<T);
    active.fill(0,m.start,m.end+1);
    masked.fill(1,m.start,Math.min(end,m.end+1));
  }
  for(const e of r.events){
    assert.ok(Number.isInteger(e.start) && e.start>=B && e.start<end);
    assert.ok(['level','impulse'].includes(e.kind) && [-1,1].includes(e.direction));
    assert.ok(r.ok);
  }
  return {active,masked,end};
}
const count = values => values.reduce((s,x)=>s+x,0);

function score(t,runs,d) {
  const w=runs.map(windowOf);
  for(const r of runs) assert.equal(r.ok,runs[0].ok,'Reference depends on future values');
  if(!runs[0].ok){t.hold++;return {alarm:0,hit:0,usable:0};}
  t.eligible++;
  for(const [i,v] of variants.entries()){
    const n=count(w[i].masked);
    t['stop'+v]+=Number(w[i].end<T);
    t['mask'+v]+=Number(n>0);
    t['masked'+v]+=n;
    t['active'+v]+=count(w[i].active);
  }
  t.observed+=count(w[0].active);
  t.lateObserved+=count(w[0].active.subarray(B+N/2));
  t.mixMaskAtPulse+=w[3].masked[d.pulse];
  t.mixMaskInStep+=Number(w[3].masked.subarray(d.start,d.start+L).some(Boolean));
  const [base,pulse,step,both]=runs.map(r=>r.events);
  const alarm=Number(base.length>0);
  t.nullEvents+=base.length;
  t.nullAny+=alarm;
  t.nullImpulse+=Number(base.some(e=>e.kind==='impulse'));
  t.nullLevel+=Number(base.some(e=>e.kind==='level'));
  t.nullBeforeStop+=Number(alarm && w[0].end<T);
  t.usableNull+=Number(alarm && w[0].end===T);
  const p=e=>e.kind==='impulse' && e.direction===d.pulseSign && e.start===d.pulse;
  const s=e=>e.kind==='level' && e.direction===d.stepSign && e.start>=d.start && e.start<d.start+L;
  // A mask cannot produce a true positive. A comparison alarm still vetoes
  // a paired hit even if its run is later stopped.
  const pc=(events,i)=>events.some(e=>p(e) && w[i].active[e.start]);
  const sc=(events,i)=>events.some(e=>s(e) && w[i].active[e.start]);
  const p1=pc(pulse,1) && !base.some(p), s1=sc(step,2) && !base.some(s);
  const p2=pc(both,3) && !step.some(p), s2=sc(both,3) && !pulse.some(s);
  t.pulse+=Number(p1); t.step+=Number(s1);
  t.usablePulse+=Number(p1 && w[1].end===T);
  t.usableStep+=Number(s1 && w[2].end===T);
  t.pulseInMix+=Number(p2); t.stepInMix+=Number(s2);
  const hit=Number(p2 && s2), usable=Number(hit && w[3].end===T);
  t.both+=hit; t.usableBoth+=usable;
  t.mixedClean+=Number(usable && both.length===2);
  return {alarm,hit,usable};
}

function finish(t){
  assert.equal(t.eligible+t.hold,R);
  assert.equal(t.nullAny,t.nullBeforeStop+t.usableNull);
  assert.ok(t.usableBoth<=t.both && t.both<=t.eligible && t.usableBoth+t.stopMix<=t.eligible);
  assert.equal(t.activeNull,t.observed);
  return {...t,coverage:t.observed/(N*R),lateCoverage:t.lateObserved/(R*N/2),
    mixCoverage:t.activeMix/(N*R),overallBoth:t.both/R,overallUsableBoth:t.usableBoth/R,
    conditionalBoth:t.eligible?t.both/t.eligible:null};
}

function evaluate(seed,row,methods) {
  const tallies=[tally(),tally()];
  const paired={alarm:[0,0,0,0],hit:[0,0,0,0],usable:[0,0,0,0]};
  for(const [k,d] of design(seed,row.id).entries()){
    const seq=quartet(seed,row,k,d);
    const outcomes=methods.map((det,i)=>score(tallies[i],seq.map(v=>det.analyze(v.slice(),B)),d));
    for(const name of Object.keys(paired)) paired[name][2*outcomes[0][name]+outcomes[1][name]]++;
  }
  for(const arr of Object.values(paired)) assert.equal(count(arr),R);
  const [ar,adaptive]=tallies.map(finish);
  return {id:row.id,label:row.label,ar,adaptive,paired};
}

function decision(results){
  const stable=results.filter(r=>plan.stable.includes(r.id));
  const moving=results.filter(r=>plan.moving.includes(r.id));
  const l=plan.limits;
  const total=(method,key)=>count(moving.map(r=>r[method][key]));
  const checks=[];
  const add=(name,observed,limit,min)=>checks.push({name,observed,limit,
    relation:min?'>=':'<=',pass:min?observed>=limit:observed<=limit});
  add('Höchste Fehlalarmzahl je Rauschtyp',Math.max(...results.map(r=>r.adaptive.nullAny)),l.falseMax,false);
  add('Kleinste stabile Abdeckung',Math.min(...stable.flatMap(r=>[r.adaptive.coverage,r.adaptive.mixCoverage])),l.stableMin,true);
  add('Grösster Verlust nutzbarer Doppeltreffer bei stabilem Rauschen',
    Math.max(...stable.map(r=>r.ar.usableBoth-r.adaptive.usableBoth)),l.stableLossMax,false);
  add('Kleinste späte Abdeckung bei Wechsel',Math.min(...moving.map(r=>r.adaptive.lateCoverage)),l.lateMin,true);
  add('Fehlalarmreihen bei Wechsel',total('adaptive','nullAny'),l.movingFalseRatioMax*total('ar','nullAny'),false);
  add('Zusätzliche nutzbare Doppeltreffer bei Wechsel',
    total('adaptive','usableBoth')-total('ar','usableBoth'),l.movingHitGainMin,true);
  return {pass:checks.every(x=>x.pass),checks};
}

function selfTest() {
  const d={start:B+95,pulse:B+100,stepSign:1,pulseSign:-1};
  const p={kind:'impulse',direction:-1,start:d.pulse};
  const s={kind:'level',direction:1,start:d.start+L-1};
  const r=(events=[],stopAt=null,masks=[])=>({ok:true,events,stopAt,masks});
  const t=tally();
  assert.deepEqual(score(t,[r(),r([p]),r([s]),r([s,p])],d),{alarm:0,hit:1,usable:1});
  assert.equal(t.pulse,1); assert.equal(t.step,1); assert.equal(t.mixedClean,1);
  assert.deepEqual(score(t,[r(),r(),r(),r([p,s],d.start+L)],d),{alarm:0,hit:1,usable:0});
  assert.deepEqual(score(t,[r([p],d.pulse+1),r([p]),r([s]),r([s,p])],d),{alarm:1,hit:1,usable:1});
  assert.equal(t.nullBeforeStop,1); assert.equal(t.pulse,1);
  for(const bad of [[p,{...s,direction:-1}],[{...p,start:p.start-1},s],[p,{...s,start:s.start+1}]]){
    assert.equal(score(t,[r(),r(),r(),r(bad)],d).hit,0);
  }
  assert.equal(score(t,[r(),r([s]),r(),r([p,s])],d).hit,0);
  assert.equal(score(t,[r(),r(),r([p]),r([p,s])],d).hit,0);
  assert.equal(score(t,[r(),r(),r(),r([p,s],null,[{start:p.start,end:p.start}])],d).hit,0);
  assert.equal(score(t,Array(4).fill({...r(),ok:false}),d).hit,0);
  assert.equal(t.hold,1);
}

function main() {
  selfTest();
  const flag=process.argv[2];
  if(flag==='--self-test') return console.log('Blind scoring controls PASS');
  assert.ok(!flag || flag==='--write' || flag==='--commit');
  const target=here('blind.json');
  const previous=flag?null:JSON.parse(fs.readFileSync(target,'utf8'));
  const seed=previous?previous.seed:fs.readFileSync(0,'utf8').trim();
  const frozen=commitment(seed);
  if(flag==='--commit') return console.log(JSON.stringify(frozen));
  const sha256={ar:fileHash('../ns11-20/ar.js'),adaptive:fileHash('adaptive.js')};
  assert.equal(sha256.ar,arHash);
  assert.equal(sha256.adaptive,previous?previous.sha256.adaptive:process.argv[3]);
  const lock=digest(JSON.stringify(frozen));
  assert.equal(lock,previous?previous.lock:process.argv[4]);
  if(previous) assert.deepStrictEqual(frozen,previous.commitment);
  else assert.ok(!fs.existsSync(target),'Refusing to overwrite first result');
  const methods=[require('../ns11-20/ar.js'),require('./adaptive.js')];
  const results=rows.map(row=>evaluate(seed,row,methods));
  const result={schema:'x6.ns25/1',plan,commitment:frozen,lock,seed,sha256,results,decision:decision(results)};
  const output=JSON.stringify(result,null,2)+'\n';
  if(previous) assert.ok(fs.readFileSync(target,'utf8')===output,'Blind result differs');
  else fs.writeFileSync(target,output,{flag:'wx'});
  console.log('NS24–NS25',R*rows.length*4,'traces per method. All gates pass:',result.decision.pass);
  console.table(results.map(r=>({row:r.id,arFalse:r.ar.nullAny,adFalse:r.adaptive.nullAny,
    arUsable:r.ar.usableBoth,adUsable:r.adaptive.usableBoth,adCoverage:r.adaptive.coverage})));
  console.table(result.decision.checks);
}
if(require.main===module)main();
