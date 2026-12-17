# SPDX-License-Identifier: Apache-2.0
"""Rationale Koeffizientenkontrollen zum globalen Ausschluss in Nachweis.md."""
import sys, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "basis" / "old"))
from modell import Q, Model, K, Z, TAU

def sign_on_ray(T, constant, squares, sign):
    """P(T+r) = c0 + c1*r + c2*r². Für alle r>=0 ergibt sich das Zeichen."""
    c0 = constant + sum(c*(T-a)**2 for c,a in squares)
    c1 = sum(2*c*(T-a) for c,a in squares)
    c2 = sum(c for c,a in squares)
    assert sign*c0>0 and sign*c1>=0 and sign*c2>=0
    return [str(a) for a in (c0,c1,c2)]

def check(n):
    q = Model(n)
    E = set(q.E)
    a = Q(2)+Q(32,K)
    assert K==2**21
    x = list(map(Q,q.seed()))
    assert x[:3]==[0,1,a] and x[n+3]==Q(1,8)
    assert all(i not in q.idx for i in (0,1,2,n+3))
    assert 3 in q.idx and (2,3) in E
    def incoming(j):
        return {i:c for i,k,c in q.r if k==j and c}
    def outgoing(i):
        return {j:c for k,j,c in q.r if k==i and c}
    side = tuple(range(23,n-1))
    assert side==((23,) if n==25 else (23,24))
    assert incoming(3)=={0:16,1:-9,2:1}
    assert outgoing(3)=={4:1,5:1,6:1,11:16,13:-8,**{j:-8 for j in side}}
    for j in (4,5,6):
        assert incoming(j)=={0:-8,1:16,2:-9,3:1}
    assert incoming(11)=={2:-8,3:16,4:1,5:1}
    assert incoming(13)=={3:-8,4:1,5:1,6:1}
    assert incoming(19)=={1:-8,2:16,15:-9,16:1}
    for j in side:
        C = incoming(j)
        assert all(C[i]==16 for i in (16,17,20))
        assert sum(c for c in C.values() if c<0)==-34
        assert all(i==22 or (2,i) in E for i,c in C.items() if c<0)
    assert (16,19) in E and (15,19) in E
    for j in (4,5,6,11,13,19,*side):
        assert n+j in q.idx and j not in (8,9,10,n-1)
        assert all((i,j) in E for i in incoming(j))
    assert Z==(15,17,20,22)
    tz = dict(zip(Z,TAU))
    assert tz[22]-5*Q("1e-7")/K>2
    assert tz[15]+5*Q("1e-7")/K<Q("3.001")
    assert max(tz[17],tz[20])+5*Q("1e-7")/K<5

    # B(t)-A(t)t = 35-9a²-t²-(32-18a)t ist ab 4 strikt negativ.
    def A(t): return 32-18*a+2*t
    def B(t): return 35-9*a*a+t*t
    assert B(2)>0 and B(4)-4*A(4)<0 and -8-(32-18*a)<0
    rays = {
        "11": sign_on_ray(9,19,[(-8,2),(16,4)],1),
        "13": sign_on_ray(9,19,[(-8,4),(3,2)],-1),
        "19": sign_on_ray(5,19,[(-8,1),(16,2),(-9,Q("3.001")),(1,5)],-1),
        "side": sign_on_ray(21,19,[(48,5),(-34,2)],1)
    }
    # K(t3-19/6) aus F3. Eingehender Term -t3-(9-a)/8.
    assert 0<2+(9-a)/8<4+(9-a)/8<5
    assert max(abs(w-2048)+Q(1,128) for w in (2042,2054))<7
    lo = -7-5-8*(9-2)-8*len(side)*(21-2)
    hi = 7+19*(9-2)
    assert -372<=lo<hi==140
    l,r = Q(19,6)-Q(372,K), Q(19,6)+Q(140,K)
    # A>0 und B/A > t auf [l,r], also f' = -2(f-t)/A < 0.
    assert A(l)>0 and B(l)>A(r)*r
    L,U = Q("3.869227"), Q("3.869375")
    assert L<B(r)/A(r)<B(l)/A(l)<U
    assert U-L==Q("0.000148") and 422*(U-L)<Q(1,16)
    slo,shi = 2*(L-r)/A(r), 2*(U-l)/A(l)
    assert Q(".602")<slo<shi<Q(".603")
    assert Q("1.659")<1/shi<1/slo<Q("1.661")
    return dict(side=side, polynomials=rays, K_times_t3_shift_open=[lo,hi],
                t4_open=["3.869227","3.869375"], pair_width_lt="0.000148",
                dt4_dt3_open=["-0.603","-0.602"], dt3_dt4_open=["-1.661","-1.659"])

def run():
    if not __debug__:
        raise RuntimeError("Ohne Optimierung ausführen")
    return {f"N{n}":check(n) for n in (25,26)}

if __name__=="__main__":
    text=json.dumps(run(),sort_keys=True,indent=2,ensure_ascii=False)+"\n"
    target=HERE/"grenze.json"
    if "--generate" in sys.argv:
        target.write_bytes(text.encode("utf-8"))
    else:
        assert target.read_bytes()==text.encode("utf-8")
    print("PASS N25/N26 | freie Gewichtszeilen, globale Schranke und Ableitungen")
