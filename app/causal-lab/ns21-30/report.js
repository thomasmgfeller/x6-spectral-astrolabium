// SPDX-License-Identifier: Apache-2.0
// Local export and exact computational replay. No archive, network or clock dependencies.
(function(root,factory) {
  'use strict';
  if (typeof module==='object'&&module.exports) {
    const api=factory(require('../io.js'),require('../ns11-20/ar.js'),require('./adaptive.js'),require('./channels.js'));
    function verify(record) {
      const expected=api.create(record.input);
      require('node:assert/strict').deepStrictEqual(record,JSON.parse(JSON.stringify(expected)),'Bericht weicht ab.');
    }
    module.exports=Object.freeze({...api,verify});
    if(require.main===module) {
      try {
        if(process.argv.length!==3)throw new Error();
        const fs=require('node:fs');
        if(fs.statSync(process.argv[2]).size>64*1024*1024)throw new Error();
        verify(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));
        console.log('PASS · Eingabe und Rechnung sind konsistent. Herkunft und Kalibrierung sind ungeprüft.');
      } catch {
        console.error('FAIL · Bericht fehlt, ist zu gross oder weicht von der Rechnung ab.');
        process.exitCode=1;
      }
    }
  } else root.X6Report30=factory(root.X6IO,root.X6AR,root.X6Adaptive,root.X6Channels);
})(globalThis,function(io,ar,adaptive,channels) {
  'use strict';
  const fail=()=>{throw new Error('Eingabefelder und Zahlen prüfen.');};
  function checkKeys(x,keys) {
    if(!x||typeof x!=='object'||Array.isArray(x)||Object.keys(x).sort().join('|')!==keys.sort().join('|'))fail();
  }
  // A counterexample, separate from the frozen evaluation. Attenuate only
  // the injected component at the tap. Preserve all original sensor noises.
  function weakTap(kind,direction) {
    const lines=channels.demo('sensor',kind,direction).split('\n');
    const width=kind==='impulse'?1:128;
    const delta=0.875*direction*(width===1?10:1);
    for(let i=641;i<641+width;i++){
      const row=lines[i].split(',');
      row[5]=(Number(row[5])-delta).toFixed(6);
      lines[i]=row.join(',');
    }
    return lines.join('\n');
  }
  function create(input) {
    if(!input||typeof input.text!=='string'||new TextEncoder().encode(input.text).length>8*1024*1024)fail();
    const record={schema:'x6.ns30/1',scope:'exploratory',input:{...input}};
    if(input.mode==='trace'){
      checkKeys(input,['mode','text','format','baseline']);
      if(!Number.isInteger(input.baseline)||input.baseline<512||input.baseline>99872)fail();
      const {values}=io.parse(input.text,input.format);
      if(values.length<input.baseline+128)throw new Error('Nach der Referenz sind mindestens 128 Werte erforderlich.');
      record.ar=ar.analyze(values,input.baseline);
      record.adaptive=adaptive.analyze(values,input.baseline);
    } else if(input.mode==='channels'){
      const keys=['mode','text','index','kind','direction','calibrated'];
      if(input.example==='weakTap')keys.push('example');
      checkKeys(input,keys);
      if(!Number.isInteger(input.index)||!['impulse','level'].includes(input.kind)||
         ![1,-1].includes(input.direction)||typeof input.calibrated!=='boolean')fail();
      const {index,kind,direction,calibrated}=input;
      if(input.example==='weakTap') {
        if(input.text!==weakTap(kind,direction)||index!==640||!calibrated)fail();
        record.counterexample={origin:'sensor',tapGain:0.125,calibrationClaimIsFalse:true};
      }
      record.comparison=channels.analyze(input.text,{index,kind,direction,calibrated});
    } else fail();
    return record;
  }
  return Object.freeze({create,weakTap});
});
