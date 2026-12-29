# Zusatzprüfung · Was misst die Zahl D an einer Grenze?

**Befund.** D misst exakt die Konzentration von Kontakten auf Elternpaare im endlichen Versuch E. Die zitierten CST-Arbeiten begründen keine Identifikation mit der lokalen Flussdichte eines Staubstroms. Weder Isotropie noch eine bevorstehende Kaustik folgen aus den Extremwerten. Diese Prüfung betrifft die Deutung der schon bekannten 207er-Endordnungen aus [N789–798](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0/pruefung/Herleitung.md). Sie verändert den [Beschluss N803](N803.md) nicht.

## Was die Primärquellen tatsächlich behandeln

* **Zeitartige Grenze.** [Dowker, Liu und Lloyd-Jones, arXiv:2501.00139v2, §§2.2–2.5, Gl. (3)–(5), (9), (12)](https://arxiv.org/pdf/2501.00139v2#page=6) untersuchen die Benincasa–Dowker–Glaser-Wirkung (BDG) für Poisson-Streuungen in Minkowski-Gebieten. Die Paare in den Intervallzahlen Nᵢ sind kausal geordnet und haben i−1 Elemente strikt dazwischen. Zwei verschiedene maximale Elemente sind unvergleichbar. Sie bilden kein solches Intervall. [Vermutung 2, Gl. (12)](https://arxiv.org/pdf/2501.00139v2#page=9) betrifft im Grenzübergang den mit der Diskretheitslänge skalierten **Mittelwert** der Wirkung und das (d−1)-Volumen der zeitartigen Grenze. Der Koeffizient hängt von der isolierten bzw. eingebetteten Auswertung ab. Die Streudichte ρ der Arbeit entspricht begrifflich der Zähldichte λ im Vertrag. Sie ist keine Staubmassendichte. Auch die Kreuzbeiträge von Teilgebieten in Gl. (9) sind Terme der Wirkung. Daraus folgt keine lokale Masse pro Fläche und Zeit.
* **Skalarer Operator.** [Belenchia, Benincasa und Dowker, arXiv:1510.04656v2, Zusammenfassung und §I](https://arxiv.org/pdf/1510.04656v2#page=1) behandeln den Grenzwert eines gemittelten vierdimensionalen skalaren d’Alembert-Operators. Unter den dortigen Voraussetzungen erhält man in gekrümmter Raumzeit □φ − Rφ/2. Dieser Befund liefert weder den Staubviererstrom noch ein Verfahren zur Flussmessung mittels gleicher Eltern.
* **Raumartige Grenze.** [Buck, Dowker, Jubb und Surya, Class. Quantum Grav. 32 (2015) 205004, §2, Gl. (3)](https://doi.org/10.1088/0264-9381/32/20/205004) verwenden Häufigkeiten Fₖ und Pₖ von Elementen mit k Nachfolgern bzw. Vorgängern in geeigneten Teilordnungen für geometrische Randterme. F₀ zählt maximale Elemente. Ein Zählen gemeinsamer Eltern zweier solcher Elemente ist eine andere Statistik.

## Endlicher Gegencheck

Die neun Kontakte haben zusammen neun Belegungen in den neun Zellen Mᵢⱼ. Bei Zeilen- und Spaltensumme drei gilt

    D = Σᵢⱼ binom(Mᵢⱼ, 2) = ½ Σᵢⱼ (Mᵢⱼ − 1)².

D = 0 bedeutet genau eine Belegung pro Zelle. D = 9 bedeutet drei dreifach belegte, disjunkte Paare, da pro Zeile höchstens drei ungeordnete Kontaktpaare möglich sind. Jede linke und rechte Zweigsumme bleibt in beiden Extremen drei. Selbst bei versuchsweise gleichem Massebeitrag jedes Kontakts blieben Gesamtmasse und sämtliche Zweigsummen gleich. Eine Ansammlung von Einträgen in einer Matrix legt keine räumliche Lokalisation ihrer Weltlinien fest. Es fehlen eine Richtungs- und Flächenzuordnung sowie die Entwicklung einer Materieströmung.

Es gibt eine direkte Kontrolle des Bezugs zur BDG-Wirkung. Jeder Kontakt hat die gleiche Verteilung der Intervallgrössen zu seinen Vorgängern, da alle Zweigenden jeweils durch Stammsymmetrien ineinander übergehen. Kein Kontakt liegt in einem anderen Intervall. Folglich sind **sämtliche Nᵢ** für alle fünf D-Klassen gleich. Auch die Nachfolgerzahl eines alten Ortes wächst allein um dreimal die Anzahl der von ihm inklusive erreichbaren Zweigenden. Für die gesamte Ordnung bleiben alle Fₖ und Pₖ gleich. Dieses Ergebnis gilt für die vollständige endliche Ordnung. Es ersetzt keine Rechnung in einem spezifizierten Ausschnitt mit zusätzlichem Aussenraum.

Die folgende direkte Prüfung benutzt die strikten Vorfahrenmengen des Referenzkerns und enumeriert alle 55 benannten Matrizen. Ergebnis für D = 0, 2, 3, 5, 9 sind 1, 18, 12, 18, 6 Matrizen. Alle haben (N₁,N₂,N₃,N₄) = (272,312,364,338) und **35 maximale Orte**, darunter neun Kontakte. Maximalität allein kennzeichnet diese neun somit nicht. Die gleichen Intervallzahlen ergeben bei einheitlicher Normierung den gleichen diskreten BDG-Wert nach Gl. (3). Das schliesst andere, unabhängig definierte Observablen nicht aus.

```sh
python3 -IBS - <<'PY'
from collections import Counter
from itertools import product
import sys
sys.path.insert(0,'.')
from kern import Order
s=Order()
s.stem(6)
s.stem(6)
A=[s.past[r]|{r} for side in s.pins for r in side[1:]]
H=set()
counts=Counter()
for a,b,c,d in product(range(4),repeat=4):
    m=(a,b,3-a-b,c,d,3-c-d,3-a-c,3-b-d,a+b+c+d-3)
    if min(m)<0: continue
    counts[sum(i*(i-1)//2 for i in m)]+=1
    P=s.past+[A[i//3]|A[3+i%3] for i,k in enumerate(m) for _ in range(k)]
    F=[{j for j,B in enumerate(P) if i in B} for i in range(207)]
    N=Counter(1+len(F[i]&B) for B in P for i in B)
    H.add(tuple(tuple(sorted(C.items())) for C in
                (N,Counter(map(len,F)),Counter(map(len,P)))))
assert len(H)==1
print(sorted(counts.items()),[N[i] for i in range(1,5)],sum(not B for B in F))
PY
```

## Welche physikalische Zuordnung fehlt?

Der [Modellvertrag CST-DUST-MC-001 §§3–5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md#L50-L111) unterscheidet die mitbewegte Materieoberfläche innerhalb der Raumzeit von der Grenze des Rechengebiets. Auf der zeitartigen mitbewegten Oberfläche der Referenz liegt die Staubgeschwindigkeit u tangential. Für die äussere raumartige Einheitsnormale s folgt daher J·s = ρ u·s = 0, auch bei positiver innerer Dichte. Die Masse auf einem raumartigen Schnitt Σ mit zukunftsgerichteter Normale n ist dagegen −∫Σ J·n dΣ. Welche dieser Grössen eine postulierte Kontaktfläche messen soll, müsste zuerst bestimmt werden. Beide Stämme liefern Eltern eines gemeinsamen zukünftigen Orts. Daraus ergibt sich keine orientierte Transportbahn von einem Stamm zum anderen.

Erforderlich wären ein definierter relationaler Schnitt, orientierte und dimensionierte Massenbeiträge, eine Bilanz über mehrere Schnitte samt Rand, eine begründete Vergröberung und ein unabhängiger Abgleich mit bekannten Flüssen, Dichten und räumlichen Volumina. Für Aussagen zur Kaustik bräuchte es ausserdem eine überprüfbare Fokussierung oder den Verlust der Eindeutigkeit des Staubflusses. Ein statischer Wert D liefert weder eine zeitliche Annäherung noch eine Skala dafür.

## Vertragsentscheid

[contract.json, candidate_closure und pilot_test](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/model_contract_v0_1/contract.json#L65-L106) trennt D1 (Träger und 4D-Auswahl), D2 (Staubvariablen, Wirkung, Mass der Materiedaten), D3 (BDG-Normierung, Sektoren und Randterme), D4 (Zustand und Quantenkonsistenz) und D5 (relationale Observablen und Gewichte der Vergröberungsfasern). Die dimensionslose Paarstatistik ist eine mögliche Eingabe für eine künftige Kalibrierung. Sie schliesst keinen dieser Punkte. Aussenraum und Laufmanifest D6–D7 bleiben erforderlich. **PST-FB-01 bleibt SPECIFIED_NOT_ELIGIBLE_NOT_RUN, P3 HOLD.** Keine Änderung des Vertrags, keine Freigabe von N804–807.
