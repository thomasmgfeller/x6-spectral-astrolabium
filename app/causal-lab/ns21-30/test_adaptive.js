// SPDX-License-Identifier: Apache-2.0
// NS21–23. Development cases only, no separate evaluation data.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'), vm=require('node:vm'), crypto=require('node:crypto');
const frozen=require('../ns11-20/ar.js');
const {analyze}=require('./adaptive.js');
const source=fs.readFileSync(require.resolve('./adaptive.js'),'utf8');
assert.equal(crypto.createHash('sha256').update(source).digest('hex'),
  'f7713f16bfe7820572332fe86d4c861f6b72b60a0583dc45b7a1140b5757bfea');

function trial(seed,p,q,scale=1) {
  let val=0;
  const u=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+0.5)/4294967296;
  return Array.from({length:1536},(_,i)=>{
    const phi=i<512?p:q;
    val=phi*val+Math.sqrt(1-phi**2)*Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u());
    return val*(i<512?1:scale);
  });
}
const pairs=r=>r.events.map(e=>[e.kind,e.start,e.direction]);
const masks=r=>r.masks.map(m=>[m.start,m.end]);
function invariant(r) {
  assert.equal(r.reasons.length===0,r.ok);
  if(!r.ok)assert.equal(r.events.length+r.masks.length+r.updates.length,0);
  for(const e of r.events) {
    assert.ok(e.start>=r.baseline && e.peak>=e.start && e.peak<=e.end);
    assert.ok(r.stopAt===null || e.end<r.stopAt);
    assert.ok(!r.masks.some(m=>e.end>=m.start && e.start<=m.end));
    assert.ok(e.direction===1||e.direction===-1);
    assert.ok(Number.isFinite(e.score));
  }
  assert.ok([0,1].includes(r.masks.length-r.updates.length));
  r.updates.forEach((u,i)=>{
    const m=r.masks[i];
    assert.equal(u.at,m.end+1);
    assert.ok(u.at-m.start>=160 && (u.at-m.start)%16===0);
    assert.ok(Math.abs(u.phi)<=0.90 && u.innovationScale>0);
  });
}
for(const input of [null,Array(640).fill(1),trial(3,0,0).slice(0,639),
    Array.from({length:770},(_,i)=>Math.sin(i*.2)),Array(100001).fill(1)]) {
  const r=analyze(input);
  assert.equal(r.ok,false);
  invariant(r);
}
const white=trial(2,0,0);
const bad=white.slice();bad[5]=NaN;
assert.equal(analyze(bad).ok,false);
assert.equal(analyze(white,511).ok,false);
assert.equal(analyze(white,512.5).ok,false);
const heavy=white.slice();
heavy[100]=5.5;heavy[1000]=7;
assert.equal(analyze(heavy).diagnostics.heavy,true);
assert.deepEqual(analyze(heavy).events,[]);
const flat=white.slice();flat.fill(0,600);
const gaps=analyze(flat);
assert.equal(gaps.masks.at(-1).end,1535);
assert.equal(gaps.updates.length,0);
invariant(gaps);

const x=trial(2,0,.7);
x[1000]+=18;
const pulse=analyze(x);
assert.deepEqual(pairs(pulse),[['impulse',1000,1]]);
assert.equal(pulse.events[0].end,1000);
assert.deepEqual(masks(pulse),[[543,702]]);
const u=pulse.updates[0];
assert.equal(u.at,703);
assert.ok(Math.abs(u.phi-.7)<.05 && Math.abs(u.innovationScale-.714)<.14);
assert.equal(pulse.center,frozen.analyze(x).center);
// The first refit uses the 160 raw samples *before* its first scored index.
const special=x.slice();special[703]=-100;
const entered=analyze(special);
assert.deepEqual(entered.updates[0],u);
assert.deepEqual(pairs(entered)[0],['impulse',703,-1]);
const error=x.slice();error[1100]=Number.POSITIVE_INFINITY;
const stopped=analyze(error);
assert.equal(stopped.stopAt,1100);
assert.deepEqual(stopped.events,pulse.events);
invariant(stopped);
for(let i=1024;i<1440;i++)x[i]+=.85;
const mixed=analyze(x);
assert.ok(mixed.events.some(e=>e.kind==='level'&&e.direction===1&&e.start>=1024&&e.start<1440));
for(const c of [1e-9,-1e6,1]) {
  const scaled=analyze(Float64Array.from(x,v=>c*v));
  assert.deepEqual(pairs(scaled),pairs(mixed).map(([kind,i,d])=>[kind,i,d*Math.sign(c)]));
  assert.deepEqual(masks(scaled),masks(mixed));
}
const world={X6AR:frozen};
vm.runInNewContext(source,world);
assert.deepEqual(JSON.parse(JSON.stringify(world.X6Adaptive.analyze(x))),mixed);

// Only decision times and completed outputs are comparable. Groups still
// active at the prefix boundary can later acquire a different peak or end.
let checked=0;
for(const values of [x,flat]){
  const all=analyze(values);
  for(let n=640;n<=values.length;n++){
    const a=analyze(values.slice(0,n));
    invariant(a);
    assert.deepEqual(pairs(a),pairs(all).filter(t=>t[1]<n));
    assert.deepEqual(masks(a),masks(all).filter(t=>t[0]<n).map(([j,k])=>[j,Math.min(k,n-1)]));
    assert.deepEqual(a.updates,all.updates.filter(v=>v.at<n));
    assert.deepEqual(a.events.filter(e=>e.end+9<n),all.events.filter(e=>e.end+9<n));
    checked++;
  }
}
assert.equal(checked,1794);
console.log('NS21–23 unit checks passed,',checked,'prefixes');

// Transparent audits of the cases used to develop thresholds. Counts for
// single events are illustrative, not paired false-positive-adjusted metrics.
const examples=[
  [0,0,1,198,7,6,0,197,197],
  [0,.7,1,198,198,198,1,186,84],
  [.7,.7,1,198,12,9,0,195,77],
  [-.7,-.7,1,198,19,16,0,189,192],
  [.8,.1,1,197,197,197,10,184,117],
  [0,0,2,198,198,198,15,180,182],
  [0,0,.5,198,198,198,0,186,184],
  [0,.85,3,198,198,198,88,188,33]
];
for(const [p,q,scale,...expected] of examples){
  let admitted=0,mask=0,resumed=0,fa=0,loud=0,quiet=0;
  for(let seed=1;seed<=200;seed++){
    const v=trial(seed,p,q,scale);
    const a=analyze(v);
    invariant(a);
    if(!a.ok)continue;
    admitted++;
    if(a.events.length)fa++;
    if(a.masks.length)mask++;
    if(a.updates.length)resumed++;
    v[1111]+=8*scale;
    for(let i=1050;i<1242;i++)v[i]+=.8*scale;
    const s=analyze(v);
    invariant(s);
    if(s.events.some(e=>e.kind==='impulse'&&e.start===1111&&e.direction===1))loud++;
    if(s.events.some(e=>e.kind==='level'&&e.start>=1050&&e.start<1242&&e.direction===1))quiet++;
  }
  const actual=[admitted,mask,resumed,fa,loud,quiet];
  assert.deepEqual(actual,expected);
  console.log('Development',p,q,scale,...actual);
}
