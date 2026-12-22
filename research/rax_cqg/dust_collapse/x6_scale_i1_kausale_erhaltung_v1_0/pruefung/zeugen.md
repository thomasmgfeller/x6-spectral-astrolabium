# I1.10 · Gleiche Vergangenheit, verschiedene stationäre Werte

**Die strikten Vergangenheiten von 3 und 19 lassen bei gleicher Präparation mehrere exakt stationäre Fortsetzungen zu.** Selbst bei identischem Gewicht an 16 können sowohl die Uhr bei 3 als auch das Gewicht bei 19 wechseln. Zwei der Fortsetzungen unterscheiden sich in ihrer Ordnung nur durch eine direkte Verbindung von 13 zu Ausgang A.

Das Ergebnis betrifft die Auswahl unter allen stationären Lösungen des Teilungsmodells. Eine zusätzliche Wachstumsregel kann einen Wert aus der Vergangenheit berechnen und ihn bei der Geburt verbindlich festlegen. Die folgenden Beispiele zeigen, welche Auswahl diese Bindung leisten muss.

## Gemeinsame Eingaben und Ordnungen

Wir verwenden N26, Modus L, $D=1941$, $a=0$, $s=+1$, $W=2049$. Beide Enden sind maximal, unvergleichbar und tragen je $2^{-21}$. Ihre Uhren dürfen verschieden sein. Alle Quellen, Zielreaktionen und lokalen Korrekturen sind dieselben wie in [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/README.md). Ein Stern bezeichnet den exakten stationären Referenzwert, ein Dach die [Polynomvorhersage von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py).

| Ordnung | Direkte Eltern von A | Direkte Eltern von B | Verbindung von 13 |
|---|---|---|---|
| Referenz | 11, 13, 23, 24 | 11, 13, 23, 24 | direkt zu beiden |
| V0 | 12, 23, 24 | 14, 23, 24 | nur indirekt zu B über 14 |
| V1 | 12, 13, 23, 24 | 14, 23, 24 | direkt zu A und indirekt zu B über 14 |

In der Referenz zeigen beide Enduhren die ursprüngliche Endzeit an. Die beiden halben Endbeiträge ergeben exakt den ursprünglichen Beitrag. V0 entspricht dem [ersten Elternpaar von I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md). Der Prüfer bildet für jedes Ende den vollständigen Abschluss nach unten und gewinnt die direkten Eltern daraus zurück. Die einzige zusätzliche Relation von V1 gegenüber V0 ist $13\prec A$.

Wir führen zwei getrennte Vergleiche durch.

1. **Exakter Referenzwert.** Bei $w_{16}=w_{16}^*$ haben die Referenz, V0 und V1 dieselben lokalen Vergangenheiten.
2. **Vorhergesagter Wert.** Bei $w_{16}=\widehat w_{16}$ haben V0 und V1 wiederum dieselben lokalen Vergangenheiten. Der Wert unterscheidet sich von $w_{16}^*$ um weniger als $3\cdot10^{-25}$. Der Prüfer weist ausdrücklich nach, dass der Unterschied von null getrennt ist.

Die Gleichheit der Vergangenheiten gilt jeweils innerhalb eines Vergleichs.

## Was die Ereignisse gemeinsam vorfinden

Es gilt $P_3=\{0,1,2\}$ und $P_{19}=\{0,1,2,15,16\}$. Die erste Vergangenheit ist die Kette $0\prec1\prec2$, die zweite setzt sie mit $2\prec15\prec16$ fort. Ereignisse 3 und 19 sind unvergleichbar. Keine der beiden Vergangenheiten enthält das jeweils andere Ereignis.

Die induzierten Ordnungen und alle eingehenden Kopplungen stimmen überein. An 0, 1, 2 gelten die Zeiten $0,1,2+32/2^{21}$ und die Gewichte $1/8$. An 15 gelten $t_{15}=196609/65536$ und $w_{15}=0$. Die Zeit bei 16 stimmt exakt mit der Referenz überein. Ihr Gewicht ist die gewählte gemeinsame Bindung. Damit sind sämtliche Uhren und Gewichte in beiden strikten Vergangenheiten gleich. Auch die vorgegebenen Reaktionssummen bei 0, 1, 2, 15 und 16 werden in jeder Lösung exakt erreicht. Die einzelnen Flüsse zu späteren Ereignissen stehen bei der Geburt noch aus.

Sogar die Uhr an 19 selbst bleibt gleich. Für $j=16$ und danach $j=19$ sind alle Vorgängerzeiten bereits gleich. Die Differenz der beiden $F_j$-Gleichungen ergibt

$$
0=(t_j-t_j^*)\sum_{i\prec j} c_{ij}(t_j+t_j^*-2t_i).
$$

Der zweite Faktor ist in allen vier geprüften Boxen kleiner als $-1$. Damit folgt die exakte Gleichheit beider Uhren ohne Rückschluss aus gerundeten Stellen.

## Was sich dennoch ändert

