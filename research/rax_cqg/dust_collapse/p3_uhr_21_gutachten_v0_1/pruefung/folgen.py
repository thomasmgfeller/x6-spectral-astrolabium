"""Zählt Daten der Folgearbeiten 2.12 und 2.13. Die dortigen Lösungen werden hier nicht erzeugt."""
from fractions import Fraction as Q
from collections import Counter,defaultdict
from zipfile import ZipFile
from pathlib import Path
from hashlib import sha256
from csv import DictReader
import io,sys
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
def read(path,k,hashval):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==hashval
    z=ZipFile(io.BytesIO(b))
    return lambda s: list(DictReader(z.read('X6_Etappe_2_'+k+'/Daten/'+s+'.csv').decode().splitlines()))
a=read(sys.argv[1],'12','f4b1c2aeee5de6614324922ff4d47197b765cd27979b36e1d4ae2f66dafaf565')
b=read(sys.argv[2],'13','0065dcfed04069b9627f2e514c2344398ceebb4cb79fcd802a0a98523ec84319')
data=a('Pruefung')
paired=a('Paare')
def key(r):return r['k'],r['Wort'],r['Endschritt']
assert len(paired)==len(set(map(key,paired)))==108
for p in paired:
    r=[]
    for n,name,sign in [('25','unten','-1'),('26','oben','1')]:
        choices=[x for x in data if key(x)==key(p) and x['N']==n and x['Status']=='OK'
               and Q(x['t21'])==Q(p[name]) and x['Vorzeichen']==sign]
        assert choices
        r.append(choices[0])
    assert all(Q(r[0][i])==Q(r[1][i]) for i in ('t2','t15','t17','t20','t22'))
    assert Q(p['oben'])>Q(p['unten']) and Q(p['Abstand_untergrenze'])>0
assert Counter((x['N25'],x['N26'],x['W25'],x['W26']) for x in a('Grenzpaare'))=={
('OK','OK','1','1'):72,('OK','OK','0','0'):57,('OK','OK','1','0'):21,('GEWICHT','OK','',''):30}
print('PASS | 2.12 | 108 Paare. Getrennte Grenzprobe mit 21 Unterschieden und 30 Ausschlüssen.')
sets=defaultdict(list)
for v in b('Endtest'):
    if v['m']=='0':continue
    sets[tuple(v[k]for k in ('m','Reihe','N','k','Wort'))].append(v)
assert len(sets)==1070
for group in sets.values():
    assert len(group)==3 and len({tuple(sorted([r['e1'],r['e2']])) for r in group})==3
    assert all(Q(r[k])!=0 for r in group for k in ('P15','P17','P20','P22','Summe'))
print('PASS | 2.13 | 1070 nichtstarre Endzeitgruppen mit vier verschiedenen Impulsen je Paar und geänderter Summe.')
