#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reproduce the V8 tables, then check against the independent interval implementation."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
from copy import deepcopy
if not __debug__:raise SystemExit("Remove -O")
base=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files={}
for line in (base/'SHA256SUMS').read_text('utf8').splitlines():
    key,name=line.split('  ',1)
    p=base/name
    assert p.resolve().is_relative_to(base) and not p.is_symlink() and name not in files
    assert sha(p)==key,name
    files[name]=key
assert set(files)=={p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file() and p!=base/'SHA256SUMS' and '__pycache__' not in p.parts}
assert files['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert files['signal.js']=='6e9f959750e8d33ecbf5c9b9a876ab9c57c74bb1fdc9d913cd6e8727b4bccd9c'
assert list(map(int,re.findall(r'^## N(\d+)\b',(base/'Herleitung.md').read_text('utf8'),re.M)))==list(range(419,459))
data=json.loads((base/'Rohdaten.json').read_text('utf8'))
assert json.loads(subprocess.check_output(['node','test.cjs'],cwd=base))==data
sys.path.insert(0,str(base))
from kern import Order,D,iv,A,Q,L,side,r,q,ell,v
def near(a,b):
    z=iv(a)-Q(str(b))
    assert z.mag()<D//10**6,(a,b)
def F(t):return Q(str(t))
p=side(6)
assert p.inside('4.695647901','4.695647902')
G=Order()
for _ in range(2):G.stem(6)
G.check()
maxima=set(range(len(G.t))).difference(*G.past)
allowed=set(sum(G.pins,[]))
assert allowed <= maxima and len(allowed)==8
for start in (0,99):
    section=maxima.intersection(range(start,start+99))
    assert len(section)==16 and len(section-allowed)==12
    assert all(G.names[i]=='g0' for i in section-allowed)
near(G.peak()[1].mag()*Q(1,D),data['baseline']['peak'])
def parents(mask):
    return [a for i,a in enumerate(sum(G.pins,[])) if mask>>i&1]
def check_case(row,t):
    g=deepcopy(G)
    j=g.add('X',t,parents(row['mask']))
    g.check()
    near(g.w[j],row['w'])
    near(g.w[j]*L,row['m'])
    near(g.S-G.S,row['dS'])
    near(Q(g.peak()[1].mag(),D),row['peak'])
    change={a[0]:a for a in row['changes']}
    for i,R in enumerate(g.R):
        old=G.R[i] if i<j else iv(0)
        if i in change:
            _,name,b,d,e=change[i]
            assert g.names[i]==name
            near(old,b);near(R-old,d);near(R,e)
        else:assert (R-old).zero()
    return g
# One term per p, one per r branch, and two exposed e per missing r if p participates.
def poly(mask):
    u=sum(bool(mask&i) for i in (1,16))
    n=(mask&238).bit_count()
    missing=sum(3-(m&14).bit_count() for m in [mask&15,mask>>4] if m&1)
    c=u+8*n-18*missing
    b=u*p+n*(r-9*q+32*ell-16*v)
    def M(t):
        return A+u*(t-p)**2+n*((t-r)**2-9*(t-q)**2+32*(t-ell)**2-16*(t-v)**2)-18*missing*t**2
    return c,b,M
local=set()
late=0
good=set()
for mask,row in enumerate(data['r'],1):
    c,b,M=poly(mask)
    assert row[0]==mask and row[1]==mask.bit_count() and row[2]==c and c!=0
    near(b,row[3])
    t=b*Q(1,c)
    near(t,row[4])
    m=M(iv('4.8'))
    near(m,row[7])
    if m.inside(0,L):good.add(mask)
    else:assert m.b<0
    if (t-p).a>0:
        late+=1
        assert M(t).b < -228*D
        near(M(t),row[9])
    else:assert (t-p).b<0
    lower=p if mask&17 else iv(r)
    if (t-lower).a>0 and M(t).inside(0,L):local.add(mask)
    else:assert (t-lower).b<0 or M(t).b<0
assert late==48 and len(data['r'])==255
assert len(good)==80 and good=={a['mask'] for a in data['at48']}
assert len(local)==62 and local=={a['mask'] for a in data['stationary']}
assert sum(bool(m&15 and m&240) for m in local)==48
for row in data['stationary']:
    c,b,M=poly(row['mask'])
    g=check_case(row,b*Q(1,c))
    assert g.R[-1].zero() and g.peak()[1].mag()<25000*D
for row in data['at48']+data['cases']:
    check_case(row,F(row['t']))
for a,b,j,ds,peak,ok in data['multiple']:
    g=deepcopy(G)
    for n,m in ((a,15),(b,240),(j,255)):
        for _ in range(n):g.add('X','4.8',parents(m))
    g.check()
    near(g.S-G.S,ds)
    near(Q(g.peak()[1].mag(),D),peak)
    assert ok==(g.peak()[1].mag()<25000*D)
class Mark(Order):
    offset=0
    def add(self,name,time,*args,**kwargs):
        if name=='r':
            time=iv(r+self.offset)
            self.offset=0
        return super().add(name,time,*args,**kwargs)
for row in data['reader']['out']:
    g=Mark()
    for i in range(2):
        g.offset=F(row['e']) if i==row['s'] else 0
        g.stem(6)
    before=g.R[:]
    rec=g.pins[1-row['s']]
    joint=g.add('X','4.8',sum(g.pins,[]) if row['mode'] else rec)
    aux=g.add('D','4.8',rec)
    y=g.add('Y',F(row['t']),[joint,aux])
    g.check()
    near(g.w[y]*L,row['m'])
    near(Q(g.peak()[1].mag(),D),row['peak'])
    for a,b in zip(g.R[198:],row['newR'],strict=True):near(a,b)
    seen=set()
    for i,a,d,t in row['past']:
        near(before[i],a);near(g.R[i]-before[i],d);near(g.R[i],t)
        seen.add(i)
    assert all(i in seen or (g.R[i]-a).zero() for i,a in enumerate(before))
g=deepcopy(G)
j=g.add('X','4.8',parents(255))
y=g.add('Y','4.81',[j])
near(g.w[y]*L,data['reader']['bare'])
assert g.w[y].b<0
print('PASS N419-N458 | 255 masks, 62 local, 48 mixed, 0 after frontier | 100 layers, 24 readers | P3 HOLD')
