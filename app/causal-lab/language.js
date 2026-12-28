// SPDX-License-Identifier: Apache-2.0
// Local, deterministic, supervised phrase classifier. No network or external weights.
(function(root){
  'use strict';
  const edges=['AB','AC','AD','BC','BD','CD'];
  const labels=['1','0','?'];
  const examples=[
    'ja|da|verbunden|ist vorhanden|sind verbunden|besteht|existiert|gibt es|wurde bestätigt|ist nachgewiesen|ist da|ist aktiv|vorhanden|bestätigt|sind direkt verbunden|hat eine verbindung|gibt es eine brücke|besteht eine verbindung|existiert eine direkte verbindung|steht|vorhanden ist|ist gesetzt|sind verknüpft|ist geschlossen|ist verbunden|ist bestätigt|besteht eine brücke|es gibt eine verbindung|ist belegt|ist eine brücke vorhanden|ist eine verbindung vorhanden',
    'nein|fehlt|fehlen|nicht vorhanden|ist nicht vorhanden|sind nicht verbunden|ist nicht verbunden|ist getrennt|getrennt|existiert nicht|keine verbindung|keine brücke|ist ausgeschlossen|fehlt die brücke|ist unterbrochen|gibt es nicht|keine direkte verbindung|ist nicht da|ist inaktiv|sind getrennt|gibt es keine brücke|besteht keine verbindung|existiert keine verbindung|ist keine brücke vorhanden|es gibt keine verbindung|nicht verbunden|besteht nicht|ausgeschlossen|ist entfernt|ist keine verbindung vorhanden',
    'offen|unklar|unbekannt|ungewiss|nicht bekannt|ist fraglich|ist unsicher|ist nicht geklärt|ist offen|ist unklar|ist unbekannt|ist nicht bekannt|ist ungeklärt|ist ungewiss|keine angabe|keine information|nicht geprüft|nicht bestätigt|ist nicht geprüft|ist nicht bestätigt|ist noch offen|keine daten|unentschieden|ist nicht dokumentiert|ist nicht nachgewiesen|ist noch unbekannt|ist nicht belegt|ist nicht untersucht'
  ].map(s=>s.split('|'));
  const W=257,H=14;
  let seed=168421;
  function random(){
    seed=(Math.imul(seed,1664525)+1013904223)>>>0;
    return seed/4294967296;
  }
  const matrix=(r,c)=>Array.from({length:r},()=>Float64Array.from({length:c},()=>.22*(random()-.5)));
  const hidden=matrix(H,W),out=matrix(3,H+1);
  function features(text){
    const x=new Set([0]);
    for(const token of text.split(' ')){
      const word='^'+token+'$';
      for(const part of [word,...Array.from(word.slice(2),(_,i)=>word.slice(i,i+3))]){
        let h=0;
        for(const c of part) h=(Math.imul(h,31)+c.charCodeAt(0))>>>0;
        x.add(1+h%(W-1));
      }
    }
    return Array.from(x);
  }
  function forward(x){
    const a=hidden.map(row=>Math.tanh(x.reduce((s,j)=>s+row[j],0)/Math.sqrt(x.length)));
    a.push(1);
    const e=out.map(row=>Math.exp(a.reduce((s,y,j)=>s+row[j]*y,0)));
    const sum=e[0]+e[1]+e[2];
    return [a,e.map(y=>y/sum)];
  }
  const train=examples.flatMap((group,c)=>group.map(phrase=>[features(phrase),c]));
  // Stochastic gradient descent on cross entropy. Fixed order per seeded shuffle.
  for(let epoch=0;epoch<48;epoch++){
    for(let k=train.length-1;k>0;k--){
      const j=Math.floor(random()*(k+1));
      [train[k],train[j]]=[train[j],train[k]];
    }
    for(const [x,c] of train){
      const [a,p]=forward(x);
      p[c]-=1;
      for(let i=0;i<H;i++){
        const d=p.reduce((s,v,j)=>s+v*out[j][i],0)*(1-a[i]*a[i])/Math.sqrt(x.length);
        for(const b of x)hidden[i][b]-=.105*d;
      }
      for(let j=0;j<3;j++)for(let i=0;i<=H;i++)out[j][i]-=.105*p[j]*a[i];
    }
  }
  function read(sentence){
    let s=sentence.toLowerCase().replace(/\s+/g,' ').trim();
    const pair=/\b([a-d])(?:\s*(?:[‐‑‒–—−\-↔/]|und|mit|zu|nach)\s*|)([a-d])\b/g;
    const found=Array.from(s.matchAll(pair)).filter((p,i)=>i===0||p[0]!=='da');
    if(found.length!==1||found[0][1]===found[0][2])throw Error('Genau ein Paar aus A, B, C und D pro Aussage angeben.');
    const edge=[found[0][1],found[0][2]].sort().join('').toUpperCase();
    const index=edges.indexOf(edge);
    s=s.replace(found[0][0],'@').replace(/\s*[:=]\s*/g,' ').trim();
    const plain=s.match(/^(?:(?:die |eine )?(?:direkte )?(?:brücke|verbindung|kante|strecke) |(?:status |für ))?(?:zwischen |von )?@ (.+)$/u);
    const reverse=s.match(/^(es gibt (?:k?eine) (?:direkte )?(?:brücke|verbindung)|k?eine (?:direkte )?(?:brücke|verbindung)|vorhanden|unbekannt|offen|ja|nein|verbunden|getrennt|nicht verbunden|nicht vorhanden)(?: zwischen| von)? @$/u);
    const phrase=(plain||reverse||[])[1];
    if(!phrase)throw Error('Bitte eine eindeutige Aussage wie „A–B ist vorhanden“ verwenden.');
    const p=forward(features(phrase))[1];
    const best=p.indexOf(Math.max(...p));
    const gold=examples.findIndex(group=>group.includes(phrase));
    const score=Math.round(p[best]*10000)/10000;
    return {sentence,edge,index,phrase,neural:labels[best],rule:labels[gold]||null,score};
  }
  function parse(text,mode='hybrid'){
    if(!['rule','neural','hybrid'].includes(mode)) throw Error('Unbekanntes Verfahren.');
    if(typeof text!=='string'||!text.trim()||text.length>2500) throw Error('Bitte 1 bis 2 500 Zeichen eingeben.');
    const clauses=text.split(/[.;\n]+/).map(s=>s.trim()).filter(Boolean);
    if(!clauses.length||clauses.length>24)throw Error('Bitte 1 bis 24 Aussagen eingeben.');
    const state=Array(6).fill('?'),seen=new Set();
    const fields=clauses.map((clause,j)=>{
      try{
        const f=read(clause);
        if(mode!=='neural'&&f.rule===null) throw Error('Nicht im geprüften Wortschatz. Bitte mit „vorhanden“, „fehlt“ oder „unbekannt“ formulieren.');
        if(mode==='hybrid'&&(f.neural!==f.rule||f.score<.80))throw Error('Klassifikation unsicher. Bitte die Brücke manuell angeben.');
        const value=mode==='rule'?f.rule:f.neural;
        if(seen.has(f.index)&&state[f.index]!==value)throw Error('Unvereinbare Angaben zu '+f.edge+'.');
        seen.add(f.index);
        state[f.index]=value;
        return {...f,value};
      }catch(e){throw Error('Aussage '+(j+1)+' · '+e.message);}
    });
    return {schema:'x6.bridges/1',text,state:state.join(''),fields};
  }
  const api=Object.freeze({parse,examples:examples.map(x=>Object.freeze(x.slice()))});
  if(typeof module==='object'&&module.exports)module.exports=api;
  else root.X6Language=api;
})(globalThis);
