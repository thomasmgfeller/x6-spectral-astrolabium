# N780 und N782 · Unabhängige Kontrolle

[Programm](kontrolle.py) · [Ausgabe](kontrolle.json) · [N610, N616 und N617](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md)

Die Rechnung verwendet ausschliesslich ganze Zahlen und rationale Brüche. Der Befehl `python3 -IBS kontrolle.py` liefert die Ergebnisse als JSON. Es gibt keine Eingaben aus der Hauptrechnung.

## Von den Vorschlägen zur nächsten vollständigen Paarung

Nach einem Zählergleichstand betrachten wir die innerhalb des laufenden Dreiers schon besetzten Paare als Teilmenge S eines 3×3-Felds. Eine erfolgreiche Ergänzung benutzt weder eine belegte Zeile noch eine belegte Spalte und jede neue höchstens einmal. Daher sind die Zwischenstände partielle Paarungen. Es gibt 1 leere, 9 einfache, 18 doppelte und 6 vollständige Paarungen. Bei jeder der 28 unvollständigen beginnt die Probe mit allen 512 möglichen Vorschlägen G. Ein leerer oder abgelehnter Vorschlag belässt S unverändert. Sonst entsteht die Vereinigung. So behandelt der Test auch gleichzeitig angenommene Paare, ohne eine Binnenreihenfolge zu erfinden.

Für k ausgewählte Zellen hat jeder Vorschlag ausser bei k = 3 das Gewicht 2^(9−k)/3⁹. Die Gesamtmasse der Dreier bleibt 1 792/6 561. Innerhalb dieser Masse klassifiziert die Kontrolle die Vorschläge nach der Zahl ungeordneter Paare von Zellen, die eine Zeile bzw. eine Spalte teilen. Die beiden Zahlen werden sortiert. Die Gewichte gelten jeweils für die ganze Zeile der Tabelle und werden gleichmässig über deren Vorschläge verteilt.

| Geteilte Linien | Anzahl | Bedingte Masse bei k = 3 |
|---|---:|---:|
| (0, 0) | 6 | t |
| (0, 1) | 36 | 4/7 − 2t |
| (1, 1) | 36 | 5/14 + t |
| (0, 3) | 6 | 1/14 |

Für jede vollständige Paarung Q setzen wir als Kandidaten für ihre Abschlusswahrscheinlichkeit h(S,Q) = 1/(3−|S|)! an, wenn S in Q enthalten ist, sonst 0. Am Rand der sechs Vollbelegungen ist das genau der Indikator des gewünschten Ziels. Im Inneren prüfen wir für jede Kombination von S und Q die Gleichung

    h(S,Q) = Σ_G w_t(G) h(S nach Vorschlag G,Q).

Alle 168 Gleichungen stimmen bei 0 und 2/7 exakt. Weil beide Seiten vor der Auflösung der Selbstschleifen affin in t sind, gilt die Gleichheit auf dem ganzen Intervall. Gleiches gilt für Normierung und Nichtnegativität der Vorschlagsgewichte. Bei 1/14 stellt der Code zusätzlich die ursprüngliche unabhängige Zellverteilung wieder her.

In jedem unvollständigen Zustand existiert mindestens ein erlaubter Einervorschlag der Masse 256/19 683. Die Wartezeit bis zur nächsten Änderung ist daher fast sicher endlich. Jede Änderung vergrössert S. Zieht man den Selbstschleifenterm ab, ist der Koeffizient links strikt positiv. Rückwärts von den Randwerten folgt Eindeutigkeit. Somit ist der geprüfte Kandidat die tatsächliche Abschlusswahrscheinlichkeit.

Jede vollständige Paarung entsteht aus dem leeren S mit Wahrscheinlichkeit 1/6. Am nächsten Gleichstand sind alle Zähler gemeinsam um eins erhöht. Die Regel hängt vor dem Stopp nur von den Minimalstellen ab. Da die weiteren Versuche frisch und unabhängig aus demselben Gesetz ziehen, gilt dieselbe Verteilung unabhängig vom gerade erreichten Dreier. Die beiden Zusatzrunden nach I liegen weit unter der Grenze 37. Das Programm prüft die Vereinigung von I und den beiden Paarungen auf vollständige Belegung. Da es insgesamt neun Kontakte gibt, schliesst diese Bedingung Wiederholungen genau beim Ziel J aus. Die summierte Zielmasse ist 1/18.

## Kontrolle des bedingten klassischen Werts

Unter der in N781 gesondert zu begründenden Gleichgewichtung der balancierten Wörter genügt eine zufällige Zuordnung von sechs unterscheidbaren linken zu sechs unterscheidbaren rechten Anschlüssen. Jeder Zweig stellt je zwei. Fixiert man die Reihenfolge der linken Zweigbuchstaben in einem Wort, hat jede balancierte rechte Buchstabenfolge genau (2!)³ Anschlusszuordnungen. Die linke Reihenfolge darf für das Ziel J festgehalten werden, weil eine gemeinsame Positionspermutation die fertige Paarmatrix unverändert lässt.

Die vollständige Aufzählung der 6! Zuordnungen findet 64 Treffer. Für J muss jeder Zweig beide anderen Zweige je einmal erreichen. Jeder der sechs Zweige kann seine zwei Anschlüsse auf die beiden nötigen Kanten in zwei Weisen verteilen. Das ergibt (2!)⁶ = 64 und damit 64/720 = 4/45. Die Anschlussmarken werden nach der Zuordnung verworfen. Die Kontrollzählung allein liefert kein Gesetz für klassische Geburten.
