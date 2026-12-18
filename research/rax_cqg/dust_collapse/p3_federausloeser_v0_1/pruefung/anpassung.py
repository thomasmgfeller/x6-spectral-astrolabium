# SPDX-License-Identifier: Apache-2.0
"""Nachträgliche Untersuchung des maximalen Fehlers bei einer gemeinsamen Trägheit."""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import *
import teilung
cfg=load(ROOT/'Zusatz.json')
assert hashlib.sha256((ROOT/'Zusatz.json').read_bytes()).hexdigest()==(ROOT/'Zusatz.sha256').read_text().split()[0]
value=num(cfg['Pruefwert'])
cut=num(cfg['Schnitt'])
def splitboxes():
    src=load(h.a.OLD/'daten/Eingaben.json')
    tables=load(h.V/'daten/Koeffizienten.json')
    E=B//10**6
    for tag in h.TAGS:
        m={k:src[tag][k]for k in ('start','endkraft')}
        H=read(m['start']['H'])
        intervals=teilung.enger(m,teilung.einschluss(m,'Bilanz'))
        for mode in ('Bilanz','Bilanz1','Bilanz2'):
            for word in itertools.product('-+',repeat=3):
                loads=[I(-E,0)if q=='-'else I(0,E) for q in word]
                if mode=='Bilanz':xs=intervals([p*10**6 for p in loads])
                s=h.a.init(int(tag[:2]),m)
                seq=[]
                for i,v in enumerate(loads):
                    if mode=='Bilanz':x=xs[i]
                    else:
                        co=tables[tag]['Bilanz'][i]
                        if mode=='Bilanz1':co=dict(co,paar=[[[0,0],[0,0]] for _ in co['paar']])
                        t,u=h.a.poly(co,loads[:i+1])
                        P2=total((num(h.a.degree(d))+(h.a.gM if d==0 else ZERO))*sq(t-read(t0)) for _,t0,d in s['active'])
                        x=[t,u-h.a.S*(19+P2)/(2*read(s['k'])),u]
                    s['loads']=['0']*i
                    row,s=h.a.step(s,dict(id=str(8+i),L=v,x=list(map(h.bit,x))))
                    j,C=arrivals(row,H,i+8,v)
                    seq.append((read(row['x'][0]),j,C))
                yield tag+'/'+mode+':'+''.join(word),seq
def analyze():
    data={};mat=material()
    for name,seq in itertools.chain(boxes(),splitboxes()):
        tag,mode=name.split('/')
        if mode.startswith('Bilanz')and ':'not in mode:continue
        H=mat[tag]
        f=(seq[2][0]-seq[1][0])/(seq[1][0]-seq[0][0])
        z=initial()
        for _,j,C in seq:z=advance(z,j,C,H,value)
        a,b,c=z['records']
        E=c['S']/(b['S']*f)-1
        (x,_),(y,_)=projected(seq)
        c9,c10=seq[1][-1],seq[2][-1]
        r0=release(c9,H,ZERO)[0]
        p=release(c9,H,cut)[0];q=release(c10,H,cut)[0]
        F=(y+q)/((x+p)*f)-1
        r=(c9/c10).sqrt()
        assert (y-x).a>0
        slope=(r*x-y)
        if mode.startswith('Eingang'):
            assert r.b<B and slope.b<0
        else:
            assert r.a>B and slope.a>0
        floor=(y+r0)/((x+r0)*f)-1
        data[name]=dict(angepasst=E,Schnitt=F,Null=floor,Verhaeltnis=r,Steigungstest=slope)
    assert len(data)==224
    for prefix in ('Quelle','Bilanz','Eingang'):
        rows=[x for k,x in data.items()if k.split('/')[1].startswith(prefix)]
        print(prefix,len(rows),*[k+str(hull(x[k]for x in rows))for k in ('angepasst','Schnitt','Null')])
    store('Anpassung.json',data)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    analyze()
