# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Offline-Daten gegen den Referenzlauf und die Schalterformeln prüfen."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import subprocess
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.joinpath(*(['ref']*15))))
from schalter import schalte

html=(ROOT/'X6_SCALE_I1_18.html').read_text(encoding='utf-8')
lauf=(ROOT/'Lauf.txt').read_text(encoding='utf-8').splitlines()
def script(tag):
    return html.split('<script'+tag+'>',1)[1].split('</script>',1)[0].strip()
daten=script(' id="data" type="text/plain"')
signale=script(' id="signals" type="application/json"')
werte=json.loads(signale)
ref={}
for line in daten.splitlines():
    tag,nums=line.split(' | ')
    assert tag not in ref and line in lauf
    ref[tag]=tuple(map(Q,nums.split()))
assert set(ref)=={m+n for m in 'LBU' for n in ('25','26')}
assert set(werte)==set('LBU')

def text(q,n=12):
    k=10**n
    v=int(abs(q)*k+Q(1,2))
    return ('−' if q<0 and v else '')+f'{v//k},{v%k:0{n}d}'

def zustand(m,s,e):
    tag=m+str((51+s)//2)
    j,p=schalte(m,1941,s,0)[2:4]
    assert list(map(Q,werte[m]))==([j,p] if s<0 else [p,j])
    r=(j-p)/2
    M=Q(1,8)
    x,y=(M+r)/3,(M-2*r)/3
    assert x>0 and y>0 and 2*x+y==M and x-y==r
    d,total,paar,einzeln,t=ref[tag]
    h=Q('5e-13')
    assert abs(2*paar+einzeln-total)<=4*h and abs(paar-einzeln-d)<=3*h
    # Auch die kürzeren Angaben bleiben trotz gerundeter Eingabedaten eindeutig.
    assert text(abs(d-r)-h,9)==text(abs(d-r)+h,9)
    assert text(d-h,7)==text(d+h,7)
    for v in (paar,einzeln):
        assert text(100*(v-h)/(total+h),2)==text(100*(v+h)/(total-h),2)
    def felder(delta,masse,u,v,t3):
        w=[v if k==e else u for k in (4,5,6)]
        return dict(v=[text(q) for q in (*w,masse,delta,t3)],
                    share=[text(100*q/masse,2) for q in w],delta=text(delta,7))
    return dict(name=tag,j=text(j),p=text(p),gap=text(abs(d-r),9),
                ref=felder(d,total,paar,einzeln,t),direct=felder(r,M,x,y,Q(19,6)))

auswahl=list(product('LBU',(-1,1),(4,5,6)))
erwartet=[zustand(*a) for a in auswahl]
for m in 'LBU':
    assert max(abs(ref[m+str((51+s)//2)][0]-(j-p)/2)
               for s in (-1,1) for j,p in [schalte(m,1941,s,0)[2:4]])>Q('.00250')+Q('5e-13')
print('PASS | HTML mit 30 Referenzwerten und den sechs Schalterpaaren abgeglichen.')

def mit_node():
    # Ein einfacher Ersatz für die Textfelder und Knöpfe. Kein Layouttest.
    werte={'data':daten,'signals':signale}
    sim='const input='+json.dumps(werte)+'; const choices='+json.dumps(auswahl)+';\n'
    sim+="""
const fields={};
const document={getElementById:id=>fields[id]??=( {
  textContent:input[id]||'',innerHTML:'',
  querySelectorAll(){return this.buttons??=Array.from({length:id==='sign'?2:3},
  ()=>({setAttribute(k,v){this[k]=v;}}));}
})};
"""
    sim+=script(' id="math"')+'\n'+script('')+'\n'
    sim+="""
const results=choices.map(([m,s,e])=>{
  for(const [id,v] of Object.entries({mode:m,sign:s,role:e})){
    const bs=el(id).querySelectorAll('button'), k=buttons[id].indexOf(v);
    bs[k].onclick();
    if(bs.some((b,i)=>b['aria-pressed']!==(i===k)))throw Error(id);
  }
  const d=model(m,s,e);
  if(el('gap').textContent!==d.gap||!el('parents').innerHTML.includes('>'+e+'</strong>')||
    ![...d.ref.v,...d.direct.v].every(q=>el('rows').innerHTML.includes(q))||
    !el('formula').innerHTML.includes(d.direct.v[4])||
    !el('branches').innerHTML.includes(model(m,-s,e).gap))throw Error(d.name);
  return d;
});
console.log(JSON.stringify(results));
"""
    assert json.loads(subprocess.check_output(['node','-e',sim]))==erwartet
    print('PASS | Node.js. Alle 18 Kombinationen aus Modus, Zweig und Einzelstelle geprüft.')

if __name__=='__main__':
    if sys.argv[1:]==['--node']:
        mit_node()
    elif sys.argv[1:]:
        raise SystemExit('Aufruf mit oder ohne --node')
