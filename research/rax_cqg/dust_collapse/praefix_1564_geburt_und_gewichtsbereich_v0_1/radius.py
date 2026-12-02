"""Exakter Bandtest auf der abgeschlossenen A/B-Linie für später gelieferte Randformen."""
from fractions import Fraction as F


def minimum(k):
    a,b,c=k
    kandidaten=[(F(0),a),(F(1),a+b+c)]
    if c>0:
        s=-b/(2*c)
        if 0<s<1:kandidaten.append((s,a+b*s+c*s*s))
    return min(kandidaten,key=lambda v:v[1])


def band(norm,wert,unten,oben):
    """Reelle quadratische Koeffizienten für q(s)*Gq(s) und q(s)*Xq(s), s in [0,1]."""
    norm=tuple(map(F,norm));wert=tuple(map(F,wert))
    lo,hi=map(F,(unten,oben))
    if len(norm)!=3 or len(wert)!=3 or hi<lo:raise ValueError('Ungültige Banddaten')
    if minimum(norm)[1]<=0:raise ValueError('Norm nicht durchweg positiv')
    links=minimum(tuple(w-lo*g for g,w in zip(norm,wert)))
    rechts=minimum(tuple(hi*g-w for g,w in zip(norm,wert)))
    return {'ueberall_im_Band':bool(min(links[1],rechts[1])>=0),
            'Minimum_unten':list(map(str,links)),'Minimum_oben':list(map(str,rechts))}


def pruefe(archiv):
    assert archiv['physical']['radius_M_1_4'] is None and archiv['physical']['radius_M_4'] is None
    ref=archiv['p3_reference_check']['reference']
    cases={}
    for row in archiv['logical_counterassignments']:
        massen={}
        for m,r in row['radii'].items():
            lo,hi=map(F,ref[m]['radius_bounds_exact'])
            # Dieselbe Referenzumschliessung, innen bzw. aussen gerundet.
            if F(19,20)*hi <= F(r) <= F(21,20)*lo:status='INNERHALB'
            elif F(r)<F(19,20)*lo or F(r)>F(21,20)*hi:status='AUSSERHALB'
            else:status='OFFEN'
            massen[m]=dict(Radius=r,Referenzband=status)
        cases[row['k']]=dict(Massen=massen,Kontrast=row['heavy_minus_light'])
    assert cases['0']['Massen']['1/4']['Referenzband']=='INNERHALB'
    assert cases['1/3']['Massen']['1/4']['Referenzband']=='AUSSERHALB'
    assert all(r['Massen']['4']['Referenzband']=='INNERHALB' for r in cases.values())
    norm=(1,-2,2) # Normquadrat von (1-s,s) bei Einheitsmetrik
    x=(1,F(-9,5),F(9,5)) # X = I + 1/10 in beiden Nebendiagonalen
    gut=band(norm,norm,F(19,20),F(21,20))
    schlecht=band(norm,x,F(19,20),F(21,20))
    assert gut['ueberall_im_Band'] and not schlecht['ueberall_im_Band']
    assert schlecht['Minimum_oben'][0]=='1/2' and schlecht['Minimum_oben'][1]=='-1/40'
    try:band((1,-4,4),x,0,2)
    except ValueError:pass
    else:raise AssertionError('Normnullrichtung nicht erkannt')
    return dict(logische_Ergaenzungen=cases,Kontrolle_identischer_Operator=gut,
                Kontrolle_Innenextremum=schlecht,physischer_Radiusbereich=None)
