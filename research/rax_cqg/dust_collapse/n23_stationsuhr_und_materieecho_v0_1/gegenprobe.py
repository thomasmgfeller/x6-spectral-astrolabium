"""Separater Ausbreitungsweg und exakter Test eines laufenden Uhrzählers."""
from fractions import Fraction as F
from functools import lru_cache

from modell import CLOCKS, POSES, SOURCE_EVENT, TICKS


def path_kernel(order,n):
    # Explizite Summe aller Kettenprodukte (einschliesslich der leeren Kette).
    coeff = {}
    for i,j in order:
        between = sum((i,k) in order and (k,j) in order for k in range(n))
        if between < 4:
            coeff[i,j] = (1,-9,16,-8)[between]

    @lru_cache(None)
    def paths(s,q):
        if s == q:
            return 1
        if (s,q) not in order:
            return 0
        return sum(k*paths(j,q) for (i,j),k in coeff.items() if i==s)
    return paths


def clock_tick(delay,dx,u):
    # Am konkreten Takt k: Ist das Gerät im abgeschlossenen Zukunftskegel?
    # Monoton, da die Stationsweltlinie strikt zeitartig ist.
    def reached(k):
        tau = F(k,TICKS)
        dt = u[0]*tau-delay
        return dt>=0 and dt**2>=sum((tau*b-x)**2 for b,x in zip(u[1:],dx,strict=True))

    lower, upper = 0,1
    assert not reached(lower)
    while not reached(upper):
        upper *= 2
    while upper-lower>1:
        mid = (upper+lower)//2
        if reached(mid):
            upper=mid
        else:
            lower=mid
    assert reached(upper) and not reached(upper-1)
    return upper


def audit(base, register, rel, archive, order_result):
    from modell import load_json
    direct = path_kernel(rel,23)
    field = load_json(base/'422/Ergebnisse.json')
    coords = load_json(base/'423/eingaben/Ortszeugen.json')
    first_ticks = {}
    for side in ('heavy','light'):
        box = field['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
        clock = [[F(x) for x in p] for p in box['normierte_Uhren']]
        weights = [[F(x) for x in p] for p in box['Gewichte']]
        for row in order_result[side]:
            order = set(map(tuple,archive['Ordnungen'][row['Ordnung']]))
            path35 = path_kernel(order,35)
            for dest,entry in row['Empfaenger'].items():
                q = int(dest)
                factors = {j:(path35(SOURCE_EVENT,j)*path35(j,q))**2 for j in range(23)
                           if weights[j][0]>0 and (SOURCE_EVENT,j) in order and (j,q) in order}
                assert entry['Intensitaetsfaktoren']==factors
                for edge in (0,1):
                    assert F(entry['Signalintervall'][edge])==sum(weights[j][edge]*f for j,f in factors.items())
                assert entry['Vakuumintervall']==['0','0']
        for pose in POSES:
            locations = [[F(x) for x in row] for row in coords[side][pose]]
            for channel,u in CLOCKS.items():
                for is_vacuum in (False,True):
                    results = {}
                    for j in range(23):
                        mass = F(0) if is_vacuum else weights[j][0]
                        if mass*direct(SOURCE_EVENT,j)**2==0 or (SOURCE_EVENT,j) not in rel:
                            continue
                        dx = [b-a for a,b in zip(locations[SOURCE_EVENT],locations[j],strict=True)]
                        delta = [clock[j][0]-clock[SOURCE_EVENT][1],clock[j][1]-clock[SOURCE_EVENT][0]]
                        results[j] = [clock_tick(d,dx,u) for d in delta]
                    possible = []
                    if results:
                        lo = min(r[0] for r in results.values())
                        hi = min(r[1] for r in results.values())
                        possible = list(range(lo,hi+1))
                    key = '/'.join((side,pose,channel))+('/Vakuum' if is_vacuum else '')
                    assert register[key]['erste_Takte']==possible
                    assert register[key]['aktive_Ereignisse']==sorted(results)
                    first_ticks[key] = possible
    return first_ticks


def lower_bound(pair):
    boxes = sorted([[F(x) for x in a['Eigenzeitintervall']] for a in pair])
    high_of_small,low_of_large = boxes[0][1],boxes[1][0]
    if high_of_small>=low_of_large:
        return F(0)
    return (low_of_large-high_of_small)/(low_of_large+high_of_small)
