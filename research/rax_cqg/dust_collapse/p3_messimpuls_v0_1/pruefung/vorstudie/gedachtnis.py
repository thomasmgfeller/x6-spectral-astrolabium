# SPDX-License-Identifier: Apache-2.0
"""Anschluss am zweiten früher gespeicherten Kontakt. Vergleich mit festen anderen Ankern."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from abschluss import *
assert hashlib.sha256((ROOT/'Anschluss.json').read_bytes()).hexdigest()==(ROOT/'Anschluss.sha256').read_text().split()[0]

def extra():
    times,_=v.early(2050)
    return {str(k)+'_'+m:v.state(times,num(k),num(k)*num(m),num('-1/32'))
            for k in (96,106,116) for m in ('15/4','4','17/4')}

def contact(p,L,token,queue,factor,feedback=True):
    """Kein Ende-Flag. Die neu erzeugten Orte werden in Empfangsreihenfolge abgelegt."""
    H,u=read(p['H']),read(p['u'])
    assert len(queue)<=2
    on=len(queue)==2
    if on:
        label,r=queue[0]
        assert label!=token
    else:label,r=None,u
    q0=H*(u-r)
    p1,q1,row,b=cell(p,q0,L,on,token,factor)
    y=read(p1['u'])
    j,C=f.arrivals(row,H,int(token),num(L))
    alt=ZERO
    if on:
        D=factor*H
        K=2*D
        old,now,delta,z=h.a.contact(K,-D,y-r)
        assert (old+b).zero() and (now-b).zero() and (old+now).zero()
        assert (q1-H*(y-r)).zero()
        if feedback:
            # Beide Seiten der neuen Kante werden als gleichzeitige Impulse behandelt.
            key='u'+label
            j[key]=j.get(key,ZERO)+old
            j['u'+token]+=now
            assert j['u'+token].zero()
            assert f.total(w for k,w in j.items() if k.startswith('u')).zero()
            alt=K*sq(delta)/2
            assert (alt-sq(b)/(4*D)).zero()
            C=C+alt
    after=(queue+[(token,y)])[-2:]
    audit=dict(Anker=label,U=y,r=r,B=b,C=C,Zusatz=alt,mu=read(row['U']),Q1=q1)
    return p1,after,(read(row['x'][0]),j,C),row,audit

def memory(p,loads,factor,anchor=8,feedback=True):
    assert anchor in (7,8,9)
    queue=[]; seq=[]; rows=[];audit=[]
    known={'7':read(p['u'])}
    for n,L in enumerate(loads,8):
        if n==10 and anchor!=8:
            # Nur für Vergleichsrechnungen die ältere Kopie austauschen.
            queue=[(str(anchor),known[str(anchor)]),queue[1]]
        p,queue,item,row,stamp=contact(p,L,str(n),queue,factor,feedback)
        known[str(n)]=read(p['u'])
        seq.append(item);rows.append(row);audit.append(stamp)
    return seq,rows,audit