Seien $d_3=t_3^*-t_3$ und $d_{19}=w_{19}^*-w_{19}$. Die Tabelle gibt **strikte untere Grenzen** an. Die jeweilige obere Grenze liegt in der angegebenen Spalte genau eine Einheit höher. Die Schranken gelten für beide Bindungen von $w_{16}$. Für die ersten beiden Spalten gelten dieselben Intervalle auch mit $\widehat t_3$ und $\widehat w_{19}$ anstelle der Sternwerte.

| Ordnung | $10^{24}d_3$ | $10^{24}d_{19}$ | $10^6 t_A$ | $10^6 t_B$ |
|---|---:|---:|---:|---:|
| V0 | 31 921 948 872 224 | 1 589 411 729 024 | 9 233 557 | 7 586 662 |
| V1 | 62 267 186 775 320 | 3 100 318 135 018 | 9 262 920 | 7 557 299 |

Schon V0 senkt $t_3$ um rund $3{,}1922\cdot10^{-11}$ und $w_{19}$ um rund $1{,}5894\cdot10^{-12}$. V0 und V1 erfüllen die beiden I1.6-Zielgrenzen von $2{,}2\cdot10^{-9}$ für $w_{16}$ und $5{,}3\cdot10^{-11}$ für $w_{19}$. Beide verfehlen jeweils die [engeren I1.9-Bedingungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) von $10^{-22}$ für $t_3$ und $10^{-17}$ für $w_{19}$ relativ zur exakten Referenz. Sämtliche vorgeschriebenen Gleichungsreste verschwinden, einschliesslich der Differenz bei 17 und 20.

Eine Vorhersage, die für beide Fortsetzungen dieselben lokalen Eingaben liest, gibt für beide dieselbe Zahl aus. Für eine beliebige gemeinsame Schätzung $h$ und die jeweiligen Werte $v_0,v_1$ gilt

$$
\max(|h-v_0|,|h-v_1|)\ge\frac{|v_0-v_1|}{2}.
$$

Aus der Tabelle folgen für den maximalen Fehler mehr als $1{,}51726\cdot10^{-11}$ bei der Uhr 3 und mehr als $7{,}5545\cdot10^{-13}$ beim Gewicht 19. Die beiden Maxima können bei verschiedenen Fortsetzungen auftreten. Die Aussage bezieht sich auf die gleichzeitige Vorhersage sämtlicher zugelassener Fortsetzungen.

## Nachricht und Bindung

In der Vorwärtsrechnung sendet 2 die Eingaben $(m,D,a,s,W)$ an 3. Über 15 gelangen die Beträge $C_{16}=\alpha\widehat w_{16}$ und $C_{19}=(\beta+\ell)\widehat w_{19}$ an 16. Dort wird $C_{19}$ an 19 weitergegeben. Der [Prüfer](zeugen.py) vergleicht diese Nachrichten mit dem unveränderten I1.6-Lauf. Da sie nur von der gemeinsamen Eingabe abhängen, können sie beiden Fortsetzungen identisch beigegeben werden.

Die konkrete Verwendung einer Nachricht ist eine weitere Bedingung. Schreibt etwa 19 zwingend $w_{19}=C_{19}/(\beta+\ell)$ und 3 zwingend $t_3=\widehat t_3$, fallen beide geänderten Fortsetzungen weg. Das Gegenbeispiel erfüllt die stationären Gleichungen und die jeweils genannte Bindung an 16. Es beansprucht keine Erfüllung aller Ausgaberegeln des I1.6-Vorwärtslaufs. Insbesondere beantwortet es nicht, welcher physikalische Mechanismus gerade die Referenzwerte erhält.

## Prüfung

`python3 -IBS zeugen.py` läuft offline mit der Python-Standardbibliothek. Der Prüfer verwendet [die Referenz- und Fixpunktfunktionen von I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.py) und baut die 35 Gleichungen aus der vollständigen Ordnung mit beiden Enden auf. Die Gleichung für $w_{16}$ schliesst das System mit 36 Variablen. Bei der ersten Bindung ersetzt $b_{42}+10^{-76}\xi$ mit $|\xi|\le1$ den unbekannten Referenzwert. Der Referenzlauf schliesst den tatsächlichen Wert in dieses Intervall ein. Die Kontraktion gilt gleichmässig für alle seine Werte. Bei der zweiten Bindung wird das rationale Polynomresultat direkt eingesetzt.

Wie im [Fixpunktnachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md) liegen die normierte Bildschranke unter $1{,}1\cdot10^{-13}$ und die Kontraktionsschranke unter $2{,}1\cdot10^{-13}$ bei Radius $10^{-30}$ je Koordinate. Die Rechnung garantiert Existenz innerhalb jeder geprüften Box. Für jedes Gewicht ausser den vier vorgeschriebenen Nullgewichten gilt $\min(w_i,1-w_i)>9{,}4\cdot10^{-8}$. Für alle Relationen prüft das Programm die strikte Zeitordnung durch Kreuzmultiplikation mit den positiven Nennern an 8, 9 und 10. Alle Tabellenintervalle und Vergleiche werden mit Brüchen geprüft.
