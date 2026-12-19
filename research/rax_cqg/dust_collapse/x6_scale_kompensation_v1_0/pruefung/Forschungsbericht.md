# Kann X6 eine Geburt ausgleichen?

<div class="lead">

Ein neues Ereignis verändert die Kräftebilanz seiner Vorgänger. Können deren Uhren, Gewichte und Quellenimpulse dabei genau so bleiben, wie sie waren? Wir prüfen die veröffentlichte Variante A an den beiden Ordnungen N25 und N26. Im Mittelpunkt steht ein neues Ereignis direkt nach Leser 18.

</div>

<div class="finding">

**Ergebnis der gemeinsamen Prüfung**

Bei der gewöhnlichen S1-Erweiterung mit freier neuer Zeit und freiem positivem Gewicht gelingt der Schritt nicht. Das gilt auch für beliebig grosse endliche Gruppen, wenn alle neuen Ereignisse dieselbe alte Vergangenheit mit 18 haben. Eine gemeinsame Randlösung lässt sich in einem älteren N26-Fall konstruieren. Sie braucht zusätzliche Vorgaben und verliert die eindeutige Anschlussrolle von 22.

</div>

<nav aria-label="Inhalt">
<a href="#wirkung">01 · Alte Felder</a> <a href="#einzel">02 · Eine oder zwei Geburten</a> <a href="#block">03 · Beliebig grosse Gruppen</a> <a href="#parallel">04 · Die Ausnahme</a> <a href="#sonde">05 · Sonde 22</a> <a href="#schalter">06 · Unabhängige Wahl</a> <a href="#geraet">07 · Vier neue Quellen</a> <a href="#entscheid">08 · Forschungsentscheid</a>
</nav>

### Was in den einzelnen Versuchen frei bleibt

| Versuch | Befund |
|:--|:--|
| Ein neuer Ort mit zwei freien Feldern | Alle 6’000 zulässigen Zeitwurzeln der Gewichtsgleichung verfehlen die Zeitgleichung. |
| Ein zweiter gewöhnlicher Partner | Auch mit frei wählbaren Randdaten des Partners kein Ausgleich in den 52 geprüften Zuständen. |
| Beliebig viele parallele Orte mit gehaltenen Uhren | In 51 Fällen bleiben nur Kopien am Anfangsrand. In einem Fall gleichen 20 Orte alle 19 alten inneren Zeitgleichungen aus. |
| Zusätzlicher Nachfolger von 18 in dieser Lösung | Bei einer kleinen unabhängigen Laständerung müssten mindestens 16 der 20 Helfergewichte wechseln. |
| Vier zusätzliche Quellen | Die vorhandene Kalibrierung scheitert. Neue Sollzeiten ermöglichen eine gemeinsame Lösung, erfordern aber eine Änderung der vorherigen Quellenzustände. |

**Reichweite.** Dies ist eine Prüfung stationärer Gleichungen und ihrer kausalen Fortsetzbarkeit. Die Befunde gelten unter den jeweils genannten Voraussetzungen. Sie beweisen weder eine Wirkung aus der Zukunft noch die Unmöglichkeit jeder anderen X6-Dynamik.

## 01 · Was soll unverändert bleiben? {#wirkung}

Ein neues Ereignis darf frühere Ereignisse als Vorgänger haben. Es darf weder eine alte Beziehung ändern noch zwischen zwei alte Ereignisse eingefügt werden. So bleibt die alte Ordnung ein Ideal. Die Zeiten steigen entlang jeder kausalen Beziehung strikt an. Für unvergleichbare Ereignisse gibt es keine globale zeitliche Reihenfolge.

### Felder und Reaktionen

Nach der Variation verlangen wir dieselben alten Zeiten $t_i$, Gewichte $w_i$, Impulse $\pi$, Rollen, Kopplungen und Geräteeinstellungen. Alle früheren inneren Gleichungen bleiben verbindlich. An den gehaltenen Zeiten

$$
H=\{0,1,2,8,9,10,T\},\qquad T=N_{\mathrm{alt}}-1,
$$

dürfen sich die Reaktionen ändern. Dabei behält der alte Endort $T$ seine Randrolle. Eine Reaktion ist die Ableitung der Wirkung nach einem Zeitwert. Ein festgehaltener Zeitwert kann also eine veränderte Reaktion tragen. An einem inneren Ort muss der Zusatz zur bisherigen Zeitgleichung dagegen verschwinden.

