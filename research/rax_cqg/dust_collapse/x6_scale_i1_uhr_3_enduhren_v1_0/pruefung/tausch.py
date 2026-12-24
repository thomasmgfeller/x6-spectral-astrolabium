# SPDX-License-Identifier: Apache-2.0
"""I1.19. Streng monotone Uhr trotz festem Mittel. Paarweise gleiches Zeitmultiset."""
import sys
from pathlib import Path
from math import lcm
if not __debug__: raise SystemExit("Ohne -O ausführen.")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'ref'))
from zusatz import (Q, S, H, TAU, GEW7, Z, INFO, N, FIDS, JIDS, MASS, UHR, OFFEN,
                    Poly, sym, sub, lo, hi, quelle, daten, ordnung, direkt,
                    start, eingang, zweig, normiere, transform, metriken, propose)
from basis import vorschlag, B

def mitte(h, x):
    """Nur zur Suche. Iterative Lösung der linearen Korrekturgleichung."""
    for _ in range(11):
        eq = normiere(h, x)
        D = [[p.get((j,), Q()) for j in range(len(x))] for p in eq]
        den = lcm(*(v.denominator for row in D for v in row))
        R = vorschlag([[int(v*den) for v in row] for row in D], den)
        u = [sum(-a*p.get((), Q()) for a,p in zip(row,eq,strict=True))/B for row in R]
        if max(map(abs,u)) < Q("1e-60"): return x
        x = [a+Q(round(v*10**85),10**85) for a,v in zip(x,u,strict=True)]
    raise AssertionError("Kein Mittelpunkt")

def stamm():
    assert N == 26 and INFO == ('L',1941,0,1,2049) and S == 2**21 and H == Q(1,2**20)
    _,P,_,_ = daten(N)
    G = {(i,j) for j in range(25) for i in P[j]}
    E = ordnung(G,P,tuple(p+(23,24) for p in ((),(11,),(13,),(11,13))))
    assert {i for i,j in E if j == 3} == {0,1,2}
    assert all((2,j) in E for j in range(25,29))
    t = [Poly(),Poly(1),Poly(2+Q(32,S))]+[None]*22
    w = [Poly(Q(1,8))]*4+[None]*21+[Poly(H/4)]*4
    w[7] = Poly(GEW7)
    for i in Z:
        t[i],w[i] = Poly(TAU[i]+quelle(i,Q(1941),Q())/(2*S)), Poly()
    assert UHR[0] == 3 and UHR[-2:] == [25,26] and len(UHR) == 20 and len(MASS) == 16
    for i,j in enumerate(UHR[:-2]): t[j] = sym(i)
    for i,j in enumerate(MASS,18): w[j] = sym(i)
    return E,t,w

def aufbau(T, amplitude):
    E,t,w = stamm()
    b,d,v = sym(68),sym(69),amplitude*sym(-1)
    eq,parts = [],[]
    # b und d werden gemeinsam mit 2 x 34 inneren Feldern bestimmt.
    for sign in (1,-1):
        ends = [T+b+sign*d,T-b+sign*v,T-b-sign*v,T+b-sign*d]
        L = {} if sign == 1 else {i:sym(i+34) for i in range(34)}
        ts,ws = ([sub(p,L) for p in vec] for vec in (t+ends,w))
        g,c = direkt(E,ts,ws)
        assert len(g) == len(FIDS)+len(JIDS) == 35 and set(c) == E
        assert sum(w[j]*ts[j] for j in range(25,29)) == Poly(H*T)
        eq.extend(g)
        parts.append((ts,ws))
    A,C = parts
    assert A[0][:3] == C[0][:3] and A[1][:4] == C[1][:4]
    assert A[0][25:] == C[0][25:][::-1] and A[1][25:] == C[1][25:]
    assert {i for p in eq for k in p for i in k} == set(range(-1,70))
    x = start(c)
    return eq, 2*(x[:18]+x[20:])+[Q(),Q()],parts,c

