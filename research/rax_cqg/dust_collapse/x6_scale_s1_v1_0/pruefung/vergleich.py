# SPDX-License-Identifier: Apache-2.0
"""Gemeinsame Kontrolle und nach aussen gerundete Internet-unabhängige Ergebnistabelle."""
from fractions import Fraction as Q
from pathlib import Path
from io import StringIO
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kontrollweg as kw
from wirkung import action,derivatives,kernels,marks,Z,eps
def intervals(u,i):
    return u['gradient_mitte'][i]-u['fehler'][i],u['gradient_mitte'][i]+u['fehler'][i]
def make(root):
    rows,model,tz=kw.lade(root)
    solutions=kw.check(root)
    output=StringIO()
    writer=csv.writer(output,lineterminator='\n')
    names=['J0','J1','J2','J8','J9','J10','J_end','minusF8_halb','minusF9_halb','minusF10_halb','minusF_end_halb']
    writer.writerow(['N','d_in_Millionsteln']+[k+suffix for k in names for suffix in ['_unten','_oben']])
    tau=dict(zip(Z,tz,strict=True))
    for row,u in zip(rows,solutions,strict=True):
        n=u['n']; d=u['d']; K=row['K']; W=row['W']
        assert (n,d)==(row['n'],Q(row['d']))
        E=set(map(tuple,model[str(n)]['E']))
        b,c,_=kernels(range(n),E,marks)
        t={i:Q(row['center'][i],10**72) for i in range(n)}
        w={i:Q(row['center'][n+i],10**72) for i in range(n)}
        pi={15:Q(0),17:-d*eps/2,20:d*eps/2,22:Q(0)}
        assert action(t,w,pi,tau,W,K,b,c,0)==u['wirkung_mitte']
        dt,dw,dp=derivatives(t,w,pi,tau,W,K,c)
        assert u['gradient_mitte']==list(dt.values())+list(dw.values())+list(dp.values())
        # Negative Gegenprobe. Gleiche Kopplung auf (17,18) und (20,18)
        # verletzt bei diesen Vorgaben die erforderliche Differenzbilanz.
        symmetric=c|{(17,18):c[20,18]}
        gt=derivatives(t,w,pi,tau,W,K,symmetric)[0]
        assert abs(gt[20]-gt[17])>Q(1,10**14)
        assert abs(dt[20]-dt[17])<Q(1,10**59)
        seq=[n,int(d*10**6)]
        for i in (0,1,2,8,9,10,n-1,n+8,n+9,n+10,2*n-1):
            lo,hi=intervals(u,i)
            assert lo>Q(1,10000) or hi<-Q(1,10000)
            D=10**12
            seq += [lo*D//1,-((-hi*D)//1)]
        writer.writerow(seq)
    # Nach aussen gerundete Schranken in der Tabelle auf Seite 10.
    for n in (25,26):
        bounds={25:((-1291,-579),(474,1374),(191,196)),26:((-1548,-636),(558,1698),(-212,-207))}[n]
        for u in (v for v in solutions if v["n"]==n):
            for i,(a,b),scale in zip((9,10,n-1),bounds,(1000,1000,10**6),strict=True):
                lo,hi=intervals(u,i)
                assert a<=lo*scale<=hi*scale<=b
        data=[u for u in solutions if u['n']==n]
        print('N',n,'maximales e und q, kleinster Betrag einer Reaktionskomponente',
          float(max(y['e']for y in data)),float(max(y['q']for y in data)),float(min(x['abstand']for x in data)))
        for name,i in [('J9',9),('J10',10),('J_end',n-1)]:
            print(' ',name,float(min(intervals(x,i)[0] for x in data)),float(max(intervals(x,i)[1] for x in data)))
    print('PASS | 22 Einschliessungen mit Radius 10^-64, beide Wirkungsformeln und alle 1 210 Gradientenkomponenten stimmen überein.')
    print('PASS | 440 formal nicht auf null gesetzte Richtungen, darunter 154 Ausgangskomponenten, jeweils Betrag > 10^-4. Negative Gegenprobe in 22 Zentren.')
    return output.getvalue().encode('utf-8')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Nur mit aktiven Prüfungen starten.')
    buf=make(Path(sys.argv[1]))
    assert buf==Path(__file__).with_name('Randdaten.csv').read_bytes()
    print('PASS | Randdaten.csv bytegleich.')
