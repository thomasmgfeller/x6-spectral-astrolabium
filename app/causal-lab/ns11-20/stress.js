// SPDX-License-Identifier: Apache-2.0
// Additional NS19 stress test, designed after reviewing the primary simulation.
'use strict';
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const {analyze} = require('./ar.js');
const B = 512, N = 1024, repeats = 256, stepLength = 192;
const plan = {
  id:'x6.ns19.stress/1', B, N, repeats, stepLength, stepSD:0.8, pulseSD:8,
  rows:[0, 0.3, -0.3, 0.7, -0.7, 0.9, -0.9, 0.97, 'switch', 'oscillation', 'laplace'],
  variants:['null','impulse','level','both'], unitScale:[1e-8,1,1e4],
  rng:'SHAKE256, 4096 little-endian uint32 per block. UTF-8 JSON [id,row,replicate,role,block].',
  design:'One onset per stratum, endpoints included. Independent permutations of onset, relative pulse offset, sign pair and scale.',
  primary:'Keep all alerts before a stop. Require correct sign, exact pulse or onset in plateau, absent in matched control.',
  usable:'Same paired hits, but suppress all results of stopped target runs. Denominators stay fixed.'
};
const read = name => fs.readFileSync(path.join(__dirname,name));
const sha256 = Object.fromEntries(['stress.js','ar.js'].map(name =>
  [name,crypto.createHash('sha256').update(read(name)).digest('hex')]));
assert.equal(sha256['ar.js'],'4c05aebf3b4ffa3cb57bb49a6980424bc01958d1c6547a354fb7319c96dd8e32',
  'NS19 requires the original frozen detector');

function stream(row, replicate, role) {
  let bytes, block = 0, cursor = 16384;
  function word() {
    if (cursor === 16384) {
      const seed = JSON.stringify([plan.id,row,replicate,role,block++]);
      bytes = crypto.createHash('shake256',{outputLength:16384}).update(seed).digest();
      cursor = 0;
    }
    const x = bytes.readUInt32LE(cursor);
    cursor += 4;
    return x;
  }
  return {
    uniform:() => (word()+0.5)/4294967296,
    index(n) {
      const limit = Math.floor(4294967296/n)*n;
      let x;
      do x = word(); while (x >= limit);
      return x % n;
    }
  };
}

function layout(row) {
  const range = n => Array.from({length:n},(_,i)=>i);
  function shuffle(values, role) {
    const rng = stream(row,null,role);
    for (let i=values.length-1; i>0; i--) {
      const j = rng.index(i+1);
      [values[i],values[j]] = [values[j],values[i]];
    }
    return values;
  }
  const jitter = stream(row,null,'stratum');
  const lower = k => Math.floor(k*(N-stepLength+1)/repeats);
  const starts = range(repeats).map(k => {
    if (k===0) return 0;
    if (k===repeats-1) return N-stepLength;
    return lower(k)+jitter.index(lower(k+1)-lower(k));
  });
  starts.forEach((x,k)=>assert.ok(x>=lower(k) && x<lower(k+1)));
  shuffle(starts,'start');
  const extra = shuffle(range(stepLength),'extra').slice(0,repeats-stepLength);
  const offsets = shuffle(range(stepLength).concat(extra),'offset');
  const signs = shuffle(range(repeats).map(j=>j%4),'signs');
  const scales = shuffle(range(repeats).map(j=>plan.unitScale[j%3]),'units');
  const design = {
    starts:new Set(starts).size, minStart:Math.min(...starts), maxStart:Math.max(...starts),
    offsets:new Set(offsets).size,
    signCounts:range(4).map(s=>signs.filter(v=>v===s).length),
    pulseTimes:new Set(starts.map((s,k)=>s+offsets[k])).size
  };
  assert.equal(design.starts,repeats);
  assert.equal(design.offsets,stepLength);
  assert.deepStrictEqual(design.signCounts,[64,64,64,64]);
  const trials = starts.map((s,k)=>({
    start:B+s, pulse:B+s+offsets[k], unit:scales[k],
    sign:signs[k]&1 ? 1 : -1, ps:signs[k]&2 ? 1 : -1
  }));
  return {design,trials};
}

function noise(row,k) {
  const {uniform} = stream(row,k,'noise');
  const normal = () => Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
  const phase = row==='oscillation' ? stream(row,k,'phase').uniform()*2*Math.PI : 0;
  let prev = normal();
  return Array.from({length:B+N},(_,i)=>{
    if (row==='laplace') return (Math.log(uniform())-Math.log(uniform()))/Math.sqrt(2);
    const rho = typeof row==='number' ? row : (row==='switch' && i>=B ? 0.7 : 0);
    let x = rho*prev + Math.sqrt(1-rho*rho)*normal();
    if (row==='oscillation') x = 0.45*x + 1.26*Math.sin(phase+2*Math.PI*i/31);
    prev = x;
    return x;
  });
}

