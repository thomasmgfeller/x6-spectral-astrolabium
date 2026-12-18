# Was wissen wir vor Ereignis 21?

X6 · CST-DUST · Autonomie 6 · Interne Begutachtung vom 18. Dezember 2026

## 1. Prüfgegenstand und Reichweite

Der vorgelegte Ausschnitt beginnt mitten im Satz. Wir prüfen die sichtbaren Folgerungen und die Frage nach den drei Anfangsreaktionen anhand des veröffentlichten Satzes in #569. In A6.3 fehlen die drei Bezeichnungen. Als eigene Konkretisierung variieren wir das reelle Stellwort W, die Steifigkeit K und den Impulsvektor p bei fester Tabellenzeile. Es gibt keine unabhängige neue Versuchsserie.

Die Notation folgt dem unveränderten Original im Paket. Zur Reproduktion genügen dessen Nachweis, Modell und Zertifikate. Es gelten die zwei vorgegebenen endlichen Ordnungen mit sechs speziellen Kopplungsänderungen und dem offenen Ausgang aus Variante A. Setze $s=2^{21}$, $A=\{0,1,2\}$, $Z=(15,17,20,22)$, $T=N-1$, $B=\{8,9,10,T\}$. Die gemeinsamen Vorgaben sind

$$q=(g,k,W,K,p),\quad 0\le W\le4096,\quad K\ge s,\quad \|p\|_\infty\le10^{-7}.$$

Die Reihe g ist H mit ganzzahligem $1\le |k|\le32$ oder G mit $1\le |k|\le6$. Alle Werte sind dimensionslos. Es gelten $t_A=(0,1,b)$ mit $b=2+k/s$, $t_i=\tau_i+(p_i+\sum_{l\in Z}p_l)/K$ auf Z und strikte Ordnung aller vergleichbaren Zeiten. Die Gewichte an 0 bis 3 sind 1/8, an 7 gilt der feste Wert aus Modell.json, an T gilt $2^{-20}$. Auf Z verschwinden die Gewichte, sonst liegen sie strikt zwischen 0 und 1. Die vier Zeiten an B und drei Gewichte an 8, 9 und 10 bleiben offen. Es wird kein gemeinsamer Ausgang angenommen.

Für jedes q bezeichne $S_N(q)$ die Menge der durch vollständige zulässige Lösungen realisierten Anfangstripel. Der Satz von #569 lautet

$$S_{25}(q)\cap S_{26}(q)=\varnothing,\qquad
\forall u\in S_{25}(q),\ v\in S_{26}(q):\quad\|u-v\|_\infty>0{,}00018962.$$

Die zweite Aussage trennt die Vektoren in mindestens einer Komponente, ohne Angabe welcher. Sie ist eine untere Schranke. Weder die Nichtleere noch das Erreichen der Schranke folgt. Für einen einzigen Schätzwert, der beide Fälle treffen soll, beträgt der grösste Fehler bei vorhandenen Lösungen deshalb mehr als 0,00009481. Das bekannte Beispiel H, k = 32, W = 2048, K = s und $p^*=(0,-10^{-14},10^{-14},0)$ zeigt die Nichtleere beider Mengen an derselben Stelle. Die beiden ausgewählten Tripel haben Abstand 0,01772124.

Die Originalprüfung wurde vollständig wiederholt. Der Kontrollweg rekonstruiert die Kopplungen, isoliert Zeitwurzeln durch Vorzeichen und prüft die 1’408 Zertifikate ohne Originalcode. Alle 2’816 Quader, 43’648 freien Gewichtsspalten und 11’264 Ausgangssteigungen bestehen. Die abgerundete Schranke beträgt 189622082120051 in Einheiten von $10^{-18}$. Die Intervalle überdecken reelles W, auch zwischen den Grenzen. Details in Kontrollweg.md. Beide Wege verwenden dieselbe Modellfestlegung und dieselben veröffentlichten Multiplikatoren. Das ist eine interne Nachrechnung.

## 2. Randform und Status von J

Für die in Modell.json festgelegten Ordnungen und die Kopplungen des Originalnachweises gelten

$$F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2,\quad
f_{ij}=c_{ij}w_j(t_j-t_i),\quad J_i=\sum_{i\prec j}f_{ij}-\sum_{l\prec i} f_{li}.$$

Die Ableitung von $S_{\rm Kante}=-\sum_j w_j F_j/2$ nach $t_i$ gibt $J_i$. Die partielle Ableitung nach $w_i$ ist $-F_i/2$. Die übrigen inneren Vorgaben lassen sich bei festen Quellen durch Hinzufügen von

