"""Rationale Seitenbits für Sphären mit unbekanntem Zentrum (0,0,-R)."""
from math import isqrt
from geometrie import EMPTY, I, Q, U, W, interp, norm2, square


def coefficients(p, t):
    c = (t-Q(1,2))/8
    return 2*(p[2]+c), norm2(p)-square(c)


def sign_bit(margin):
    if margin.l > 0:
        return 1
    if margin.h < 0:
        return 0
    return None


def constant_bit(p,t,r):
    assert r > (t.h-Q(1,2))/8
    slope, intercept = coefficients(p,t)
    bit = sign_bit(slope)
    return bit if bit == sign_bit(r*slope+intercept) else None


def event_readout(p,t,control):
    unchanged = control == 'gleiches_Seitenbit'
    r = 10 if unchanged else 5
    limit = 23 if unchanged else 22
    bits = [constant_bit(p[i],t[i],r) for i in range(limit)]
    assert bits == [int(i in EMPTY) for i in range(limit)]
    result = {'R_ab':r,'Ereignisbits_konstant':bits}
    if not unchanged:
        slope, intercept = coefficients(p[22],t[22])
        assert sign_bit(5*slope+intercept)==1 and sign_bit(6*slope+intercept)==0
        crossing = -intercept/slope
        assert 5 < crossing.l <= crossing.h < 6
        result.update({'Sonde_22_bei_5_und_6':[1,0],'Umschlagsradius':crossing.data()})
    return result


def hasse(rel):
    return sorted((i,j) for i,j in rel if not any(
        (i,k) in rel and (k,j) in rel for k in range(23)))


def link_vector(edges,p,t,when,r):
    bits = []
    for i,j in edges:
        if t[j].h <= when.l or when.h <= t[i].l:
            continue
        if not t[i].h < when.l <= when.h < t[j].l:
            return None
        pos = interp(p[i],p[j],t[i],t[j],when)
        bit = constant_bit(pos,when,r)
        if bit is None:
            return None
        bits.append([i,j,bit])
    return bits


def cover(lo,hi,reader):
    """Alle geschlossenen Teilintervalle auswerten, einschließlich beider Endpunkte."""
    todo = [(lo,hi)]
    value = None
    leaves = 0
    while todo:
        a,b = todo.pop()
        current = reader(I(a,b))
        if current is None:
            if b-a < Q(1,2**20):
                raise ArithmeticError('Teilintervall offen',a,b)
            mid = (a+b)/2
            todo.extend(((a,mid),(mid,b)))
            continue
        if value is None:
            value = current
        assert current == value
        leaves += 1
    return {'Wert':value,'Anzahl_Teilintervalle':leaves}


def band_time(u,t):
    a = I(max(t[i].l for i in (17,20)),max(t[i].h for i in (17,20)))
    b = I(min(t[i].l for i in (18,19)),min(t[i].h for i in (18,19)))
    assert a.h < b.l and 0 <= u.l <= u.h <= 1
    return I((1-u.l)*a.l+u.l*b.l,(1-u.h)*a.h+u.h*b.h)


def radial_distinctions(p,t):
    """Das normierte Radialquadrat ist 1+s*G(s) mit s=1/R."""
    ids = [i for i in range(23) if i not in EMPTY]
    coeff = {i:coefficients(p[i],t[i]) for i in ids}
    def rank(s):
        values = {}
        for i in ids:
            slope,intercept = coeff[i]
            c = (t[i]-Q(1,2))/8
            values[i] = (slope+s*intercept)/square(1-c*s)
        order = sorted(ids,key=lambda i:values[i].l)
        if any(values[i].h >= values[j].l for i,j in zip(order,order[1:])):
            return None
        return order
    return cover(Q(0),Q(1,1024),rank)


def complete_controls(p,t,old,new):
    r = 1024
    edges = {'N22':hasse(old),'N23':hasse(new)}
    assert [len(v) for v in edges.values()] == [32,35]
    result = {}
    for name,links in edges.items():
        cuts = {str(Q(n,64)):link_vector(links,p,t,I(Q(n,64)),r) for n in range(30,35)}
        assert all(v for v in cuts.values())
        band = cover(*U,lambda u:link_vector(links,p,t,band_time(u,t),r))
        assert band['Wert']
        result[name] = {'absolute_Schnitte':cuts,'relatives_Band':band,
                        'Hasse_Links_gesamt':len(links)}
    def rays(when):
        bits = [constant_bit(interp(p[i],p[11],t[i],t[11],when),when,r) for i in (3,4,5)]
        return None if None in bits else bits
    assert t[11].h < W[0]
    ray = cover(*W,rays)
    assert ray['Wert'] == [0,0,0]
    delays = [link_vector([(i,21)],p,t,t[i]+Q(7,1024),r) for i in (17,20)]
    assert all(v and len(v)==1 for v in delays)
    result.update({'R_ab':r,'Strahlen_3_4_5_ueber_11':ray,
                   'Startregel_7_1024':delays,
                   'Rangfolge_der_19_positiven_Radialquadrate':radial_distinctions(p,t)})
    return result


def centre_control(p,t):
    """Zentrumsinformation als zusätzlich vorgegebene Kontrolle. Nur 22 alte Marken."""
    radius_grid = 10**12
    thresholds = []
    for q,when in zip(p[:22],t[:22],strict=True):
        # Abstand zum angegebenen Zentrum C0=(0,0,-10).
        dist2 = norm2([q[0],q[1],q[2]+10])
        lo = Q(isqrt(int(dist2.l*radius_grid**2)),radius_grid)
        hi = Q(isqrt(int(dist2.h*radius_grid**2))+1,radius_grid)
        assert lo*lo <= dist2.l and dist2.h < hi*hi
        thresholds.append(I(lo,hi)+(when-Q(1,2))/8)
    lower,inside = max((value.l,i) for i,value in enumerate(thresholds) if i not in EMPTY)
    upper,outside = min((value.h,i) for i,value in enumerate(thresholds) if i in EMPTY)
    assert Q('9.99999') < lower < 10 < upper < Q('10.00068')
    delta = Q(9,20)
    lo,hi = lower-delta,upper+delta
    risk = (hi-lo)/(hi+lo)
    # Gegenrechnung für den harmonischen Mittelpunkt und beide Extremwerte.
    estimate = 2*lo*hi/(lo+hi)
    assert (estimate-lo)/lo == (hi-estimate)/hi == risk < Q('0.0451')
    return {'Zentrum':[0,0,-10],'Innenmarke':inside,'Aussenmarke':outside,
            'Radiusintervall_bei_exaktem_Zentrum':[str(lower),str(upper)],
            'Zentrumsfehler_euklidisch_hoechstens':str(delta),
            'Radiusintervall_mit_Zentrumsfehler':[str(lo),str(hi)],
            'Schaetzer':str(estimate),'relativer_Maximalfehler_hoechstens':str(risk)}
