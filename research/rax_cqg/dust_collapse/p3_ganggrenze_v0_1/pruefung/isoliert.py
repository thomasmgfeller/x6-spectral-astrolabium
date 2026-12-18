# SPDX-License-Identifier: Apache-2.0
"""Erneute Ablesung in einem Prozess ohne Feldmodell und Zielwerte."""
import hashlib,json,sys,subprocess,copy,shutil,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from gangleser import lesen
def source(k):return json.loads((D/'daten'/(k+'.json')).read_bytes())
def canon(obs):
    last=None;rows=[]
    for x in obs:
        z={k:v for k,v in x.items()if k not in ('vorher','id')}
        z['vorher']=last
        last=hashlib.sha256(json.dumps(z,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        z['id']=last
        rows.append(z)
    return rows
def replay():
    pairs=source('Paarprobe')
    inp=[];hashes=[];cnt=0
    for mode in ('Fest','Regel','Rad'):
        for t,s in source('Messung_'+mode).items():
            rows=canon(s['Messung'])
            if mode=='Rad':
                for p in pairs[t]:
                    assert rows[int(p['Ort'][1:])+1]['id']==p['Praefix']
                    assert all(p[a+'Signal']['vorher']==p['Praefix'] for a in ('Minus','Plus'))
            inp.append(json.dumps([rows,mode]))
            cnt+=len(rows)-2
            hashes.append(s['Leser_SHA256'])
    assert len(inp)==189 and cnt==8762
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/'basis/vorstudie').mkdir(parents=True)
        for f in ('gangleser.py','basis/vorstudie/lesung.py','basis/vorstudie/intervall.py'):
            shutil.copyfile(D/f,d/f)
        raw=subprocess.run([sys.executable,'-I','-B','-S','gangleser.py'],cwd=d,
            input=('\n'.join(inp)+'\n').encode(),stdout=subprocess.PIPE,check=True)
        results=raw.stdout.splitlines()
        assert [hashlib.sha256(x+b'\n').hexdigest()for x in results]==hashes
    print('PASS 189 isolierte Folgen, 8762 Vergleichskontakte, Kennungen nur aus Anzeigen')
def negative():
    rad=source('Messung_Rad')['Z']['Messung']
    rules=source('Messung_Regel')['Z']['Messung']
    for x in [rad,rules]:
        mode='Rad'if x is rad else 'Regel'
        a=lesen(x,mode)
        for n in (2,3,20,33,40,49):
            same=lesen(x[:n],mode)
            assert json.dumps(same,default=lambda v:v.pack(24))==json.dumps(a[:n],default=lambda v:v.pack(24))
    tests=[(2,'feld',100),(4,'ziel',7),(6,'winkel',[27,28]),(8,'tempo',[1,2]),(9,'vorher',None),
           (10,'n',23),(11,'rad',[]),(13,'rad',rad[20]['rad']),(1,'feld',rad[0]['feld']),(0,'tempo',[])]
    for pos,k,v in tests:
        x=copy.deepcopy(rad)
        x[pos][k]=v
        try:lesen(x,'Rad')
        except ValueError:continue
        raise AssertionError((pos,k))
    print('PASS zehn Negativtests und zwölf abgekürzte Folgen')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    negative();replay()