### Warum die vorhandenen Geräte nicht nachgeben können

Auf den Quellenorten $Z=(15,17,20,22)$ sind die Gewichte null. Ihre Zeiten unterliegen trotzdem den Gleichungen

$$
J_Z=\pi,\qquad \pi=K M^{-1}(t_Z-\tau),\qquad
M=I_4+\mathbf1\mathbf1^\top .
$$

Bei festen Uhren und Sollwerten ist jeder Impuls festgelegt, auch ohne eine zusätzliche Impulsvorgabe. Ebenso bleiben die Stellerkräfte bei 3 und 7 durch ihre Zeiten und Einstellungen bestimmt. Die geometrische Wirkung und die optionale skalare Probe besitzen im S1-Modell keine entsprechenden Ableitungen nach den Staubfeldern. Ein vorhandener Vergleich der Uhren 17 und 20 bei 18 ändert bei gleichen Eingaben seine Antwort ebenfalls nicht.

### Die geprüfte Fortsetzung

Wir verwenden die Hypothese aus [#580](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/580). Jede gewöhnliche Geburt $z$ ergänzt die dimensionslose Wirkung um

$$
-\tfrac12 w_z F_z,\qquad F_z=19+\sum_{i\prec z} b_{iz}(t_z-t_i)^2,
\qquad b_{iz}=\beta(|I(i,z)|).
$$

Die Folge $\beta$ lautet $1,-9,16,-8,0,\ldots$ für null bis vier und mehr Zwischenorte. Es gilt $0<w_z<1$. Alte Sonderkopplungen bleiben erhalten. Neue Steller, äussere Kräfte und globale Neuskalierungen fehlen. S1 allein schreibt diese Wachstumsregel nicht vor.

## 02 · Bereits die neue Uhr bleibt belastet {#einzel}

Für eine einzelne Geburt ergibt die Variation des Gewichts $F_z=0$. Die freie Uhr verlangt zusätzlich $J_z=-w_zF'_z/2=0$. Für einen früheren Ort $i$ beträgt der neue Beitrag $\Delta J_i=w_z b_{iz}(t_z-t_i)$. Entscheidend ist das Gewicht des neuen Ziels. Ein altes Gewicht null schützt eine Quelle deshalb nicht.

Für eine nichtleere Vergangenheit $S$ setzen wir $u=t_z-\max_{i\in S}t_i>0$. Mit $F_z=Au^2+2Bu+C$ gilt an jeder Nullstelle

$$
(J_z/w_z)^2=(Au+B)^2=B^2-AC=:D .
$$

Das gilt auch bei $A=0$. Bei leerer Vergangenheit ist $F_z=19$. Wir haben sämtliche 470 beziehungsweise 506 möglichen Vergangenheiten mit allen passenden zertifizierten Zeitbereichen kombiniert. Die Intervalle schliessen jeweils die gesamte Unsicherheit der alten Lösung ein.

| Referenz | Zustände | Kombinationen | Wurzeln mit $u>0$ |
|:--|--:|--:|--:|
| S1, N25 | 11 | 5’170 | 1’256 |
| S1, N26 | 11 | 5’566 | 1’288 |
| A7, N25 | 18 | 8’460 | 2’052 |
| A7, N26 | 12 | 6’072 | 1’404 |
| **Gesamt** | **52** | **25’268** | **6’000** |

Es gibt 5’688 Kombinationen mit einer und 156 mit zwei zulässigen Wurzeln. An jeder gilt $D>0{,}50341813$ und damit **$|J_z|>0{,}7095\,w_z$**. Selbst die vollständige Übernahme aller alten Zusatzreaktionen durch einen äusseren Apparat würde diese neue Gleichung offen lassen. Für beliebig kleine Gewichte gibt es daraus keine feste absolute Mindestlast.

### Kann ein zweiter Ort helfen?

Bei zwei unvergleichbaren Orten bleibt die Rechnung getrennt. Bei $p\prec q$ prüfen wir alle 49’388 beziehungsweise 62’046 geschachtelten Paare alter Vergangenheiten. Die notwendigen Gegenzeichen und Gewichtsverhältnisse lassen je 40 Paare übrig. Über die 52 Zustände scheitert bei freiem $p$ die notwendige positive Steigung. Bei freiem $q$ hat die Eliminationsgleichung in keinem der 2’080 Fälle eine zulässige Lösung. Der Partner durfte sogar eine vorgegebene Zeit und ein vorgegebenes positives Gewicht haben. Der Anhang «Zwei Orte» enthält die Rechnung.

## 03 · Der Ausschluss gilt auch für ganze Gruppen {#block}

Sei $Y$ eine beliebige nichtleere endliche Menge neuer Orte. Sie darf intern beliebig viele Ketten und Verzweigungen haben. Schreibe $r_i$ für die zusätzliche alte Reaktion oder die neue Zeitreaktion. Jedes Paar trägt $f=w_zb_{iz}(t_z-t_i)$ am Anfang und $-f$ am Ende bei. Damit gelten für jeden Bezug $a$

$$
\sum_i r_i=0,\qquad
\sum_i(t_i-a)r_i=19\sum_{z\in Y}w_z-\sum_{z\in Y}w_zF_z .
$$

Sind alle neuen Uhren und Gewichte frei und alle inneren Gleichungen erfüllt, bleiben links nur die offenen alten Reaktionen. Rechts im Zeitmoment steht $19\sum w_z>0$. **Mindestens zwei verschiedene alte Randzeiten müssen reagieren.** Bei einer Zeitspanne $D_H>0$ zwischen den äussersten erreichbaren Randzeiten folgt mit deren Mittelpunkt als Bezug

$$
\sum_{h\in H}|r_h|\ \ge\ 38\sum_{z\in Y}w_z / D_H .
$$

### Speziell hinter Leser 18

Alle neuen Orte sollen als alten Teil ihrer Vergangenheit genau $J^-[18]=\{0,1,2,15,16,17,18,20\}$ sehen. Zwischen 0 beziehungsweise 1 und einem neuen Ziel liegen schon sieben beziehungsweise vier alte Orte. Beide Kopplungen verschwinden. Unter den Randorten kann nur 2 reagieren. Tatsächlich erhält 2 von jedem minimalen neuen Ort den Koeffizienten $-8$, von allen übrigen null. Damit ist

$$
r_2=-8\sum_{z\in\min Y} w_z(t_z-t_2)<0 .
$$

Das widerspricht bereits der Summenbilanz. Hier genügen freie neue Zeiten bei positiven Gewichten, auch wenn man die Gewichte vorgibt.

### Jede gemeinsame alte Vergangenheit mit 18

Es gibt 110 solche Vergangenheiten in N25 und 132 in N26. Ohne 8 kann jeweils höchstens ein alter Randort reagieren. Mit 8 hat die Kette $8,9,10$ im Ideal Länge eins, zwei oder drei. Dann hat jeweils der alte Pflichtort 12, 14 oder 7 genau drei alte Nachfolger im Ideal. Er erhält von den minimalen neuen Orten strikt negative Beiträge und sonst null. Damit ist auch dieser Fall ausgeschlossen. Der Beweis gilt für jede endliche Grösse. Verschiedene alte Vergangenheiten innerhalb derselben Gruppe verlangen eine gesonderte Prüfung.

## 04 · Die Ausnahme mit festgehaltenen Uhren {#parallel}

Wir lockern jetzt genau eine Forderung. Die neuen Uhren dürfen einzeln als Randwerte gehalten werden. Ihre Reaktionen bleiben offen. Die neuen Gewichte sind frei, alle neuen Ereignisse untereinander unvergleichbar. Die alten inneren Gleichungen und jedes neue $F_z=0$ bleiben verbindlich.

### Warum in 51 Fällen nur Anfangskopien bleiben

Von den 25’268 Kombinationen enthalten 1’744 den alten Ort 7 oder den alten Endort. Unter diesen haben nur die folgenden Vergangenheiten eine zulässige Wurzel. Die Tabelle nennt jeweils die maximalen alten Vorgänger.

| Betroffene Zustände | Maximale Vorgänger | $b_{7z}$ |
|:--|:--|--:|
| Zwei S1-Fälle N25 | 9 und 24 | $16$ |
| Alle 23 Fälle N26 | 7 und 25 | $1$ |
| Zusätzlich S1 N26 bei $d=0{,}002001$ | 10 | $-8$ |

In 51 Fällen sind alle möglichen Beiträge bei 7 gleichgerichtet oder es fehlt ein solcher Typ. Ohne 7 und Endort kann ein maximaler innerer Ort in der Vereinigung der gewählten Vergangenheiten nur direkte, strikt positive Beiträge erhalten. Somit bleibt für eine Lösung allein die Vergangenheit $\{0,1\}$ mit Uhrwert $(\sqrt{161}-1)/8$. Kopien davon erreichen die alten inneren Orte gar nicht.

### Ein gemeinsamer Ausgleich existiert

Im einen verbleibenden N26-Fall sind zwei gegenläufige Beiträge bei 7 möglich. Von 118 zulässigen Kombinationen aus Vergangenheit und Wurzel wählen wir 20. Ihre Beiträge pro Gewicht ergeben 19 innere Zeilen. Mit der Normierung $\sum w_z=1$ entsteht eine invertierbare Matrix der Grösse $20\times20$.

Eine rationale Inversenprüfung über den gesamten alten Zeitbereich begrenzt den Fehler jedes Gewichts gegenüber der Mittelpunktrechnung auf weniger als $2{,}46\cdot10^{-36}$. Alle Gewichte liegen zwischen $3{,}45\cdot10^{-9}$ und $0{,}942$. Alle 19 alten inneren Reaktionen gleichen sich exakt aus.

**Der Preis der Randlösung.** Alle sieben alten Randreaktionen ändern sich. Alle 20 neuen Uhren benötigen eine Reaktion mit Betrag über $3{,}5\cdot10^{-9}$. Die Lösung funktioniert als gemeinsam gestelltes Randproblem. Sie liefert keine Folge einzeln stationärer Geburten.

## 05 · Warum die Sonde 22 entscheidend ist {#sonde}

Bisher behielten die alten Orte ihre Rollen. Wir verlangen nun zusätzlich, dass das ursprüngliche Verfahren aus [S2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) diese Rollen nach dem Wachstum auf dem gesamten Graphen wieder eindeutig erkennt. Das ist eine strengere, rückblickende Bedingung.

Die Sonde 22 hat im Archiv genau die direkten Nachfolger 7 und 21. Das Verfahren verlangt neben 7 genau einen weiteren direkten Anschluss. Ein zusätzlicher Link von 22 würde diesen Test verletzen. Die alten Links bleiben bei jeder zulässigen Erweiterung erhalten.

### Ein Test für alle parallelen Lösungen des Ausnahmefalls

Wir betrachten die Kombination $L=\Delta J_{22}+9\Delta J_{21}$. Im Ausnahmefall haben 115 verschiedene Vergangenheiten mindestens eine zulässige Zeitwurzel. Sie zerfallen vollständig in fünf Klassen. Gezählt sind Vergangenheiten, bei mehrfachen Wurzeln gilt das Vorzeichen für jede davon.

| $(b_{22,z},b_{21,z})$ | Anzahl | Beitrag zu $L/w_z$ |
|:--|--:|:--|
| $(0,0)$ | 64 | $0$ |
| $(-9,1)$ | 13 | $9(t_{22}-t_{21})<0$ |
| $(16,-9)$ | 4 | $-65(t_z-t_{21})+16(t_{21}-t_{22})<0$ |
| $(0,-8)$ | 1 | $-72(t_z-t_{21})<0$ |
| $(1,0)$ | 33 | $t_z-t_{22}>0$ |

Für die dritte Zeile gehören 23 oder 24 zur Vergangenheit. Deshalb gilt $t_z>6{,}45$, während $5{,}13<t_{22}<t_{21}<5{,}23$. Das sichert das strikte Vorzeichen.

Die vierte Zeile ist der unverzichtbare Typ mit maximalen Vorgängern 7 und 25. Sein Beitrag ist negativ. Zur Kompensation muss deshalb mindestens ein Ort der fünften Zeile auftreten. Jeder davon hat 22 als direkten Vorgänger.

**Folgerung.** Bei erneuter globaler S2-Rollenerkennung gibt es in keiner der 52 geprüften Boxen einen nichttrivialen parallelen Ausgleich dieser Art. Der Beweis erfasst jede positive Mischung, unabhängig von der Auswahl der 20 Beispielorte. Im konkreten Beispiel entstehen drei zusätzliche Links von 22. Die reinen Anfangskopien bestehen den Rollentest weiterhin.

## 06 · Was müsste ein Helfer vorher wissen? {#schalter}

Wir kehren zu fest übernommenen Rollen zurück. Zu den 20 gleichzeitig als Randorte gesetzten Helfern aus Abschnitt 04 kommt ein weiterer, ebenfalls unvergleichbarer Ort $z$ mit alter Vergangenheit $J^-[18]$. Seine Uhr liegt um etwa $0{,}156787635824$ über der von 18. Wir verändern sein Gewicht $\eta$ und halten alle 21 Uhrwerte fest.

### Eine Familie exakt ausgeglichener Lösungen

Sei $M$ die Matrix aus Abschnitt 04 und $f$ die neue Reaktionsspalte mit letzter Komponente eins. Mit dem letzten Einheitsvektor $e$ und der Gesamtsumme $L$ inklusive Ziel gelten

$$
a=M^{-1}e,\qquad s=M^{-1}f,\qquad w=L a-\eta s.
$$

Für $L=1$ sind alle 20 Helfergewichte von $\eta=0$ bis $\eta=0{,}00009$ positiv. Bei null fehlt das Ziel. Seine Aufnahme ist bei gemeinsamer Abstimmung also tatsächlich möglich.

Bei einer Änderung $\Delta\eta\ne0$ bleibt $w_j$ genau dann gleich, wenn $\Delta L/\Delta\eta=s_j/a_j$. Die alten Gleichungen an 7, 14 und 24 erzwingen denselben Quotienten für die **Hilfsspalten** 13, 17, 19 und 20. Alle anderen Quotienten sind durch rationale Intervalle voneinander und von dieser Vierergruppe getrennt. Keiner ist null.

| Vom Ausgangspunkt $L=1,\ \eta=0$ aus | Nötige Änderungen |
|:--|--:|
| Freie Summe, $0<\eta<\eta_4$ | genau 16 |
| Freie Summe, $\eta_4\le\eta\le0{,}00009$ | genau 19 |
| Feste Summe, $0<\eta\le0{,}00009$ | genau 20 |

Die Grenze ist $\eta_4\approx0{,}00007443859414$. Diese Zahlen betreffen die gewählten Hilfsorte und Zeitwurzeln. Das Ziel zählt zusätzlich.

### Zwei mögliche Entscheidungen am Ziel

Bei einer unabhängigen Wahl zwischen $\eta$ und $\eta'$ sehen die parallelen Helfer dieselbe eigene Vergangenheit. Bleiben ihre Antworten gleich, unterscheiden sich die Restreaktionen an 18 um $(\eta'-\eta)(t_z-t_{18})$. Mindestens eine hat Betrag grösser als $0{,}0783938|\eta'-\eta|$ für verschiedene Lasten. Ohne Vorabinformation kann eine lokale Regel daher nicht beide Fälle ausgleichen. Eine gemeinsame, bereits korrelierte Präparation bleibt möglich.

