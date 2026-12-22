# I1.8 · Was vor der Geburt von 16 feststeht

## 1. Frage und Satz

Sei $T$ der bisherige und $T'$ der zusätzliche Ausgang in der [Zusatzprobe D](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/Zusatzplan.md). Beide haben dieselbe freie Endzeit und je die Hälfte des bisherigen Endgewichts. Sei $b=1$, wenn 13 direkter Elternteil von $T'$ ist, und sonst $b=0$. Die betrachteten Ordnungen D1 bis D7 benennen die beiden Ausgänge nach ihrer Rolle. Im Fall zweier identischer Elternmengen spielt ihre Benennung keine Rolle.

**Satz.** Für den Stamm N26 und jeden gemeinsamen Eingang $q=(m,D,a,s,W)$ in den geprüften Quadern ist $b$ unter den zulässigen Fortsetzungen der Familie D mehrdeutig. Dies gilt sogar bei Kenntnis aller festen frühen Felder, Kopplungen, Reaktionen, der gesamten Präparation, des Schalterergebnisses und der unveränderten I1.6-Nachrichten. Es genügt der Vergleich D1 gegen D2. Soll die zweite Elternmenge von der ersten abweichen, genügt D2 gegen D4 überall dort, wo beide zulässig sind. Im zweiten Paar scheitert auch jede gemeinsame Schätzung für $w_{16}$ innerhalb der festgelegten Toleranz.

Der Satz prüft, ob die bisherigen Eingaben und Gleichungen das Bit logisch erzwingen. Ein zusätzliches Gesetz kann die Menge der erlaubten Fortsetzungen verkleinern. Die ursprüngliche I1.6-Wachstumsregel erzeugt von sich aus nur einen Ausgang.

## 2. Exakte Übereinstimmung der Vergangenheit

Der [Prüfer](vergangenheit.py) rekonstruiert die Ordnungen aus den Stammrelationen und den unteren Abschlüssen der direkten Elternmengen. Er vergleicht jede Relation mit [I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.py). Für alle 14 Kombinationen aus Stamm und Variante gilt

$$
P=J^-(16)=\{0,1,2,15\},\qquad 0\prec1\prec2\prec15\prec16.
$$

Die einzige direkte Elternstelle von 16 ist 15. Die folgende Tabelle enthält die aus den Zwischenereignissen neu berechneten Kopplungen, die Uhren, die Gewichte und die Sollreaktionen. Die Spalten der Kopplungen sind nach der Reihenfolge $0,1,2,15$ geordnet.

| Ort | Eingehende Kopplungen | Zeit | Gewicht | Reaktion |
| --- | --- | --- | --- | --- |
| 0 | keine | $0$ | $1/8$ | $J_0(m,D)$ |
| 1 | $1$ | $1$ | $1/8$ | $J_1(m,D)$ |
| 2 | $-9,1$ | $2+32/2^{21}$ | $1/8$ | $J_2(m,D,s)$ |
| 15 | $16,-9,1$ | $196609/65536$ | $0$ | $0$ |
| 16, nur Eingang | $-8,16,-9,1-\epsilon$ | durch $F_{16}=0$ | zu bestimmen | $0$ |

Hier ist $\epsilon=10^{-11}$. Die ersten drei Reaktionen sind exakt die Funktionen des [Schalters](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schalter.py) und der [stationären Vorbereitung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/pruefung/entwurf.py). Der Schalterimpuls $P_{15}=\mu-s\delta$ ist vom Quellwert $p_{15}=J_{15}=0$ zu unterscheiden. Die vier Quellwerte summieren sich zu null. Daher entfällt auch der gemeinsame Zeitversatz an 15. Die grössere Information, sämtliche Quellen und $q$ zu kennen, ändert die Mehrdeutigkeit nicht.

Die vier frühen Felder sind ausdrücklich feste Grössen im Gleichungssystem. Keine spätere stationäre Neuberechnung kann ihre Werte ändern. Das Argument für die Reaktionen bezieht sich auf eine fertige zulässige Lösung. Einzelne zukünftige Beiträge zu diesen Reaktionen sind bei Geburt noch nicht berechnet. Würde ein Beobachter dennoch die endgültige Summe jeder Zeile kennen, wäre auch sie in beiden Fortsetzungen gleich.

Der [Vorwärtskanal von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py) gibt von 2 über 15 die Beträge $A\hat x$ und $(B+\ell)\hat y$ weiter. $A,B,\ell$ sind die festen lokalen I1.6-Koeffizienten und $\hat x,\hat y$ die eingefrorenen Vorhersagen. Ihre Berechnung enthält keinen Parameter für die zweite Elternmenge. Der Prüfer ruft den alten Lauf an allen 168 Eingaben auf und vergleicht die Nachrichten mit den exakten Brüchen der [Prognosen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/Prognosen.json). Für Zwischenwerte folgt die Gleichheit aus derselben Funktionsvorschrift. Diese Nachrichten sind zusätzliche frühe Informationen aus der bisherigen Vorschrift. Ihre Vorhersagen als exakte stationäre Gewichte jeder neuen Ordnung vorzuschreiben wäre eine weitere Bedingung.

