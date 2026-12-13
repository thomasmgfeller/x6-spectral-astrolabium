"""Passive Staubstreuung und unabhängige Modelluhr. Nur Standardbibliothek."""
from contextlib import contextmanager
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = '204a674a568414b5c9070d3420a306b2454b4349928ef52423023b7e33eec8c1'
CONTRACT = '7485ebc2933859ec3de6c757809efb69b46cfe23c65d8c0d892841c8de2bf6c0'
SOURCE_EVENT = 17
TICKS = 4096
CLOCKS = {'ruhend': (F(1), F(0), F(0), F(0)),
          'neue_Richtung': (F(5,4), F(3,14), F(-9,28), F(9,14))}
POSES = ('gleiches_Seitenbit', 'wechselndes_Seitenbit')


def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


@contextmanager
def sources():
    assert sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest() == CONTRACT
    bundle = ROOT/'eingaben/PR425_Pruefpaket.zip'
    assert sha256(bundle.read_bytes()).hexdigest() == SOURCE
    with TemporaryDirectory() as tmp:
        for n in (425, 424, 423, 422):
            folder = Path(tmp)/str(n)
            with ZipFile(bundle) as source:
                manifest = source.read('SHA256SUMS').decode().splitlines()
                members = set()
                for line in manifest:
                    checksum, name = line.split('  ', 1)
                    assert sha256(source.read(name)).hexdigest() == checksum
                    members.add(name)
                assert set(source.namelist()) == members | {'SHA256SUMS'}
                source.extractall(folder)
            bundle = folder/f'eingaben/PR{n-1}_Pruefpaket.zip'
        base = Path(tmp)
        sys.path[:0] = [str(base/'425'), str(base/'423')]
        try:
            yield base
        finally:
            del sys.path[:2]


def sqrt_bounds(x):
    assert x >= 0
    scale = 10**15
    q = isqrt((x.numerator * scale**2)//x.denominator)
    a = F(q, scale)
    return a, a if a*a == x else a + F(1, scale)


def endpoint_time(delta_t, dx, u):
    """Positive Nullwurzel vom Streuereignis zur zeitartigen Stationslinie."""
    assert u[0]**2 - sum(v*v for v in u[1:]) == 1 and u[0] > 0
    norm = delta_t**2 - sum(v*v for v in dx)
    a = u[0]*delta_t - sum(v*x for v,x in zip(u[1:], dx, strict=True))
    lo, hi = sqrt_bounds(a*a - norm)
    return a+lo, a+hi


def response(events, u, archive_end):
    returns = []
    for j, delta, dx, intensity in events:
        # Verzögerung des Streupulses bei gleichem Ort kann den Empfang nur verzögern.
        lo = endpoint_time(delta.l, dx, u)[0]
        hi = endpoint_time(delta.h, dx, u)[1]
        assert 0 < lo <= hi
        returns.append((j,lo,hi,intensity))
    if not returns:
        return {'Status': 'STUMM', 'aktive_Ereignisse': [], 'erste_Takte': []}
    low = min(r[1] for r in returns)
    high = min(r[2] for r in returns)
    first = [r[0] for r in returns if r[1] <= high]
    before = 'JA' if u[0]*high < archive_end.l else (
        'NEIN' if u[0]*low > archive_end.h else 'OFFEN')
    return {'Status': 'SIGNAL', 'aktive_Ereignisse': [r[0] for r in returns],
            'erste_Orte_moeglich': first, 'Eigenzeitintervall': [str(low), str(high)],
            'erste_Takte': list(range(ceil(TICKS*low), ceil(TICKS*high)+1)),
            'Ankunft_vor_Archivende': before,
            'Einzelbeitraege': {str(j): {'Eigenzeit': [str(a),str(b)],
                                        'Anregungsintensitaet': intensity.data()}
                               for j,a,b,intensity in returns}}


def inputs(base):
    from geometrie import I, classify, points
    from lichtordnung import propagate
    archive = load_json(base/'425/Ergebnisse.json')
    field = load_json(base/'422/Ergebnisse.json')
    coords = load_json(base/'423/eingaben/Ortszeugen.json')
    rel = set(map(tuple, archive['Ordnungen'][archive['N23_Ordnung']]))
    prop = propagate(rel, 23)
    controls = {}
    for side in ('heavy','light'):
        box = field['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
        times = [I(*pair) for pair in box['normierte_Uhren']]
        weights = [I(*pair) for pair in box['Gewichte']]
        assert len(times) == len(weights) == 23
        assert all(w.l>0 or w.l==w.h==0 for w in weights)
        poses = {}
        for name in POSES:
            p = points(coords[side][name], times, SOURCE_EVENT)
            classify(p, times, rel)
            events = []
            for j, w in enumerate(weights):
                if (SOURCE_EVENT,j) not in rel or not prop[j][SOURCE_EVENT] or w.l==0:
                    continue
                raw = [a-b for a,b in zip(p[j],p[SOURCE_EVENT],strict=True)]
                assert all(x.l==x.h for x in raw)
                dx = [x.l for x in raw]
                delta = times[j]-times[SOURCE_EVENT]
                intensity = w*prop[j][SOURCE_EVENT]**2
                events.append((j,delta,dx,intensity))
            poses[name] = events
        controls[side] = (times,weights,poses)
    return archive,rel,prop,controls


def order_test(archive, controls):
    from lichtordnung import propagate
    result = {}
    for side, (_, weights, _) in controls.items():
        family = []
        for row in archive['Praeparationen'][side]['Sechs_Nahechos']:
            assert not row['Gewichtsreduktion']['unentschieden']
            order = set(map(tuple,archive['Ordnungen'][row['Ordnung_SHA256']]))
            g = propagate(order,35)
            receptions = {}
            for q in range(24,35,2):
                interval = sorted(j for j in range(35)
                                  if (SOURCE_EVENT,j) in order and (j,q) in order)
                support = [j for j in interval if j<23 and weights[j].l>0]
                factors = {j:(g[j][SOURCE_EVENT]*g[q][j])**2 for j in interval if j<23}
                terms = {j:factors[j] for j in support}
                def intensity(field):
                    return sum((field[j]*k for j,k in factors.items()), weights[0]*0)
                total = intensity(weights)
                vacuum = intensity([w*0 for w in weights])
                assert vacuum.l==vacuum.h==0
                receptions[str(q)] = {'Zwischenereignisse':interval, 'positive_Orte':support,
                                      'Intensitaetsfaktoren':terms,
                                      'positive_Beitraege':sum(k>0 for k in terms.values()),
                                      'Signalintervall':total.data(), 'Vakuumintervall':vacuum.data()}
            family.append({'Ordnung':row['Ordnung_SHA256'],'Empfaenger':receptions})
        result[side] = family
    return result


def predictions(controls):
    result = {}
    for side,(times,weights,poses) in controls.items():
        last = max(times,key=lambda t:t.l)
        assert all(t is last or t.h<last.l for t in times)
        for name,events in poses.items():
            for channel,u in CLOCKS.items():
                key = '/'.join((side,name,channel))
                result[key] = response(events,u,last-times[SOURCE_EVENT])
                vacuum = [(j,d,x,w*0) for j,d,x,w in events]
                result[key+'/Vakuum'] = response([e for e in vacuum if e[3].h>0],
                                                  u,last-times[SOURCE_EVENT])
    return result
