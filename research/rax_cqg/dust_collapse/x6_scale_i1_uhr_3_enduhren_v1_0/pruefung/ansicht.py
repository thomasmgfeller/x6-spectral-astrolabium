# SPDX-License-Identifier: Apache-2.0
"""Optional mit Node.js. Beide Rechner gegen rationale Werte, ohne Browserdarstellung."""
from pathlib import Path
import sys,json,subprocess
from fractions import Fraction as Q
if not __debug__: raise SystemExit('Ohne -O ausführen.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from geburt import uhr
s=(root/'X6_SCALE_I1_19.html').read_text(encoding='utf-8')
code=s.split('<script>')[1].split('</script>')[0]
js="""
const all={};
const document={getElementById:(id)=>all[id]??=( {textContent:'',value:'0',setAttribute(k,v){this[k]=v}} )};
"""+code+"""
const out=[];
for (const sw of ['m','p']){
 el(sw).onclick();
 for(let i=0;i<=1750;i++){
 el('din').value=''+i; el('din').oninput();
 out.push(['dout','jout','zout','tout'].map(id=>el(id).textContent))
 }}
for (const sw of ['wide','narrow']){
 el(sw).onclick();
 for(let i=0;i<=100;i++){
 el('u').value=''+i; el('u').oninput();
 out.push(['tp','tq','gap'].map(id=>el(id).textContent))
 }}
console.log(JSON.stringify(out))
"""
def q(v):return Q(v.replace('−','-').replace(',','.'))
rows=iter(json.loads(subprocess.check_output(['node','-e',js])))
for s in (-1,1):
    for i in range(1751):
        D=1941+Q(i,1000)
        j=Q('.3585245')+s*Q('.0298695')+(Q('.00635995')+s*Q('.00004045'))*(D-1941)
        _,Z,t=uhr(s,j)
        d0,j0,z0,t0=map(q,next(rows))
        assert d0==D and j0==j and abs(z0-Z)<=Q('5e-11') and abs(t0-t)<=Q('5e-16')
print('PASS | 3502 Einstellungen. Beide Zweige und alle D-Werte des Reglers.')
log=(root/'Lauf.txt').read_text(encoding='utf-8')
vals=[tuple(map(int,r.split()[-2:])) for r in log.splitlines() if r.startswith('Zentrum und Steigung x 10^24')]
assert len(vals)==8
for ix in (0,4):
    for i in range(101):
        p,t,gap=next(rows)
        for v,(a,b) in zip((p,t),vals[ix:ix+2]):
            assert abs(q(v)-(a+Q(i,100)*b)/10**24)<=Q('5e-19')
        if i:
            assert q(gap.split(' ')[3])==Q(1692*i,100000)
            assert gap.endswith('10⁻¹¹' if ix==0 else '10⁻¹⁴')
        else:assert p==t and 'gleich' in gap
assert next(rows,None) is None
print('PASS | 202 Einstellungen der Gegenprobe mit den affinen Koeffizienten im Protokoll.')
