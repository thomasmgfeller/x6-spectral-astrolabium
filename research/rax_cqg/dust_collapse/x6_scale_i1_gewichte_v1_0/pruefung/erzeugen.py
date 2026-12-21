# SPDX-License-Identifier: Apache-2.0
"""Erzeugt für alle Präparationen gleichzeitig sechs feste Polynompaarungen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reihe import *
from math import ceil
def check(b,free,E,typ,s,u,fehler,scale):
    n=len(b)//2
    # Jede Koordinate ist ein Polynom plus einem Rest der l1-Norm h.
    z=[[Q(v)] for v in b]
    l,r=P[typ]
    for i,sig in [(17,-1),(20,1)]:
        unit=8*C*S*10**6
        z[i]=[b[i]+sig*(l+r)/unit,sig*(r-l)/unit]
    h=[Q(0)]*len(b)
    for k,row,err in zip(free,u,fehler,strict=True):
        z[k]=[Q(v,scale) for v in row]
        z[k][0]+=b[k]
        h[k]=err
    def interv(p,err):
        diff=sum(map(abs,p[1:]))+err
        return I(p[0]-diff,p[0]+diff)
    box=[interv(p,e)for p,e in zip(z,h,strict=True)]
    assert all(box[n+i].l==box[n+i].h==0 for i in Z)
    slack=min(min(box[n+i].l,1-box[n+i].h) for i in range(n) if i not in Z)
    def prod(i,j):
        if j not in (8,9,10):return z[i],h[i]
        j+=n
        p=mul(z[i],z[j])
        e=h[i]*sum(map(abs,z[j]))+h[j]*sum(map(abs,z[i]))+h[i]*h[j]
        return p,e
    def gap(i,j):
        p,a=prod(j,i);v,c=prod(i,j)
        from itertools import zip_longest
        tmp=interv([e-f for e,f in zip_longest(p,v,fillvalue=0)],a+c)
        for k in (i,j):
            if k in (8,9,10):tmp=tmp/box[n+k]
        return tmp.l
    dt=min(gap(i,j)for i,j in E)
    x,y=n+16,n+19
    assert box[x].l>box[y].h and box[x].h<Q(1,8)
    R=[s*(v-Q('.0252')*w) for v,w in zip(z[y],z[x],strict=True)]
    R[0]-=s*Q('.005476')
    tr=interv(R,h[y]+Q('.0252')*h[x]).l
    print('Gewichtsrand, Zeitabstand, sR',*(format(float(x),'.7g') for x in (slack,dt,tr)))
    assert slack>Q('9e-8') and dt>Q('0.032') and tr>Q('.000026')
    tmin=Q('5.227124249280' if s==-1 else '5.227252314849')
    assert tmin<box[21].l<=box[21].h<tmin+Q('1e-12')
    return z,h

def generiere(grad=10,stellen=112,anz=42):
    feld={'grad':grad,'skala':10**stellen,'regeln':{}}
    for t in P:
        feld['regeln'][t]={'D':list(map(str,P[t]))}
    for s in (-1,1):
        eq,b,free,E=aufbau(s)
        n=len(b)//2
        assert len(eq)==len(free)==2*n-17
        assert b[n+16]==b[n+19]==0
        TT=transform(eq)
        for t in P:
            T=spez(TT,t,s)
            r,q,image,u,fehler,k=zertifikat(T,grad,stellen,anz)
            # Zusätzlicher Konvergenzradius des exakten Reihenpaares.
            twice=[Poly({key:c*2**key.count(-1) for key,c in row.items()}) for row in T]
            rr=propose(twice)
            assert min(rr)>0
            for row,rz in zip(twice,rr,strict=True):
                c,d,e=bounds(row,rr)
                assert (c+d+e)<Q('.801')*rz and d+2*e<Q('.502')*rz
            scale=feld['skala']
            print(t,s,'Bild, Norm',format(float(image),'.6g'),format(float(q),'.6g'),flush=True)
            z,h=check(b,free,E,t,s,u,fehler,scale)
            out={}
            for i in (16,19):
                p=z[n+i]
                e=h[n+i]
                if (grad,stellen,anz)==(10,112,42):
                    # Kontrollierter Koeffizient ungleich null bis Grad 10.
                    assert e < (Q('1e-51') if i==16 else Q('2e-53'))
                    assert abs(p[10])>e
                    assert sum(map(abs,p[3:]))+e<(Q('1.56e-14') if i==16 else Q('3.85e-16'))
                    assert sum(map(abs,p[9:]))+e<Q('1.36e-42')
                assert all((v*scale).denominator==1 for v in p)
                print('w',i,'Verlust <=' ,format(float(e),'.7g'),'Koeff. 10',format(float(p[10]),'.7g'))
                out[str(i)]=dict(c=[int(v*scale) for v in p],fehler=str(e))
            feld['regeln'][t][str(s)]=out
    return feld

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('--schreiben',action='store_true', help='Tafel im aktuellen Verzeichnis erzeugen')
    a.add_argument('--stellen',type=int,default=51,help='Mindestzahl gewünschter absoluter Dezimalstellen')
    arg=a.parse_args()
    assert arg.stellen>=1
    g,h,k=10,112,42
    while True:
        f=generiere(g,h,k)
        if all(Q(v[str(s)][str(i)]['fehler'])<Q(1,10**arg.stellen) for v in f['regeln'].values() for s in (-1,1) for i in (16,19)):break
        g,h,k=g+4,h+40,k+16
    data=json.dumps(f,ensure_ascii=False,indent=2)+'\n'
    if arg.schreiben:
        dest=Path('Tafel.json')
        with dest.open('x',encoding='utf-8') as file:file.write(data)
    else:
        assert arg.stellen==51 and data==(ROOT/'Tafel.json').read_text(encoding='utf-8')
    print('PASS: sechs selbst erzeugte Paare. Keine gespeicherten Lösungspunkte als Eingabe.')

