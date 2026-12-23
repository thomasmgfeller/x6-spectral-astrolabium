# I1.18 nachgezählt · Geburtsfolgen, Beschriftungen und Gewichte

**Die beiden Zahlen 11 713 528 128 und 55 299 285 696 stimmen.** Sie zählen pro fester Rollenzuteilung lineare Erweiterungen der beiden Referenzordnungen mit unterscheidbaren Ereignisnamen. In einer linearen Erweiterung steht jedes Ereignis hinter allen seinen Vorgängern. Die Zählung allein bestimmt weder die Wahrscheinlichkeit einer Kausalmenge noch eine physikalische Entropie oder eine optische Amplitude.

## Was genau gezählt wird

Die [Referenz I1.18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcb68de7474f44ef7260e22cba521fe3479a3314/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung) dokumentiert die Anschlüsse in `Rolle.md`, Abschnitte 3 und 4, die Erzeugung in `rolle.py` und die Zahlen in `Lauf.txt`, Zeilen 1 bis 4. Der neue [Prüfer](ordnung.py) importiert keine dieser Dateien. Er setzt die direkten **Nachfolger** separat auf und entfernt mögliche letzte Ereignisse. 4 und 5 sind das Paar, 6 trägt die Einzelrolle E. Die anderen beiden Zuteilungen sind isomorph. Diese Rechnung bezieht sich auf die ursprüngliche Paarregel. Die gesonderte Existenzkonstruktion mit 18 Enden hat eine andere Ordnung.

| Grösse | N25 | N26 |
|---|---:|---:|
| Gemeinsame Kinder | 23 | 23 und 24 |
| Eltern jedes der beiden Enden | 23 | 11, 13, 23, 24 |
| Ereignisse nach der Endteilung | 26 | 27 |
| Direkte Ordnungskanten | 41 | 51 |
| Vergleichbare Paare | 205 | 225 |
| Unvergleichbare Paare | 120 | 126 |
| Ideale einschliesslich leer und voll | 506 | 518 |
| Zulässige Einzelschritte zwischen Idealen | 1 563 | 1 591 |
| Lineare Erweiterungen $L$ | 11 713 528 128 | 55 299 285 696 |
| E zuerst unter den drei Geschwistern | 3 223 243 584 | 15 270 482 400 |
| E an zweiter Stelle | 3 223 243 584 | 15 270 482 400 |
| E zuletzt | 5 267 040 960 | 24 758 320 896 |
| 11 vor E im Wort | 2 043 797 376 | 9 487 838 496 |

Die Zweignamen stammen vom Graphen mit **einem** Ende. Mit diesem einen Ende ergäben sich 470 bzw. 498 Ideale und 2 139 988 236 bzw. 11 594 604 192 Folgen. Beim verdoppelten Ende umfasst eine direkte Mitgliedsmaske 26 bzw. 27 Bit. Eine 26-Bit-Maske für N26 ist mit einer Sonderbehandlung möglich. Die 0 gehört jedem nichtleeren Ideal an und kann dann implizit bleiben. Ein Index in einer fertigen Idealliste benötigt nur 9 bzw. 10 Bit. Für den Endzähler braucht man 34 bzw. 36 Bit ohne Vorzeichen. Das Originalprogramm verwendet für die Ideale Python-Mengen vom Typ `frozenset`.

## Unabhängige Zählung und Aufwand

Ein Ideal $I$ enthält mit jedem Ereignis alle seine Vorgänger. Jedes zulässige letzte Ereignis $x$ ist maximal in $I$ und umgekehrt. Damit gilt

$$
L(\varnothing)=1,\qquad
L(I)=\sum_{x\in\max I}L(I\setminus\{x\}).
$$

Das ursprüngliche `rolle.py` ermittelt die verfügbaren Nachfolger schrittweise. An jeder möglichen Geburt von E zählt es die zulässigen Präfixe mal die zulässigen Fortsetzungen und addiert deren Produkt für „11 vor E“, wenn 11 bereits im Ideal liegt. Es ergänzt dazu keine Kante.

Die neue Rückwärtsrechnung speichert jedes Teilresultat einmal. Beim Entfernen von E ist genau bekannt, welche Geschwister und ob 11 früher im Wort stehen. Alle Erweiterungen des Restideals tragen dann zu dieser Kategorie bei. Eine zweite Rechnung erzwingt jeweils die Hilfsrelation $11<E$ bzw. $E<11$. Die beiden Zählwerte ergänzen sich zu $L$. Das Einfügen einer solchen Relation ist ein rechnerischer Filter. Im ursprünglichen Graphen bleiben 11 und E unvergleichbar. Würde man die Kante physisch ergänzen, änderten sich die Ordnung und potenziell auch ihre Kopplungen.

Die erste und zweite Rangzahl sind gleich. Falls 11 nach allen Geschwistern kommt, können deren Namen in den drei besetzten Positionen frei permutiert werden. Andernfalls müssen 4 und 5 bereits vor 11 stehen, also ist E zuletzt. Darum ist der Überschuss der dritten Rangzahl genau die Zahl der Folgen mit 11 vor E.

