# SPDX-License-Identifier: Apache-2.0
"""N479–497. Integer interval classification over the maximal layer."""
import json, sys
from pathlib import Path
from collections import Counter
from math import comb
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import Order, Q, iv, A, C, D, L

S = 10**11

def floor(z):
    k = z.a*S//D
    assert z.b*S <= (k+1)*D
    return k

def profiles(o, mx):
    # Intervals derived from the full transitive relation, no branch formula.
    # For r choices use representatives only after checking r symmetry.
    rs = [i for i in mx if o.names[i]=='r']
    other = sorted(set(mx)-set(rs))
    assert len(rs)==3 and len(other)==13
    for s in (1,2):
        perm=list(range(99))
        for start,width in [(59,6),(77,7)]:
            for k in range(width):
                i=start+k
                j=i+width*s
                perm[i],perm[j]=j,i
        for i,j in enumerate(perm):
            assert {perm[k] for k in o.past[i]}==o.past[j]
            assert (o.t[i].a,o.t[i].b,o.names[i])==(o.t[j].a,o.t[j].b,o.names[j])
        assert {perm[i] for i in o.targets}==set(o.targets)
    # Precompute bit representations for open intervals.
    future=[sum(1<<j for j,a in enumerate(o.past) if i in a) for i in range(99)]
    lower=[sum(1<<k for k in a|{j}) for j,a in enumerate(o.past)]
    raw=Counter()
    for mask in range(1<<len(other)):
        base=[v for k,v in enumerate(other) if mask>>k&1]
        for n in range(4):
            parents=base+rs[:n]
            cone=0
            for i in parents: cone |= lower[i]
            active=[]
            for i,f in enumerate(future):
                if cone>>i&1:
                    k=(cone&f).bit_count()
                    if k<4:
                        if o.t[i].a<0: assert i in (9,10,11,12,13,18,19,20,21,22) and k==3
                        active.append((o.t[i].a,o.t[i].b,k,i in o.target_ids))
            t=max((floor(o.t[i]) for i in parents),default=0)
            counts=tuple(sum(o.names[i]==name for i in parents) for name in ('g0','p','r'))
            raw[t,counts,tuple(sorted(active))]+=comb(3,n)
    rows=[]
    for (t,counts,active),mult in raw.items():
        a=b=iv(0)
        c=0
        targets=0
        for lo,hi,k,hit in active:
            z=type(a)(lo,hi)
            a+=C[k]*z**2
            b+=C[k]*z
            c+=C[k]
            targets+=hit
            if hit: assert k==1 and lo==hi==0
        rows.append((c,floor(a),floor(b),t,mult,*counts,targets))
    assert sum(row[4] for row in rows)==2**16 and rows[0][3]==0
    return rows

