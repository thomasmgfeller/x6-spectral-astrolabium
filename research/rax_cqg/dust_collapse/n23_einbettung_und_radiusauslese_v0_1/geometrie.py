"""Exakte Kegel- und Dreieckstests für geschlossene Uhrboxen."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from brueche import I

SIDES=('heavy','light')
W=(Q(15,32),Q(17,32))
U=(Q(5,16),Q(3,8))
COLLAR=(0,1,2,3,7,8,9,10)
EMPTY=(15,17,20,22)

def square(x):
    lo=min(x.l*x.l,x.h*x.h) if x.l*x.h>0 else Q(0)
    return I(lo,x.mag()**2)

def norm2(v):
    return sum((square(x) for x in v),I())

def diff(a,b):
    return [x-y for x,y in zip(a,b,strict=True)]

def root_up(v):
    grid=10**12
    assert v>=0
    return Q(isqrt(int(v*grid**2))+1,grid)

def interp(pa,pb,ta,tb,t):
    assert tb.l>ta.h
    u=(t-ta)/(tb-ta)
    return [a+u*(b-a) for a,b in zip(pa,pb,strict=True)]

def points(stored,clock,channel=None):
    p=[[I(x) for x in coord] for coord in stored]
    if channel is not None:
        assert len(p)==22 and channel in (17,20)
        if channel==20:
            p[17],p[20]=p[20],p[17]
        p.append(interp(p[channel],p[21],clock[channel],clock[21],clock[22]))
    assert len(p)==len(clock)==23
    return p

def classify(p,t,rel):
    """Input relation is used only after the cone and its time orientation are computed."""
    timelike=[];spacelike=0;minima=[]
    for i,j in combinations(range(23),2):
        delta=t[j]-t[i]
        interval=square(delta)-norm2(diff(p[j],p[i]))
        if interval.l>0 and delta.l*delta.h>0:
            edge=(i,j) if delta.l>0 else (j,i)
            timelike.append(edge);minima.append(interval.l)
        elif interval.h<0:
            spacelike+=1;minima.append(-interval.h)
        else:
            raise ArithmeticError('Kegelschwelle offen',i,j)
    assert set(timelike)==rel and len(timelike)==161 and spacelike==92
    return {'zeitartig':len(timelike),'raumartig':spacelike,'kleinste_quadratische_Marge':str(min(minima))}

def common_scale(clocks,rel):
    h,l=(clocks[s] for s in SIDES)
    # 16 and 17 are incomparable, both precede 18.
    # 18 and 21 are incomparable, both follow 17.
    assert {(16,18),(17,18),(17,21)}<=rel
    assert not {(16,17),(17,16),(18,21),(21,18)}&rel
    d=lambda t,i,j:t[j]-t[i]
    pairs=[d(l,16,17),d(h,16,18),d(h,17,18),d(h,18,21),d(l,17,21)]
    assert all(v.l>0 for v in pairs)
    upper=(pairs[1].h+pairs[2].h)/pairs[0].l
    lower=(pairs[3].l-pairs[2].h)/pairs[4].h
    assert upper<Q(944,1000) and lower>Q(975,1000)
    return {'Skalierung_leicht_relativ_zu_schwer':{'notwendig_kleiner_als':str(upper),
            'notwendig_groesser_als':str(lower)},'Paarluecken':[v.data() for v in pairs]}

def collar_obstruction(archive,t,rel):
    assert {(1,22),(22,7),(22,21)}<=rel and not {(10,21),(21,10)}&rel
    a=Q(1,6)
    c=[a*v+(1-a)*w for v,w in zip(archive[1],archive[7],strict=True)]
    r1=t[22]-t[1];r7=t[7]-t[22];leg=t[21]-t[22];space=t[10]-t[21]
    assert min(r1.l,r7.l,leg.l,space.l)>0
    r2=a*square(r1)+(1-a)*square(r7)-a*(1-a)*norm2(diff(archive[1],archive[7]))
    bound=root_up(r2.h)+root_up(norm2(diff(c,archive[10])).h)+leg.h
    gap=space.l-bound
    assert gap>0
    return {'Randorte':[1,7,10],'alpha':str(a),'Abstand_21_10_obere_Schranke':str(bound),
            'raumartig_verlangt_mehr_als':str(space.l),'Widerspruchsabstand_unten':str(gap)}

def timing(clocks):
    by_side={}
    for s,t in clocks.items():
        starts={}
        for i in (17,20):
            delay=t[22]-t[i]
            old=t[i]+Q(7,1024)
            common=t[i]+Q(3,32)
            assert old.h<W[0] and W[0]<common.l<=common.h<W[1] and common.h<t[22].l
            starts[str(i)]={'Sondenverzoegerung':delay.data(),'alte_Abtastzeit':old.data(),
                            'Kontrollzeit_3_32':common.data()}
        by_side[s]=starts
    error=min(((clocks['heavy'][22]-clocks['heavy'][i]).l-
               (clocks['light'][22]-clocks['light'][i]).h)/2 for i in (17,20))
    assert error>Q(57,10000)
    return {'Praeparationen':by_side,'unvermeidbarer_absoluter_Fehler_eines_gemeinsamen_Offsets_mindestens':str(error)}