function tally() {
  return {eligible:0, stopNull:0, stopPulse:0, stopStep:0, stopMix:0,
    nullAny:0, nullLoud:0, nullLevel:0, nullOther:0, nullAnyEvents:0,
    pulse:0, step:0, both:0, pulseInMix:0, stepInMix:0, delays:[]};
}

function count(t,runs,d,blockStopped) {
  if (!runs[0].ok) return;
  t.eligible++;
  ['stopNull','stopPulse','stopStep','stopMix'].forEach((key,i)=>{
    if (runs[i].stopAt!==null) t[key]++;
  });
  const allowed = k => !blockStopped || runs[k].stopAt===null;
  const [base, pulse, step, both] = runs.map(run=>run.events);
  if (allowed(0)) {
    if (base.length) t.nullAny++;
    t.nullAnyEvents += base.length;
    if (base.some(e=>e.kind==='impulse')) t.nullLoud++;
    if (base.some(e=>e.kind==='level')) t.nullLevel++;
  }
  // Controls always retain their original alerts. Removing a control alert
  // must never manufacture a new hit when a target is still usable.
  const loud = e => e.kind==='impulse' && e.direction===d.ps && e.start===d.pulse;
  const weak = e => e.kind==='level' && e.direction===d.sign &&
    e.start>=d.start && e.start<d.start+stepLength;
  if (allowed(1) && pulse.some(loud) && !base.some(loud)) t.pulse++;
  const level = step.find(weak);
  if (allowed(2) && level && !base.some(weak)) {
    t.step++;
    t.delays.push(level.start-d.start);
  }
  const p = allowed(3) && both.some(loud) && !step.some(loud);
  const s = allowed(3) && both.some(weak) && !pulse.some(weak);
  if (p) t.pulseInMix++;
  if (s) t.stepInMix++;
  if (p && s) t.both++;
}

function finish(t) {
  const a = t.delays.sort((x,y)=>x-y), n = a.length;
  t.medianDelay = n ? (a[(n-1)>>1]+a[n>>1])/2 : null;
  delete t.delays;
  t.hold = repeats-t.eligible;
  t.bothRate = t.eligible ? t.both/t.eligible : null;
  t.bothOverall = t.both/repeats;
  assert.ok(t.both<=Math.min(t.pulseInMix,t.stepInMix));
  return t;
}

function evaluate(rho) {
  const {design,trials} = layout(rho);
  const candidate = tally(), usable = tally();
  trials.forEach((d,k)=>{
    const xs = noise(rho,k);
    const runs = plan.variants.map(variant=>{
      const step = variant==='level' || variant==='both';
      const pulse = variant==='impulse' || variant==='both';
      return analyze(xs.map((x,i)=>d.unit*(x+
        (step && i>=d.start && i<d.start+stepLength ? d.sign*plan.stepSD : 0)+
        (pulse && i===d.pulse ? d.ps*plan.pulseSD : 0))),B);
    });
    for (const r of runs) {
      assert.equal(r.ok,runs[0].ok);
      assert.equal(r.phi,runs[0].phi);
      assert.ok(r.events.every(e => (e.kind==='impulse' || e.kind==='level') &&
        (r.stopAt===null || e.end<r.stopAt)));
    }
    count(candidate,runs,d,false);
    count(usable,runs,d,true);
  });
  for (const [key,stop] of [['nullAny','stopNull'],['pulse','stopPulse'],['step','stopStep'],['both','stopMix']]) {
    assert.ok(usable[key]<=candidate[key] && candidate[key]-usable[key]<=candidate[stop]);
    assert.ok(usable[key]+usable[stop]<=usable.eligible);
  }
  return {rho,design,candidate:finish(candidate),usable:finish(usable)};
}

if (require.main===module) {
  const flag = process.argv[2];
  if (flag==='--plan') console.log(JSON.stringify({plan,sha256}));
  else {
    assert.ok(flag===undefined || flag==='--write');
    const result = {plan,sha256,results:plan.rows.map(evaluate)};
    if (flag==='--write') fs.writeFileSync(path.join(__dirname,'stress.json'),JSON.stringify(result,null,2)+'\n');
    else assert.deepStrictEqual(result,JSON.parse(read('stress.json')),'NS19 stress results differ');
    console.log('NS19 stress',plan.rows.length*repeats,'paired sets x',plan.variants.length);
    for (const {rho,candidate:t,usable:u} of result.results) {
      console.log(rho,'admitted',t.eligible,'null, pulse, level, both',t.nullAny,t.pulse,t.step,t.both,
        'usable',u.nullAny,u.pulse,u.step,u.both,'stops',t.stopNull,t.stopPulse,t.stopStep,t.stopMix);
    }
  }
}