### Selbst die gesamten Schnittlasten trennen die Varianten nicht

Betrachte die Summe aller aus $i\in P$ nach ausserhalb von $P$ gerichteten Beiträge. Mit $G_i=\sum_{h\prec i}c_{hi}(t_i-t_h)$ gilt in jeder zulässigen Lösung

$$
L_i=\sum_{j\notin P,\,i\prec j} c_{ij} w_j(t_j-t_i)
   = J_i + w_iG_i-\sum_{j\in P,\,i\prec j}c_{ij}w_j(t_j-t_i).
$$

Die rechte Seite besteht ausschliesslich aus den Daten der Tabelle. Somit stimmen sogar die vier Lasten getrennt überein. Insbesondere ist $L_{15}=0$. Beim Summieren über $P$ heben sich alle inneren Beiträge auf und $\sum_{i\in P}L_i=\sum_{i\in P}J_i$.

Die einzelne Last von 15 nach 16 wäre dagegen ein exakter Ersatz für die gesuchte Ausgabe. Es gilt

$$
 f_{15,16}=(1-\epsilon)(t_{16}-t_{15})w_{16},\qquad
 (1-\epsilon)(t_{16}-t_{15})>1.
$$

Die Zeitgleichung $F_{16}(x)$ hat die feste quadratische Leitkonstante $-\epsilon$ und bereits bei $x=t_{15}$ negative Ableitung. Die Vorzeichen an $4{,}00025$ und $4{,}00027$ sind positiv bzw. negativ. Damit existiert nur eine zeitlich zulässige Nullstelle, die für alle Fortsetzungen dieselbe ist. Folglich trennen D2 und D4 im Stamm N26 die einzelnen Kantenlasten bei gemeinsamer Zulässigkeit um mehr als $4{,}50\cdot10^{-9}$. Wer die einzelne Last im Voraus übermittelt, müsste bereits wissen, wie sich die gesamte Last aufteilt.

## 3. Kein Ausweg über eine Reihenfolge

In keiner der 14 Ordnungen gilt $13\prec16$ oder $16\prec13$. Im Modell liegen 13 und 16 auf verschiedenen Zweigen. Eine zulässige numerische Zeit ist von der Reihenfolge zu unterscheiden, in der eine partielle Ordnung aufgelistet wird. Die [globalen Zeithüllen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/drittes.md) werden für alle gemittelten Endspalten erneut geprüft. In jeder zulässigen Lösung der betrachteten Familie gilt

$$
4{,}81242 < t_{13} < 4{,}81247,\qquad
4{,}00025 < t_{16} < 4{,}00027,\qquad
t_{13}-t_{16}>0{,}81215.
$$

Eine nach dieser Uhr sortierte Folge enthält 13 erst nach 16. Eine rein ordnungsverträgliche Auflistung kann dagegen beide Reihenfolgen enthalten. Schon früher gelistete Orte wie 3, 4, 5 oder 6 sind keine Vorgänger von 16. Ihre aus der fertigen stationären Lösung abgelesenen Felder gehören nicht zu den Daten von $P$.

### Vollständige Zählung

Für ein Ordnungsideal $I$ unmittelbar vor 16 muss $P\subseteq I$ und $16\notin I$ gelten. Sei $A(I)$ die Zahl zulässiger Reihenfolgen innerhalb von $I$. Sie ergibt sich rekursiv durch Entfernen jedes maximalen Elements, mit $A(\varnothing)=1$. Sei $B(I)$ die Zahl vollständiger Fortsetzungen ab $I$. Sie ist die Summe der Fortsetzungszahlen nach Hinzufügen je eines Orts mit allen Vorgängern in $I$. Für die volle Menge gilt $B(V)=1$.

Der Prüfer erfasst bei jedem möglichen Schritt zu 16 das Paar $A(I),B(I\cup\{16\})$. Die Summe der Produkte ergibt unabhängig die gesamte Zahl der linearen Erweiterungen. Er vergleicht ausserdem die vollständige induzierte Ordnung auf jedem dieser $I$.

| Grösse | Alle | Darin 13 vor 16 |
| --- | ---: | ---: |
| Mögliche Mengen unmittelbar vor 16, je D-Fall | 80 | 20 |
| Unterschiedliche geordnete Folgen bis unmittelbar vor 16, je D-Fall | 452 058 | 378 680 |
| Vollständige lineare Erweiterungen in N26, D2 | 56 077 648 272 | 5 087 404 512 |
| Vollständige lineare Erweiterungen in N26, D4 | 55 413 392 592 | 5 087 404 512 |

