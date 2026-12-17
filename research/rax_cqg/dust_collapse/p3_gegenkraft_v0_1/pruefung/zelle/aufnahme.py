# SPDX-License-Identifier: Apache-2.0
"""Ein aktueller Empfänger. Die Reaktionsregel kennt weder Restkette noch Sollkräfte."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervall import *
from schritt import Box,SCALE,next_cell
S=num(Q(786361718748578919257229775609,2*10**32))
gM=num(Q(3,4*2**38))
def pack(x):return [x.a,x.b]
def un(x):return I(*x)
def raw(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def seal(x):return hashlib.sha256(raw(x)).hexdigest()
def degree(d):
    assert type(d)==int and 0<=d<=3
    return (1,-9,16,-8)[d]
def local(z,prev,k,H,last,L):
    # Der rein eingehende Zweig hat keine spätere Geometrie und keine Vorhersagetabelle.
    def b(x):return Box.grid(x.a*SCALE//B,-(-x.b*SCALE//B))
    def i(x):return I(x.a*(B//SCALE),x.b*(B//SCALE))
    a,u=prev
    q=[(b(t),d,d==0) for _,t,d in z]
    (t,w,f),_=next_cell(b(a),b(u),q,b(k),b(H),b(S),b(gM),b(last),b(L))
    return [i(t),i(w)/S-1,i(f)]
def poly(row,inputs):
    assert set(row)=={'null','linear','paar'}
    v=list(map(num,inputs))
    assert len(row['linear'])==len(v)
    factors=[ONE]+v+[x*y for j,x in enumerate(v)for y in v[j:]]
    data=[row['null']]+row['linear']+row['paar']
    assert all(len(a)==2 for a in data)
    return [sum((c*un(a[j])for c,a in zip(factors,data,strict=True)),ZERO)for j in range(2)]
def contact(K,r,d):
    # W = K s²/2 − b(d−s)²/2. Nur die Gleichung der freien Feder wird gelöst.
    assert (K+r).a>0
    b=K*r/(K+r)
    assert (K-b).a>0
    s=-b*d/(K-b)
    F=K*s
    live=b*(d-s)
    assert (F+live).zero()
    assert (K*s*s-b*(d-s)*(d-s)+r*d*d).zero()
    assert (live-r*d).zero()
    weighted=(K/(K+r))*(d-s)
    return F,live,s,weighted*weighted
def measure(z,u0,x,k,H,K,L):
    t,v,u=x;w=S*(1+v)
    assert 0<w.a<=w.b<B and all(t.a>r.b for a,r,c in z)
    forces={};moves={};T=-L;weight=19*S/2-k*(u-v)
    for a,p,d in z:
        c=num(degree(d))+(gM if d==0 else ZERO)
        force,live,s,D=contact(K,c*w,t-p)
        forces[a]=force;moves[a]=s
        T+=live;weight+=S*c*D/2
        if d==0:parent=a;old=p
    assert weight.zero()
    f,b,s,_=contact(K,k,t-1-u-old)
    U,h,l,_=contact(K,-H,u-u0)
    forces[parent]+=f;moves['e']=s;moves['U']=l
    T+=b
    V=h-b+k*(u-v)
    assert (sum(forces.values(),T)+L).zero()
    return forces,U,T,V,moves,weight
def step(state,cmd):
    assert set(state)=={'k','H','active','u','loads'}
    assert set(cmd) in ({'id','L','x'},{'id','L','last'},{'id','L','poly'})
    a=cmd['id'];L=num(cmd['L'])
    q=[(p,un(t),d)for p,t,d in state['active']]
    assert len({p for p,_,_ in q})==len(q) and all(p!=a for p,_,_ in q)
    prev,=[(p,t)for p,t,d in q if d==0]
    parent,t0=prev
    k,H,u0=map(un,[state['k'],state['H'],state['u']])
    loads=state['loads']+[cmd['L']]
    if 'x'in cmd:x=list(map(un,cmd['x']))
    elif 'poly'in cmd:
        t,u=poly(cmd['poly'],loads)
        P2=sum((num(degree(d))+(gM if d==0 else ZERO))*(t-h)*(t-h)for _,h,d in q)
        x=[t,u-S*(19+P2)/(2*k),u]
    else:x=local(q,(t0,u0),k,H,un(cmd['last']),L)
    A,m,t,v,s,e=measure(q,u0,x,k,H,2*H,L)
    D,n,u,w,r,g=measure(q,u0,x,k,H,4*H,L)
    assert all((A[p]-D[p]).zero()for p in A)
    assert all((p-q).zero()for p,q in [(m,n),(u,t),(v,w)])
    assert all((s[p]-2*r[p]).zero()for p in s)
    if 'last'in cmd:
        assert t.zero()and(v+un(cmd['last'])).zero()
    row=dict(x=list(map(pack,x)),parent=parent,F={p:pack(h)for p,h in A.items()},U=pack(m),T=pack(t),V=pack(v),
             s={p:pack(h)for p,h in s.items()},vrest=pack(e),davor=seal(state))
    nxt=dict(state,active=[[p,pack(h),d+1]for p,h,d in q if d<3]+[[a,pack(x[0]),0]],u=pack(x[2]),loads=loads)
    return row,nxt
def carry(before,row,key):
    # Der bewegliche Speicher sitzt am aktuellen Schnitt, keine alten Ereignisobjekte.
    assert set(before)=={'t','u'}
    P={name:un(x)for name,x in before['t'].items()}
    M={name:un(x)for name,x in before['u'].items()}
    assert key not in P and key not in M
    for a,force in row['F'].items():P[a]=P.get(a,ZERO)+un(force)
    b=row['parent']
    M[b]=M.get(b,ZERO)+un(row['U'])
    P[key]=un(row['T']);M[key]=un(row['V'])
    return dict(t={a:pack(f)for a,f in P.items()},u={a:pack(f)for a,f in M.items()})
def transition(state,cmd,carrier):
    row,nxt=step(state,cmd)
    new=carry(carrier,row,cmd['id'])
    return row,nxt,new
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for line in sys.stdin:
        state,cmd,carrier=json.loads(line)
        print(raw(transition(state,cmd,carrier)).decode(),flush=True)