## 07 · Würde ein weiterer Quellenapparat helfen? {#geraet}

Wir prüfen eine ausdrückliche Erweiterung der Wirkung. Vier neue Quellen mit festem Gewicht null liegen zwischen 18 und $z$. Die vier Orte haben untereinander eine beliebige Ordnung. Ihre einzigen alten Vorgänger bilden $J^-[18]$. Damit hat jeder alte Ort auf dem Weg zu $z$ mindestens vier Zwischenorte. Die direkte alte Kopplung zum Ziel verschwindet.

### Dieselbe Kalibrierung scheitert

Als zusätzliche Vorschrift beziehen wir den neuen Apparat auf die Uhr von 18. Mit $x_i=t_{q_i}-t_{18}$ und $y=t_z-t_{18}$ verlangt er $x=\tau+M\pi/K$, jetzt mit der Quellenmatrix aus Abschnitt 01. Die Schranken $K\ge2^{21}$ und $|\pi_i|\le10^{-7}$ erlauben je Sollwert höchstens $5\cdot10^{-7}/2^{21}$ Abweichung.

Die 76 ursprünglichen Tabellenzeilen und alle 219 beschrifteten strikten Ordnungen ergeben 16’644 Fälle. Nach dem ersten Zeitordnungstest bleiben 4’180. In jedem ist der Betrag von $D$ aus Abschnitt 02 grösser als $6{,}361$. Die neue Uhr und das freie Gewicht können also auch in diesem Aufbau nicht gleichzeitig stationär sein.

