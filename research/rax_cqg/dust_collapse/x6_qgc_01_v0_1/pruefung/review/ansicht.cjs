'use strict'
const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('node:assert/strict')
const root=path.resolve(__dirname,'..'),src=fs.readFileSync(path.join(root,'X6_QGC_Pruefung.html'),'utf8')
const scripts=[...src.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(x=>x[1])
assert.equal(scripts.length,3)
const ids=[...src.matchAll(/ id="([^"]+)"/g)].map(x=>x[1])
assert.equal(new Set(ids).size,ids.length)
const nodes=Object.fromEntries(ids.map(id=>[id,{style:{},value:'',checked:true}]))
nodes.data.textContent=scripts[0]
assert.deepEqual(JSON.parse(scripts[0]),JSON.parse(fs.readFileSync(path.join(root,'modell','Soll.json'),'utf8')))
const buttons=[...src.matchAll(/data-p="(\d+)"/g)].map(x=>({dataset:{p:x[1]},setAttribute(k,v){this[k]=v}}))
assert.equal(buttons.length,5)
for(const [k,v] of Object.entries({phi:'90',alpha:'1',pair:'0,1',probe:'i'}))nodes[k].value=v
const context=vm.createContext({document:{getElementById:k=>nodes[k],querySelectorAll:q=>q=='[data-p]'?buttons:['alpha','pair','probe','phi','herald','pure'].map(x=>nodes[x])}})
for(const script of scripts.slice(1))vm.runInContext(script,context)
assert.equal(nodes.a.textContent,'0,427141')
assert.equal(nodes.aconj.textContent,'0,276763')
for (const b of buttons){b.onclick();assert.equal(b['aria-pressed'],'true');assert.equal(nodes.angle.textContent,b.dataset.p+'°')}
for(let k=0;k<=360;k++)for(const on of [true,false]){
 nodes.phi.value=k;nodes.pure.checked=on;nodes.phi.oninput()
 const xy=Array.from(nodes.t0.innerHTML.matchAll(/<td>([^<]+)<\/td>/g),x=>Number(x[1].replace(',','.').replace('−','-')))
 assert.equal(xy.length,9)
 for(let i=0;i<3;i++){
  const a=on?k*Math.PI/180:Math.PI/2
  assert.ok(Math.abs(xy[3*i]-Math.cos(a/2)**2)<.000501)
  assert.ok(Math.abs(xy[3*i+1]-Math.sin(a/2)**2)<.000501)
  assert.ok(Math.abs(xy[3*i+2]-(on?[-1,1,0][i]*Math.sin(a):0))<.000501)
 }
}
for(const row of JSON.parse(scripts[0]))for(const p of ['i','r','s'])for(const h of [true,false]){
 nodes.alpha.value=row.alpha;nodes.pair.value=[row.kg,row.kd].join(',');nodes.probe.value=p;nodes.herald.checked=h;nodes.probe.oninput()
 const [a,b,c]=['a','b','aconj'].map(id=>Number(nodes[id].textContent.replace(',','.')))
 assert.ok(a>=0&&a<=b&&b<=1&&c>=0&&c<=1)
 if(p!='i')assert.equal(a,c)
 const j=row.ports_A_B_joint_random
 assert.ok(nodes.needed.textContent.includes(' '+(j[2]+Number(h))+' Kanäle'))
 assert.ok(nodes.needed.textContent.includes(' '+(j[3]+Number(h))+'.'))
}
console.log('PASS | HTML-Rechenlogik, 722 Phasen/Zustände, 72 Einstellungen, 5 Direktknöpfe. Simulierte Bedienelemente.')
