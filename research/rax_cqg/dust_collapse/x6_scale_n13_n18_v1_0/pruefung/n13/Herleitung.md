# N13 · Welche Unterschiede sind physikalisch?

**Die Antwort hängt davon ab, welche Messrollen erhalten bleiben.** Im Sieben-Orte-Beispiel kehrt sich bei derselben Wachstumswahrscheinlichkeit die Rangfolge zweier Formen um, wenn man die Rollen festhält. In den beiden grossen Ordnungen verdoppelt sich die Zahl der natürlich beschrifteten Möglichkeiten, sobald man die Kopplungswerte mitführt. Beide Aussagen betreffen Zählungen. Ob die Zusatzdaten physikalisch zugänglich sind, ist gesondert zu begründen.

## Vier verschiedene Vergleiche

Eine endliche strikte Ordnung C besteht aus den Orten und allen vergleichbaren Paaren. Eine Umbenennung, die die Relation erhält, heisst Automorphismus. Bei messbaren Markierungen fordern wir zusätzlich deren Erhaltung. Zwei Darstellungen derselben so definierten Struktur bilden einen Isomorphietyp. Wer Unterschiede der Markierungen ignoriert, betrachtet eine gröbere Frage.

Mit n Orten, A Automorphismen und E linearen Erweiterungen gelten folgende Anzahlen pro Form.

- Unmarkierte Form bei einheitlichem Gewicht je Isomorphietyp: eins.
- Beliebig nummerierte Relationen: n! / A.
- Natürlich nummerierte Relationen, bei denen jeder Vorgänger eine kleinere Nummer trägt: E / A.
- Festgelegte Rollen an Geburtspositionen: nur die mit diesen Rollen vereinbaren Nummerierungen oder Elternwahlen zählen.

Die ersten beiden Quotienten folgen daraus, dass kein nichttrivialer Automorphismus eine vollständige Nummerierung punktweise festhält. E zählt mögliche Reihenfolgen unterscheidbarer Elemente. Bei verschiedenen Grundmassen muss daher mit unterschiedlichen Vielfachheiten korrigiert werden. Die Tabelle unten behandelt die natürliche Beschriftung des gesamten Graphen oder die Wahl einer Elternmenge in einem bereits festgelegten Schema. Das sind verschiedene Stichprobenräume.

## Kontrolle und Erweiterung der N5-Familie

Auf einen Ursprung folgen m ≥ 1 unvergleichbare Geschwister. Eine Kette aus b ≥ 2 weiteren Orten beginnt oberhalb von genau k dieser Geschwister, 1 ≤ k ≤ m. Der Schlussort liegt über allen. [N5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n5/Herleitung.md) verwendet m = 3, b = 2. Der Fall k = 2 besitzt dort keine innere stationäre Lösung, bleibt aber als Ordnung in der Zählung.

Die Geschwister zerfallen in zwei austauschbare Gruppen. Der Ursprung, die Kette und das Ende sind einzeln gekennzeichnet durch ihre strukturellen Positionen. Damit ist A = k! (m−k)!. Die Ordnung hat L = 2m + b Links und U = m(m−1)/2 + b(m−k) unvergleichbare Paare. Vor Endpunkt und nach Ursprung stehen m+b frei zu nummerierende Orte. Von deren (m+b)! Reihenfolgen hat genau 1/b! die vorgegebene Kettenreihenfolge. Unter diesen steht in genau einem von binom(k+b,b) relativen Mustern die ganze Gruppe der k gewählten Geschwister vor der Kette. Daraus folgt

    E = (m+b)! / [b! binom(k+b,b)]
    W = E/A = binom(m+b,m−k).

Der Test vergleicht die Formel in 45 Fällen mit expliziten Reihenfolgen und einer Rekursion über Ideale. Der N5-Befund aus der Vorarbeit wird reproduziert.

| k | L | U | E | A | W | Elternwahlen im festen Schema |
|---|---|---|---|---|---|---|
| 1 | 8 | 7 | 20 | 2 | 10 | 3 |
| 2 | 8 | 5 | 10 | 2 | 5 | 3 |
| 3 | 8 | 3 | 6 | 6 | 1 | 1 |

