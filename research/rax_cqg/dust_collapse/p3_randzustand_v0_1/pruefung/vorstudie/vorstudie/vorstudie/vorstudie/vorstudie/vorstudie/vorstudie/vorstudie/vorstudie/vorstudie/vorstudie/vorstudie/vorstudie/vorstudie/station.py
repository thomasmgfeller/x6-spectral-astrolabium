# SPDX-License-Identifier: Apache-2.0
"""Erneute Existenzprüfung an festgehaltenen Mittelpunkten der Randdaten."""
from pathlib import Path
import sys,json,hashlib
from fractions import Fraction as F
from math import ceil,floor
from zipfile import ZipFile
from io import BytesIO
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen'
sys.path.insert(0,str(ROOT/'vorstudie'/'vorstudie'/'vorstudie'/'vorstudie'/'vorstudie'/'basis'/'old'))
from modell import dec,inv,op,norm,mv,mm
def sha(b):return hashlib.sha256(b).hexdigest()
def raw(v):return (json.dumps(v,ensure_ascii=False,indent=2,sort_keys=True,default=str)+'\n').encode()
def read(src):return json.loads(src.read_bytes())
def register():
    b=(SRC/'Strombilanz.zip').read_bytes()
    assert sha(b)=='427cb348a5aad54a2eeebda572b1d308741a66df125a77d8ad367fb8c276040f'
    for name in ('Transport_und_Traegerzeit_Pruefpaket','Empfang_und_Traegerfortsetzung_Pruefpaket','Traegeruhr_2_und_4_Pruefpaket','Sondenbeschleunigung_Pruefpaket','Zeitstandard_und_Laenge_Pruefpaket','Ungleiche_Takte_Pruefpaket','Native_Massenreferenz_Reproduktion','N25_N26_Massenpruefung'):
        with ZipFile(BytesIO(b))as f:
            p,=[s for s in f.namelist()if s.endswith(name+'.zip')]
            b=f.read(p)
    with ZipFile(BytesIO(b))as f:
        b=f.read('N25_Referenzlauf/quellen/Eingabenregister.json')
    assert sha(b)=='7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5'
    rows=json.loads(b)['cases']
    assert set(rows)=={f'N{n}_{j}_{k}'for n in (25,26)for j in ('heavy','light')for k in range(20,28)}
    return rows
Z={15,17,20,22}
A=set(range(4));B=set(range(7,11))
rad=F('1e-55')
def kernel(E,n):
    adapt={(15,16):-F(1,10**11),(16,18):-F(1,10**11),(17,18):-F(1,10**11),(18,7):-F(1,10**11),(22,7):-F(89,8),(22,21):100}
    out={}
    for i,j in sorted(E):
        length=sum((i,v)in E and (v,j)in E for v in range(n))
        c=(1,-9,16,-8,0)[min(4,length)]+adapt.get((i,j),0)
        if c:out[i,j]=F(c)
    return out
def full(x,n,C):
    # Gradient (Uhr, minus halbe Dichtezeile) und symmetrische Hesse-Matrix
    f=[F(0)]*n+[-F(19,2)]*n
    M=[[F(0)]*(2*n) for _ in f]
    for (i,j),c in C.items():
        d=x[j]-x[i];u=c*x[n+j];v=c*d
        f[i]+=u*d;f[j]-=u*d;f[n+j]-=v*d/2
        M[i][i]-=u;M[j][j]-=u;M[i][j]+=u;M[j][i]+=u
        M[i][n+j]+=v;M[n+j][i]+=v;M[j][n+j]-=v;M[n+j][j]-=v
    return f,M
