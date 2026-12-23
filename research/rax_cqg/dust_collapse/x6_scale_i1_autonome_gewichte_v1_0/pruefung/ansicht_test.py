# SPDX-License-Identifier: Apache-2.0
"""Optional, Python 3.12 und Node.js. Der JavaScript-Löser liest keine Antwortliste."""
from pathlib import Path
import json,sys,subprocess
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from positiv import anzeige
text=(root/'X6_SCALE_I1_15.html').read_text(encoding='utf-8')
code=text.split('<script id="solver">',1)[1].split('</script>',1)[0]
test="""
const assert=require('node:assert/strict');
const cases=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
let count=0,steps=0;
for(const [mode,rows] of Object.entries(cases))for(const row of rows){
 const out=solve(mode[0],Number(mode.slice(1)),row.d,row.a,row.W);
 for(const f of ['w16','w19','Z','t3'])assert.equal(fmt(out[f]),row[f]);
 assert(abs(out.r)<10n**45n);
 count++;steps=Math.max(steps,out.k)
}
assert.equal(count,216);
assert.equal(steps,27);
console.log('PASS HTML | 216 Eingaben, 864 Werte mit 20 Nachkommastellen. Höchstens 27 Korrekturen.');
"""
subprocess.run(['node','-e',code+test],input=json.dumps(anzeige()).encode('ascii'),check=True)
