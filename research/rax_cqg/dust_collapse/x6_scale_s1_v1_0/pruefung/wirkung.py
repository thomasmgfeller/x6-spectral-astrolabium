# SPDX-License-Identifier: Apache-2.0
"""S1 • dimensionslose Wirkung 19 S / S_* auf transitiven Ordnungen.
Die Hilfsvariablen pi sind unabhängig von der äusseren Vorgabe p.
Kein Strukturgesetz für die sechs Markierungen wird angenommen.
"""
from fractions import Fraction as Q

s = 2**21
eps = Q(1,10**11)
Z = (15,17,20,22)
marks = {(i,j):-eps for i,j in ((15,16),(16,18),(17,18),(18,7))}
marks.update({(22,7):-Q(89,8),(22,21):Q(19969,256)})

def kernels(nodes,relation,defects=None):
    """b steuert den geometrischen Teil und das optionale Skalarfeld.
    c steuert die Staubwirkung. Der Aufrufer liefert die Markierungen.
    """
    V=set(nodes)
    E=set(relation)
    if defects is None: defects={}
    assert set(defects)<=E and all(i in V and j in V and i!=j for i,j in E)
    past={j:set() for j in V}
    future={i:set() for i in V}
    for i,j in E:
        past[j].add(i)
        future[i].add(j)
    assert all(past[i]<=past[j] for i,j in E)
    counts={e:len(future[e[0]]&past[e[1]]) for e in E}
    b={e:(1,-9,16,-8,0)[min(r,4)] for e,r in counts.items()}
    c={e:u+defects.get(e,0) for e,u in b.items()}
    return b,c,counts

def dust(t,w,c):
    # Der Aufrufer gibt die tatsächlichen Vektoren für alle Knoten an.
    return -Q(19,2)*sum(w.values())-Q(1,2)*sum(
        w[j]*a*(t[j]-t[i])**2 for (i,j),a in c.items())

def scalar(phi,v,b,a0,mu2):
    # S_phi in physikalischen Einheiten mit konstantem mu^2.
    return -Q(1,2)*mu2*sum(v[j]*phi[j]**2 for j in v)-Q(1,4)*a0*sum(
        v[j]*a*(phi[j]-phi[i])**2 for (i,j),a in b.items())

def actuator(t,W):
    return -Q(s,2)*((t[3]-Q(19,6))**2+(t[7]-7)**2)+(W-2048)*t[3]

def mixed(t,pi,tau,K):
    return -sum(pi[i]*(t[i]-tau[i]) for i in Z)+Q(1,2*K)*(
        sum(pi[i]**2 for i in Z)+sum(pi[i] for i in Z)**2)

def action(t,w,pi,tau,W,K,b,c,g):
    """A7 mit Geometriekoeffizient g, ohne Skalaranregung."""
    return g*(len(t)-sum(b.values()))+dust(t,w,c)+actuator(t,W)+mixed(t,pi,tau,K)

def derivatives(t,w,pi,tau,W,K,c):
    """Volle Ableitung, auch in gesperrten Richtungen. Reihenfolge t, w, pi."""
    jt={i:0 for i in t}
    jw={i:-Q(19,2) for i in t}
    for (i,j),a in c.items():
        q=t[j]-t[i]
        z=a*w[j]*q
        jt[i]+=z
        jt[j]-=z
        jw[j]-=Q(1,2)*a*q**2
    jt[3]-=s*(t[3]-Q(19,6))-(W-2048)
    jt[7]-=s*(t[7]-7)
    for i in Z: jt[i]-=pi[i]
    jp={i:tau[i]-t[i]+Q(1,K)*(pi[i]+sum(pi[k] for k in Z)) for i in Z}
    return jt,jw,jp
