# SPDX-License-Identifier: Apache-2.0
"""N669–678. Two mutually exclusive inputs to one prepared switch."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
if not __debug__:
    raise SystemExit("Ohne -O ausführen")
from kern import Order, D, iv, Q, A, B, L, C, ell, v, r, q

K = 10**6
x = (r-9*q+32*ell-16*v)*Q(1,8)
d = Q(1,10)
X5, Z = 202, 203
limit = 25000

def dot(y,z):
    return sum(i*j for i,j in zip(y,z,strict=True))

def sub(y,z):
    return [i-j for i,j in zip(y,z,strict=True)]

def close(y):
    return y.zero() and y.mag()<D//10**10

def potential(g):
    return -g.S*(L*L/4096)

def state(extra,reader):
    g = Order()
    g.stem(6)
    g.stem(6)
    g.check()
    fixed = g.R.copy()
    xs = []
    for j in [1,2,3,1]+[2]*extra:
        xs.append(g.add('X',x,[p[j] for p in g.pins],bridge=True))
    if reader:
        z = g.add('Z',x+d,[xs[i] for i in [0,1,3]+[4]*extra]+
                  [p[3] for p in g.pins],bridge=True)
        assert [i for i in xs if i in g.past[z]]==[i for i in xs if i!=xs[2]]
    g.check()
    assert all(g.R[i] is fixed[i] for i in g.held+g.targets+[98,197])
    neg = [0]*len(g.R)
    for j,past in enumerate(g.past):
        for i in past:
            n = sum(i in g.past[k] for k in past)
            if n<4 and C[n]<0:
                neg[i]-=C[n]
                neg[j]-=C[n]
    F = g.R.copy()
    if not extra:
        F.insert(X5,iv(0))
    if not reader:
        F.append(iv(0))
    assert len(F)==204 and close(sum(F)) and 2*L*max(neg)<K
    assert all(f.mag()<limit*D for f in F)
    assert g.peak()[1].dec(6)=='22324.012998'
    assert close(F[200])
    if reader:
        assert all(close(F[i]-d*g.w[z]*L) for i in xs if i!=200)
        assert F[Z].b<0 if extra else F[Z].a>0
    else:
        assert all(close(f) for f in F[198:])
    return F,potential(g),dict(U=(dot(F,F)*Q(1,2*K)).dec(),peak=g.peak()[1].dec(),
        neg=max(neg),F=[f.dec() for f in F],t=[t.dec() for t in g.t[:202]+[x,x+d]])

def formula(extra):
    a,b,c = 3+extra,iv(0),iv(A)
    for n in [2,1+extra,0]*2:
        for j,t in enumerate([r,q,ell,ell,v,v]):
            h = n+[0,1,2,2,3,3][j]
            if h<4:
                a+=C[h]
                b+=C[h]*(x-t)
                c+=C[h]*(x-t)**2
    assert (a==52 and b.a>0) if extra else (a==17 and b.b<0)
    m = a*d*d+2*b*d+c
    assert m.inside(0,L)
    assert (b+a*Q(1,20)).a>0 if extra else (b+a*Q(1,20)).b<0
    if extra:
        for e in (Q(1,20),Q(3,20)):
            assert (a*e*e+2*b*e+c).inside(0,L)
    else:
        assert (b+a*Q(3,20)).b<0 and (c-b*b*Q(1,a)).a>0 and c.b<L*D
    return m,-m*(a*d+b),dict(a=a,b=b.dec(),c=c.dec(),mass=m.dec(),
                              stationary=(-b*Q(1,a)).dec())

def run():
    stages = {'base':state(0,0),'BB':state(1,0),'Z0':state(0,1),'Z1':state(1,1)}
    f0,v0,_ = stages['base']
    u0 = dot(f0,f0)*Q(1,2*K)
    data = {'states':{s:st[2] for s,st in stages.items()}}
    increments = []
    for e in (0,1):
        m,R,report = formula(e)
        t0 = iv(1)
        previous = 'base'
        rows = []
        for cur in (['BB'] if e else [])+['Z'+str(e)]:
            f,v,_ = stages[previous]
            ff,vv,_ = stages[cur]
            z = sub(ff,f)
            dv = vv-v
            if cur=='BB':
                mass = A+2*B(x)
            else:
                mass = m
                assert close(ff[Z]-R)
                increments.append(z)
            assert close(dv-(mass**2*Q(1,4)-L*L/256))
            alpha = dv+dot(f,z)*Q(1,K)
            beta = dot(z,z)*Q(1,2*K)
            cost = alpha+beta
            t1 = t0-cost
            assert beta.a>0 and t1.a>D
            assert (alpha+2*beta).b<0 if cur!='Z1' else alpha.a>0 and cost.a>D
            assert max(abs(alpha.a),abs((alpha+2*beta).b))*15<8*limit*D
            probes = []
            for i in range(11):
                w = Q(i,10)
                h = w**3*(10-15*w+6*w*w)
                hp = 30*w*w*(1-w)**2
                spring = [(y+h*u)*Q(1,K) for y,u in zip(f,z,strict=True)]
                U = dot(spring,spring)*Q(K,2)
                T = t0-alpha*h-beta*h*h
                V = v-v0+h*dv
                acc = -hp*(alpha+2*h*beta)
                assert close(K*sum(spring)) and close(U+T+V-u0-1)
                assert close(acc+hp*(dv+dot(spring,z))) and T.a>=D
                probes.append([str(w),U.dec(),V.dec(),T.dec(),acc.dec()])
            rows.append(dict(step=cur,dV=dv.dec(),alpha=alpha.dec(),beta=beta.dec(),
                             cost=cost.dec(),T_out=t1.dec(),probes=probes))
            previous,t0 = cur,t1
        assert t0.inside(300,900)
        assert 2*t0.b < 35**2*D if e else 2*t0.a > 39**2*D
        report.update(rows=rows)
        data[str(e)] = report
    mismatch = sub(*increments)
    assert close(mismatch[Z]-stages['Z0'][0][Z]+stages['Z1'][0][Z])
    assert sum(not i.zero() for i in mismatch)==29
    assert mismatch[Z].inside(2109,2110) and max(i.mag() for i in mismatch)==mismatch[Z].mag()
    data['wrong_Z_support'] = dict(residue=mismatch[Z].dec(),
        changed=sum(not i.zero() for i in mismatch),
        peak=iv(Q(max(i.mag() for i in mismatch),D)).dec())
    return data

if __name__=='__main__':
    result = json.dumps(run(),sort_keys=True,ensure_ascii=False,indent=1)+'\n'
    Path('mechanik.json').write_bytes(result.encode('utf-8'))