**Die Einheit des Aufwands ist entscheidend.** Bei schon vorliegendem Idealgraphen mit $V$ Zuständen und $K$ Schritten lässt sich $L$ allein mit $K-(V-1)$ Additionen berechnen, indem jede Summe mit ihrem ersten Summanden beginnt. Das sind 1 058 und 1 074 Additionen. Die Konstruktion, Zustandsabfragen, Prüfungen und Nebenstatistiken kosten zusätzlich. Der unabhängige Rückwärtslauf prüft schon im jeweiligen Hauptgraphen 5 983 bzw. 6 269 Kandidaten auf Maximalität. Die Originalroutine besucht für die Vorwärtszählung über drei Zuteilungen und zwei Zweige insgesamt $3(1563+1591)=9462$ Kanten. Die anschliessende Rückwärtszählung kommt hinzu. `verify.py` kontrolliert ferner Prüfsummen, Ansicht, sechs neue Rechenprogramme und die frühere Referenz. Eine Millisekundenangabe für das gesamte Prüfprogramm folgt aus keiner dieser Operationszahlen.

Ein Versuch aller Permutationen müsste $26!$ bzw. $27!$ prüfen. Bereits eine einfache Tiefensuche, die nur mögliche nächste Geburten anhängt, besucht ohne Zusammenfassung gleicher Ideale genau $\sum_I L(I)$ Präfixe. Das sind einschliesslich des leeren Wortes 43 005 329 279 und 191 093 256 635. Die dynamische Programmierung fasst diese Pfade zusammen. Angaben in Jahren setzen einen Algorithmus und einen gemessenen Durchsatz in passenden Einheiten voraus. Der geringe Aufwand hier hängt von der kleinen Zahl an Idealen ab. Eine Antikette mit $n$ Elementen hat $2^n$ Ideale.

## Drei verschiedene Zählungen

Hier wird nur die Ordnung betrachtet. Uhren, Spezialkopplungen und externe Namen können Symmetrien einschränken, wenn sie als zusätzliche Merkmale erhalten werden müssen.

| Grösse | N25 | N26 |
|---|---:|---:|
| Automorphismen der vollständigen Ordnung | 8 | 16 |
| Verschiedene natürlich beschriftete Ordnungsrelationen | 1 464 191 016 | 3 456 205 356 |
| Bahnen der Ideale unter den Symmetrien des gesamten Graphen | 378 | 380 |
| Isomorphietypen der Ideale | 320 | 322 |
| Folgen von Isomorphietypen ohne Kantenmultiplizität | 318 436 840 | 738 902 952 |

Eine natürliche Beschriftung vergibt die Ränge $0,\ldots,n-1$ entlang eines zulässigen Wortes. Zwei Wörter ergeben dieselbe Relation auf diesen Rängen genau dann, wenn eine Ordnungsautomorphie sie ineinander überführt. Die Wirkung auf den Wörtern ist frei, da alle Namen vorkommen. Somit gibt es $L/|\mathrm{Aut}(C)|$ verschiedene solche Relationen. Unabhängig tauschbar sind 4 und 5, 17 und 20 sowie die beiden Enden. In N26 gilt dies auch für 23 und 24. Markiert man beispielsweise 17 und 20 durch verschiedene Quellenwerte, entfällt ihr Tausch.

Die Symmetrien der vollständigen Ordnung zerlegen die Ideale in 378 bzw. 380 Bahnen. Die Zahl der abstrakten Idealtypen ist kleiner. Beispielsweise bilden $\{0,1,2,3\}$ und $\{0,1,2,15\}$ beide eine Viererkette. Im Gesamtgraphen lässt sich 3 aber nicht mit 15 vertauschen.

Der Prüfer ordnet die Elemente jedes Ideals nach der Grösse von Vergangenheit und Zukunft und den entsprechenden Grössen ihrer Vorgänger und Nachfolger. Innerhalb gleicher Merkmalsklassen werden alle Anordnungen berücksichtigt. Bei vollständigen Zwillingen genügt eine Anordnung mit dem Faktor ihrer Fakultät. Das lexikographisch kleinste Tupel der Vorgängermasken ist ein vollständiger Isomorphiecode. Die Anzahl der Anordnungen, die ihn ergeben, ist die Grösse der Automorphismengruppe.

Identifiziert man nach jeder Geburt isomorphe Zwischenordnungen, kann ein Übergang vom Typ $A$ zum Typ $B$ auf mehrere Arten entstehen. Sind $r$ maximale Elemente von $B$ so löschbar, dass jeweils $A$ entsteht, gibt es

$$
m(A,B)=r\,|\mathrm{Aut}(A)|/|\mathrm{Aut}(B)|
$$

verschiedene mögliche Vergangenheiten des neuen Elements in einem festen Vertreter von $A$. Für jede Löschung gibt es $|\mathrm{Aut}(A)|$ Isomorphismen des Restes mit dem Vertreter. Jede mögliche Vergangenheit wird dabei genau $|\mathrm{Aut}(B)|$-mal erzeugt, einmal pro Isomorphismus der erweiterten Ordnung mit $B$. Die Pfadzählung mit diesen Faktoren ergibt nochmals $L/|\mathrm{Aut}(C)|$. Lässt man die Faktoren weg, erhält man die niedrigeren Zahlen der letzten Tabellenzeile.