In der [transitiven Perkolation bei Rideout und Sorkin](https://arxiv.org/pdf/gr-qc/9904062#page=7) wird jedes mögliche Vorwärtspaar mit Wahrscheinlichkeit p unabhängig angeboten und danach die transitive Hülle genommen. Für eine vorgegebene natürliche Beschriftung sind alle Links erforderlich und alle unvergleichbaren Paare ausgeschlossen. Die übrigen Angebote sind frei. Daher beträgt ihr Gewicht p^L (1−p)^U. Jede endliche Ordnung hat für 0 < p < 1 positives Gewicht. Für m > 1 ergibt sich das Verhältnis k = 1 zu k = m

    alle natürlichen Nummerierungen: binom(m+b,m−1) (1−p)^[b(m−1)]
    festes N5-artiges Schema:        m (1−p)^[b(m−1)].

Im zweiten Versuch werden die ersten m Geburten nach dem Ursprung als Geschwister verlangt und die nächsten b als Kette. Der Faktor ist die Anzahl der möglichen Elternmengen für den Kettenanfang. In jeder Zeile mit Vorfaktor B herrscht Gleichstand bei p = 1 − B^(−1/[b(m−1)]). Für N5 und p = 1/4 folgen **405/128 > 1** und **243/256 < 1**. Die Vorliebe wechselt allein mit der Rollenfestlegung. Bei p = 1/2 erhält man 5/8 und 3/16. Die Verhältnisse vergleichen nur zwei Klassen. Weitere Ordnungen tragen ebenfalls Gewicht.

## Anwendung auf die beiden Stämme mit ihren Hilfsenden

Die Ordnungen stammen aus [I1.36](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/pruefung/a36/test.py). C enthält auch vergleichbare Paare mit Koeffizient null. Die Spalten c verlangen zusätzlich die Erhaltung sämtlicher Kopplungswerte. Uhren, Gewichte und weitere Rollen werden hier nicht als Markierungen verwendet.

| Stamm mit Hilfsenden | Ideale | E | A(C) | A(c) | W(C) | W(c) |
|---|---|---|---|---|---|---|
| N25 + 2 | 1 402 | 807 683 506 104 | 4 | 2 | 201 920 876 526 | 403 841 753 052 |
| N26 + 2 | 1 546 | 4 930 101 576 576 | 8 | 4 | 616 262 697 072 | 1 232 525 394 144 |

Die Rekursion entfernt jeweils ein minimales Element und summiert die Anzahlen der Fortsetzungen, mit eins als Wert für die leere Menge. Die Gegenrechnung entfernt maximale Elemente. Beide Zählungen stimmen einschliesslich der Zahl der besuchten Restmengen überein. Jede Symmetrie erhält die Anzahlen strikter Vorgänger und Nachfolger. Innerhalb der so eingegrenzten Klassen werden alle Permutationen direkt geprüft. Eine Umnummerierung wiederholt die Rechnung. Insbesondere vertauscht die nackte Ordnung 17 und 20 gemeinsam mit den Hilfsenden. Die ungleichen Kopplungen an 18 verhindern diesen Tausch bei c.

## Grenze

Kein Zähler ermittelt die physikalischen Messrollen oder die stationäre Auswahl aus N5. Eine Wirkungsphase exp(iS/ℏ) gehört zur Amplitude. Bei kohärenten Alternativen enthält das Quadrat der summierten Amplitude Kreuzterme. Ein physikalisches Quantenmass benötigt zusätzlich eine begründete Paarung der Historien und Randdaten. Eine positive Perkolationswahrscheinlichkeit liefert diese nicht. Die [Historiengewichtung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/history_weighting_v0_1) und die [Schnittprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/histories_v0_1) bleiben massgebend. Die offene Rollenwahl motiviert in N14 einen konkreten Anschluss statt einer Umdeutung der Vielfachheit.

[Plan](Plan.md) · [Rechnung](test.py) · [Ausgabe](Lauf.txt) · Interne Prüfung, P3 HOLD.
