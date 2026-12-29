# SPDX-License-Identifier: Apache-2.0
"""N639–648. Two prepared activations and a mismatched control."""
from pathlib import Path
import sys, json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import Order, D, iv, Q, A, B, L, C, ell, v, r, q

k = 10**6
x = (r - 9*q + 32*ell - 16*v)*Q(1,8)
m = A + 2*B(x)
dV = m**2*Q(1,4) - L**2/256

def dot(a, b):
    return sum(y*z for y,z in zip(a,b,strict=True))

def diff(a, b):
    return [y-z for y,z in zip(a,b,strict=True)]

def small(z):
    return z.zero() and z.mag() < D//10**10

def trial(pairs):
    g = Order()
    g.stem(6)
    g.stem(6)
    g.check()
    S0 = g.S
    t = g.t+[x,x]
    rows = []
    vectors = []
    for j in range(3):
        if j:
            a,b = pairs[j-1]
            g.add('X',x,[g.pins[0][a],g.pins[1][b]],bridge=True)
        g.check()
        assert all(small(z) for z in g.R[198:])
        assert all(z.mag()<25000*D for z in g.R)
        assert all(max(anc)<198 for anc in g.past[198:])
        neg = [0]*200
        for l,anc in enumerate(g.past):
            for i in anc:
                n = sum(i in g.past[u] for u in anc)
                if n<4 and C[n]<0:
                    neg[l] -= C[n]
                    neg[i] -= C[n]
        assert 2*L*max(neg)<k
        F = g.R+[iv(0)]*(2-j)
        vectors.append(F)
        U = dot(F,F)*Q(1,2*k)
        V = -(g.S-S0)*(L**2/4096)
        assert small(V-dV*j)
        rows.append(dict(j=j,U=U.dec(),V=V.dec(),peak=g.peak()[1].dec(),
                         negative_degree=max(neg),F=[z.dec() for z in F]))
    F0,F1,F2 = vectors
    b1,b2 = diff(F1,F0),diff(F2,F1)
    alpha = dV+dot(F0,b1)*Q(1,k)
    beta = dot(b1,b1)*Q(1,2*k)
    gamma = dot(b1,b2)*Q(1,k)
    assert small(dV+dot(F0,b2)*Q(1,k)-alpha)
    assert small(dot(b2,b2)*Q(1,2*k)-beta)
    common = sum(i==j for i,j in zip(*pairs))
    assert small(gamma-common*beta)
    assert beta.a>0 and (alpha+4*beta).b<0
    steps = []
    for i,b in enumerate((b1,b2)):
        assert sum(not z.zero() for z in b)==12
        for n in range(11):
            h0=Q(n,10)
            h=h0**3*(10-15*h0+6*h0**2)
            hp=30*h0**2*(1-h0)**2
            F = [y+h*z for y,z in zip(vectors[i],b)]
            offsets = [y-z*Q(1,k) for y,z in zip(t,F)]
            spring = diff(t,offsets)
            assert all(small(k*y-z) for y,z in zip(spring,F))
            assert small(sum(spring)*k)
            U = dot(spring,spring)*Q(k,2)
            V = dV*(i+h)
            T = 1-i*(alpha+beta)-(alpha+i*gamma)*h-beta*h*h
            assert T.a>=D and small(T+V+U-dot(F0,F0)*Q(1,2*k)-1)
            acc = -hp*(alpha+i*gamma+2*beta*h)
            assert small(acc+hp*(dV+dot(spring,b)))
            steps.append(dict(s=str(i+h0),h=str(h),U=U.dec(),V=V.dec(),
                              T=T.dec(),acc=acc.dec()))
    return dict(pairs=pairs,states=rows,alpha=alpha.dec(),beta=beta.dec(),
                gamma=gamma.dec(),steps=steps),b2

if __name__=='__main__':
    data = {}
    loads = []
    for key,pair in [('disjoint',(2,2)),('one',(1,2)),('both',(1,1))]:
        data[key],b=trial(((1,1),pair))
        loads.append(b)
    errors=[]
    for b in loads:
        e = diff(b,loads[0])
        errors.append(dict(peak=iv(Q(max(z.mag() for z in e),D)).dec(6),
                           changed=sum(not z.zero() for z in e)))
    assert [a['changed'] for a in errors]==[0,12,24]
    # No contacts, ramp hardware deactivated, same prepared spring field.
    F0=data["disjoint"]["states"][0]
    data["no_contact"]=dict(T=1,U=F0["U"],V=0,acc=0,translation_impulse=0)
    # Shifting one activated column by +700 blocks even the first crossing.
    assert Q(data["disjoint"]["steps"][10]["T"])<700
    data['mismatch']=errors
    data['dV']=dV.dec()
    print(json.dumps(data,sort_keys=True,indent=2))
