// SPDX-License-Identifier: Apache-2.0
// Optionale Zusatzkontrolle mit Node.js. Kein Browser, kein Netzwerk.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'X6_SCALE_I1_14.html'),'utf8');
const model=html.split('<script type="application/json" id="pakete">')[1].split('</script>')[0];
const src=html.split('<script>')[1].split('</script>')[0];
const ui=Object.fromEntries(Array.from(html.matchAll(/ id="(\w+)"/g),m=>[m[1],{addEventListener(){},selectedIndex:0}]));
ui.pakete.textContent=model;
const ctx=vm.createContext({document:{getElementById:id=>ui[id]},setTimeout});
ui.st.value='26';ui.mo.value='L';
vm.runInContext(src,ctx);
const ergebnisse=[];
for(const [key,rows] of Object.entries(JSON.parse(model))){
 ui.mo.value=key[0];ui.st.value=key.slice(1);
 for(let i=0;i<rows.length;i++){
  ui.pr.selectedIndex=Math.floor(i/9);ui.qu.selectedIndex=Math.floor(i/3)%3;ui.we.selectedIndex=i%3;
  vm.runInContext('draw()',ctx);
  const values=vm.runInContext('(()=>{let a=lesen(data["'+key+'"]['+i+'],'+(key.endsWith("25")?'-1n':'1n')+');return [a.t[21],a.q,a.t[3],a.v,a.t[18],a.t[23],a.det,fmt(a.q,16)].map(String)})()',ctx);
  assert.equal(ui.zahl.textContent,values.pop());
  ergebnisse.push([key.endsWith('25')?-1:1,rows[i],values]);
 }
}
assert.equal(ergebnisse.length,216);
process.stdout.write(JSON.stringify(ergebnisse));
