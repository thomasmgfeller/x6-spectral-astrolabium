# SPDX-License-Identifier: Apache-2.0
"""Direkte Kantensummen mit neu ausgezählten Intervallen und zwölf Anzeigefällen."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordnung import Q, Z, C, S, GRENZEN, sub, iteration, decimal, schalte, ROOT, IDEAL
from boxen import aufbau15
from intervalle import I
AUSWAHL=((),(11,),(11,13),(13,))
def messen(typ,add,daten):
    T,r,q,H,b,free,E,t,w,origin,_=daten
    D=Q(1941)
    n=26
    assert len(t)==n
    l,h=GRENZEN[typ]
    params={-1:(2*D-l-h)/(h-l),-2:Q(0),-3:Q(0)}
    u,err=iteration(T,r,q,params,steps=45,digits=84)
    args={**params,**dict(enumerate(u))}
    def wert(x):
        f=sub(x,args)
        assert set(f)<={()}
        return f.get((),Q())
    vals=list(map(wert,t+w))
    t,w=vals[:n],vals[n:]
    assert max(err)<Q('1e-46')
    for i in (8,9,10):t[i]/=w[i]
    assert all(t[j]>t[i] for i,j in E)
    assert all(w[i]==0 if i in Z else 0<w[i]<1 for i in range(n))
    F=[Q(19)]*n;J=[Q(0)]*n
    R={16:Q(0),19:Q(0)}
    bonus={(i,j):-Q(1,C)for i,j in ((15,16),(16,18),(17,18),(18,7))}
    bonus.update({(22,7):Q(-89,8),(22,21):Q(19969,256)})
    for i,j in E:
        m=sum((i,k) in E and (k,j) in E for k in range(n))
        c=(1,-9,16,-8,0)[min(m,4)]+bonus.get((i,j),Q())
        f=c*w[j]*(t[j]-t[i])
        F[j]+=c*(t[j]-t[i])**2
        J[i]+=f
        J[j]-=f
        if i in R and j not in IDEAL:R[i]+=f
    assert sum(J)==0
    j0,j1,j2,P,rest,W=schalte(typ,D,1,0)
    p={15:0,17:-D/(2*10**6*C),20:D/(2*10**6*C),22:0}
    for k,v in {0:j0,1:j1,2:j2,3:S*(t[3]-Q(19,6))-1,7:S*(t[7]-7),**p}.items():J[k]-=v
    rows=[F[i]for i in range(n)if i not in (0,1,2,3,7,8,9,10,*Z,n-1)]
    rows+=[J[i] for i in range(n) if i not in (8,9,10,n-1)]
    assert len(rows)==len(free) and max(map(abs,rows))<Q('1e-39')
    obs={'x':w[16],'y':w[19],'R16':R[16],'R19':R[19],'t3':t[3]}
    # Der exakte Fluss wird auch über die innere 2x2-Matrix geprüft.
    from transfer import konstanten
    a,g,ell=konstanten()
    xx=I(w[16])+I('-1e-46','1e-46'); yy=I(w[19])+I('-1e-46','1e-46')
    for f,h in ((R[16],-a*xx-ell*yy),(R[19],-g*yy)):
        assert f-Q('1e-29')<h.l<=h.h<f+Q('1e-29')
    return dict(Modus=typ,N=n,D='1941',W='2049',a='0',extra=list(add),**{k:decimal(v,24)for k,v in obs.items()})
if __name__=='__main__':
    werte=[messen(typ,add,aufbau15(typ,1,add))for typ in 'LBU' for add in AUSWAHL]
    assert werte==json.loads((ROOT/'Beispiele.json').read_bytes())
    print("PASS 12 direkte Kontrollen der Kantensummen bei D=1941, a=0, W=2049.")
