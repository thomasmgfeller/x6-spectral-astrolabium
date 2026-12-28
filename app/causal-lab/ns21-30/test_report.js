// SPDX-License-Identifier: Apache-2.0
// NS30. Export, independent detector calls and a real CLI process, all offline.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const os=require('node:os');
const vm=require('node:vm');
const {spawnSync}=require('node:child_process');
const {create,verify}=require('./report.js');
const io=require('../io.js');
const ar=require('../ns11-20/ar.js');
const adaptive=require('./adaptive.js');
const channels=require('./channels.js');
const clone=x=>JSON.parse(JSON.stringify(x));
const trace=io.demo('null');
trace[551]+=10;
const input={mode:'trace',text:trace.join('\n'),format:'single',baseline:512};
const channelInput=(id,kind='impulse',direction=1,calibrated=true)=>({
  mode:'channels',text:channels.demo(id,kind,direction),index:640,kind,direction,calibrated
});
const sensor=channelInput('sensor');
const envelope=input=>({schema:'x6.ns30/1',scope:'exploratory',input});
const examples=[];
function good(x) {
  const snapshot=clone(x);
  const rec=create(Object.freeze(x));
  assert.deepEqual(x,snapshot);
  if(x.mode==='trace'){
    const values=io.parse(x.text,x.format).values;
    assert.deepEqual(rec,{...envelope(x),ar:ar.analyze(values,x.baseline),
      adaptive:adaptive.analyze(values,x.baseline)});
  } else {
    const {index,kind,direction,calibrated}=x;
    assert.deepEqual(rec,{...envelope(x),comparison:channels.analyze(x.text,{index,kind,direction,calibrated})});
  }
  verify(clone(rec));
  examples.push(rec);
  return rec;
}
const single=good(input);
for (const out of [single.ar,single.adaptive]) {
  assert.ok(out.ok);
  assert.equal(out.events.length,1);
  assert.equal(out.events[0].start,551);
}
for(const [format,sep] of [['csv',','],['semi',';'],['tab','\t']]){
  const lines=['Zeit'+sep+'Wert',...trace.map((x,i)=>i+sep+x)];
  const rec=good({...input,format,text:'\uFEFF'+lines.join('\r\n')+'\r\n'});
  assert.deepEqual(rec.ar,single.ar);
  assert.deepEqual(rec.adaptive,single.adaptive);
}
const mix=good({...input,text:[...trace,...trace.slice(0,512).map((x,i)=>x+7*(i%2))].join('\n')});
assert.ok(mix.adaptive.masks.length>0);
const abstain=good({...input,text:'0\n'.repeat(640)});
assert.equal(abstain.ar.ok,false);
assert.equal(abstain.adaptive.ok,false);
const multi=good(sensor);
assert.deepEqual(multi.comparison.candidates,['sensor']);
const level=good(channelInput('cable','level',-1));
assert.deepEqual(level.comparison.candidates,['cable']);
assert.equal(good(channelInput('missing')).comparison.status,'open');
assert.equal(good(channelInput('conflict')).comparison.status,'conflict');
const hidden=good({...sensor,calibrated:false});
assert.equal(hidden.comparison.status,'hold');
assert.ok(hidden.comparison.channels.every(c=>c.value==='?'));

for (const sample of [input,sensor]) {
  for (const key of Object.keys(sample)){
    const incomplete={...sample};
    delete incomplete[key];
    assert.throws(()=>create(incomplete));
  }
  for(const patch of [{extra:0},{mode:'other'},{text:[]},{text:''},{text:'NaN'}]){
    assert.throws(()=>create({...sample,...patch}));
  }
}
for(const bad of [undefined,[],null,0,'trace',{},{...input,format:'unknown'},
  {...input,text:trace.slice(1).join('\n')},{...input,text:input.text+'\n1e999'},
  {...sensor,text:sensor.text.replace('time,raw,twin','time,twin,raw')},
  {...sensor,kind:'step'},{...sensor,calibrated:1},{...sensor,direction:0},
  {...sensor,index:527},{...sensor,index:'640'},{...sensor,index:944},
  ...[511,99873,512.5,'512',Infinity].map(baseline=>({...input,baseline}))
]) assert.throws(()=>create(bad));
// UTF-8 byte count, including whitespace accepted by the channel parser.
const pad=' '.repeat(8*1024*1024-Buffer.byteLength(sensor.text));
assert.doesNotThrow(()=>create({...sensor,text:pad+sensor.text}));
assert.throws(()=>create({...sensor,text:'\u00A0'+pad.slice(1)+sensor.text}));

