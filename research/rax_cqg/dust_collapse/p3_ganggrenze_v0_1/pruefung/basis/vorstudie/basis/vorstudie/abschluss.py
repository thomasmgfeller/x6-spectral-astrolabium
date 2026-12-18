# SPDX-License-Identifier: Apache-2.0
"""Lokale Materialreaktion. Der Kern benötigt weder Endkraft noch Uhrdaten."""
from pathlib import Path
import sys, json, hashlib
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
sys.path[:0]=[str(ROOT),str(V)]
import versuche as v
from versuche import f, h, num, read, enc, sq, B, I, Q, Band
ZERO=f.ZERO
S=h.a.S
startplan=json.loads((ROOT/'Plan.json').read_bytes())
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Vorgabe.sha256').read_text().split()[0]
assert v.Inertia.a==v.Inertia.b==num('145/100000000').a
MODES=list(startplan['Varianten'])
def setup(local_only=False):
    t,_=v.early(2048)
    cases={tag:v.state(t,num(106),num(424),num(u))for tag,u in [('P','-17/500'),('Z',0)]}
    for W,k,H,u in startplan['Zusatz']:
        t,_=v.early(W)
        cases['W'+str(W)]=v.state(t,num(k),num(H),num(u))
    if not local_only:
        for name,packet in f.load(V/'daten/Stationaer.json').items():
            s=packet['start']
            cases['N'+name[:2]]=v.state(s['zeit'],read(s['k']),read(s['H']),read(s['A'])/read(s['H']))
    return cases
def init(p,mode):
    assert mode in MODES
    u,H=read(p['u']),read(p['H'])
    return H*u if mode in ('null','immer')else ZERO
def active(mode,close):
    assert mode in MODES
    return mode in ('immer','folgend') or (close and mode in ('mit','null'))
def cell(p,mem,L,engaged,token,factor=1):
    """Zellzustand, Speicher, aktuelle Last, Kupplung, Kennung. Keine Zukunftseingaben."""
    assert set(p)=={'active','u','k','H','loads'} and type(engaged)is bool
    H,u=read(p['H']),read(p['u'])
    # Hilfsproblem nach Elimination der Schlussspannung. Nur für die Feldwahl.
    assert factor in (1,2,4)
    aux=dict(p,H=h.bit((1+factor)*H if engaged else H))
    trial,_=v.c.step(aux,dict(id=token,L=L,last=h.bit(-factor*mem if engaged else ZERO)))
    # Der Originalkontakt sieht das unveränderte H und die tatsächlich gelösten Werte.
    row,nxt=h.a.step(p,dict(id=token,L=L,x=trial['x']))
    nxt['loads'][-1]=h.bit(num(L))
    u1=read(nxt['u'])
    mu=read(row['U'])
    assert (mu-H*(u1-u)).zero()
    new=f.meet(mem+mu,mem+H*(u1-u))
    force=-factor*new if engaged else ZERO
    assert read(row['T']).zero() and (read(row['V'])+force).zero()
    assert (sq(new)/(2*H)-sq(mem)/(2*H)-(new+mem)*(u1-u)/2).zero()
    return nxt,new,row,force

def field(p,loads,mode):
    H,u=read(p['H']),read(p['u'])
    mem=init(p,mode)
    ref=u-mem/H
    series=[];rows=[];audit=[]
    for n,L in enumerate(loads,8):
        old=mem
        engaged=active(mode,n==10)
        p,mem,row,end=cell(p,mem,L,engaged,str(n))
        U=read(p['u'])
        assert (mem-H*(U-ref)).zero()
        j,C=f.arrivals(row,H,n,num(L))
        assert (j['u'+str(n)]+end).zero()
        rows.append(row)
        series.append((read(row['x'][0]),j,C))
        audit.append(dict(n=n,aktiv=engaged,U=U,B=end,mu=read(row['U']),Q0=old,Q1=mem,
                          Potential=sq(mem)/(2*H),C=C))
    return series,rows,audit

def save(name,z,n=24):
    data=(json.dumps(enc(z,n),sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    path=ROOT/'daten'/name
    if '--generate'in sys.argv:path.write_bytes(data)
    else:assert data==path.read_bytes(),name
