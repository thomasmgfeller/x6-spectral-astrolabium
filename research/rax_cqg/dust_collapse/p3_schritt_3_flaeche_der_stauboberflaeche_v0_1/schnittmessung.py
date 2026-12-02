"""Zweite Auslese am selben Staubschnitt aus sechs räumlichen Sehnenquadraten."""
from itertools import combinations,permutations
from decimal import ROUND_FLOOR
from intervall import I,iv
from kontrollen import T_STAR,radius,band

PAARE=tuple(combinations(range(4),2))

def det(g):
    return (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1])
            -g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])
            +g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))


def flaeche(l):
    if set(l)!=set(PAARE) or any(x.lo<=0 for x in l.values()):
        return None
    def length(i,j):return iv(0) if i==j else l[tuple(sorted((i,j)))]
    d=[length(0,i)/2 for i in (1,2,3)]
    g=[[(length(0,i)+length(0,j)-length(i,j))/2 for j in (1,2,3)] for i in (1,2,3)]
    delta=det(g)
    if (g[0][0]*g[1][1]-g[0][1]**2).lo<=0 or delta.lo<=0:return None
    r2=iv(0)
    for col in range(3):
        replaced=[[d[i] if j==col else g[i][j] for j in range(3)] for i in range(3)]
        r2+=d[col]*det(replaced)/delta
    if r2.lo<=0:return None
    return r2.sqrt(),4*r2


def geraet(r,coplanar=False):
    n=[(3,0,0),(0,3,0),(0,0,3),(-2,-2,-1)]
    if coplanar:n=[(3,0,0),(0,3,0),(-3,0,0),(0,-3,0)]
    assert all(sum(x*x for x in v)==9 for v in n)
    out={}
    tick=iv(1)/4096
    for i,j in PAARE:
        exact=r**2*sum((a-b)**2 for a,b in zip(n[i],n[j]))/9
        idx=exact/tick+iv('0.5')
        a=idx.lo.to_integral_value(rounding=ROUND_FLOOR)
        assert a==idx.hi.to_integral_value(rounding=ROUND_FLOOR)
        out[i,j]=tick*(iv(a)+iv(('-0.5','0.5')))
        assert out[i,j].umfasst(exact)
    return out


def kontrollieren(optik):
    result={}
    for m in ('0.25','1','4'):
        for epoch,t in [('halb',T_STAR/2),('stern',T_STAR)]:
            r=radius(iv(m),t,10)
            measurements=geraet(r)
            rr,aa=flaeche(measurements)
            assert rr.umfasst(r) and aa.umfasst(4*r**2)
            assert band(rr,r,'0.95','1.05')=='PASS'
            area_opt=iv(optik['nah/'+m+'/'+epoch]['Profile']['standard']['Auslese']['A_durch_pi'])
            assert area_opt.trifft(aa)
            result[m+'/'+epoch]=dict(R=rr.bericht(),A_durch_pi=aa.bericht(),
               sechs_Sehnenquadrate={f'{i}-{j}':v.bericht(16) for (i,j),v in measurements.items()})
            for perm in permutations(range(4)):
                ren={tuple(sorted((perm[i],perm[j]))):v for (i,j),v in measurements.items()}
                assert flaeche(ren)[0].umfasst(r)
    assert flaeche(geraet(r,coplanar=True)) is None
    small=radius(iv(1),T_STAR,8)
    small_area=flaeche(geraet(small))[1]
    optics=iv(optik['nah/1/stern']['Profile']['standard']['Auslese']['A_durch_pi'])
    assert small_area.hi<optics.lo
    return dict(Messungen=result,koplanare_Kontrolle='OFFEN',
                falscher_Reflektor=dict(Materieflaeche_durch_pi=small_area.bericht(),
                                       optische_Flaeche_durch_pi=optics.bericht(), disjunkt=True))
