# SPDX-License-Identifier: Apache-2.0
"""Vier Präparationen mit denselben Regeln. Rechnen und Zertifizieren."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from raum import *
from multiprocessing import Pool
g0=Q(1,2**38)
eta0=Q(1,2**12)
L0=Q('1e-6')
CODES={
 'ohne_Leser':(g0,0,0,0),
 'Leser_18':(g0,eta0,0,0),
 'Leser_19':(g0,eta0,0,1),
 'negativ':(g0,eta0,-L0,0),
 'positiv':(g0,eta0,L0,0),
 'frei_negativ':(g0,0,-L0,0),
 'frei_positiv':(g0,0,L0,0),
 'doppelt':(2*g0,eta0,0,0),
 'ohne_Feldkopplung':(0,eta0,0,0)}
def control(t):
    # Unabhängige exakte Differenzenformel für die Zusatzwirkung (Polynom bis Grad 4).
    t.side=1
    v=t.start();v[-1]=Q(7,13)
    def extra(v):
        x,y,nu,z=t.unpack(v)
        s=L0*(x[10]-x[7])+nu*(sum(y)-M)
        for a,j in E:
            flow=sum(y[i] for i,p in enumerate(P)if (a,j)in p)
            s+=flow*(flow/2-1-g0*x[t.n+j]*(x[j]-x[a])**2/2)
        return s+((y[6]+y[7])*z-y[6])**2/2-eta0*(z-1)**2/2
    def delta(v):
        x,_,_,_=t.unpack(v)
        g,A,*_=t.eq(v,g0,eta0,L0)
        b,H,_=t.q.q.eq(x,t.q.p,t.q.W)
        for i,l in enumerate(pair):
            b[i]-=l*(x[i+1]-t.q.x[i+1]);H[i][i]-=l
        for i,u in enumerate(b):
            g[i]-=u
            for j,w in enumerate(H[i]):A[i][j]-=w
        return g,A
    f,H=delta(v)
    for k in (1,2):
        r=[Q(((i+4)**k+7*k)%23-11,31) for i in range(len(v))]
        def w(a):return [u+a*b for u,b in zip(v,r)]
        assert sum(a*b for a,b in zip(f,r))==(extra(w(-2))-8*extra(w(-1))+8*extra(w(1))-extra(w(2)))/12
        d=[delta(w(a))[0]for a in [-2,-1,1,2]]
        assert mv(H,r)==[(a-8*b+8*c-e)/12 for a,b,c,e in zip(*d)]
    t.side=0
def one(job):
    k,W=job;t=Joint(k,W);control(t)
    if k=='V25-'and W==2042:
        z0=json.loads((V/'daten/Identitaet.json').read_text())['fall']
        assert t.x0==list(map(Q,z0['zentrum']))and list(pair)==z0['federn']
    base=linear(t,g0)
    states={};vs={}
    for event,(g,eta,load,side) in CODES.items():
        t.side=side
        v=t.approximate(g,eta,load)
        r=t.certify(v,g,eta,load)
        r['delta_h']=checkidentity(t,v,g,eta,load)
        if g==0:assert norm([a-b for a,b in zip(r['x'],t.x0)])<RAD
        assert r['steller_ok']==(event!='doppelt')
        states[event]=r;vs[event]=v
    t.side=0
    tube_data=tube(t,vs['ohne_Leser'],g0,[vs[e]for e in ('Leser_18','Leser_19','ohne_Leser')])
    def dif(a,b,key):return states[b]['werte'][key]-states[a]['werte'][key]
    diff={}
    for title,a,b in [('leser','Leser_19','Leser_18'),('last','negativ','positiv'),
                      ('last_ohne','frei_negativ','frei_positiv'),('messung','ohne_Leser','Leser_18')]:
        diff[title]={j:dif(a,b,j)for j in ('F','A','z','t16','w16','anteil')}
    assert diff['leser']['z']>Q('.0104') and diff['leser']['z']<Q('.0105')
    assert abs(diff['last']['z'])>Q('1e-23') and abs(diff['last_ohne']['z'])>Q('1e-23')
    assert abs(diff['messung']['w16'])>Q('1e-14')
    return (k+'_'+str(W),dict(n=t.n,W=W,name=k,idx=t.q.idx,ursprung=t.x0,linear=base,versuche=states,vergleich=diff,band=tube_data))
def raw(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,default=str)+'\n').encode()
def run(jobs):
    ns=native()
    jobs0=[(k,w)for k in ('V25-','V26-') for w in (2042,2054)]
    with Pool(jobs)as pool:out=dict(pool.map(one,jobs0))
    for k in ['V25-','V26-']:
        assert not out[k+'_2042']['versuche']['doppelt']['steller_ok']
    assert cuts(25)==cuts(26)==396
    settings=dict(M=M,marke=TAG,federn=pair,radius=RAD,schnitte=396,aktiv=I,
        reihenfolge=['g','eta','lambda','s'],konfigurationen=CODES)
    data={'Netz':ns,'Versuchsplan':settings,**out}
    return {f'daten/{n}.json':raw(contents)for n,contents in data.items()}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for name,v in run(int(sys.argv[1])).items():
        p=ROOT/name
        if '--generate'in sys.argv:p.write_bytes(v)
        assert p.read_bytes()==v,name
    print('PASS 4 lineare und 36 gekoppelte Zustände, 4 stetige Parameterbereiche, 396 Schnitte je Ordnung')
