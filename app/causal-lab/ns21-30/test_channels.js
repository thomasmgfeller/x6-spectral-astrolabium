// SPDX-License-Identifier: Apache-2.0
// No network. Exhaust all ternary channel observations against a separate truth table.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const c=require('./channels.js');
const names=['raw','twin','source','blank','tap'];
const truth={
  source:'11101', local:'11001', sensor:'10001', cable:'10000', converter:'11010',
  processing:'00000', export:'00000'
};
const mode={index:640,kind:'impulse',direction:1,calibrated:true};
function check(text, options={}) { return c.analyze(text,{...mode,...options}); }
function serialize(data, columns=Object.keys(data)) {
  return columns.join(',')+'\n'+Array.from({length:data.time.length},(_,i)=>
    columns.map(k=>data[k][i]).join(',')).join('\n');
}
const quiet=c.demo('quiet');
function modify(edit,columns) {
  const data=c.parse(quiet);
  edit(data);
  return serialize(data,columns);
}
function readings(a) {return a.channels.map(s=>s.value).join('');}
function matches(pattern, number) {
  if (pattern[0]!=='1') return [];
  return Object.entries(truth).filter(([,row])=>Array.from(pattern).slice(0,number)
    .every((v,i)=>v==='?' || row[i]===v)).map(([id])=>id);
}

// All three observations for each channel. Zero variance creates an explicit '?'.
// The quiet carrier is shared. These are logical checks, not independent replicas.
const counts={hold:0,conflict:0,single:0,open:0};
for(let n=0;n<3**5;n++) {
  const pattern=n.toString(3).padStart(5,'0').replaceAll('2','?');
  const report=check(modify(data=>{
    names.forEach((id,i)=>{
      if (pattern[i]==='1') data[id][640]+=10;
      if (pattern[i]==='?') data[id].fill(0);
    });
  }));
  const valid=matches(pattern,5);
  assert.equal(readings(report),pattern);
  assert.deepEqual(report.before,matches(pattern,4));
  assert.deepEqual(report.candidates,valid);
  const status=pattern[0]!=='1'?'hold':!valid.length?'conflict':valid.length===1?'single':'open';
  assert.equal(report.status,status);
  counts[status]++;
}
assert.deepEqual(matches('1000?',5),['sensor','cable']);
assert.deepEqual(matches('10001',5),['sensor']);
assert.deepEqual(matches('10000',5),['cable']);

const cases=[...Object.keys(truth).slice(0,5),'missing','delay','conflict','quiet'];
for (const kind of ['impulse','level']) for(const direction of [1,-1]) {
  const options={kind,direction};
  for(const id of cases) {
    const input=c.demo(id,kind,direction);
    assert.equal(input,c.demo(id,kind,direction));
    const report=check(input,options);
    assert.equal(report.time,640);
    assert.equal(report.index,640);
    assert.equal(report.channels.length,5);
    assert.equal(readings(report),truth[id] || {missing:'1000?',delay:'1?001',conflict:'10100',quiet:'00000'}[id]);
    if (truth[id]) assert.deepEqual(report.candidates,[id]);
    if (id==='missing') assert.deepEqual(report.candidates,['sensor','cable']);
    if (id==='delay') assert.deepEqual(report.candidates,['local','sensor']);
    if (id==='conflict') assert.equal(report.status,'conflict');
    if (id==='quiet') assert.equal(report.status,'hold');
    assert.equal(check(input,{kind,direction:-direction}).status,'hold');
    assert.deepEqual(JSON.parse(JSON.stringify(report)),report);
  }
  const inverse=c.parse(c.demo('local',kind,direction));
  inverse.twin=inverse.twin.map(v=>-v);
  const flipped=check(serialize(inverse),options);
  assert.equal(flipped.channels[1].value,'?');
  assert.equal(flipped.status,'open');
}

