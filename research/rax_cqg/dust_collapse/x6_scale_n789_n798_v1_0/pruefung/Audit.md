# Zusatzkontrolle nach N793

Diese separate ganzzahlige Rechnung kontrolliert die Stammteile der exakten Integration und die Normierung bei den beiden Vergleichsschnitten. Sie reproduziert die komplette 207er-Integration nicht ein zweites Mal. Die unabhängige Schranke für die Entscheidung steht in [Kontrolle.md](Kontrolle.md).

## Diskrete Zählung des Stamms

Die fünf ersten gemeinsamen Orte haben feste Reihenfolge. Danach genügen beide Armstände a und b und die Zahl k freier unterscheidbarer Orte. Jedes neu erreichte der sechs alten Schwellenpaare schaltet sechs Orte frei. Die interne Ordnung der beiden Dreierketten je Paar lässt sich im Nachhinein durch Division durch (3!)² einsetzen. Bei (7,7) kommen d weitere freie Orte hinzu. Jeder DP-Schritt setzt einen der k Orte oder verlängert einen Arm. Für d von 0 bis 49 entspricht die Zahl dem d-ten Moment der Verzweigungsrestlänge mal (59+d)!. Alle 50 Werte stimmen exakt mit release überein.

Im eigentlichen Stamm ist d = 40. Für die drei Zweige mit je 13 Orten und das gemeinsame p ergeben sich **4 238 302 040 817 980 825 088 000** interne Erweiterungen. Dazu zählt man getrennt die Mischungen vor und nach p. Sind k Orte eines Zweigs vor p gesetzt, gibt inc(k) die Zahl der vollständigen Zweigfolgen mit beiden e vor p an. Die Zahl 6 darin stammt aus der freien Verflechtung der beiden Zweierketten nach h. Der Anteil der zulässigen internen Ordnungen ist auf die Zählung der freien Plätze anzuwenden. Das Ergebnis bestätigt stem_extensions in [volumen.json](volumen.json) exakt.

Zusätzlich hängen wir probeweise mᵢ unabhängige Blätter über jedes rᵢ. Jedes Blatt liefert bei der Integration eine weitere Potenz der Restlänge. Die vier Tests mit positiven Zusatzgraden stimmen mit density überein. Dies prüft auch gemischte Momente und die Behandlung von p.

## Kontrollen N795–796

Bei Schnitt 201 verteilen wir sechs unterscheidbare Anschlüsse je Seite, bei Schnitt 198 neun. Jede Zuordnung wird nach D, der Zahl gleicher Elternpaare, ausgewertet. D trennt hier die fünf Klassen. In der Reihenfolge D = 0, 2, 3, 5, 9 ergeben sich die Zähler 64, 384, 144, 120, 8 von 720 bzw. 46 656, 209 952, 69 984, 34 992, 1 296 von 362 880. Damit stimmen die beiden Kontrollgesetze überein mit [vergleich.json](vergleich.json). Beim Schnitt 198 tragen alle konkreten Matrizen denselben Stammfaktor und jedes Kontaktmultiset hat 9!/∏mᵢⱼ! Wörter. Zur Berücksichtigung der Verflechtung bei festem Endtyp sind diese Massen mit der jeweiligen Zahl linearer Erweiterungen des gesamten Typs zu multiplizieren und neu zu normieren. Dies bestätigt den Übergang zu CSG0 unter Verwendung der Erweiterungszahlen aus der Hauptrechnung.

## Reproduktion

Im entpackten Prüfverzeichnis mit der Python-Standardbibliothek ausführen. Erwartet werden die beiden Zählungen und PASS.

```sh
python3 -IBS - <<'PY'
from functools import lru_cache
from math import factorial as f, prod
from itertools import product, permutations
from fractions import Fraction as Q
import json,sys
sys.path.insert(0,'.')
import volumen as v

def count(d):
    def released(a,b):
        return d*(a>=7 and b>=7)+6*sum(a>=i and b>=j for i,j in [(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)])
    @lru_cache(None)
    def go(a,b,k):
        if a==b==9: return f(k)
        val=k*go(a,b,k-1) if k else 0
        for x,y in [(a+1,b),(a,b+1)]:
            if max(x,y)<=9:
                val+=go(x,y,k+released(x,y)-released(a,b))
        return val
    return Q(go(0,0,0),6**12)

r=v.release()
for d in range(50):
    assert count(d)==f(59+d)*sum(w/(d+i+1) for i,w in r.items())

def inc(k):
    return 6*(12*(k>=2)+6*(k>=3)+2*(k>=4))

p,u,stem=v.density()
for m in [(0,0,0),(1,0,0),(2,1,0),(3,3,3),(4,1,2)]:
    n=[13+x for x in m]
    d=sum(n)+1
    e=0
    for a in product(*(range(t+1) for t in n)):
        e+=f(sum(a))*f(d-1-sum(a))*prod(inc(k)*f(x) for k,x in zip(a,m))//prod(f(k)*f(t-k) for k,t in zip(a,n))
    ext=count(d)*e/f(d)
    if d==40: assert ext==stem==json.load(open('volumen.json'))['stem_extensions']
    vol=u*sum(Q(y,(i+A+1)*(i+j+A+B+2)*(t+A+B+C+3))
              for A,B,C in permutations(m) for (i,j),q in p.items() for t,y in q)
    assert ext==f(59+d)*vol

from collections import Counter
o=json.load(open('vergleich.json'))
def collision(w):
    return sum(int(i)*(int(i)-1)//2 for i in w)

for t in [2,3]:
    c=Counter()
    for p in permutations(range(3*t)):
        cells=[int(t==2 and i%4==0) for i in range(9)]
        for i,j in enumerate(p):
            cells[3*(i//t)+j//t]+=1
        c[collision(cells)]+=1
    law=o['laws']['CSG201' if t==2 else 'CSG198']
    assert len(c)==len(law)==5
    assert all(Q(c[collision(w)],f(3*t))==Q(mass) for w,mass in law.items())
    print(t,c)
free={s:Q(mass)*o['extensions'][s] for s,mass in law.items()}
assert all(vv/sum(free.values())==Q(o['laws']['CSG0'][s]) for s,vv in free.items())
print('PASS')
PY
```