$$-\frac{s}{2}[(t_3-19/6)^2+(t_7-7)^2]+(W-2048)t_3-\sum_{i\in Z}p_i t_i$$

abbilden. Auf Z gilt die Übereinstimmung $J_i=p_i$ zusätzlich zur Vorgabe der Zeiten. Sie folgt bei festgehaltenen Zeiten nicht allein aus den zulässigen Variationen. An 3 und 7 gelten $J_3=s(t_3-19/6)-(W-2048)$ und $J_7=s(t_7-7)$. Die übrigen inneren J ausser A, B, Z sind null. Die F-Gleichungen gelten an 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21 und 23 bis T−1.

Wertet man das Differential an einer Lösung formal mit veränderlichen Randzeiten aus, bleiben bei festen Quellen und festgehaltenen Randgewichten ausser 8, 9, 10 die Terme

$$\sum_{i\in A}J_i\,\mathrm dt_i+\sum_{i\in B}(J_i\,\mathrm dt_i-F_i\,\mathrm dw_i/2).$$

Im eigentlichen Problem ist $\mathrm dt_A=0$, insbesondere liegt der Zeitursprung fest. Man darf die drei Koeffizienten daher weder als drei unabhängig eingestellte Kräfte voraussetzen noch bei veränderlichem Ausgang unbesehen als alleinige Ableitung einer reduzierten Wirkung lesen. Werden die Reaktionen durch ein angeschlossenes System vorgeschrieben, muss dessen Randform bei freier gemeinsamer Variation die entsprechende Gegenreaktion liefern. Das setzt eine zusätzliche physikalische Vorschrift voraus.

Für jede nach unten abgeschlossene Menge D und $i\in D$ gilt bei Einschränkung derselben Kopplungen

$$J_i-J_i^{D}=\sum_{j\notin D,\ i\prec j}c_{ij}w_j(t_j-t_i).$$

Alle Vorgänger von i bleiben enthalten und alle Intervalle zwischen Ereignissen von D bleiben gleich. Insbesondere trägt die Anfangskette $j^s=((1-9b)/8,(b-2)/8,(8b+1)/8)$. Bei gleichen Vorgaben ist dieser Anteil identisch. Die äusseren Beiträge sind in der stationären Rechnung lösungsabhängig. Aus der Formel allein folgt keine gerichtete physikalische Wirkung. Abschnitt 4 belegt die tatsächliche Mehrdeutigkeit.

## 3. Ein Unterscheidungsmerkmal im strikten Vergangenheitsbereich

In beiden Ordnungen ist $D=\operatorname{Past}(21)=\{0,1,2,15,16,17,19,20,22\}$ mit gleicher induzierter Ordnung. Die Nummer eines Ereignisses legt seine kausale Lage nicht fest. Insbesondere gehören 3 und 18 nicht dazu. Bei gleichem q sind sämtliche Zeiten auf D gleich. Für 16 und 19 gibt es jeweils nur eine zeitlich zulässige Nullstelle mit diesen Vorgängern. Die einzigen freien Gewichte auf D sind $w_{16},w_{19}$.

Mit $\epsilon=10^{-11}$, $d=(p_{20}-p_{17})/\epsilon$ definiere

$$R=a w_{16}-w_{19}+m d.$$

| Reihe | a | m | Schwelle h | Untere Schranke für den Abstand zu h |
|---|---:|---:|---:|---:|
| H | 0,0252 | 0 | −0,005476 | 0,00000299 |
| G | 0,0368 | −1,91 | −0,009059 | 0,00000192 |

**Satz.** Für jede zulässige Lösung der untersuchten Variante gilt $R>h$ in N25 und $R<h$ in N26. Damit ist zugleich der kleinere bzw. grössere Zeitwert an 21 identifiziert. Für dieselben Vorgaben q und zwei vorhandene Lösungen unterschiedlicher Ordnung gilt

$$\max(|\Delta w_{16}|,|\Delta w_{19}|)>0{,}00001227.$$

**Beweis.** Die Eingaben enthalten weder N noch die Zeitwurzel. Die Reihe ist vorgegeben oder im Modell an $t_{17}>4{,}86$ für H und $t_{17}<4{,}86$ für G erkennbar. Dies folgt aus den Sollwerten 39/8 bzw. 40654161/8388608 und der Abweichung höchstens $5\cdot10^{-7}/s$. Für G wird zusätzlich d benötigt, bei bekanntem K auch als $K(t_{20}-t_{17})/\epsilon$ zugänglich. Eine reale Messung mit dieser Auflösung ist nicht belegt.