### Eine gezielte Änderung als Gegenprobe

Wir wählen jetzt neue Sollwerte. In einer Kette mit $q_1$ unmittelbar vor $z$ seien

$$
d_i=y-x_i,\qquad d=\sqrt{152/89}\,(1,2,3,31/8),\qquad
b=(1,-9,16,-8).
$$

Direktes Einsetzen liefert $\sum b_i d_i=0$ und $\sum b_i d_i^2=-19$. Mit $y=6$, $w_z=2^{-30}$, $K=2^{21}$, $\pi_i=w_z b_i d_i$ und $\tau_i=6-d_i-\pi_i/K$ gelten alle neuen freien Gleichungen. An 18 bleibt die zusätzliche Reaktion $\sum\pi_i=0$. Die beiden mittleren Sollwerte sind jetzt verschieden. Der Anhang zeigt auch die lokale Eindeutigkeit bei freien neuen Impulsen.

**Der entscheidende Vergleich.** Solange das Ziel fehlt, erzwingt derselbe Apparat $\pi=0$ und $x=\tau$. Sobald das Ziel da ist, werden alle vier Impulse ungleich null. Die älteren N25- oder N26-Felder bleiben zwar unberührt. Die vier inzwischen entstandenen Quellen müssten sich aber nachträglich ändern. Damit scheitert auch diese Konstruktion als Folge stationärer Einzelschritte.

