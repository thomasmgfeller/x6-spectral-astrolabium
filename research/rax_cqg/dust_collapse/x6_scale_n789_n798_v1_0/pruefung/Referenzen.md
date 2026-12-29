# N789–798 · Reproduktion der Vorarbeiten

Basis [#682](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/682), [Quellstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse) einschliesslich [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md). Variante II, Λ = 0 vorgegeben. Die offenen Modellanforderungen und P3 HOLD bleiben bestehen.

## Umfang und Ergebnis

Sieben getrennte temporäre Kopien, Linux, Python 3.12.16. Beide SHA-256-Listen je Block bestanden. Die entpackten Prüfbäume waren dateiweise identisch mit den jeweiligen Quellbäumen `pruefung/`. Alle sieben Originalprüfer aus den ZIPs liefen mit Exitcode 0. Die Spalte „Einträge“ zählt die äusseren und inneren Manifestzeilen.

| Prüfbaum | Einträge | SHA-256 des ZIP |
|---|---:|---|
| [N579–618](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung) | 23 / 17 | `c813c85f440448fab976be05a91def152746a01cd425ef55217324804ac39c48` |
| [N659–698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung) | 24 / 18 | `5c8cb45f007b8729116ee20841aa5794420baae3c92270193080b9af8c8555c4` |
| [N699–738](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung) | 24 / 18 | `1d318988e08a9743765dd372000e52402ea64aa48b338c77d427fb121378104b` |
| [N749–758](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung) | 25 / 19 | `d640cf4376d9476006c5aa6ec1bfedca2fa2c81c2ce5f954980c1fb2311f0c8c` |
| [N759–768](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/pruefung) | 23 / 17 | `d900ebc6cd33baab6a9c6a3b11a4fc838cd5ddd52989de8603f6bf177d5c789a` |
| [N769–778](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n769_n778_v1_0/pruefung) | 20 / 14 | `29bd44f43e1974fed0b470c2c4235256d116a2264ba57f57548b3af6c4bcb5c9` |
| [N779–788](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung) | 27 / 21 | `69b9f74143adde4b4495ffd411cd6e030c8bd12b83fb0868b56bb5002b0fdb47` |

## Für den Vergleich relevante Befunde

* N610, N616–617 (`auswahl.py`). Für t = 0, 1/14 und 2/7 je 512 Vorschläge. Bedingt auf drei Vorschlagskanten hat jede Seite das Profil (1,1,1) mit Wahrscheinlichkeit 9/28. Gemeinsame perfekte Paarung hat bedingt die Wahrscheinlichkeit t. Bei 19 Paaren gleich grosser, nichtleerer Restmengen prüft der Code die Annahme ganzer nichtleerer Teilpaarungen. Ein bestimmter Einzelvorschlag hat Gewicht 256/19683. Die Wartezeitrechnung setzt frische Ziehungen nach Annahme und Ablehnung voraus. Der Nachweis für das gesamte Intervall und das Gesetz abgeschlossener Runden gehören zu N780.
* N689–698 (`verify.py`). 2 258 074 beschriftete Zustände ergeben 66 092 Klassen einschliesslich Stopp, davon 775 blockiert, 203 mit späterem Verlust und 65 114 mit Gewinnstrategie. Diese Analyse der deterministischen Auswahl verwendet die Paarbelegung. Sie liefert kein Wahrscheinlichkeitsmass für die Endklassen.
* N709–714 (`partner.py`). Bei frischen gleichverteilten Paarungen ergeben sich nach zwei Runden 6, 18 und 12 Fälle unter 36 geordneten Folgen. Nach drei Runden ab leerer Matrix zählt J für 12 von 216 Folgen. Das ergibt 1/18 unter der dortigen Ziehungsannahme. Die Übertragung auf eine vorgegebene erste Paarung und auf die Vorschlagsregel ist eigens zu begründen.
* N749–758 (`ordnung.py`, `kontrolle.py`). 201 Orte fixiert, 2 592 zulässige Folgen unter 9! Nachordnungen von neun verschiedenen Zusatzkontakten. N753 STOP. Diese Auswahl ist im neuen Experiment unzulässig.
* N759–768 (`kegel.py`). Im geprüften 210-Orte-Beispiel 4 474 strikte Relationen und je 64 Vorfahren pro Kontakt ohne andere Kontakte darunter. N763 STOP, N764–766 NOT_RUN.
* N769–778 (`pfade.py`, `kontrolle.py`). Die erneute Zählung liefert 2 592 von 362 880. N773 STOP für die strikte CSG-Deutung, N774–777 NOT_RUN. Eine bedingte Endstatistik ändert diesen Beschluss nicht.
* N779–788. Der Prüfer bestätigt für die bei 201 Orten fixierte erste Paarung I die Massen 2/36 und 720/8100 für J und die unabhängige Zählung 64/720. Totale Variation 1/10 bei den damaligen fünf unmarkierten Klassen. Die 168 Absorptionsgleichungen des Zählerprotokolls werden bei beiden Endpunkten und t = 1/14 erneut exakt geprüft. N783 PASS gilt nur für die dortige Konditionierung. Die klassische Hauptrechnung von N792 kann diese Pfadgewichte nicht einfach übernehmen.

Die Reproduktion prüft die publizierten Programme und ihre gespeicherten Prüfwerte. Sie umfasst keine unabhängige Neuentwicklung dieser Programme, keine Messung und keine erneute Freigabe gesperrter Arbeiten.

## Ausführung ab Repository-Wurzel mit Bash

```bash
set -euo pipefail
base=341b635d119176716de68a1f8ae834395d69bd62
for d in research/rax_cqg/dust_collapse/x6_scale_n{579_n618,659_n698,699_n738,749_n758,759_n768,769_n778,779_n788}_v1_0; do
  (
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    git archive "$base:$d" | tar -x -C "$tmp"
    cd "$tmp"
    sha256sum --quiet -c SHA256SUMS
    sha256sum *_Pruefpaket.zip
    wc -l SHA256SUMS
    unzip -qq *_Pruefpaket.zip
    diff -qr pruefung X6_SCALE_*/
    cd X6_SCALE_*/
    sha256sum --quiet -c SHA256SUMS
    wc -l SHA256SUMS
    ulimit -v 2097152
    timeout 900 python3 -IBS verify.py
  )
done
```

## Zusätzliche Kontrolle zur Stammstruktur für N789–792

Die Referenzdatei kern.py ist mit der von #682 bytegleich (SHA-256 a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade). Die folgende Prüfung verwendet nur die strikte Ordnung eines Stamms. Er hat 99 Orte und 1 853 strikte Relationen. Sein Minimum macht den Vergleichbarkeitsgraphen zusammenhängend. Genau die drei Zweigenden mit Indizes 83, 90 und 97 haben die im Stamm grösste Vorfahrenzahl 31. In der vereinigten Ordnung haben die neuen Kontakte deshalb je 64 Vorfahren. Entfernt man alle neun anhand dieser Zahl, erhält man die beiden ursprünglichen Komponenten eindeutig bis auf Seitentausch.

**Untere Schranke.** Die Funktion check prüft die folgenden erzeugenden Vertauschungen explizit an sämtlichen strikten Vergangenheiten. Die beiden langen Arme können zusammen mit den an ihnen hängenden Dreiern vertauscht werden. Bei festgehaltenen Armen sind die sechs Paare gleicher alter Dreier unabhängig vertauschbar. An jedem der drei Zweige können die beiden Eingangsketten und separat die beiden inneren Zweierketten getauscht werden. Die sechs plus sechs lokalen Vertauschungen wirken auf disjunkten Mengen, der Armtausch verdoppelt die Gruppengrösse erneut. Damit gibt es mindestens 2¹³ Symmetrien bei punktweise fixierten Zweigenden. Die letzten beiden erzeugenden Vertauschungen realisieren zusätzlich alle sechs Permutationen der drei Zweige.

**Obere Schranke.** Nach jeder Fixierung verfeinert upper die Farbklassen durch die Multimengen der Farben von Vorgängern und Nachfolgern bis zur Stabilität. Die noch zulässigen Bilder eines Orts liegen in seiner Farbklasse. Ihre Grösse ist also eine obere Schranke für die Bahngrösse. Nach Fixierung des nächsten Orts setzt die Rechnung mit dem Stabilisator fort. Sobald alle Klassen einelementig sind, ist der verbleibende Stabilisator trivial. Das Produkt der Schranken beträgt bei fixierten Zweigenden 8 192 und ohne Fixierung 49 152. Beide Werte erreichen die entsprechenden unteren Schranken.

Für zwei Stämme ergibt sich deshalb der gemeinsame Faktor 8 192² für festgehaltene Seiten und Zweigenden. Hinzu kommen genau diejenigen der 72 Seiten- und Zweigabbildungen, die die Belegungsmatrix erhalten, und die freien Permutationen gleicher Kontakte innerhalb jeder Zelle. Die Zahl 72 allein ist keine Automorphismenzahl der Gesamtordnung.

Diese Kontrolle ist separat ausführbar. Im Verzeichnis dieses Prüfpakets den folgenden Python-Block mit `python3 -IBS -` über die Standardeingabe ausführen.

```python
import sys
from math import prod
sys.path.insert(0, '.')
import kern

s = kern.Order()
s.stem(6)
P = s.past
V = range(99)
assert len(P) == 99 and sum(map(len, P)) == 1853
assert all(0 in P[i] for i in V if i)
R = [i for i in V if len(P[i]) == 31]
assert R == s.pins[0][1:] == [83, 90, 97] and max(map(len, P)) == 31
F = [{j for j in V if i in P[j]} for i in V]

def upper(fixed):
    c = [(i if i in fixed else -1) for i in V]
    factors = []
    while True:
        keys = {}
        d = [keys.setdefault((c[i], tuple(sorted(c[j] for j in P[i])),
                              tuple(sorted(c[j] for j in F[i]))), len(keys)) for i in V]
        if len(set(c)) == len(set(d)):
            if len(keys) == len(V):
                return factors
            i = next(i for i in V if d.count(d[i]) > 1)
            factors.append(d.count(d[i]))
            d[i] = len(keys)
        c = d

def check(*pairs):
    a = list(V)
    for i,j,n in pairs:
        for t in range(n):
            a[i+t],a[j+t] = a[j+t],a[i+t]
    assert sorted(a) == list(V)
    assert all({a[j] for j in P[i]} == P[a[i]] for i in V)

check((5,14,9),(23,32,3),(29,38,3),(41,50,3),(47,56,3))
for i in range(6):
    check((23+3*i,41+3*i,3))
for i in range(3):
    check((59+6*i,62+6*i,3))
    check((78+7*i,80+7*i,2))
for i in range(2):
    check((59+6*i,65+6*i,6),(77+7*i,84+7*i,7))
for fixed,expected in [(R,2**13),([],6*2**13)]:
    f = upper(fixed)
    assert prod(f) == expected
    print(fixed, f, prod(f))
```
