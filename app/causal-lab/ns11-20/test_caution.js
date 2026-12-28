// SPDX-License-Identifier: Apache-2.0
// Separate post hoc study on new synthetic series. No injected anomalies.
'use strict';
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const {analyze}=require('./ar.js');
const {check}=require('./caution.js');
const B=512,N=512,H=1024;
function generate(seed,law,phi,after){
  let s=seed>>>0;
  function u(){
    s^=s<<13;s^=s>>>17;s^=s<<5;
    return ((s>>>0)+.5)/4294967296;
  }
  const x=[];
  let y=0;
  for(let j=-512;j<B+H;j++){
    const a=u(), b=u();
    const error=law==='normal'?Math.sqrt(-2*Math.log(a))*Math.sin(2*Math.PI*b):
      (a<0.5?-1:1)*(-Math.log(b))/Math.SQRT2;
    const rho=j<B?phi:after;
    y=rho*y+Math.sqrt(1-rho*rho)*error;
    if (j>=0) x.push(y);
  }
  return x;
}
const context={};
vm.runInNewContext(fs.readFileSync(require.resolve('./caution.js'),'utf8'),context);
const fixed=generate(123,'normal',0,0), r=analyze(fixed);
assert.ok(r.ok);
const original=JSON.stringify(r);
const c=check(fixed,B,r);
assert.equal(JSON.stringify(r),original);
assert.deepEqual(c,check(fixed.slice(0,B),B,r));
assert.equal(JSON.stringify(c),JSON.stringify(context.X6Caution.check(fixed,B,r)));
assert.deepEqual(check(fixed,B,{ok:false}),{warnings:[],kurtosis:null});
const known={...r,phi:0,center:0,innovationScale:1};
const spikes=Array(B).fill(0);
spikes[2]=10;spikes[4]=-10;
assert.equal(check(spikes,B,known).kurtosis,(B-1)/2);
assert.equal(check(spikes,B,known).warnings.length,1);
assert.equal(check(spikes,B,{...known,phi:0.75}).warnings.length,1);
assert.equal(check(spikes,B,{...known,phi:0.751}).warnings.length,2);
function trial(law,phi,after,group){
  const row={law,phi,after,total:N,denied:0,admitted:0,highK:0,highPhi:0,warned:0,
    stops:0,withEvent:0,warnedWithEvent:0,impulse:0,warnedImpulse:0};
  for(let i=0;i<N;i++){
    const x=generate(0x623ac9af+group*N+i,law,phi,after);
    const a=analyze(x,B);
    if(!a.ok){row.denied++;continue}
    row.admitted++;
    const result=check(x,B,a);
    assert.deepEqual(result,check(x.slice(0,B),B,a));
    assert.ok(Number.isFinite(result.kurtosis));
    const high=result.kurtosis>3+3.5*Math.sqrt(24/(B-1));
    const persistent=a.phi>0.75;
    const warning=!!result.warnings.length;
    assert.equal(warning,high||persistent);
    const event=!!a.events.length;
    const pulse=a.events.some(e=>e.kind==='impulse');
    row.highK+=Number(high);
    row.highPhi+=Number(persistent);
    row.warned+=Number(warning);
    row.stops+=Number(a.stopAt!==null);
    row.withEvent+=Number(event);
    row.warnedWithEvent+=Number(warning&&event);
    row.impulse+=Number(pulse);
    row.warnedImpulse+=Number(warning&&pulse);
  }
  assert.equal(row.denied+row.admitted,N);
  return row;
}
const rows=[];
for(const law of ['normal','laplace']){
  for(const phi of [-.7,0,.5,.8])rows.push(trial(law,phi,phi,rows.length));
}
rows.push(trial('normal',0,.7,rows.length));
console.log(JSON.stringify(rows,null,2));
// Freeze the observed counts for future regression checks.
assert.deepEqual(rows.map(r=>[r.denied,r.admitted,r.highK,r.highPhi,r.warned,r.stops,r.withEvent,
  r.warnedWithEvent,r.impulse,r.warnedImpulse]),[
  [6,506,0,0,0,0,3,0,0,0],
  [14,498,1,0,1,0,3,0,0,0],
  [6,506,3,0,3,0,5,0,0,0],
  [7,505,2,467,467,0,9,7,0,0],
  [45,467,466,0,466,0,165,164,162,161],
  [71,441,441,0,441,0,145,145,143,143],
  [40,472,472,0,472,0,177,177,173,173],
  [52,460,460,442,460,0,160,160,158,158],
  [11,501,2,0,2,501,234,2,0,0]
]);