const corrupted=[];
function tamper(sample,mutate) {
  const rec=clone(sample);
  mutate(rec);
  assert.throws(()=>verify(rec));
  corrupted.push(rec);
}
for (const sample of [single,multi]){
  for(const key of Object.keys(sample)) tamper(sample,r=>delete r[key]);
  for(const key of Object.keys(sample.input)) tamper(sample,r=>delete r.input[key]);
  tamper(sample,r=>r.schema='x6.ns30/2');
  tamper(sample,r=>r.scope='confirmed');
  tamper(sample,r=>r.extra='unexpected');
}
tamper(single,r=>r.ar.events[0].start++);
tamper(single,r=>r.adaptive.events[0].score+=1e-10);
tamper(single,r=>r.input.text=r.input.text.replace(String(trace[551]),'0'));
tamper(mix,r=>r.adaptive.masks.pop());
tamper(abstain,r=>r.ar.ok=true);
tamper(multi,r=>r.comparison.candidates=['cable']);
tamper(multi,r=>r.comparison.channels[4].value='0');
tamper(level,r=>r.input.direction=1);
tamper(hidden,r=>r.input.calibrated=true);

// Classic browser scripts must export reports the standalone CLI can verify.
const ctx=vm.createContext({TextEncoder});
vm.runInContext('window=globalThis',ctx);
for(const source of ['../io.js','../ns11-20/ar.js','../ns11-20/planner.js',
                     './adaptive.js','./channels.js','./report.js']){
  vm.runInContext(fs.readFileSync(require.resolve(source),'utf8'),ctx,{filename:source});
}
for(const rec of examples) {
  ctx.input=clone(rec.input);
  const exported=clone(vm.runInContext('window.X6Report30.create(input)',ctx));
  assert.deepEqual(exported,clone(rec));
  verify(exported);
}

const secret='PRIVATE_MARKER_7315942';
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'ns30-report-'));
const file=path.join(dir,secret+'.json');
const cli=require.resolve('./report.js');
let calls=0;
function check(args,passed) {
  calls++;
  const r=spawnSync(process.execPath,[cli,...args],{encoding:'utf8',timeout:15000});
  assert.ifError(r.error);
  assert.equal(r.status,passed?0:1);
  assert.equal(passed?r.stderr:r.stdout,'');
  const shown=passed?r.stdout:r.stderr;
  assert.match(shown,passed?/^PASS\b/:/^FAIL\b/);
  assert.ok(shown.length<200 && !shown.includes(secret) && !shown.includes(dir));
  assert.ok(!shown.includes(String(trace[551])) && !shown.includes('time,raw,twin'));
}
try {
  check([],false);
  check([file],false);
  check([file,file],false);
  for(const rec of [single,mix,abstain,multi,level,hidden]){
    fs.writeFileSync(file,JSON.stringify(rec,null,2)+'\n');
    check([file],true);
  }
  // Valid JSON with altered detector output, missing fields and altered inputs.
  for(const rec of [corrupted[0],corrupted.at(-1),{...single,adaptive:single.ar},
      {...multi,comparison:{...multi.comparison,status:'other'}},
      {...multi,input:{...sensor,text:secret}},{...single,other:secret},null]){
    fs.writeFileSync(file,JSON.stringify(rec));
    check([file],false);
  }
  fs.writeFileSync(file,'{"schema":"'+secret);
  check([file],false);
  // Sparse oversized file. No large memory allocation for its payload.
  fs.truncateSync(file,64*1024*1024+1);
  check([file],false);
} finally {
  fs.rmSync(dir,{recursive:true,force:true});
}
console.log('NS30 PASS',examples.length,'browser/Node exports,',corrupted.length,
  'tamper checks,',calls,'CLI checks with redacted output');

// A counterexample must remain labelled in its exported record.
{
  const lab=require('./report.js');
  for(const kind of ['impulse','level']) for(const direction of [-1,1]){
    const input={mode:'channels',kind,direction,index:640,calibrated:true,
      example:'weakTap',text:lab.weakTap(kind,direction)};
    const record=lab.create(input);
    lab.verify(JSON.parse(JSON.stringify(record)));
    require('node:assert/strict').deepEqual(record.comparison.candidates,['cable']);
    require('node:assert/strict').equal(record.counterexample.origin,'sensor');
    require('node:assert/strict').throws(()=>lab.verify({...record,counterexample:null}));
    require('node:assert/strict').throws(()=>lab.create({...input,calibrated:false}));
  }
}
