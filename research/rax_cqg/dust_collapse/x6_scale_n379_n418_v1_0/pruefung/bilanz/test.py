# SPDX-License-Identifier: Apache-2.0
"""N409–418. Zeitplan der Abhängigkeiten, keine Codierung ganzer Pakete durch eine Uhr."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import Order, Q, D, A, L, r, band, iv, x, side
from collections import defaultdict
from functools import lru_cache

dt=x/4
class Clock(Order):
    def add(self,name,time,*args,**kw):
        if name=='r':
            time=band(r+self.mark*Q(1,2**26),Q(1,2**28))
        return super().add(name,time,*args,**kw)

def stem(g,a):
    g.mark=a
    g.stem(6)
    p,*rr=g.pins[-1]
    for i in rr:
        z=(g.t[i]-r)*2**26
        assert round(Q(z.a,D))==round(Q(z.b,D))==a
    return [g.add('P',g.t[p]+j*dt,g.pins[-1],late=True,bridge=True) for j in range(1,5)]

@lru_cache(None)
def baseline(a):
    g=Clock()
    stem(g,a)
    g.check()
    return g.S,g.R

def trial(k,shape,full=False,loss=None,delay=0):
    adj=[[] for _ in range(k)]
    for u in range(1,k):
        v={'path':u-1,'binary':(u-1)//2,'star':0}[shape]
        adj[u].append(v)
        adj[v].append(u)
    d=[len(j) for j in adj]
    marks=[(40503*j+23)%65536 for j in range(k)]
    seq=sorted(range(k),key=marks.__getitem__)
    # P coordinates use names ('P',u,j), all other coordinates name one group.
    time={}
    copies={}
    ids={}
    reaction=defaultdict(Q)
    g=Clock() if full else None
    S=iv(0)
    count=103*k
    links=16*k
    for u,a in enumerate(marks):
        S+=baseline(a)[0]
        if full: pins=stem(g,a)
        for j in range(4):
            c=('P',u,j)
            time[c]=j+1
            copies[c]=1
            if full:ids[c]=[pins[j]]
    def column(key,parents,mult=4,wait=0):
        nonlocal S,count,links
        if any(p not in time for p in parents):return
        t=time[key]=max(time[p] for p in parents)+1+wait
        copies[key]=mult
        count+=mult
        links+=mult*sum(copies[p] for p in parents)
        mass=A+sum(copies[p]*((t-time[p])*dt)**2 for p in parents)
        assert 0<mass<L,(key,mass)
        S+=mult*(16-1024*(mass/L)**2)
        for p in parents:
            f=mass*(t-time[p])*dt
            reaction[p]+=mult*f
            reaction[key]-=copies[p]*f
        if full:
            par=[j for p in parents for j in ids[p]]
            ids[key]=[g.add(key[0],side(6)+t*dt,par,late=True,bridge=True) for _ in range(mult)]
            assert (g.w[-1]*L-mass).zero()
    def parents(u,v):
        return [('P',u,j) for j in range(4)]+[('M',w,u) for w in adj[u] if w!=v]
    # Tree postorder, then preorder. Every predecessor comes first.
    edges=[(u,adj[u][0]) for u in range(1,k)]
    for u,v in edges[::-1]+[(b,a) for a,b in edges]:
        if loss!=(u,v):
            column(('M',u,v),parents(u,v),wait=delay if (u,v)==(0,1) else 0)
    for u in range(k):column(('T',u),parents(u,None))
    for u,v in zip(seq,seq[1:]):column(('O',u,v),[('T',u),('T',v)],1)
    assert sum(copies[c]*a for c,a in reaction.items())==0
    done=sum(c[0]=='T' for c in time)
    outs=sum(c[0]=='O' for c in time)
    if loss is None:
        assert count==116*k-9 and done==k and outs==k-1
        assert links==16*(2*k+sum(t*t for t in d)+2*(k-1))+8*(k-1)
    vals=[]
    for u,a in enumerate(marks):
        for j,R in enumerate(baseline(a)[1]):
            v=R+reaction['P',u,j-99] if j>=99 else R
            vals.append(v)
            if full:assert (v-g.R[103*u+j]).zero()
    for c,a in reaction.items():
        if c[0]=='P':continue
        vals.append(iv(a))
        if full:assert all((g.R[i]-a).zero() for i in ids[c])
    if full:
        g.check()
        if delay>=5:assert (g.R[ids["M",0,1][0]]-local(delay)[1]).zero()
        if delay>=7:assert (g.w[ids["T",6][0]]*L-(A+(sum((delay+j)**2 for j in range(7,11))+4+4*(delay+6)**2)*dt**2)).zero()
        if delay>=7:assert (g.R[ids['T',6][0]]-load6(delay)).zero()
        assert len(g.t)==count and (g.S-S).zero()
    peak=max(vals,key=lambda z:z.mag())
    assert peak.mag()<25000*D or peak.a>25000*D or peak.b< -25000*D
    new=max(abs(z) for c,z in reaction.items() if c[0]!='P')
    supply=16*(k+sum(t*t for t in d)) if loss is None else '-'
    print('full' if full else 'reduced',shape,k,loss or '-',delay,done,outs,count,links,supply,
          max(time.values()),(peak.mag()+D-1)//D, -(-new//1),S.a//D,-(-S.b//D))
    return peak.mag()<25000*D

# At M(0,1) on the 8-path: two groups of four children once delay >= 5.
def local(n):
    m=A+sum(((n+j)*dt)**2 for j in range(1,5))
    b=A+sum(((n+j)*dt)**2 for j in range(2,6))+4*dt**2
    c=b+4*((n-4)*dt)**2
    return max(m,b,c),-m*(4*n+10)*dt+4*(b+c)*dt
def load6(n):
    m=A+(sum((n+j)**2 for j in range(7,11))+4+4*(n+6)**2)*dt**2
    return -m*(8*n+62)*dt+(2*A+4*(2+36+16)*dt**2)*dt

print('method shape K missing delay finished pairs sites links supply last_tick ceil_peak ceil_new_MTO floorS ceilS')
for k in [2,4,8,12,16,32,64,128,256,512]:
    for s in ['path','binary','star']:
        trial(k,s,k<=12)
for cut in [(0,1),(1,0),(3,4),(4,3)]:
    trial(8,'path',True,loss=cut)
for ticks in (0,256,1024,1600,1933):
    trial(8,'path',True,delay=ticks)
print('p_all_per_million floor and retries for 99% at p=.99, independent, capped per edge')
for k in (8,128,512):
    p=Q(99,100)
    n=2*(k-1)
    print(k,int(10**6*p**n),next(i for i in range(1,6) if (1-(1-p)**i)**n>=p))
# Reject the attempted delay if even a single column is inadmissible.
assert local(2048)[0]>L
print('delay 2048 rejected, T1 mass',local(2048)[0],'>',L)
def sixth(n):
    return A+(sum((n+j)**2 for j in range(7,11))+4+4*(n+6)**2)*dt**2
assert sixth(1933)<L<sixth(1934)
print('T6 delay 1933 and 1934',sixth(1933),sixth(1934))
n=next(i for i in range(7,1934) if load6(i)<-25000)
for i in (n-1,n):
    print('T6',i,load6(i),iv(load6(i)).dec(8))
    assert trial(8,'path',True,delay=i)==(i<n)