## 08 · Forschungsentscheid und Nachrechnung {#entscheid}

### Was jetzt geklärt ist

Unter der Fortsetzungshypothese aus Abschnitt 01 kann eine erste gewöhnliche positive Geburt mit freien Feldern die früheren Gleichungen nicht unverändert fortsetzen. Ein zweiter gewöhnlicher Ort behebt das in den geprüften Zuständen ebenfalls nicht. Der Ausschluss für Gruppen mit gemeinsamer alter Vergangenheit hinter 18 benötigt keine Obergrenze für die Zahl neuer Orte.

Auch vorgeschaltete Nullorte ohne eigene Gegenkräfte helfen bei schrittweiser Stationarität nicht. Liegt einer davon vor der ersten positiven Geburt, wähle einen maximalen unter deren neuen Nullvorgängern. Zum positiven Ziel führt dann ein Link. Der letzte Nullort erhält eine strikt positive Zusatzreaktion. Seine zuvor freie Zeitgleichung kann so nicht erfüllt bleiben.

### Was offen bleibt

Für drei oder mehr miteinander verbundene neue Orte mit **verschiedenen** alten Vergangenheiten und mindestens zwei erreichbaren alten Randzeiten ist die allgemeine gemeinsame Existenzfrage offen. Ebenso offen ist ein lokales Entwicklungsgesetz, das eine Geburt durch einen zeitlich aufgelösten Übergang mit eigener Bilanz ermöglicht. Die Rechnung setzt Stationarität nach jedem abgeschlossenen Schritt voraus.