def felder(c,t,w,r,unter,ober):
    assert all(w[j] == Poly() for j in Z)
    assert all(Q('1e-8') < lo(p,r) <= hi(p,r) < 1 for j,p in enumerate(w) if j not in Z)
    d = [w[j] if j in OFFEN else Poly(1) for j in range(len(t))]
    assert min(lo(t[j]*d[i]-t[i]*d[j],r) for i,j in c) > Q('1e-6')
    assert all(lo(zweig(j)*sum(a*(t[j]-t[i]) for i,a in eingang(c,j).items()),r)>0
               for j in FIDS)
    assert -32 < lo(S*(t[3]-Q(19,6)),r) <= hi(S*(t[3]-Q(19,6)),r) < 34
    assert all(unter < lo(p,r) <= hi(p,r) < ober for p in t[25:])

def intervall(p,r,n):
    f = 10**n
    return [int(lo(p,r)*f//1),int(-((-hi(p,r)*f)//1))]

def pruefe(T,amp,unter,ober,k,rr):
    h,x,teile,c = aufbau(T,amp)
    h0 = [Poly({a:v for a,v in p.items() if -1 not in a}) for p in h]
    x = mitte(h0,x)
    U = transform(normiere(h,x))
    y = [Poly(v)+p.get((-1,),0)*sym(-1) for v,p in zip(x,U,strict=True)]
    F = transform(normiere(h,y))
    r = propose(F)
    m,q = metriken(F,r)
    assert min(r)>0 and max(r)<Q('2e-9') and m<Q('.801') and q<Q('.41')
    assert max(r[0],r[34])<rr
    # Alle Polynomgrade <= 2. Im Parameter ist die Norm der Ableitung <= 2 m.
    # Daher ist der Fehler der affinen Näherung in Koordinate i Lipschitz
    # mit Konstante <= 2 m r_i/(1-q) < 3 r_i.
    assert all(len(key)<=2 for row in F for key in row)
    assert 2*m < 3*(1-q)
    assert y[0][(-1,)]+3*r[0]<-k and y[34][(-1,)]-3*r[34]>k
    L = {i:p+sym(i) for i,p in enumerate(y)}
    A,C = [tuple([sub(p,L) for p in vec] for vec in pair) for pair in teile]
    for t,w in (A,C): felder(c,t,w,r,unter,ober)
    assert A[0][25:] == C[0][25:][::-1]
    # Bei u=0 ist die Verschiebung unter Austausch invariant, d wechselt
    # sein Vorzeichen. Mit paarweise identischen Zentren und Radien folgt
    # die exakte Gleichheit aus Eindeutigkeit in der Box.
    assert x[:34]==x[34:68] and x[69]==0 and r[:34]==r[34:68]
    assert all(sub(h[i],{-1:0,69:-sym(69),**{j:sym(j+34) for j in range(34)}})
                ==sub(h[i+35],{-1:0}) for i in range(35))
    print('PASS | Tausch bei u=0 erhaelt die Box und vertauscht die Gleichungen.')
    print('PASS | 70 Zeilen | T =',T,'| Amplitude',amp,'| Enduhren strikt in',unter,ober)
    print('Steigung je Richtung strikt >',k,'| Radius t3 <',rr,'| m < .801, q < .41')
    for i in (0,34,68,69):
        print('Zentrum und Steigung x 10^24',i, *(int(y[i].get(key,0)*10**24//1) for key in ((),(-1,))))
    def at(p): return sub(p,{-1:Q(1)})
    for label,p in zip(('t3(P)','t3(Q)','Abstand','T0','T1','T2','T3'),
                        [A[0][3],C[0][3],C[0][3]-A[0][3],*A[0][25:]],strict=True):
        print('u=1',label,'x 10^22',*intervall(at(p),r,22))
    assert lo(at(C[0][3]-A[0][3]),r)>2*k

if __name__=='__main__':
    pruefe(Q('8.41010984'),Q('.009'),8,9,Q('8.46e-12'),Q('3e-21'))
    pruefe(Q('8.41010983967644'),Q('.000009'),Q('8.409'),Q('8.411'),Q('8.46e-15'),Q('3e-26'))
