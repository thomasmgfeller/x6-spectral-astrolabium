// SPDX-License-Identifier: Apache-2.0
// NS29. Controlled injections in a simulated acquisition chain. No detector calls in generation.
'use strict';
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const read = f => fs.readFileSync(path.join(__dirname,f));
const digest = f => crypto.createHash('sha256').update(read(f)).digest('hex');
const plan = {
  id:'x6.ns29/1', n:832, index:640, repeats:32, baseline:512, amplitude:{impulse:8,level:0.8}, duration:128,
  origins:['source','local','sensor','cable','converter'],
  kinds:['impulse','level'],
  conditions:['complete','withoutTap','uncalibrated','lateTwin','weakTap','common','noise'],
  key:'ns29-acquisition-2026-12-28-v1', precision:6
};
const columns=['raw','twin','source','blank','tap'];
// Unit-variance Gaussian innovations on separate counter streams, one for each channel.
function track(channel, kind, origin, r) {
  const key=JSON.stringify([plan.key,channel,kind,origin,r]);
  const u = crypto.createHash('shake256',{outputLength:8*plan.n}).update(key).digest();
  const uniform=i=>(u.readUInt32LE(i)+0.5)/4294967296;
  return Array.from({length:plan.n},(_,i)=>
    Math.sqrt(-2*Math.log(uniform(8*i)))*Math.cos(2*Math.PI*uniform(8*i+4)));
}
function generate(kind,origin,r) {
  const data=Object.fromEntries(columns.map(id=>[id,track(id,kind,origin,r)]));
  const direction = r%2 ? -1 : 1;
  function stimulus(i) {
    const width=kind==='level'?plan.duration:1;
    return i>=plan.index && i<plan.index+width ? direction*plan.amplitude[kind] : 0;
  }
  // Feed-forward structural equations. Each perturbation enters a single node.
  // The tap measures the primary sensor output before the primary cable.
  function acquire(i,condition) {
    const injected = j => condition==='noise' ? 0 : stimulus(j);
    const upstream = j => origin==='source'?injected(j):0;
    const site = j => upstream(j)+(origin==='local'?injected(j):0);
    const sensor = site(i)+(origin==='sensor'?injected(i):0);
    const line = sensor+(origin==='cable'?injected(i):0);
    const converter = origin==='converter'?injected(i):0;
    const tapGain=condition==='weakTap'?0.125:1;
    const twinIndex=condition==='lateTwin'?i-12:i;
    return [line+converter, site(twinIndex)+(origin==='converter'?injected(twinIndex):0),
            upstream(i), converter, tapGain*sensor].map((signal,k)=>{
      const interference=condition==='common' ? stimulus(i):0;
      return (signal+data[columns[k]][i]+interference).toFixed(plan.precision);
    });
  }
  return condition=>{
    const count=condition==='withoutTap'?4:5;
    const csv=['time,'+columns.slice(0,count).join(',')];
    for(let i=0;i<plan.n;i++) csv.push(i+','+acquire(i,condition).slice(0,count).join(','));
    return {text:csv.join('\n'),options:{kind,direction,index:plan.index,calibrated:condition!=='uncalibrated'}};
  };
}
function blank() {
  return {trials:0,correctSingle:0,wrongSingle:0,open:0,conflict:0,hold:0,openWithTruth:0};
}
function tally(t, answer, truth) {
  t.trials++;
  const {status,candidates}=answer;
  assert.ok(['single','open','hold','conflict'].includes(status));
  assert.ok(Array.isArray(candidates));
  if(status==='single'){
    assert.equal(candidates.length,1);
    t[candidates[0]===truth?'correctSingle':'wrongSingle']++;
  } else {
    t[status]++;
    if(status==='open'&&candidates.includes(truth))t.openWithTruth++;
  }
}
function run() {
  const channels=require('./channels.js');
  const results=[];
  for(const kind of plan.kinds) {
    const byCondition=Object.fromEntries(plan.conditions.map(id=>[id,{id,all:blank(),byOrigin:{}}]));
    for (const origin of plan.origins) {
      for(const row of Object.values(byCondition)) row.byOrigin[origin]=blank();
      for(let r=0;r<plan.repeats;r++) {
        const series=generate(kind,origin,r);
        for(const row of Object.values(byCondition)) {
          const {text,options}=series(row.id);
          const answer=channels.analyze(text,options);
          const truth=row.id==='noise'?null:origin;
          tally(row.all,answer,truth);
          tally(row.byOrigin[origin],answer,truth);
        }
      }
    }
    for (const row of Object.values(byCondition)) {
      const t=row.all;
      assert.equal(t.trials,t.correctSingle+t.wrongSingle+t.open+t.conflict+t.hold);
    }
    results.push({kind,conditions:Object.values(byCondition)});
  }
  return {plan,sha256:Object.fromEntries(['interventions.js','channels.js','../ns11-20/planner.js'].map(f=>[f,digest(f)])),results};
}
if (require.main===module) {
  const arg=process.argv[2];
  if(arg==='--plan') console.log(JSON.stringify({plan,hash:digest('interventions.js')}));
  else {
    assert.ok(!arg||arg==='--write');
    const result=run();
    if(arg==='--write')fs.writeFileSync(path.join(__dirname,'interventions.json'),JSON.stringify(result,null,2)+'\n');
    else assert.deepStrictEqual(result,JSON.parse(read('interventions.json')),'NS29 changed');
    for(const row of result.results) for(const x of row.conditions) console.log(row.kind,x.id,...Object.values(x.all));
  }
}
module.exports={generate,plan};