## Welche Wahrscheinlichkeit ist gemeint?

- **Gleichverteilung über vollständige Wörter.** Der Anteil mit 11 vor E ist rund 17,4482 % bzw. 17,1573 %. Der Anteil ist eine Invariante der betreffenden Ordnung mit bezeichnetem Paar. Ob in einem konkreten Wort 11 vor E steht, hängt von der gewählten natürlichen Beschriftung ab.
- **Gleichverteilung unter momentan verfügbaren Ereignissen des Zielgraphen.** E erscheint mit Wahrscheinlichkeit 1/3 zuletzt unter den Geschwistern, da die verbleibenden Geschwister stets dieselbe Auswahlchance haben. Danach sind E und 11 beide verfügbar. 11 gewinnt mit Wahrscheinlichkeit 1/2. Das Produkt ist 1/6 in beiden Fällen. Der Prüfer bestätigt es mit exakten Brüchen. Dieser Ablauf setzt den Zielgraphen voraus.
- **Beispiel für ein Wachstumsgesetz.** Bei transitiver Perkolation wählt jede neue Geburt unabhängig jedes ältere Element mit Wahrscheinlichkeit $p$ und schliesst transitiv ab. Für eine konkrete natürliche Relation müssen alle $k$ direkten Kanten gewählt sein und alle $u$ unvergleichbaren Paare frei bleiben. Die restlichen Wahlen sind redundant. Die Wahrscheinlichkeit des unbeschrifteten Typs bei seiner jeweiligen Grösse ist daher $(L/|\mathrm{Aut}(C)|)p^k(1-p)^u$. Bei $p=1/2$ erhält man $1\,464\,191\,016/2^{161}$ und $3\,456\,205\,356/2^{177}$. Die Graphen gehören verschiedenen Grössenstufen an. Diese Modellrechnung legt keine Dynamik für X6 fest.

Bei einer diskret kovarianten klassischen Wachstumsregel mit gleichem Einzelgewicht $q_C$ für jede natürlich beschriftete Relation desselben unmarkierten Typs $C$ ist seine Wahrscheinlichkeit auf dieser Stufe $L(C)q_C/|\mathrm{Aut}(C)|$. Bedingt auf diesen Typ mit positiver Wahrscheinlichkeit sind die entsprechenden Relationen gleichverteilt. Werden Übergänge zwischen unbeschrifteten Typen bereits mit $m(A,B)$ gewichtet, darf diese Multiplizität nicht erneut eingerechnet werden.

Die Wahl der natürlichen Beschriftung ist in einer beschriftungsunabhängigen Beschreibung eine Eichfreiheit. Unter einem ausdrücklich uniformen Mass auf den benannten Wörtern beträgt die Shannon-Entropie $\log_2 L$ Bit. Andere Ergebnisräume oder Gewichte ergeben andere Entropien. Ein physikalischer Prozessor muss zusätzlich festlegen, welche Wege experimentell unterscheidbar bleiben und wie ihnen Amplituden oder Wahrscheinlichkeiten zugeordnet werden.

## Reproduktion

Im Ordner mit [ordnung.py](ordnung.py) genügt Python 3.12 mit Standardbibliothek.

~~~sh
python3 -IBS ordnung.py
~~~

Geprüfte Ausgabe

~~~text
N25 | Knoten 26 | 26! = 403291461126605635584000000
Links / Relationen / unvergleichbar 41 205 120
Ideale / Schritte / Kandidaten / Präfixe 506 1563 5983 43005329279
Folgen / 11 vor E / Ränge 11713528128 2043797376 3223243584 3223243584 5267040960
Bruch / lokale Terminwahl / Zählerbits 10644778/61007959 1/6 34
Aut / Zwillinge / Idealbahnen 8 ((17, 20), (4, 5), (24, 25)) 378
Idealtypen / ungewichtete Typpfade / natürliche Beschriftungen 320 318436840 1464191016
Transitive Perkolation p=1/2 1464191016 / 2^ 161
Mit nur einem Ende | Ideale / Folgen 470 2139988236
N26 | Knoten 27 | 27! = 10888869450418352160768000000
Links / Relationen / unvergleichbar 51 225 126
Ideale / Schritte / Kandidaten / Präfixe 518 1591 6269 191093256635
Folgen / 11 vor E / Ränge 55299285696 9487838496 15270482400 15270482400 24758320896
Bruch / lokale Terminwahl / Zählerbits 98831651/576034226 1/6 36
Aut / Zwillinge / Idealbahnen 16 ((17, 20), (4, 5), (23, 24), (25, 26)) 380
Idealtypen / ungewichtete Typpfade / natürliche Beschriftungen 322 738902952 3456205356
Transitive Perkolation p=1/2 3456205356 / 2^ 177
Mit nur einem Ende | Ideale / Folgen 498 11594604192
~~~
