# SPDX-License-Identifier: Apache-2.0
"""I1.6. Optionale Prüfung mit Node.js und vereinfachten Bedienelementen.
Die Python-Gegenrechnung benutzt eigene ganzzahlige Monome und Rundung.
"""
from pathlib import Path
from fractions import Fraction as Q
from html.parser import HTMLParser
from itertools import product
import json
import re
import subprocess

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO ausführen.')
root = Path(__file__).resolve().parent
html = (root/'X6_SCALE_I1_Wachstumsregel.html').read_text(encoding='utf-8')
embedded = html.split('id="daten">')[1].split('</script>')[0]
raw = (root/'Anzeige.json').read_text(encoding='utf-8').strip()
assert embedded==raw
assert not re.search(r'\b(?:href|src)\s*=|\bfetch\s*\(|\bXMLHttpRequest\b',html,re.I)
data = json.loads(raw)
assert len(data)==6 and {(r['modus'],r['s']) for r in data}==set(product('LBU',(-1,1)))


class Elemente(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids[a['id']] = a

p = Elemente()
p.feed(html)
script = html.split('<script>')[1].split('</script>')[0]
start = """
const assert=require('node:assert/strict');
const items={};
for(const [id,a] of Object.entries(IDS)){
  items[id]={...a,style:{},textContent:'',innerHTML:'',setAttribute(k,v){this[k]=v}};
}
items.daten.textContent=JSON.stringify(DATA);
const document={getElementById:id=>items[id]};
""".replace('IDS',json.dumps(p.ids)).replace('DATA',raw)
end = """
function state(){
  return [mode,s,el('d').value,el('a').value,el('w').value,el('flow').innerHTML,el('parents').textContent,
          ...['dval','aval','wval','x1','x4','y1','y4','xdelta','ydelta','xpct','ypct'].map(id=>el(id).textContent)];
}
const initial=state();
assert.deepEqual(initial.slice(0,5),['L',1,'2190','0','0']);
assert.deepEqual(initial.slice(7,10),['1941,000','0','2049,0000']);
for(const m of 'LBU'){
  el('m'+m).onclick();
  for(const t of 'LBU')assert.equal(el('m'+t)['aria-pressed'],String(t===m));
  for(const sign of [-1,1]){
    el(sign===1?'plus':'minus').onclick();
    assert.equal(el('plus')['aria-pressed'],String(sign===1));
    assert.equal(el('minus')['aria-pressed'],String(sign===-1));
    assert.equal(el('branch').textContent,sign===1?'N26':'N25');
    const g=el('flow').innerHTML;
    assert.equal(el('parents').textContent,sign===1?'Eltern von 25 · 11, 13, 23 und 24':'Eltern von 24 · nur 23');
    assert.equal((g.match(/<circle /g)||[]).length,sign===1?10:9);
    assert.equal((g.match(/<path /g)||[]).length,sign===1?25:17);
    assert.ok(g.includes(sign===1?'Ereignisse 11, 13, 23 und 24 führen zu 25.':'Nur Ereignis 23 führt zu 24.'));
    const N=Number(el('d').max);
    function check(t,v,z,key){
       el('d').value=String(t);el('a').value=String(v);el('w').value=String(z);
       el(key).oninput();
       for(const k of ['d','a','w']){
         assert.equal(el(k+'Dec').disabled,el(k).value===el(k).min);
         assert.equal(el(k+'Inc').disabled,el(k).value===el(k).max);
         assert.equal(el(k)['aria-valuetext'],el(k+'val').textContent);
       }
       for(const k of ['x','y']){
         const pct=el(k+'pct').textContent.replace(',','.').replace(' %','%');
         assert.equal(el(k+'bar').style.width,pct);
       }
       assert.equal(el('flow').innerHTML,g);
       console.log(state().slice(7).join('|'));
    }
    for(let j=0;j<=N;j++)check(j,0,0,'d');
    for(let j=-150;j<=150;j++)check(N/2,j,0,'a');
    for(let j=-100;j<=100;j++)check(N/2,0,j,'w');
    for(const t of [0,1,N/2,N-1,N])for(const a of [-150,-83,0,42,150])for(const w of [-100,-47,0,61,100])check(t,a,w,'d');
    for(const k of ['d','a','w']){
      const atEnd=state();
      el(k+'Dec').onclick();assert.equal(+el(k).value,+el(k).max-1);
      el(k+'Inc').onclick();assert.deepEqual(state(),atEnd);
      el(k+'Inc').onclick();assert.deepEqual(state(),atEnd);
    }
  }
}
el('reset').onclick();assert.deepEqual(state(),initial);
el('dInc').onclick();el('mB').onclick();assert.equal(el('dval').textContent,'1941,00');
el('d').value='0';el('d').oninput();el('mU').onclick();assert.equal(el('dval').textContent,'1941,000000');
el('reset').onclick();assert.deepEqual(state(),initial);
"""
proc = subprocess.run(['node','-'],input=(start+script+end).encode('utf-8'),stdout=subprocess.PIPE,check=True)
lines = iter(proc.stdout.decode('utf-8').splitlines())


def fmt(n,d,k):
    a,r = divmod(abs(n)*10**k,d)
    a += int(2*r>=d)
    t = str(a).zfill(k+1)
    return ('−' if n<0 and a else '') + t[:-k]+','+t[-k:]


def science(n,d):
    if not n:
        return '0'
    e = len(str(d))-len(str(n))
    while n*10**e<d:e+=1
    while n*10**e>=10*d:e-=1
    a = fmt(n*10**e,d,3)
    if a=='10,000':
        e-=1
        a='1,000'
    return a+' · 10⁻'+str(e).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹'))


def cases(n):
    for j in range(n+1):yield j,0,0
    for j in range(-150,151):yield n//2,j,0
    for j in range(-100,101):yield n//2,0,j
    yield from product((0,1,n//2,n-1,n),(-150,-83,0,42,150),(-100,-47,0,61,100))


def integer(q):
    assert q.denominator==1
    return q.numerator


total=0
for mode,sign in product('LBU',(-1,1)):
    r, = [z for z in data if (z['modus'],z['s'])==(mode,sign)]
    places = {'L':3,'B':2,'U':6}[mode]
    unit = 10**places
    l,h = [integer(Q(r[k])*unit) for k in ('l','h')]
    n=h-l
    assert l<1941*unit<h and n=={'L':9260,'B':14900,'U':2500}[mode]
    den = 10**60 * n**4 * 150**4 * 100**4
    def coefficients(k):
        assert len({tuple(row[:3]) for row in r[k]})==len(r[k])
        for i,j,h,c in r[k]:
            assert 0<=min(i,j,h) and i+j+h<=4
            yield i,j,h,integer(Q(c)*10**60)*n**(4-i)*150**(4-j)*100**(4-h)
    cols = [list(coefficients(k)) for k in ('x','y')]
    for count,(t,a,w) in enumerate(cases(n)):
        values=[]
        deltas=[]
        shares=[]
        for terms,tol in zip(cols,(2200,53),strict=True):
            v1=v4=0
            for i,j,k,c in terms:
                if (j and not a) or (k and not w):continue
                v=c*(2*t-n)**i*a**j*w**k
                v4+=v
                if i+j+k<=1:v1+=v
            assert 0<v1<den and 0<v4<den and abs(v1-v4)*10**12<den*tol
            values.extend((fmt(v1,den,14),fmt(v4,den,14)))
            deltas.append(science(abs(v1-v4),den))
            shares.append(fmt(abs(v1-v4)*10**14,den*tol,2)+' %')
        shown=[fmt(l+t,unit,places),fmt(a,100,2)+' · 10⁻⁹' if a else '0',fmt(20490000+w,10000,4)]
        line=next(lines).split('|')
        assert line==shown+values+deltas+shares,(mode,sign,t,a,w,line,shown+values+deltas+shares)
        total+=1
assert next(lines,None) is None and total==57088
print('PASS I1.6 | 6 Familien, 57088 Eingaben, darunter 750 kombinierte Proben, beide Schemata und Rücksetzen.')
