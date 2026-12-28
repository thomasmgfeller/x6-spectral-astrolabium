// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const {spawnSync} = require('node:child_process');
const {create,verify} = require('./replay.js');
const io = require('../io.js');
const ar = require('./ar.js');
const caution = require('./caution.js');
const planner = require('./planner.js');
const json = x => JSON.parse(JSON.stringify(x));

const data = io.demo('null');
data[520] += 20;
const input = {text:data.join('\n'), format:'single', baseline:512};
const answers = {twin:'1', source:'0'};
const report = create(input, 0, answers);
const analysis = ar.analyze(data);
assert.deepEqual(report, {
  schema:'x6.ns20/1', input, analysis, caution:caution.check(data,512,analysis),
  selected:0, answers, plan:planner.solve('impulse', answers)
});
verify(json(report));
for (const [format, sep] of [['csv',','], ['semi',';'], ['tab','\t']]) {
  const text = ['Zeit'+sep+'Wert', ...data.map((y,i) => i+sep+y)].join('\r\n')+'\r\n';
  const r = create({text,format,baseline:512});
  assert.equal(r.input.text, text);
  assert.deepEqual(r.analysis, analysis);
  assert.equal(r.selected, null);
  assert.equal(r.plan, null);
  assert.deepEqual(r.answers, {});
  verify(json(r));
}
const changed = data.map((v,i)=>i>=530?v+1.8:v);
const shift = create({...input, text:changed.join('\n')}, 1);
assert.equal(shift.analysis.events[1].kind, 'level');
assert.deepEqual(shift.plan, planner.solve('level'));
verify(json(shift));
const constant = {...input, text:data.map(()=>0).join('\n')};
const stopped = {...input, text:data.concat(Array.from({length:200}, (_,i)=>i%2?1:-1)).join('\n')};
assert.equal(create(constant).analysis.ok, false);
assert.ok(create(stopped).analysis.stopAt !== null && create(stopped).analysis.events.length);
for (const row of [constant, stopped]) {
  verify(json(create(row)));
  assert.throws(()=>create(row, 0));
}
for (const bad of [
  [null], [{...input, extra:null}], [{...input, baseline:'512'}], [{...input, text:data}],
  [{...input, format:'other'}], [{...input, text:'1\ninvalid'}], [input, null, answers],
  [input, 0, []], [input, 0, {raw:1}], [input, 0, {other:'1'}],
  [input, 0.5], [input, -1], [input, 1], [input, '0']
]) assert.throws(()=>create(...bad));
for (const alter of [
  r=>r.schema='x6.ns20/2', r=>r.extra=0, r=>delete r.selected, r=>delete r.answers,
  r=>r.input.text=r.input.text.replace(String(data[520]),'0'), r=>r.input.baseline++,
  r=>r.analysis.events[0].score+=1e-12, r=>r.analysis.ok=false,
  r=>r.caution.warnings.push('Zusatz'), r=>r.selected=null, r=>r.answers.twin='0',
  r=>r.plan.cost++
]) {
  const copy = json(report);
  alter(copy);
  assert.throws(()=>verify(copy));
}

// Run the same scripts as classic browser scripts without a module loader.
const ctx = vm.createContext({});
vm.runInContext('window=globalThis',ctx);
for (const file of ['../io.js','./ar.js','./caution.js','./planner.js','./replay.js']) {
  vm.runInContext(fs.readFileSync(require.resolve(file),'utf8'),ctx);
}
const browser = vm.runInContext('window.X6Report.create('+JSON.stringify(input)+',0,'+JSON.stringify(answers)+')',ctx);
assert.deepEqual(json(browser),json(report));
verify(json(browser));

const dir = fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'x6-replay-'));
try {
  const file = path.join(dir,'report.json');
  function run(body) {
    fs.writeFileSync(file,body);
    return spawnSync(process.execPath,[require.resolve('./replay.js'),file],{encoding:'utf8'});
  }
  const good = run(JSON.stringify(report));
  assert.equal(good.status,0);
  assert.match(good.stdout,/PASS/);
  for (const bad of ['{private', JSON.stringify({...report, extra:'private'.repeat(10000)})]) {
    const result = run(bad);
    assert.equal(result.status,1);
    assert.match(result.stderr,/FAIL/);
    assert.ok(result.stderr.length<200 && !result.stderr.includes('private'));
    assert.equal(result.stdout,'');
  }
} finally {
  fs.rmSync(dir,{recursive:true,force:true});
}
console.log('PASS NS20 · four formats, abstention, stop, both event kinds, altered reports, browser API, CLI');
