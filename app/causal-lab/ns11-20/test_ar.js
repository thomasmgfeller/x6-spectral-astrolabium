// SPDX-License-Identifier: Apache-2.0
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const AR = require('./ar.js');
const {analyze} = AR;
const close = (a,b) => assert.ok(Math.abs(a-b)<1e-9, a+' / '+b);
const b = 512;
const series = phi => {
  let state = 89114;
  function uniform() {
    state = (Math.imul(1664525,state)+1013904223)>>>0;
    return (state+0.5)/4294967296;
  }
  let prev=0;
  const x=[];
  for (let j=0; j<2048; j++) {
    const g=Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform());
    prev=phi*prev+Math.sqrt(1-phi*phi)*g;
    if (j>=512) x.push(prev);
  }
  return x;
};
const base=series(0);
assert.deepEqual(AR.windows,[24,64,128,256]);
for (const [x,n] of [
  [base,511],[base,512.5],[base.slice(0,639),512],[base,1600],
  [new Float64Array(100001),512],[null,512],['AB',512],
  [base.concat(NaN),512],[base.concat(Infinity),512],
  [base.map(()=>3),512],[base.map((v,i)=>i%2),512],
  [base.map((v,i)=>i===77?1200:v),512],
  [base.map((v,i)=>i>255?v*10:v),512]
]) {
  const r=analyze(x,n);
  assert.ok(!r.ok && r.reasons.length);
  assert.deepEqual(r.events,[]);
}
assert.ok(analyze(base.slice(0,640)).ok);

for(const phi of [-0.7,0,0.25,0.7]){
  const x=series(phi), r=analyze(x);
  assert.ok(r.ok && r.stopAt===null);
  assert.deepEqual(r.events,[]);
  assert.deepEqual(analyze(Float64Array.from(x)),r);
  // Direct reconstruction in native units, without numerical rescaling.
  const avg=x.slice(0,b).reduce((s,y)=>s+y,0)/b;
  const a=x.slice(0,b).map(y=>y-avg);
  const square=arr=>arr.reduce((s,v)=>s+v*v,0);
  const rho=a.slice(1).reduce((s,v,i)=>s+v*a[i],0)/square(a.slice(0,-1));
  const innovationSD=Math.sqrt(square(a.slice(1).map((v,i)=>v-rho*a[i]))/(b-2));
  close(r.center,avg); close(r.phi,rho); close(r.scale,Math.sqrt(square(a)/(b-1)));
  close(r.innovationScale,innovationSD);
  for (const sign of [-1,1]){
    const y=Object.freeze(x.map((v,i)=>v+sign*(i===600?13:(i>=800&&i<1056?1.1:0))));
    const out=analyze(y);
    assert.ok(out.ok && out.stopAt===null);
    assert.deepEqual(out.diagnostics,r.diagnostics);
    const pulse=out.events.filter(e=>e.kind==='impulse');
    assert.equal(pulse.length,1);
    assert.equal(pulse[0].start,600);
    assert.equal(pulse[0].end,600);
    assert.equal(pulse[0].direction,sign);
    close(pulse[0].score,Math.abs(y[600]-avg-rho*(y[599]-avg))/innovationSD);
    assert.ok(out.events.some(e=>e.kind==='level' && e.direction===sign && e.start>=800 && e.start<1056));
    for(const [scale,offset] of [[1e-21,0],[-1e12,0],[0.125,340]]){
      const z=analyze(y.map(v=>v*scale+offset));
      assert.equal(z.events.length,out.events.length);
      z.events.forEach((e,i)=>{
        const expected=out.events[i];
        close(e.score,expected.score);
        assert.deepEqual({...e,score:expected.score,direction:e.direction*Math.sign(scale)},expected);
      });
    }
  }
}
// The larger threshold of the second block uses no future data.
const borderline=base.concat(0);
const fit=analyze(base);
for (const i of [1024,1536]) borderline[i]=fit.center+fit.phi*(base[i-1]-fit.center)+5.65*fit.innovationScale;
assert.deepEqual(analyze(borderline).events.filter(e=>e.kind==='impulse').map(e=>e.start),[1024]);
// A strong change of dependence stops the analysis prospectively.
const y=base.map((v,i)=>i===600?12:i>=975?(i%2?1:-1):v);
const final=analyze(y);
assert.ok(final.ok && final.stopAt>=975 && final.stopAt<1200 && final.stopReason);
assert.ok(final.events.some(e=>e.start===600));
assert.ok(final.events.every(e=>e.end<final.stopAt));
const z=y.slice();
z[final.stopAt+1]=1e30;
assert.deepEqual(analyze(z),final);
const signature=e=>[e.kind,e.direction,e.start];
const testPrefix=series(-0.7).map((v,i)=>v+(i>=800&&i<1056?1.1:0));
const answer=analyze(testPrefix);
for (let n=640;n<=y.length;n++){
  for (const [x,r] of [[y,final],[testPrefix,answer]]){
    const prefix=analyze(x.slice(0,n));
    assert.equal(prefix.stopAt,r.stopAt!==null&&r.stopAt<n?r.stopAt:null);
    assert.deepEqual(prefix.events.map(signature),r.events.filter(e=>e.start<n).map(signature));
  }
}
const ctx={};
vm.runInNewContext(fs.readFileSync(require.resolve('./ar.js'),'utf8'),ctx);
assert.equal(JSON.stringify(ctx.X6AR.analyze(y)),JSON.stringify(final));
console.log('PASS NS12/13 · AR(1) equations, pulse echo, levels, scaling, stopping, 1794 prefixes, browser API');
