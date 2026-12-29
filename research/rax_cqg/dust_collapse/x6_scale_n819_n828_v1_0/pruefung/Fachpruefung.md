# Fachliche Gegenprüfung N819–N822

[Vorabfestlegung](Pruefplan.md) · [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md#L27-L49) · Variante II · Λ = 0 vorgegeben

## Welche Daten werden verglichen?

In der Ausgangsordnung liegen die neun X auf einer Antikette. Der neue Empfänger Z sieht genau die beiden vorgesehenen X und die vollständige Vergangenheit seiner direkten Eltern. Die sieben übrigen X bleiben unvergleichbar mit Z. Die früheren Anschlüsse der übrigen X können daher nicht als Zwischenorte in die Spalte Z eingehen. Sie tragen weiterhin zur Belastung der Stämme bei. Jeder Zweig trägt insgesamt drei Kontakte. Die unveränderten Beiträge seiner nicht gelesenen X hängen nur von deren Anzahl ab.

Anders als in [N810–813](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/pruefung/Herleitung.md#L15-L71) gibt es nun einen gemeinsamen Ort. Dies allein gewährleistet weder seine freie Stationarität noch zwei verschiedene Wertepaare (tZ,wZ). Die zwei direkten Eltern X zu zählen würde den Überlappungstyp nicht unterscheiden. Die extern berechnete Zahl ihrer gemeinsamen Vorfahren gehört ebenfalls nicht zu den beiden festgelegten Ausgangsgrössen. Ein Z mit anderen Zusatzeltern prüft eine andere Randvorgabe.

## Kann eine unsymmetrische Lösung übersehen werden?

Nach [N631–632](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md#L73-L95) und [N650](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md#L208-L217) setze T gleich der Ausgangsuhr eines X, M gleich seinem positiven Spaltenkoeffizienten, tZ = T + y und tXₗ = T + hₗ. Schreibe m für den Koeffizienten von Z. Zulässige Gewichte erzwingen 0 < m < L. Der direkt verknüpfte Ort Xₗ erhält den Reaktionsbeitrag m(y−hₗ) > 0. Die Bedingung für seine freie Uhr lautet

    16(M+16hₗ²)hₗ + m hₗ = m y .

Damit ist hₗ positiv. Für festes gemeinsames m und y ist die Ableitung der linken Seite 16M + 768hₗ² + m > 0. Also sind beide hₗ gleich, selbst wenn die Abbildung der beiden X aufeinander keine Symmetrie der gesamten Ordnung ist. Im gehaltenen Fall h = 0 bleibt die Reaktion strikt positiv. Schon ein freier Empfänger an zwei festgehaltenen X würde daher deren Stützung voraussetzen.

## Vorzeichentest ohne numerische Wurzelsuche

Sei s die Zahl gemeinsamer Zweigenden. Genau 4−2s Zweige werden einfach und s Zweige doppelt genutzt. Auf den 2+s übrigen Zweigen seien i zusätzliche q und j zusätzliche r direkt verbunden. Das direkte q liefert die Schichtsumme 1−18+32 = 15, das direkte r die Summe 8 und wegen der Definition von T keinen linearen Term in y. Die einfach und doppelt belegten Zweige liefern −9 bzw. 8. Beide X selbst liefern zusammen 2. Für g = y−h > 0 muss daher gelten

    0 = b + (a−2) h + a g
    a = −34 + 26s + 15i + 8j
    b = (4−2s) u₁ + s u₂ + i u_q
    u₁ = −9(T−r) + 16(ℓ−q)
    u₂ = 16(T−r) − 8(T−q)
    u_q = (T−q) − 18(T−ℓ) + 32(T−v).

Für a ≤ 0 und b < 0 oder für a ≥ 2 und b > 0 ist das unmöglich, auch bei h = 0. Die drei folgenden Zeilen sind die einzigen verbleibenden Kombinationen. Insbesondere gehört a = 0 bei (s,i,j) = (1,0,1) wegen b < 0 zu den ausgeschlossenen Fällen. Keine Division durch null ist nötig.

| s | i | j | a | b gerundet | Spitzenlast bei h = 0 | Spitzenlast bei freier Neulösung |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 0 | −4 | 29,707337 | 52 550,60 | 43 413,10 |
| 1 | 0 | 2 | 8 | −10,957352 | 22 324,01 | 22 324,01 |
| 1 | 0 | 3 | 16 | −10,957352 | 22 324,01 | 22 324,01 |

**Der Vergleich scheitert bereits vor der Lastprüfung.** Die drei verbliebenen Zeilen haben drei verschiedene (i,j). Schon bei global gleicher Anzahl der beiden Zusatztypen kann es höchstens einen zulässigen Wert von s geben. Erst recht trifft dies auf jede einzelne feste Sechsermaske zu. Der Hauptfall i = j = 0 fehlt vollständig. Die zwei tragfähigen Zeilen unterscheiden sich um ein direktes r und haben beide s = 1.

## Können weitere positive Lösungen die Lastgrenze retten?

Die Methode von [N655–656](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md#L252-L265) lässt sich an den drei überlebenden Zeilen prüfen. Setze y(h) = (2h−b)/a. Dann ist g′ = 2/a−1 < 0. Entlang der freien Z-Gleichung gilt m′ = −4g, weil bei festem y jede der beiden bewegten Quellen −2g zur Ableitung beiträgt und die partielle Ableitung nach y verschwindet. Folglich sinkt m g strikt im Bereich g,m > 0, während 16(M+16h²)h strikt steigt. Der Bereich mit h ≥ 0, g > 0, 0 < m < L und 0 < M+16h² < L ist ein Intervall. Ein zweiter Schnitt ist ausgeschlossen.

Für die folgende Gegenprobe dient die Endordnung mit jedem Elternpaar genau einmal. Die Wahl AA,BB repräsentiert s = 0 und AA,AB repräsentiert s = 1. Wir rekonstruieren die drei Lösungen direkt im 208er-Kern und vergleichen die Extrembeträge. Der Code prüft die Intervalle mit der unveränderten Bibliothek [kern.py](kern.py) und liefert für die drei Zeilen jeweils h, tZ und den maximalen Reaktionsbetrag. Die unabhängige vollständige Enumeration des Prüfblocks geht über diese drei Zeugen hinaus.

```sh
python3 -IBS - <<'PY'
import sys
from itertools import product
sys.path.insert(0,'.')
import kern as k
Q = k.Q
T = (k.r-9*k.q+32*k.ell-16*k.v)*Q(1,8)
M = k.A+2*k.B(T)
u = -9*(T-k.r)+16*(k.ell-k.q)
v = 16*(T-k.r)-8*(T-k.q)
w = (T-k.q)-18*(T-k.ell)+32*(T-k.v)
assert u.inside('-8.562','-8.561') and v.inside('6.165','6.166')
assert w.inside('31.976','31.977')
rows = []
for s in range(3):
    for i in range(3+s):
        for j in range(3+s-i):
            a = 26*s-34+15*i+8*j
            b = (4-2*s)*u+s*v+i*w
            if not ((a>=2 and b.a>0) or (a<=0 and b.b<0)):
                rows.append((s,i,j,a,b))
assert [z[:3] for z in rows]==[(0,2,0),(1,0,2),(1,0,3)]

def state(h,y,s,i,j):
    o = k.Order()
    o.stem(6)
    o.stem(6)
    pins = [p for side in o.pins for p in side[1:]]
    before = o.R.copy()
    pair = (0,1 if s else 4)
    rest = set(range(6))
    for n,(l,r) in enumerate(product(range(3),range(3,6))):
        if n in pair:
            rest -= {l,r}
        o.add('X',T+h if n in pair else T,[pins[l],pins[r]],late=True,bridge=True)
    extra = [pins[l]-int(n<i) for n,l in enumerate(sorted(rest)[:i+j])]
    z = o.add('Z',T+y,[198+e for e in pair]+extra,late=True,bridge=True)
    o.check()
    assert z==207 and o.R[z].zero()
    assert all(o.R[t] is before[t] for t in (98,197))
    assert all(o.R[t].zero() for t in range(198,207) if t-198 not in pair)
    for n in pair:
        if h.a:
            assert o.R[198+n].zero()
        else:
            assert o.R[198+n].a>0
    peak = o.peak()[1]
    assert peak.mag()<25000*k.D if s else peak.a>25000*k.D
    print(h.dec(),(T+y).dec(),peak.dec())
    return o.w[z]*k.L

for s,i,j,a,b in rows:
    y = lambda h:(2*h-b)*Q(1,a)
    m0 = state(k.iv(0),y(0),s,i,j)
    m = lambda h:m0+2*h*h+4*h*(b-h)*Q(1,a)
    hi = Q(1,20) if s else Q(2)
    assert (y(hi)-hi).a>0 and m(hi).a>0 and m0.inside(0,k.L)
    assert (M+16*hi*hi).inside(0,k.L)
    f = lambda h:16*h*(M+16*h*h)-m(h)*(y(h)-h)
    h = k.root(f,0,hi,16)
    assert (state(h,y(h),s,i,j)-m(h)).zero()
PY
```

## Masken und vergleichbare Fälle

Nach [N740](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/pruefung/Herleitung.md#L32-L41) transportiert eine Zweigumbenennung auch die ganzen Zweigprofile. Der Tausch der beiden Stämme, der ausgewählten X oder identischer Kopien lässt s,i,j invariant, wenn die Eingaben mitgeführt werden. Für die statische Spalte gehen nur die Häufigkeiten ein. Das bedeutet keine Isomorphie aller vollständigen Ordnungen mit demselben Tripel.

Als Zählkontrolle besitzt jede Matrix 18+D, 18−2D und D Kontaktpaare der drei Typen. Über die 55 Matrizen ergeben sich 1206, 558 und 216 Paare. Für jedes Paar gibt es einschliesslich der leeren Maske 3^(2+s) zulässige Masken. Das sind 43 416 Fälle insgesamt, darunter 1980 Hauptfälle. Jedes der 558 Paare des mittleren Typs hat drei Masken mit zwei r und eine Maske mit drei r. Daraus folgen 2232 tragfähige statische Erweiterungen. Die Häufigkeiten tragen kein Wahrscheinlichkeitsmass.

## Empfehlung an N823

**STOP.** Der Schluss beruht auf der Unvereinbarkeit der notwendigen Anschlussbedingungen für zwei verschiedene s. Der positive statische Teilbefund für einen einzigen Typ bleibt bestehen. Eine fehlende zulässige Lösung ist kein zweiter ablesbarer Wert. Eine zeitliche Herstellung, eine Arbeitsbilanz oder ein Experiment wurden in dieser Gegenprüfung nicht vorausgesetzt oder simuliert. Der Ausschluss gilt innerhalb der festgelegten Familie.
