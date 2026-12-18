# SPDX-License-Identifier: Apache-2.0
"""Gegenprobe an einem weiteren maximalen Ort mit nur einem direkten Vorgänger."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gedachtnis import *
sys.path.insert(0,str(ROOT))
from vierter import advance
assert hashlib.sha256((ROOT/'Fortsetzung.json').read_bytes()).hexdigest()==(ROOT/'Fortsetzung.sha256').read_text().split()[0]

def schluss(p,L,r,n):
    # Eigene Isolation für die fast entartete vierte Zelle, angepasst aus #555.
    H,k,u=map(read,(p['H'],p['k'],p['u']))
    times={lab:read(t)for lab,t,a in p['active']}
    assert {lab:d for lab,t,d in p['active']}=={'7':3,'8':2,'9':1,'10':0}
    t0=times['10'];g=h.a.gM
    assert g.a>0
    A=f.total(num(c)*(t0-times[i])for i,c in [('7',-8),('8',16),('9',-9)])
    D=f.total(num(c)*sq(t0-times[i])for i,c in [('7',-8),('8',16),('9',-9)])
    def val(d):
        p1=A+g*d
        a=S*(19+D+2*A*d+g*sq(d))/(2*k)
        m=(H*(u+n*r)+k*(1-d+a))/((1+n)*H-k)
        w=S*(1+m-a)
        dm=(S*p1-k)/((1+n)*H-k)
        dw=S*(dm-S*p1/k)
        return k*(1+m-d)-w*p1+L,k*(dm-1)-dw*p1-g*w,m,w,dw
    assert ((1+n)*H-2*k).a>0
    # w''<0. Nach 32 ist w negativ, bis dahin fällt die Zeitgleichung strikt.
    assert val(ZERO)[4].b<0 and val(num(32))[3].b<0
    assert val(I(0,32*B))[1].b<0
    lo=num('.8');hi=num('1.2')
    assert val(lo)[0].a>0>val(hi)[0].b
    d=I(lo.a,hi.b)
    for _ in range(14):
        mid=I(d.mid(),d.mid())
        box=f.meet(d,mid-val(mid)[0]/val(d)[1])
        if box.width()>=d.width():break
        d=box
    F,df,m,w,dw=val(d)
    assert F.zero() and 0<w.a<=w.b<B
    row,_=h.a.step(p,dict(id='X',L=L,x=[h.bit(z)for z in (t0+d,w/S-1,m)]))
    mu=read(row['U']);end=n*H*(r-m)
    assert read(row['T']).zero() and (read(row['V'])+end).zero()
    assert (mu-H*(m-u)).zero()
    j,C=h.request(h.stripped(row),H,'X')
    f.meet(j['t*'],L); j['t*']=L
    if n==0:
        assert read(row["V"]).zero()
        return (t0+d,j,C),row,dict(Anker=None,r=r,U=m,B=end,C=C,Zusatz=ZERO,mu=mu,Ableitung=df)
    old,now,s,z=h.a.contact(2*n*H,-n*H,m-r)
    assert (old+end).zero() and (now-end).zero()
    j['u9']=j.get('u9',ZERO)+old
    j['uX']+=now
    assert j['uX'].zero()and f.total(x for k,x in j.items()if k.startswith('u')).zero()
    add=n*H*sq(s)
    assert (add-sq(end)/(4*n*H)).zero()
    return (t0+d,j,C+add),row,dict(Anker='9',r=r,U=m,B=end,C=C+add,Zusatz=add,mu=mu,Ableitung=df)
def extend(p,loads,factor,inertia=v.Inertia):
    H=read(p['H']);queue=[];seq=[];rows=[];audit=[]
    assert len(loads)==4
    for n,L in enumerate(loads[:3],8):
        if factor:
            p,queue,item,row,trace=contact(p,L,str(n),queue,factor)
        else:
            p,_,row,b=cell(p,ZERO,L,False,str(n))
            queue=(queue+[(str(n),read(p['u']))])[-2:]
            j,C=f.arrivals(row,H,n,num(L))
            item=(read(row['x'][0]),j,C)
            trace=dict(Anker=None,U=read(p['u']),B=b,C=C,mu=read(row['U']),Zusatz=ZERO)
        seq.append(item);rows.append(row);audit.append(trace)
    assert queue[0][0]=='9'
    item,row,trace=schluss(p,num(loads[3]),queue[0][1],factor)
    seq.append(item);rows.append(row);audit.append(trace)
    z=f.initial()
    for _,j,C in seq:z=advance(z,j,C,H,inertia)
    rec=z['records']
    assert enc(rec[:3],72)==enc(v.run(seq[:3],H,inertia),72)
    a,b,c,x=[s[0]for s in seq]
    rho=(b-a)/rec[1]['S']
    return seq,rows,audit,rec,dict(dX=x-c,Fehler10=rho*rec[2]['S']/(c-b)-1,
                                   FehlerX=rho*rec[3]['S']/(x-c)-1,Gang=rho)