Der nächste unterscheidende Versuch wäre ein lokaler Speicher mit vorab festgelegtem Anfangszustand. Er müsste zwei unabhängig gewählte Lasten an 18 aufnehmen, seine eigene Zustandsänderung und alle Gegenkräfte bilanzieren und eine von null verschiedene wirksame Kopplung behalten. Der Anhang «Zusatzversuche» zeigt, wie ein nominell positives Gewicht durch eine blosse Variablenverschiebung wirkungslos werden kann.

### Belegstand

Die fünf beteiligten Agenten prüften Ordnung und Rollen, Einzel- und Paarfälle, Randbilanzen, Quellen sowie die kausale Interpretation. Die Nachrechnung verwendet lokale CPU und die Python-Standardbibliothek. Die Beweise stehen im Bericht und in den Anhängen. Die Programme prüfen die endlichen Voraussetzungen und die rationalen Schranken. Eine externe Replikation oder vollständige Formalisierung in Lean liegt nicht vor. Die Freigabe von P3 bleibt ausgesetzt.

**Quellen im Projekt.** [S1 und Randvariation](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) · [S2 und Rollen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) · [Lokale A7-Lösungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578) · [Zweigwahl](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/579) · [Schnittstellen und Einzelerweiterung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/580)

**Reproduktion.** Im entpackten Paket führt der Befehl «python3 -IBS verify.py» die Kernprüfungen der Vorgänger und die neuen Vergleiche aus. Der alte Fall mit negativem Gewicht bei 6 bleibt als Negativkontrolle sichtbar und ist in den 52 zulässigen Einschlüssen nicht enthalten.