Die vollständige Menge der geordneten Präfixe ist in allen 14 Fällen identisch. In dieser Aussage geht es um bezeichnete Orte und ihre Ordnung. Sie umfasst keine stationären Felder ausserhalb von $P$. Die abweichende Anzahl späterer Fortsetzungen macht die jeweilige Gesamtzahl zu einer globalen Information. Aus der Zählung folgt keine Wahrscheinlichkeitsverteilung.

## 4. Zwei Gegenbeispiele und eine verschärfte Kontrolle

Für N26 haben die vier relevanten Varianten folgende direkten Eltern am zweiten Ausgang.

| Fall | Direkte Eltern von $T'$ | $b$ | Zulässige Rastereingaben |
| --- | --- | ---: | ---: |
| D1 | 11, 13, 23, 24 | 1 | 84 |
| D2 | 23, 24 | 0 | 84 |
| D3 | 11, 23, 24 | 0 | 76 |
| D4 | 13, 23, 24 | 1 | 75 |

D1 und D2 sind im ganzen Bereich zulässig. Bei beiden hält die I1.6-Prognose für beide frühen Gewichte die Fehlertoleranzen ein. Somit erzwingt selbst die Zusatzforderung, beide frühen Toleranzen einzuhalten, keine eindeutige Entscheidung über 13. Die vollständige unveränderte Feldbelegung ist eine strengere Forderung.

D2 und D4 unterscheiden sich als Ordnungen durch die einzige zusätzliche Relation $13\prec T'$. Der [Nachweis von I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) gibt bei gemeinsamer Zulässigkeit $|x_{\rm D4}-x_{\rm D2}|>4{,}50\cdot10^{-9}$ für $x=w_{16}$. Für jede gemeinsame Schätzung $h$ ist dann

$$
 \max(|x_{\rm D2}-h|,|x_{\rm D4}-h|)
 \geq \tfrac12|x_{\rm D4}-x_{\rm D2}|
 > 2{,}25\cdot10^{-9}.
$$

Bei D3 und D4 sind sogar die Anzahl direkter Eltern und die Anzahl sämtlicher Relationen gleich. Sie sind an 67 Rastereingaben gemeinsam zulässig, unter anderem in L bei $D=1941$, $a=0$, $W=2049$. Auch diese beiden zusätzlichen globalen Zählwerte genügen daher zur sicheren Entscheidung über 13 nicht. Die obige Schranke für den Gewichtsfehler ist für das Paar D2 und D4 gezeigt.

## 5. Was ein Entscheidungsverfahren mindestens offenlassen muss

Wir gruppieren die [1 176 Rasterzeilen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/Transfer.json) nach der vollständigen Eingabe und zählen jede zulässige Elternmenge je Eingabe einmal. D1, D2 und D5 fallen in N25 zusammen. In jeder Gruppe seien $r_0$ und $r_1$ die Anzahlen für $b=0$ und $b=1$. Jeder totale binäre Entscheider auf den frühen Daten macht bei gleicher Gewichtung der Fälle mindestens $\min(r_0,r_1)$ Fehler. Ein Verfahren, das niemals irren darf, muss bei $r_0r_1>0$ die gesamte Gruppe offenlassen.

| Auswahl in D1 bis D7 | Fälle | Eingaben mit Lösung | Mehrdeutige Eingaben | Mindestfehler | Nötige Enthaltungen |
| --- | ---: | ---: | ---: | ---: | ---: |
| Einschliesslich identischer Endspalten, ohne Doppelzählung | 410 | 168 | 91 | 158 | 333 |
| Nur geänderte Endspalten | 242 | 91 | 75 | 75 | 217 |

Für die erste Zeile sind alle 84 Eingaben in N26 mehrdeutig, in N25 die sieben zulässigen D4-Eingaben. Die 77 übrigen N25-Eingaben lassen nur die ursprüngliche Elternmenge zu. Die Fallzählung bewertet die sichere Bestimmung des Bits, unabhängig von der Genauigkeit der Gewichtsprognose.

Stellt ein Entscheider bei gleicher Eingabe mit Wahrscheinlichkeit $p$ auf 1, so sind bei identischer Verteilung seiner internen Zufallsquelle in beiden Fortsetzungen die bedingten Fehlerraten $p$ und $1-p$. Ihr Maximum beträgt mindestens $1/2$. Auch für die beiden disjunkten Toleranzintervalle von D2 und D4 können die Trefferwahrscheinlichkeiten einer gemeinsamen Ausgabeverteilung zusammen höchstens eins betragen. Eine Zufallsquelle, die den späteren Abschluss selbst festlegt oder mit ihm korreliert ist, ändert die Voraussetzung des Satzes.
