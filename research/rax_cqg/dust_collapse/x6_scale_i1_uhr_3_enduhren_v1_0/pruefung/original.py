# SPDX-License-Identifier: Apache-2.0
"""Unveränderte Paarregel. Benötigte Angaben vor dem Zweigentscheid."""
import sys
from pathlib import Path
if not __debug__: raise SystemExit('Ohne -O ausführen.')
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
from eingaben import (Q, A, I, W, FENSTER, ableitungen, baue, schaltertest,
                       maxabs, schalte, struktur, feld, FEHLER, wert)
from polynom import lo,hi
def pruefe(m):
    jac=[]
    for s in (-1,1):
        (p,*_),(q,*_),(v,*_)=ableitungen(m,s)
        jac.append((p,q))
        _,r,_,_,_,_,E,t,w,_,status=baue(m,s)
        assert status=='OK' and {i for i,j in E if j==3}=={0,1,2}
        assert lo(t[-1],r)>0 and hi(t[-1],r)<11
        assert p.h<0 and q.l>Q('.0015') and v.l>Q('4.77e-7')
        assert q.l*2*A>Q('4.5e-12')
        print(m,s,'| T x 1000 von',int(lo(t[-1],r)*1000//1),'bis',int(-(-hi(t[-1],r)*1000//1)),
              '| dt3/da x 1e9',q.ints(10**9))
        if m=='L':
            p3=feld(m,s)['t3']
            base=wert(p3,Q(1941),Q(),W,*FENSTER[m])
            z=(I(base-FEHLER,base+FEHLER)-Q(19,6))*2**21
            prop=-3+Q(7-2*s,50)
            print('D=1941, a=0, W=2049 | Z x 1e9',z.ints(10**9),'| Vorgabe',prop)
            assert z.l>prop+Q('.0001') or z.h<prop-Q('.0001')
    (p,q),(g,h)=jac
    det=p*h-g*q
    print(m,'| det x 1e16',det.ints(10**16))
    assert det.h<0
    if m=='U':
        assert Q('-1.846e-11')<det.l<=det.h<Q('-1.767e-11')
        l,u=FENSTER[m]
        assert all(schalte(m,D,s,0)==schalte('L',1941,s,0)for s in (-1,1)for D in (l,u))
        lower=-det.h/max((maxabs(q)+maxabs(h))/((u-l)/2),(maxabs(p)+maxabs(g))/A)
        upper=A*max(maxabs(q+5363*p),maxabs(h+5363*g))
        assert Q('4.49e-14')<lower<upper<Q('4.71e-14')
        print('U | Fehler einer stetigen Meldung in 1e-18',int(lower*10**18//1),int(-(-upper*10**18//1)))
if __name__=='__main__':
    schaltertest()
    for m in 'ULB':pruefe(m)