Mit $g_{20}=\sum_j c_{20,j}w_j$ und $\alpha=d/K$ folgt aus den beiden Zeilen 17 und 20 wie in § 3 von #569

$$w_{18}(t_{18}-t_{17})-\alpha g_{20}=d,\qquad 0<d<1/5.$$

Der Koeffizientenunterschied ist genau $\epsilon$ bei 18. Es gelten $|g_{20}|\le67$ und $0<t_{18}-t_{17}<0{,}191$. Daher reicht $0\le\alpha\le1/(5s)$.

Verwende für jede Ordnung die Multiplikatoren Y aus Praefix.json mit $Y_A=Y_B=0$. Sei $\sigma=1$ in N25 und $\sigma=-1$ in N26. Addiere zur gewichteten Kantenbilanz die vorige Identität mit Faktor $\sigma m$ sowie die zwei Gewichtsbeiträge. Setze

$$D_j=\sum_{i\prec j}c_{ij}(Y_i-Y_j)(t_j-t_i)+\sigma m [\mathbf1_{j=18}(t_{18}-t_{17})-\alpha c_{20,j}]+\sigma(a\mathbf1_{j=16}-\mathbf1_{j=19}).$$

Nicht vorkommende Kopplungen sind null. Es folgt exakt

$$\sigma R=\sum_j w_jD_j-Y_3[s(t_3-19/6)-(W-2048)]-Y_7s(t_7-7)-\sum_{i\in Z}Y_i p_i.$$

Gleichzeitige feste Beiträge werden je Ordnung vor der Minimierung addiert. Die übrigen 2’356 freien Spalten sind streng positiv. Ausgänge haben nur Ausgänge als Nachfolger, deren Y null ist. Ihre eigenen 608 Steigungen sind positiv. Für 8, 9, 10 und T genügen folglich die unteren Hilfswerte 6,9966 bzw. 6,35. Der affine Rest wird innerhalb des Zeitquaders und unabhängiger äusserer Grenzen für W, p und α nach unten abgeschätzt. Dadurch entstehen je Tabellenzeile Schranken $R_{25}>L_k$ und $R_{26}<U_k$. Praefix.json speichert die Zeiten und Multiplikatoren mit Nenner $10^{18}$. Der zweite Kontrollweg prüft die 152 weiten Zeitquader in 2’432 Teilintervallen und die Spalten mit einer eigenen Mittelpunkt-Radius-Rechnung.

| Reihe | kleinstes L, abgerundet | grösstes U, aufgerundet | kleinste Lücke bei gleichem k, abgerundet |
|---|---:|---:|---:|
| H | −0,005472935 | −0,005478992 | 0,00001296637 |
| G | −0,009057051 | −0,009060920 | 0,00001272380 |

Die ersten beiden Spalten dürfen von verschiedenen k stammen. Die letzte minimiert die Differenz pro Zeile. Für gleiches q kürzt sich $md$ heraus. Die Dreiecksungleichung liefert $(1+a)\|\Delta w_D\|_\infty\ge|R_{25}-R_{26}|>L_k-U_k$. Division ergibt die behauptete Grenze. Die Fehlerrechnung und ein zweiter Nachweis stehen in Nachweis_Zusatz.md, dort heisst R auch P.

**Geltungsgrenze.** Ein Skalar genügt bei gegebenen Eingaben für die Zuordnung einer bereits zulässigen Lösung. Die Auswertung im Programm leser.py erhält ausschliesslich die Reihe und lokale Daten. Bei grosser Unsicherheit oder fehlender erforderlicher Eingabe enthält sie sich. Ein beliebiges Messpaar auf einer Seite der Schwelle bestätigt keine Lösbarkeit. Die Konstanten wurden nach Sichtung beider Modellklassen bestimmt. Die Zertifikate beweisen eine Implikation für den gesamten genannten Bereich. Sie belegen keine autonome Erzeugung, experimentelle Verfügbarkeit, Minimalität der Zahl der Messgrössen oder prospektive Validierung.

## 4. Gegenpaare mit identischer Vergangenheit innerhalb einer Ordnung

Fixiere die Vorgaben des Beispiels aus Abschnitt 1. Eliminiere alle festgehaltenen Variablen. Es bleiben 33 bzw. 35 Unbekannte und ohne die drei Reaktionsvorgaben 30 bzw. 32 Gleichungen E. Die gleichzeitige Ableitung von $(E,J_0,J_1,J_2)$ ist an jedem der beiden bekannten Lösungspunkte invertierbar. In beiden Fällen gilt das auch für $(E,w_{16},w_{19},J_i)$, jeweils für jedes i aus A. Der Satz über die lokale Umkehrfunktion gibt bei festem q eine dreidimensionale Lösungsmenge in der Umgebung dieser Punkte. Die Reaktionen können als lokale Koordinaten dienen. Nach Fixierung beider Gewichte bleibt lokal ein Freiheitsgrad, längs dessen jede Komponente variieren kann. Die Dimension allein ohne Rangprüfung würde das nicht zeigen.

