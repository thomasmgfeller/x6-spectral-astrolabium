// SPDX-License-Identifier: Apache-2.0
// Offline-Test der Anzeigelogik mit einem minimalen DOM. Keine Layoutprüfung.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const read=x=>fs.readFileSync(path.join(__dirname,x),'utf8');
const html=read('X6_Anfangsreaktionen.html');
const nodes=Object.fromEntries(Array.from(html.matchAll(/ id="([^"]+)"/g),m=>[m[1],{
  replaceChildren(...xs){this.options=xs;this.value=xs[0].value;}}]));
const independent=x=>{const z=BigInt(x); return String(z/10n**18n)+','+String(z%10n**18n).padStart(18,'0')};
nodes.werte.textContent=html.split('<script id="werte" type="application/json">')[1].split('</script>')[0];
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],
 {document:{getElementById:x=>nodes[x]},Option:function(text,value){this.text=text;this.value=value;}},{timeout:5000});
assert.equal(nodes.grenze.textContent,'> 0,00085763');
assert.equal(nodes.explorer.hidden,false);
const input=read('Grenzen.csv').trim().split('\n').slice(1);
let total=0;
for(const g of ['H','G']){
 nodes.serie.value=g;
 nodes.serie.onchange();
 for(const k of nodes.index.options){
  nodes.index.value=k.value;
  nodes.index.onchange();
  for(const s of nodes.spanne.options){
   nodes.spanne.value=s.value;
   nodes.spanne.onchange();
   const [series,key,l,r,one,j1,j2,c,n]=input[total++].split(',');
   assert.equal(g,series);assert.equal(key,k.value);assert.equal(one,'1000000000000000000');
   assert.equal(nodes.wahl.textContent,series+' · k = '+key+' · '+l+' ≤ W ≤ '+r);
   assert.equal(nodes.grenze.textContent,'> '+independent(n).slice(0,10));
   assert.equal(nodes.gleichung.textContent,'ΔJ₀ + '+independent(j1)+' ΔJ₁ − '+independent(-BigInt(j2))+' ΔJ₂ > '+independent(c));
  }
 }
}
assert.equal(total,1408);
nodes.minimum.onclick();
assert.equal(nodes.grenze.textContent,'> 0,00018962');
nodes.beispiel.onclick();
assert.equal(nodes.grenze.textContent,'> 0,00085763');
console.log('PASS | Anzeigelogik für alle 1408 Intervalle und beide Direktauswahlen.');
