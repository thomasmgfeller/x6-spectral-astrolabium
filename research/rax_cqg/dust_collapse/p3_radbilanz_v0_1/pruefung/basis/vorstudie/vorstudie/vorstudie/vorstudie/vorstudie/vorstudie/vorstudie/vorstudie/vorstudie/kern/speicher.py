# SPDX-License-Identifier: Apache-2.0
"""Lokaler Energiewandler mit endlichem Vorrat. Unveränderte Übergabe bei Sperre."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervall import I,Q,num,B,ONE,ZERO
import json
def bit(z):return [z.a,z.b]
def read(z):return I(*z)
def sq(x):
    return I(0 if x.zero()else min(x.a*x.a,x.b*x.b)//B,-(-x.norm()**2//B))
def total(v):return sum(v,ZERO)
def maximum(*xs):return I(max(x.a for x in xs),max(x.b for x in xs))
def minimum(*xs):return I(min(x.a for x in xs),min(x.b for x in xs))
def pack(p):return {k:bit(v)for k,v in p.items()}
def add(p,j):return {k:p.get(k,ZERO)+j.get(k,ZERO) for k in sorted(p.keys()|j.keys())}
def mul(j,v):return {k:f*v for k,f in j.items()}
def diff(p,r):return add(p,mul(r,-1))
def close(a,b):
    w=a-b
    assert w.zero() and w.norm()<10**50,(a,b)
def energy(v,m=ONE):
    return total(sq(x)/(2*m if a.startswith('u')else 2)for a,x in v.items())
def parts(v,m=ONE):
    return {name:energy({k:x for k,x in v.items()if k[0]==s and (k.endswith('*')==opp)},m)
         for name,s,opp in [('Zeit','t',False),('Material','u',False),('Zeitgegen','t',True),('Materialgegen','u',True)]}
def dot(p,j,m=ONE):
    return total(x*p.get(a,ZERO)/(m if a.startswith('u')else ONE) for a,x in j.items())
def request(row,H,label,factor=2):
    assert set(row)=={'F','T','U','V','s','parent'}
    assert factor in (2,4)
    a=row['parent'];assert a in row['F'] and label not in row['F']
    K=H*factor
    s={k:read(b)*2/factor for k,b in row['s'].items()}
    assert set(s)==set(row['F'])|{'e','U'}and len(s)<=13
    j={}
    for k,x in row['F'].items():
        j['t'+k]=read(x)
        assert (K*(s[k]+(s['e'] if k==a else ZERO))-j['t'+k]).zero()
    j['t'+label]=read(row['T']);j['u'+a]=read(row['U']);j['u'+label]=read(row['V'])
    assert (K*s['U']-j['u'+a]).zero()
    for ch in 'tu':j[ch+'*']=-total(x for k,x in j.items()if k.startswith(ch))
    C=K*total(sq(x)for x in s.values())/2
    assert C.a>0
    return j,C
def profile(p,j,C,m=ONE):
    post=add(p,j)
    assert sum(a[0]=='t'for a in post)<=15 and sum(a[0]=='u'for a in post)<=5
    e=energy(p,m);f=energy(post,m)
    a=dot(p,j,m);b=energy(j,m)
    work=a+b
    peak=maximum(e,f)+C
    return post,e,f,work,peak
def initial(budget=64):return dict(p={},heat=ZERO,b2=num(2*budget))
def gate(state,j,C,m=ONE,loss=ZERO,floor=ONE):
    assert 0<=loss.a<=loss.b<=B and C.a>0 and m.a>0
    p=state['p'];z=state['b2'];d=state['heat']
    post,e,f,w,top=profile(p,j,C,m)
    # Erst prüfen, dann atomar annehmen. Die Abfrage sieht nur die aktuelle Anforderung.
    margin=z/2-C-maximum(ZERO,w)-floor
    if margin.b<0:return state,{'ok':False,'abstand':bit(margin)}
    if margin.a<0:raise ArithmeticError('Grenzfall')
    z1=z-2*C
    z2=z1-2*w
    z3=z2+2*(ONE-loss)*C
    q=[g.sqrt()for g in [z,z1,z2,z3]]
    assert min(z1.a,z2.a)>=2*floor.a
    for x,y in zip(q,[z,z1,z2,z3]):close(sq(x),y)
    # Unabhängige Kontrolle an den vier Phasengrenzen und in allen drei Hubmitten.
    E=e+z/2+d
    close(z1/2+d+C+e,E);close(z2/2+d+C+f,E);close(z3/2+d+loss*C+f,E)
    close((z-C/2)/2+C/4+e+d,E)
    middle=add(p,{k:x/2 for k,x in j.items()})
    wmid=dot(p,j,m)/2+energy(j,m)/4
    close((z1-2*wmid)/2+C+energy(middle,m)+d,E)
    close((z2+3*(ONE-loss)*C/2)/2+C/4+f+d+3*loss*C/4,E)
    for ch in 'tu':close(total(x for k,x in post.items()if k.startswith(ch)),ZERO)
    nxt=dict(p=post,heat=d+loss*C,b2=z3)
    return nxt,dict(ok=True,abstand=bit(margin),arbeit=bit(w),q= list(map(bit,q)),waerme=bit(nxt['heat']))
def serial(state):return dict(p=pack(state['p']),heat=bit(state['heat']),b2=bit(state['b2']))
def run():
    # Ein Paket pro Aufruf, ohne Uhrwerte, Endzustände, Wortlänge oder spätere Lasten.
    for line in sys.stdin:
        inp=json.loads(line)
        assert set(inp)=={'state','H','aktueller_ort','messung'}
        s=inp['state'];state=dict(p={k:read(x)for k,x in s['p'].items()},heat=read(s['heat']),b2=read(s['b2']))
        j,C=request(inp['messung'],read(inp['H']),inp['aktueller_ort'])
        after,r=gate(state,j,C)
        print(json.dumps([serial(after),r],sort_keys=True),flush=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
