"""Endlicher radialer Einstein-Staub-Träger mit konservativen Materialzellen."""
from fractions import Fraction as F
from itertools import pairwise
from math import sqrt


def shell_number(left, right, amplitude, shape):
    """Positive Boole-Integration des quartischen Integranden."""
    width = right-left
    points = [left + width*F(i,4) for i in range(5)]
    def integrand(r):
        return amplitude*(1-shape*r*r/100)*r*r/1000
    return width*sum(w*integrand(r) for w,r in zip((7,32,12,32,7),points))/90


def gravity_increment(left, right, amplitude, shape):
    """Einstein-Bedingung aus lokalem Stress, ohne Zugriff auf Transportgewichte."""
    mu = F(3,4)
    b, a = min(right,F(10)), min(left,F(10))
    return 2*mu*amplitude*((b**3-a**3)/3-shape*(b**5-a**5)/500)/1000


def radius_bin(r, X, tau):
    """Rundungsvorschlag mit exakter rationaler Verifikation beider Schwellen."""
    scale = 2**34
    def at_least(i):
        s = F(i,scale)
        a = r**3-s**3-F(9,4)*tau*tau*X
        return a>=0 and a*a >= 9*tau*tau*X*s**3
    estimate = max(0, int(scale*(float(r)**1.5-1.5*float(tau)*sqrt(float(X)))**(2/3)))
    while not at_least(estimate):
        estimate -= 1
    while at_least(estimate+1):
        estimate += 1
    assert at_least(estimate) and not at_least(estimate+1)
    return estimate


def history(n, amplitude, shape):
    assert n in (16,32) and 0<=amplitude<=4 and 0<=shape<=F(1,2)
    bounds = [F(10*i,n) for i in range(n+1)]
    tracks = [((a+b)/2,'dust',shell_number(a,b,amplitude,shape)) for a,b in pairwise(bounds)]
    tracks.append((F(10),'edge',F(0)))
    for i in range(1,13):
        r = 10+F(i,2)
        tracks.append((r,'probe' if r in (12,16) else 'vacuum',F(0)))
    # R' <= (1-3 sqrt(X/r^3)/2)^(-1/3) < 4/3 for 0 <= tau <= 1.
    max_ratio = 2*F(3,4)*amplitude/3000
    assert F(9,4)*max_ratio < (1-F(3,4)**3)**2
    assert F(4,3)*max(b[0]-a[0] for a,b in pairwise(tracks)) < F(7,8)
    events=[]; edges=[]; cells=[]; stations=[]
    previous=F(0); X=F(0)
    def event(i,k):
        return f'e{i*9+k:04}'
    for i,(r,role,number) in enumerate(tracks):
        X += gravity_increment(previous,r,amplitude,shape)
        previous = r
        readings=[]
        for k in range(9):
            radius = radius_bin(r,X,F(k,8))
            events.append({'id':event(i,k),'tick':k,'track':i,'radius_tick':radius})
            readings.append(radius)
            if k<8:
                edges.append([event(i,k),event(i,k+1)])
            if i and k<2:
                edges.extend([[event(i-1,k),event(i,k+7)],[event(i,k),event(i-1,k+7)]])
        if role=='dust':
            scaled=number*2**36
            ticks=scaled.numerator//scaled.denominator
            cells.append({'events':[event(i,k) for k in range(9)],'charge_ticks':[ticks]*8})
        if role=='probe':
            assert r>=12 and F(readings[-1],2**34)>10 and F(readings[-1],2**34)>X
            stations.append({'events':[event(i,k) for k in (3,4,5)]})
    surface=[event(n,k) for k in range(9)] if amplitude else []
    by_id={e['id']:e for e in events}
    assert all(by_id[a]['tick']<by_id[b]['tick'] for a,b in edges)
    assert all(by_id[event(i,k)]['radius_tick']<by_id[event(i+1,k)]['radius_tick']
               for i in range(len(tracks)-1) for k in range(9))
    return {'model':'finite radial Einstein-dust reference v1','shells':n,'proper_tick':'1/8',
            'charge_tick':'1/68719476736','radius_tick':'1/17179869184','events':events,
            'causal_edges':edges,'material_cells':cells,'outer_material_boundary':surface,
            'vacuum_probes':stations}
