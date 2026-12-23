# SPDX-License-Identifier: Apache-2.0
"""I1.17 · Die Summe bei exakt gleicher Vorgängeruhr 3."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O starten.')
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
from sechs import (Q,Poly,sub,sym,N,RHO,INFO,referenz,vorgaben,VAR,ordnung,
                   system,beweis,test_stamm,lo,hi,grenzen)
def main():
    ref=referenz()
    _,_,G,_,b,_=ref
    P,c0,_=vorgaben(ref)
    cases=[]
    for index,eltern in enumerate(VAR):
        E=ordnung(G,P,eltern)
        h,c,t,w,x=system(ref,E,Poly(Q(1,2)))
        shift,r,_,_=beweis(h+[t[3]-b[3]-RHO*sym(-1)],x,36)
        t,w=([sub(v,shift)for v in u] for u in (t,w))
        test_stamm(c,c0,t,w,b,r,True)
        assert all(c.get((0,k),0)==0 for k in (25,26))
        M=sum(w[4:7])
        cases.append([M,w[16],t[3],w[6]])
        print('V'+str(index),'| × 10^18 ab für M, w16, t3, w6',*(grenzen(v,r,18)for v in cases[-1]))
    for k,s,l,h in [(0,-1,'2.34420290238e-10','2.34420290239e-10'),
                    (1,1,'2.26744054157e-10','2.26744054158e-10')]:
        a,u=cases[0][k],cases[1][k]
        assert Q(l)<lo(s*a,r)-hi(s*u,r)<=hi(s*a,r)-lo(s*u,r)<Q(h)
    print('PASS | identisches t3*, M(V1)-M(V0) > 2.34420290238e-10.')
if __name__=='__main__':main()