def classify(rows,front):
    log=Counter()
    bins=Counter()
    bound=[0]*3
    for i,(c1,a1,b1,t1,k1,g1,p1,r1,h1) in enumerate(rows):
        for j in range(i+1):
            c2,a2,b2,t2,k2,g2,p2,r2,h2=rows[j]
            if i==0: continue
            k=k1*k2*(1 if i==j else 2)
            c=c1+c2
            b=b1+b2
            if c==0:
                assert b>0 or b+2<0
                log['linear']+=k
                continue
            F=t1 if t1>t2 else t2
            lo,hi=(b,b+2) if c>0 else (-b-2,-b)
            d=abs(c)
            if hi<d*F:
                log['early']+=k
                continue
            assert lo>d*(F+1)
            a=a1+a2+137*S//2
            # Outward bounds for m*S*S*d
            l,u=(a*S*d-hi*hi,(a+2)*S*d-lo*lo) if c>0 else (a*S*d+lo*lo,(a+2)*S*d+hi*hi)
            if u<0:
                log['negative']+=k
                continue
            if l*531>280576*S*S*d:
                log['heavy']+=k
                continue
            assert l>0 and u*531<280576*S*S*d
            log['pass']+=k
            assert hi<front*d or lo>(front+1)*d
            late=lo>(front+1)*d
            h=h1+h2
            g,p,r=g1+g2,p1+p2,r1+r2
            mixed=int(j!=0)
            bins[g,p,r,h,int(late),mixed]+=k
            if not h:
                bound[0]=max(bound[0],hi//d+1)
                bound[1]=max(bound[1],u//(S*d)+1)
                bound[2]=max(bound[2],(hi*u)//(d*d*S*S)+1)
    assert sum(log.values())==2**32-1
    return dict(counts=log,bounds=bound,scale=S,profiles=len(rows),
                table=[[*key,val] for key,val in sorted(bins.items())])

o=Order()
o.stem(6)
o.check()
mx=sorted(set(range(99)).difference(*o.past))
results=classify(profiles(o,mx),max(floor(t) for t in o.t))

def loads():
    assert results['bounds'][0]<3*S and results['bounds'][1]<88*S
    assert results['bounds'][2]<167*S
    assert max(z.mag() for z in o.R)<22325*D
    # Old arms only receive a negative increment. All other active
    # ancestors have nonnegative clocks, and |c_i|<=16.
    for i in [9,10,11,12,13,18,19,20,21,22]: assert o.R[i].inside(0,22325)
    assert 22325+16*167<25000 and 8*(167+9*88)<25000
    t=results['table']
    assert all((not p and not h and not front) or
               (g,p,r,h,front)==(4,1,1,4,1) for g,p,r,h,front,m,k in t)
    assert all(g or not p for g,p,r,h,front,m,k in t)
    assert sum(k for g,p,r,h,f,m,k in t if m and not h)==13829064
    assert sum(k for g,p,r,h,f,m,k in t if m and not g)==48
    assert sum(k for g,p,r,h,f,m,k in t if m and g+p+r==2)==9

def layer():
    a=Order()
    a.stem(6)
    a.stem(6)
    a.check()
    left,right=[s[1:] for s in a.pins]
    from kern import r,q,ell,v
    t=(r-9*q+32*ell-16*v)*Q(1,8)
    trial=[]
    for i in left:
        for j in right:
            u=a.add('X',t,[i,j])
            assert a.R[u].zero() and a.R[u].mag()*10**13 < D
            a.check()
            trial.append(a.peak()[1].dec())
    assert a.peak()[1].mag()<25000*D
    return trial

def rules():
    stats={}
    for rule in ['none','all','burst','matching','independent','single']:
        totals=Counter()
        for mask in range(512):
            d=[0]*6
            for e in range(9):
                if mask>>e&1:
                    d[e//3]+=1
                    d[3+e%3]+=1
            n=mask.bit_count()
            prob={'none':Q(n==0), 'all':Q(n==9),
                  'burst':Q(2*(n==0)+(n==9),3),
                  'matching':Q(min(d)==max(d)==1,6),
                  'independent':Q(2**(9-n),3**9),
                  'single':Q(n==1,9)}[rule]
            totals['total']+=prob
            totals['zero']+=prob*(n==0)
            totals['over']+=prob*(max(d)>1)
            totals['links']+=prob*2*n
            totals['valid_contact']+=prob*(n>0 and max(d)==1)
            totals['peak_use']+=prob*max(d)
            totals['max_links']=max(totals['max_links'],2*n if prob else 0)
            totals['max_use']=max(totals['max_use'],max(d) if prob else 0)
        assert totals['total']==1 and totals['over']+totals['zero']+totals['valid_contact']==1
        stats[rule]={k:str(v) for k,v in totals.items()}
    return stats

loads()
def witness():
    from itertools import combinations
    a=Order()
    a.stem(6)
    a.stem(6)
    zs=[i+start for start in (0,99) for i in mx if o.names[i]=='g0']
    for four in combinations(zs,4):
        parents=[98,83,*four]
        if max(parents)<99:continue
        cone=set(parents).union(*(a.past[j] for j in parents))
        c=0
        b=iv(0)
        for i in cone:
            k=sum(i in a.past[j] for j in cone)
            if k<4:
                c+=C[k]
                b+=C[k]*a.t[i]
        if c==0: continue
        t=b*Q(1,c)
        if t.a<=a.t[98].b: continue
        from copy import deepcopy
        trial=deepcopy(a)
        idx=trial.add('X',t,parents)
        if trial.warn:continue
        diff=[i for i in trial.targets if not trial.R[i].zero()]
        assert len(diff)==4 and trial.R[idx].zero()
        return dict(parents=parents, t=t.dec(), m=(trial.w[idx]*L).dec(), targets=diff, peak=trial.peak()[1].dec())
    raise AssertionError

results['witness']=witness()
results['layer']=layer()
results['rules']=rules()
print(json.dumps(results, sort_keys=True, separators=(',',':')))
