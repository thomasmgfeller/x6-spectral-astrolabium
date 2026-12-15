# SPDX-License-Identifier: Apache-2.0
"""Übersetze die gekoppelten Gleichungen der beiden gerundeten Zeugen in Ganzzahlarithmetik."""
from fractions import Fraction as Q

def source(data,r):
    s=r.Case(25).x[32];a=s.numerator
    D=3*10**40*a
    assert (D/s).denominator==1
    def exact(z):
        v=Q(z)*D
        assert v.denominator==1
        return int(v)
    buf=['''-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Int.Basic

/-!
# Gekoppelte Zeugen bei W = 2048

T, W, Q, A und C sind Zeiten, Gewichte, Feld, Stellervorgaben und
Kopplungen in Einheiten von 1/D. Alle Gleichungsreste stehen in
Einheiten von 1/(10 D³). Der Grenzwert beträgt 10⁻³⁰.
-/
namespace X6Dynamik.Zertifikat
set_option maxRecDepth 24000
set_option maxHeartbeats 6000000

def D : ℤ := '''+str(D)+'''
def unitS : ℤ := '''+str(int(D/s))+'''
def scale : ℤ := 10*D*D
def small (z : ℤ) : Bool := decide (z.natAbs * 10^30 < (scale*D).natAbs)
def flow (c w t u : ℤ) := 10*c*w*(u-t)
def sq (c t u : ℤ) := 5*c*(u-t)*(u-t)
def force (q e : ℤ) := 128*(q-e)*scale
def momentum (q p : ℤ) := 512*(q-p)*scale
def density (w : ℤ) := w*unitS/D-D
def loadW (q w : ℤ) := 128*(q-density w)*(10*D*unitS)
def clock (t u : ℤ) := 2097152*(t-u)*scale
''']
    for n in (25,26):
        q=r.Case(n)
        assert s==q.x[n+7]
        rec=data[str(n)]['fixed'];x=list(map(Q,rec['state']))
        v=[round(t*D)for t in x]
        v[n-1]=8*round(x[n-1]*D/8)
        for j in (8,9,10):v[n+j]=a*round(x[n+j]*D/a)
        tau=[round(t*D) for t in q.tau]
        y=[Q(t,D)for t in v]
        assert r.norm([i-j for i,j in zip(x,y,strict=True)])<=Q('1e-40')
        assert all((y[n+j]*D/s).denominator==1 for j in (8,9,10))
        assert all(abs(Q(v,D)-t)<=Q('1e-40')for v,t in zip(tau,q.tau,strict=True))
        tag='n'+str(n)+'_'
        def t(i):return tag+'t'+str(i)
        def w(i):return tag+'w'+str(i)
        def h(i):return tag+'q'+str(i)
        def f(i):return tag+'f'+str(i)
        def g(i):return tag+'g'+str(i)
        def P(i):return tag+'p'+str(i)
        def z(i):return tag+'z'+str(i)
        def add(n,e):buf.append(f'def {n} : ℤ := {e}')
        T=n-1
        a0,b0,c0=map(lambda u:exact(Q(u)),rec['prep'])
        for i in range(n):
            add(t(i),v[i]);add(w(i),v[n+i])
        add(h(7),a0)
        for j,i in enumerate((8,9,10,T)):
            add(h(i),v[2*n+j])
            pr=h(i-1)if i!=T else str(c0)
            add(P(i),f'momentum {h(i)} ({pr})')
            e=f'{t(i)}-{t(i-1)}-D' if i!=T else f'({t(T)}-{t(0)})/8-D'
            add(f(i),f'force {h(i)} ({e})')
            add(g(i),f'force {h(i)} (density {w(i)})'if i!=T else f'force {h(i)} 0')
        add(P(11),f'512*({b0})*scale')
        for i,v0 in zip(r.Z,tau,strict=True):add(z(i),f'{t(i)}-({v0})')
        add(tag+'total',' + '.join(z(i) for i in r.Z))
        def term(i,j):return f'flow ({exact(q.c[i,j])}) {w(j)} {t(i)} {t(j)}'
        eq=[]
        for i in range(3,n):
            name=tag+'J'+str(i)
            e='0'+''.join((' + ' if i==l else ' - ')+term(l,j)for (l,j),c in q.c.items()if c and i in (l,j))
            if i in r.Z:e+=f' - 2097152*(5*{z(i)}-{tag}total)*(2*D*D)'
            if i==3:e+=f' - clock {t(i)} (19*D/6)'
            if i==7:e+=f' - clock {t(i)} (7*D) - {f(8)}'
            if i in [8,9,10]:
                e+=' + '+f(i)
                if i!=10:e+=' - '+f(i+1)
            if i==T:e+=' + '+f(T)+'/8'
            add(name,e);eq.append(name)
        for i in q.F+[8,9,10]:
            name=tag+'A'+str(i)
            e='-(95*D*D*D)'+''.join(f' - sq ({exact(c)}) {t(l)} {t(j)}'for (l,j),c in q.c.items()if c and j==i)
            if i in [8,9,10]:e+=f' + loadW {h(i)} {w(i)}'
            add(name,e);eq.append(name)
        for i in (8,9,10,T):
            name=tag+'Q'+str(i)
            add(name,P(i)+(' - '+P(i+1)if i!=T else '')+' - '+f(i)+' - '+g(i));eq.append(name)
        assert len(eq)==len(set(eq))==2*n-9
        assert set(range(3,n))==set(q.U+q.B)&set(range(n))
        buf.append(f'def rows{n} : List ℤ := [\n  '+',\n  '.join(eq)+']\n')
        buf.append(f'theorem residual{n} : rows{n}.length = {len(eq)} ∧ rows{n}.all small = true := by decide +kernel\n')
    buf.append('end X6Dynamik.Zertifikat\n')
    return '\n'.join(buf)
