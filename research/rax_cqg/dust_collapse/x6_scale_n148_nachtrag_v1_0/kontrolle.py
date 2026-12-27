# SPDX-License-Identifier: Apache-2.0
"""N143 und N145/147. Exakte Vergleichsrechnung ohne externe Bibliotheken."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
import json

if not __debug__:
    raise SystemExit("Bitte ohne -O starten.")

basis = Path(__file__).resolve().parent
modell = run_path(str(basis/'marken.py'))

# Unabhängiger Zugriff auf den Impuls durch das inverse Polynom modulo x^7.
def produkt(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            c[j+k] += x*y
    return c


d = [F(k, 128) for k in (-73240, -154481, 80682, -8261, 310600)]
d += d[-2::-1]
b = [1/d[0]]
for grad in (2, 4, 7):
    t = produkt(d, b)
    t[0] -= 2
    b = produkt(b, [-x for x in t])[:grad]
u = produkt(d, b)
u[0] -= 1
u = [x/16384 for x in u]
w = [x*x for x in u]
assert w == list(modell['quelle']())
assert [j for j, x in enumerate(w) if x] == list(range(7, 15))
assert max(map(abs, u)) <= 1

# N143. Exakter, gleichsinniger Puls. Streuer und drei Plätze je Richtung.
z, tank = [F(0)]*2, [F(0)]*2
wege = [[F(1), F(0), F(0)], [F(0)]*3]
bezahlt = F(0)
for j in range(32):
    kosten = w[j] if j < len(w) else F(0)
    eingang = [l.pop(0) for l in wege]
    for arm, r in enumerate(eingang):
        h = (3*z[arm]+4*r)/5
        wege[1-arm].append((3*r-4*z[arm])/5)
        z[arm] = h/(1+1024*kosten)
        tank[arm] += (h*h-z[arm]**2)/2 - kosten
    bezahlt += 2*kosten
    netz = sum(x*x for x in z+wege[0]+wege[1])/2
    assert min(tank) >= 0 and netz + sum(tank) + bezahlt == F(1, 2)
assert bezahlt == 2*sum(w)
assert [int(x*10**12) for x in (netz, *tank, bezahlt)] == [
    81960639573, 163905365192, 225499838972, 28634156260]
print(f"PASS N143 | 32 Takte | W/E0 = {float(bezahlt):.16f} | Bilanzrest 0")

# Die zeitversetzte kumulierte Rekursion verwendet keine Leitungssimulation.
# Die eingebetteten HTML-Daten enthalten die ersten 21 Zustände beider Arme.
def daten():
    result = {}
    for n, r, m, letzte, retour in [(256, 0, 6, 11, -1), (256, F(1,2), 12, 17, 20),
                                   (128, 0, 2, 10, -1), (128, F(1,2), 4, 13, 16)]:
        q = F(1, n)
        M = [0, 0, 0]
        W = F(0)
        liste = []
        emission = ankunft = -1
        for j, total, neu, ein, rest, weg, fest in modell['lauf'](q, r):
            W += w[j] if j < len(w) else F(0)
            M.append((W + q*r*M[-3])//q)
            assert total == 2*M[-1] and neu == 2*(M[-1]-M[-2])
            assert fest == (1-r)*q*total
            assert weg == 2*r*q*(M[-1]-M[-4])
            assert ein == (2*r*q*(M[-4]-M[-5]) if j >= 3 else 0)
            assert rest+weg+fest == 2*W
            if neu:
                emission = j
            if ein:
                ankunft = j
            if j < 21:
                liste.append([total] + [round(float(x), 12) for x in (rest, weg, fest)])
            else:
                assert neu == ein == weg == 0 and total == m
        grenze = max(0, (W/q-1)//(1-r) + 1)
        assert j == 999 and 2*grenze == m == total
        assert (emission, ankunft) == (letzte, retour) and weg == 0
        result[f'{n}-{int(2*r)}'] = liste
    return result


vergleich = daten()
if __name__ == '__main__':
    html = (basis/'index.html').read_text('utf8')
    src = html.split('<script type="application/json" id="daten">')[1].split('</script>')[0]
    assert vergleich == json.loads(src)
    print("PASS N145/N147 | 4 × 1000 Takte | 6, 12, 2, 4 | Grafik abgeglichen")