const signal=c.demo('source');
const unconfirmed=c.analyze(signal,{index:640,kind:'impulse',direction:1});
assert.equal(unconfirmed.status,'hold');
assert.equal(readings(unconfirmed),'?????');
assert.equal(check(signal,{calibrated:false}).status,'hold');
const subset=serialize(c.parse(signal),['time','raw','twin']);
assert.deepEqual(check(subset).candidates,['source','local','converter']);
assert.equal(readings(check(subset)),'11???');
assert.deepEqual(check(serialize(c.parse(signal),['time','raw','twin','tap','blank','source'])),check(signal));
assert.deepEqual(check('\uFEFF'+signal.replaceAll('\n','\r\n')),check(signal));
for(const direction of [1,-1]) {
  const duplicate=c.parse(signal);
  duplicate.twin=duplicate.raw.map(x=>direction*x+0.125);
  assert.equal(check(serialize(duplicate)).status,'hold');
}
for(const lag of [-16,-1,1,16]) {
  const delayed=c.parse(c.demo('sensor'));
  delayed.twin[640+lag]-=10;
  assert.equal(check(serialize(delayed)).channels[1].value,'?');
}
const wrongDelay=c.parse(c.demo('sensor'));
wrongDelay.twin[640+17]+=10;
assert.equal(readings(check(serialize(wrongDelay))),'10001'); // Outside the guard. Timing contract matters.
const hiddenSource=c.parse(signal);
hiddenSource.source[640]-=10;
assert.deepEqual(check(serialize(hiddenSource)).candidates,['local']); // Blind monitor mimics a local effect.
const saturation=c.parse(c.demo('sensor'));
saturation.raw[639]-=30;
assert.equal(check(serialize(saturation)).status,'hold');
assert.equal(check(modify(d=>{d.raw[640]=3.6;})).channels[0].value,'?');
assert.equal(check(modify(d=>{d.raw[64]=34; d.raw[640]=40;})).status,'hold');
assert.equal(check(modify(d=>{d.raw.fill(2,0,240); d.raw[640]=40;})).status,'hold');
assert.equal(check(modify(d=>{d.raw.fill(4);})).status,'hold');
assert.equal(check(modify(d=>{d.raw[640]=200;}),{kind:'level'}).status,'hold');
for(const scale of [1e-170,1e170]) {
  const data=c.parse(signal);
  for (const id of names) data[id]=data[id].map(x=>scale*(x+50));
  data.time=data.time.map(i=>i/128);
  assert.deepEqual(check(serialize(data)).candidates,['source']);
}
const valid='time,raw,twin\n0,0,0\n1,1,1\n2,2,2';
for(const invalid of [
  '',null, [], 'a'.repeat(8388609), valid.replace('twin','raw'),valid.replace('twin','Twin'),
  valid.replace('twin','twin,blank,blank'),valid.replace('raw','twin'),valid.replace('time','timestamp'),
  valid.replace('1,1,1','1,1,1,1'),valid.replace('1,1,1','1,1'),
  valid.replace('1,1,1','1,NaN,0'),valid.replace('1,1,1','1,1e+309,0'),
  valid.replace('1,1,1','1,1e-700,1'),valid.replace('1,1,1','1,,1'),
  valid.replace('1,1,1','1,=1+1,1'),valid.replace('1,1,1','1,0x1,1'),
  valid.replace('1,1,1',''),valid.replace('1,1,1','2,1,1'),valid.replace('1,1,1','0.99,1,1'),
  valid.replace('1,1,1','-1,1,1'),valid+'\n\n',
  'time,raw,twin\n'+'0,0,0\n'.repeat(100001)
]) assert.throws(()=>c.parse(invalid));
assert.throws(()=>check(valid));
for(const x of [{index:527},{index:640.5},{index:944},{kind:'level',index:817},
  {kind:'spread'},{direction:0},{direction:'1'},{calibrated:'true'}]) assert.throws(()=>check(signal,x));
for(const x of [{index:528},{index:943},{kind:'level',index:816}]) assert.doesNotThrow(()=>check(quiet,x));
assert.throws(()=>c.demo('__proto__'));

const context=vm.createContext({});
for (const file of ['../ns11-20/planner.js','./channels.js'])
  vm.runInContext(fs.readFileSync(require.resolve(file),'utf8'),context);
assert.equal(context.X6Channels.demo('source'),signal);
assert.deepEqual(JSON.parse(JSON.stringify(context.X6Channels.analyze(signal,mode))),check(signal));
console.log('NS26–28 PASS · all 243 input combinations',counts,'· 36 demonstrations, parser and browser API');
