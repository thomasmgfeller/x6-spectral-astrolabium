// SPDX-License-Identifier: Apache-2.0
// NS19: paired, synthetic, fixed before evaluating the new method.
// --plan needs no detector. Hold this file constant while fitting or comparing.
'use strict';
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto');
const strict=require('node:assert/strict');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const B=512, N=1024, repeats=256, firstSeed=0x6e735832;
const rows=[0, .3, -.3, .7, -.7, .9, -.9, .97, 'switch','oscillation','laplace'];
const variants=['null','impulse','level','both'];
const plan={id:'x6.ns19/1', B, N, repeats, firstSeed, rows, variants,
  pulseSD:8, stepSD:.8, stepLength:192, loudTolerance:0,
  unitScale:[1e-8,1,1e4], ordering:'per row, paired innovations and reference, no future refit'};
function make(row,r){
  let seed=(firstSeed+rows.indexOf(row)*repeats+r)>>>0;
  function rand(){
    seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;
    return ((seed>>>0)+.5)/4294967296;
  }
  function norm(){return Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand())}
  const start=B+96+Math.floor(rand()*576), pulse=start+32+Math.floor(rand()*128);
  const sign=(r&1)?1:-1, ps=(r&2)?1:-1, unit=plan.unitScale[r%3];
  const xs=[];let prev=norm(),phase=rand()*2*Math.PI;
  for(let i=0;i<B+N;i++){
    let rho=typeof row==='number'?row:(row==='switch'&&i>=B?.7:0);
    let x=rho*prev+Math.sqrt(1-rho*rho)*norm();
    if(row==='oscillation')x=.45*x+1.26*Math.sin(phase+2*Math.PI*i/31);
    if(row==='laplace')x=(Math.log(rand())-Math.log(rand()))/Math.sqrt(2);
    xs.push(x);prev=x;
  }
  return {start,pulse,sign,ps,unit,values(variant){
    return xs.map((x,i)=>unit*(x+((variant==='level'||variant==='both')&&i>=start&&i<start+plan.stepLength?sign*plan.stepSD:0)
      +((variant==='impulse'||variant==='both')&&i===pulse?ps*plan.pulseSD:0)));
  }};
}
function tally(){return {eligible:0,stopNull:0,stopPulse:0,stopStep:0,stopMix:0,nullAny:0,nullLoud:0,nullLevel:0,nullOther:0,nullAnyEvents:0,pulse:0,step:0,both:0,pulseInMix:0,stepInMix:0,delays:[]}}
function metrics(t,data,run){
  const rec=variants.map(variant=>run(data.values(variant)));
  for(const v of rec) strict.equal(v.ok,rec[0].ok,'eligibility must use only reference');
  if(!rec[0].ok)return;
  ++t.eligible;
  ['stopNull','stopPulse','stopStep','stopMix'].forEach((key,i)=>{ if(rec[i].stopAt!=null)++t[key]; });
  const [base,pulse,step,both]=rec.map(v=>v.events);
  if(base.length)t.nullAny++;
  t.nullAnyEvents+=base.length;
  if(base.some(e=>e.kind==='impulse'))t.nullLoud++;
  if(base.some(e=>e.kind==='level'))t.nullLevel++;
  if(base.some(e=>e.kind!=='level'&&e.kind!=='impulse'))t.nullOther++;
  const loud=e=>e.kind==='impulse'&&e.direction===data.ps&&e.start===data.pulse;
  const weak=e=>e.kind==='level'&&e.direction===data.sign&&e.start>=data.start&&e.start<data.start+plan.stepLength;
  const p1=pulse.some(loud)&&!base.some(loud), p2=both.some(loud)&&!step.some(loud);
  const s1=step.find(weak),s2=both.some(weak)&&!pulse.some(weak);
  if(p1)t.pulse++;
  if(s1&&!base.some(weak)){t.step++;t.delays.push(s1.start-data.start)}
  if(p2)t.pulseInMix++;
  if(s2)t.stepInMix++;
  if(p2&&s2)t.both++;
}
function finalize(t){
  const arr=t.delays.sort((a,b)=>a-b);
  t.medianDelay=arr.length?(arr[(arr.length-1)>>1]+arr[arr.length>>1])/2:null;
  delete t.delays;
  t.hold=repeats-t.eligible;
  return t;
}
function evaluate(){
  const old=require('../signal.js'), guard=require('../guard.js'), ar=require('./ar.js');
  const results=[];
  for(const rho of rows){
    const raw=tally(),v1=tally(),candidate=tally(),strictPair={n:0,oldFalse:0,newFalse:0,oldPulse:0,newPulse:0,oldStep:0,newStep:0};
    for(let j=0;j<repeats;j++){
      const data=make(rho,j);
      const saved=[];
      metrics(raw,data,v=>{const o={ok:true,...old.detect(v,B)};saved.push(o);return o});
      const allow=guard.check(data.values('null'),B).ok;
      let k=0;
      const a=tally(),b=tally();
      metrics(a,data,()=>({...saved[k++],ok:allow}));
      metrics(b,data,v=>ar.analyze(v,B));
      for(const [to,from] of [[v1,a],[candidate,b]]){
        for(const key of Object.keys(from)){
          if(key==='delays')to.delays.push(...from.delays);
          else to[key]+=from[key];
        }
      }
      if(a.eligible&&b.eligible){
        strictPair.n++;
        for(const [key,f] of [['False','nullAny'],['Pulse','pulse'],['Step','step']]){
          strictPair['old'+key]+=a[f]; strictPair['new'+key]+=b[f];
        }
      }
    }
    results.push({rho,raw:finalize(raw),v1:finalize(v1),candidate:finalize(candidate),strictPair});
  }
  return {plan,sha256:Object.fromEntries(['evaluation.js','../signal.js','../guard.js','ar.js'].map(n=>[n,hash(fs.readFileSync(path.join(__dirname,n)))])),results};
}
if(require.main===module){
  if(process.argv[2]==='--plan')console.log(JSON.stringify({plan,sha256:hash(fs.readFileSync(__filename))}));
  else{
    const target=path.join(__dirname,'synthetic.json'), result=evaluate();
    if(process.argv[2]==='--write')fs.writeFileSync(target,JSON.stringify(result,null,2)+'\n');
    else strict.deepEqual(result, JSON.parse(fs.readFileSync(target,'utf8')));
    console.log('NS19',rows.length*repeats, 'paired sets x',variants.length);
    for(const {rho,v1,candidate:t} of result.results)console.log(rho,'v1',v1.eligible,v1.nullAny,v1.pulse,v1.step,'AR',t.eligible,t.nullAny,t.pulse,t.step,t.both,t.medianDelay);
  }
}
module.exports={plan,make};