Für explizite Paare werden die beiden Gewichte je Ordnung exakt auf die rationalen Werte der mit $10^{72}$ skalierten Originalzentren gesetzt. Zwischen N25 und N26 sind die Gewichte verschieden. In jeder Ordnung wird $J_0$ für den Nachweis zweimal um 0,01 gegenüber dem dortigen Anker gesenkt bzw. erhöht. Die anderen beiden Komponenten folgen aus der Rechnung. Die folgenden Ausgaben sind auf acht Stellen gerundet.

| Ordnung und Fall | $J_0$ | $J_1$ | $J_2$ |
|---|---:|---:|---:|
| N25 a | −0,16303505 | 3,41638035 | 0,43912037 |
| N25 b | −0,14303505 | 3,38671823 | 0,45004085 |
| N26 a | −0,16129794 | 3,41174370 | 0,45684161 |
| N26 b | −0,14129794 | 3,38208158 | 0,46776209 |

Für jede der vier Lösungen prüft gegenpaar.py für das quadratische System U am rationalen Zentrum x eine rationale Matrix M. Mit $r=10^{-28}$ und zeilenweisen Schranken H für die absoluten Hessensummen gelten

$$e=\|MU(x)\|_\infty<10^{-55},\quad
\lambda=\max_i\big(\sum_j |(I-MU'(x))_{ij}|+r(|M|H)_i\big)<0{,}000024,\quad e+\lambda r<r.$$

Eine Zeitgleichung F erhält die Schranke $8\sum|c|$ der Eingänge, eine J-Gleichung $4\sum|c|$ aller inzidenten Kanten. Jede quadratische Zeitdifferenz und jedes bilineare Produkt erfüllt dies direkt. Für die linearen Gewichtszeilen ist H null. Die Abbildung $z\mapsto z-MU(z)$ kontrahiert den geschlossenen Würfel in sich. Wegen $\|I-MU'(x)\|<1$ ist M invertierbar. Der Fixpunkt ist also eine echte Lösung. Die Zeitabstände übersteigen 0,09, die positiven Gewichte halten mehr als $9\cdot10^{-8}$ Abstand zu 0 und 1. Der Fehler der mittig ausgewerteten freien Reaktionen liegt unter $10^{-24}$, kontrolliert durch linearen Anteil und quadratischen Rest. Dasselbe Ableitungskriterium mit $\lambda<0{,}0002$ liefert in dirichlet.py die genannten Rangprüfungen in beiden Ankerwürfeln.

Für b minus a innerhalb jeder Ordnung gilt exakt $\Delta J_0=0{,}02$, weiter $\Delta J_1<-0{,}02966$, $\Delta J_2>0{,}01092$. Zeiten und Gewichte auf D sind paarweise exakt gleich. Dies folgt aus den festen Zeilen und der Eindeutigkeit der zulässigen Zeitwurzeln an 16 und 19. Auch die Wurzel an 21 ist innerhalb derselben Ordnung gleich. Andere Zustandsanteile dürfen verschieden sein. So ändert sich $t_3$ um mehr als $4{,}28\cdot10^{-10}$, und 3 gehört nicht zu D. Jeder einzelne Schätzer aus q, N und den Zeiten und Gewichten auf D macht daher an mindestens einem der beiden Fälle einen Fehler in Maximumsnorm über 0,01483. Das betrifft die Rekonstruktion aller zulässigen Antworten. Es hindert ein zusätzliches Gesetz nicht daran, eine Teilmenge zuzulassen.

## 5. Konsequenzen für die vorgeschlagenen Tests

- **A6.1.** Ein einziges vorgegebenes Tripel hat höchstens eine kompatible Ordnung. Es kann keine zulässige Lösung geben, und globale Eindeutigkeit innerhalb einer Ordnung folgt nicht. Die bekannten festen Tripel zeigen lokale Kompatibilität, ihre Wahl erfolgte nachträglich. Für $\delta=J-j^s$ ist eine gemeinsame affine Zusatzreaktion $\delta_i=u+v t_i$ an allen drei Stellen ausgeschlossen. Der Interpolationsfehler an 1 ist strikt grösser als 0,155424. Herleitung und Grenzen der Aussage stehen in Nachweis_Zusatz.md. Ein Modell, das die Reaktion am festgehaltenen Zeitursprung gar nicht anpasst, wird von diesem Dreipunkttest nicht automatisch erfasst.
- **A6.2.** Bei gleichem q und gleichen bekannten Anfangsdaten existieren zwei verschiedene Fälle. Wer beide deterministisch anhand eines Eingangs unterscheiden will, braucht mindestens zwei unterscheidbare Eingangszustände. Der Schwellenvergleich liefert genau zwei Ausgänge für zulässige Lösungen. Ob ein einziges Rohgewicht genügt oder ein zusätzliches physikalisches Bit präpariert werden muss, ist offen. Wer nur eine Fortsetzung zulassen will, muss die andere nicht reproduzieren.
- **A6.3.** Die Schwellen gelten bedingt für sämtliche zugelassenen Lösungen. Für H, k = 32 bleiben bei je eigenem festem J beide Lösungen lokal in getrennten Quadern erhalten, simultan für $|W-2048|\le0{,}1$, $s\le K\le10s/9$, $\|p-p^*\|_\infty\le10^{-21}$. Das letzte Intervall ist sehr klein. Für ganzzahliges W ist nur 2048 enthalten. Der Nachweis umfasst keine zeitliche Störungsentwicklung, Änderungen der Kopplungen oder dynamische Stabilität einer physikalischen Auswahl.

Der leere Schnitt verbietet eine gemeinsame identische Vorgabe des vollständigen stationären J für zwei Lösungen. Er verbietet keine gemeinsame Festlegung der Zeiten und Quellen mit unterschiedlichen Antworten. Ob eine physikalische Randpräparation eine Antwort bindet, muss das Modell festlegen. Es gibt keinen Beweis für eine Wirkung aus der Zukunft, einen Fehler einer der Ordnungen, die Unmöglichkeit kausaler CST-Modelle oder den Ausschluss quantaler Präparationen. Amplituden und Wahrscheinlichkeiten wurden hier nicht konstruiert. Die Alternative im Artefakt ist zu eng. In einem offenen Randproblem können die Reaktionen Antworten sein, in einer erweiterten Theorie könnten unabhängige Quellen eine zulässige Teilmenge auswählen. **P3 bleibt HOLD.**

## 6. Vorschlag für die nächste Prüfung

1. Vor der nächsten Auswertung eine Vorschrift für $w_{16}$ und $w_{19}$ samt erlaubter Eingaben festlegen und mit Prüfsumme archivieren. Jedes Gewicht darf nur von den jeweiligen kausalen Vorgängern und nachweislich dort verfügbaren Präparationsgrössen abhängen. Die Sichtbarkeit eines Wertes an 21 genügt noch nicht für seine Verwendung an 16 oder 19.
2. Eine getrennte Instanz erzeugt zurückgehaltene Präparationen. Den bisher bekannten H-Anker und die hier untersuchten Umgebungen als Entwicklungsmaterial kennzeichnen. Die Auswahl hat keinen Zugriff auf N, die spätere Wurzel, Ausgangsdaten, nachträglich gelöste Gewichte oder daraus berechnete Reaktionen.
3. Vor Öffnung der vollständigen Rechnungen Eingaben, beide Gewichte, Fehlergrenzen und Ergebnis des Lesers protokollieren. Danach beide vollständigen Ordnungen mit denselben Vorgaben prüfen. Null, eine oder zwei kompatible Ordnungen sowie ungeklärte Fälle separat berichten. Fehlende Konvergenz ist kein Unmöglichkeitsnachweis. Zwei zertifizierte Ordnungen bei exakt gleichem q und Gewichtspaar wären ein Widerspruch zum Präfixsatz.
4. Eine neue physikalische Randvorschrift separat aus der Wirkung und einer vollständigen Bilanz ableiten. Nur bei explizitem Anspruch auf ein bestimmtes J ist die Vorhersage des Tripels selbst das Erfolgskriterium.

## Quellen im geprüften Projektstand

- [Autonomie 2, Randform](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dda0600d41e3be7c0f91e504462531322928a253/research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/Nachweis.md)
- [Autonomie 3, Zusatzvorgabe am Anfang](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dda0600d41e3be7c0f91e504462531322928a253/research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/Nachweis.md)
- [Autonomie 5, Variante A und die beiden Lösungspunkte](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dda0600d41e3be7c0f91e504462531322928a253/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md)
- [Schnitt der Reaktionsmengen, #569](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dda0600d41e3be7c0f91e504462531322928a253/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md)