def solve(key,c):
    n=c['n'];z=c['final_state'];end=n-1
    assert sha(json.dumps(z,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==c['final_state_sha256']
    E=set(map(tuple,z['order']));C=kernel(E,n)
    assert C=={(a,b):F(v)for a,b,v in z['coeff']}
    assert all(i!=j for i,j in E)and all((i,k)in E for i,j in E for l,k in E if j==l)
    free=sorted(set(range(n))-A-B-{end})
    den=sorted(set(free)-Z);cols=free+[n+j for j in den]
    assert (len(free),len(den))==(c['free_clock_slots'],c['free_weight_slots'])
    assert set(c['original_held_parameter_intervals'])=={'tau','W'}|{s+str(j)for s in ('w','y')for j in A|B}
    limits=[tuple(map(F,v))for v in z['y']+z['w']]
    x=[(a+b)/2 for a,b in limits]
    assert x[end]==x[7]==2 and x[n+end]==F(1,2**c['power'])
    def jac():
        f,M=full(x,n,C)
        g=[f[j]for j in cols];J=[[M[i][j] for j in cols]for i in cols]
        H=[[round(F(t),89) for t in r] for r in inv([list(map(dec,row))for row in J])]
        return g,J,H
    for _ in range(8):
        g,J,H=jac();corr=mv(H,g)
        if norm(corr)<F('1e-66'):break
        for j,t in zip(cols,corr,strict=True):x[j]=round(x[j]-t,85)
    else:raise ValueError('Newton',key)
    delta=op([[F(i==j)-v for j,v in enumerate(row)]for i,row in enumerate(mm(H,J))])
    L=4*sum(map(abs,C.values()))
    alpha=delta+op(H)*L*rad;beta=norm(corr)
    assert alpha<1 and beta+alpha*rad<rad
    assert all(limits[i][0]<=x[i]-rad<=x[i]+rad<=limits[i][1]for i in cols),(key,[i for i in cols if not limits[i][0]<=x[i]-rad<=x[i]+rad<=limits[i][1]])
    assert all(x[j]-x[i]>2*rad for i,j in E)
    assert all((x[n+i]==0 if i in Z else rad<x[n+i]<1-rad)for i in range(n))
    # Prüfe jede freie Zeile zusätzlich direkt aus Vorgängern und Nachfolgern.
    for i in den:
        assert abs(19+sum(t*(x[b]-x[a])**2 for (a,b),t in C.items()if b==i))<F('1e-57')
    flow={(a,b):t*x[n+b]*(x[b]-x[a])for (a,b),t in C.items()}
    bal=[sum((F(i==a)-F(i==b))*v for (a,b),v in flow.items())for i in range(n)]
    assert max(abs(bal[i])for i in free)<F('1e-57')
    assert max(map(abs,x))<6 and sum(map(abs,C.values()))<2000
    err=F(10**5)*rad
    Q=-sum(bal[:4]);M=sum(bal[7:11]);S=bal[end]
    assert Q>err and M>abs(S)+2*err and abs(Q-M-S)<err
    assert bal[10]>err and bal[9]+bal[10]<-err
    assert S>err if n==25 else S< -err
    assert x[7]-x[3]>3
    clock=[(a-x[3])/(x[7]-x[3])for a in x[:n]]
    xwin=[(a-rad,a+rad)for a in clock]
    lo,hi=F(15,32),F(17,32)
    assert [i for i,(a,b)in enumerate(xwin) if lo<=a<=b<=hi]==[21,22]
    assert [i for i,(a,b)in enumerate(xwin) if a<=hi and b>=lo]==[21,22]
    assert (22,21)in E and not any((21,j)in E for j in B)and (3,21)not in E
    def pair(t):return [floor((t-err)*10**24),ceil((t+err)*10**24)]
    m=[(S+d*err)/(Q+e*err) for d in (-1,1)for e in (-1,1)]
    r=dict(n=n,source=c['final_state_sha256'],sol=x,alpha_1e60=ceil(alpha*10**60),beta_1e85=ceil(beta*10**85),L=int(ceil(L)),
           Q=pair(Q),B=pair(M),S=pair(S),b10=pair(bal[10]),b9_10=pair(bal[9]+bal[10]),
           S_Q=[floor(min(m)*10**24),ceil(max(m)*10**24)],x21=pair(clock[21]),x22=pair(clock[22]))
    return r
def run():
    return {k:solve(k,c)for k,c in sorted(register().items())}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    result=run();f=ROOT/'daten/Stationaer.json'
    if '--generate'in sys.argv:f.write_bytes(raw(result))
    assert f.read_bytes()==raw(result)
    print('PASS 32 eingeschlossene stationäre Lösungen und Randbilanzen')
