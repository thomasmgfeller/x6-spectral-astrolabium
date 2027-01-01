# SW194 · Welche Spitzen bleiben sichtbar?

[Vorabplan](Pruefplan.md) · [Eigene Rechnung](kritik194.py) · [Exakte Werte](kritik194.json) · [Ausgangsfall mit 40 Spitzen](../sw181_sw190_v1_0/SW184_Kritik.md) · [Entscheid der Vorstufe](../sw181_sw190_v1_0/SW185.md)

Die Gegenprüfung trennt drei Fragen. Kann eine Erweiterung ein bestimmtes altes Beispiel erkennen? Können bei schrumpfender Störung dennoch grosse Filterspitzen entstehen? Kann ein Gerät aus F **jede** falsche Freigabe verhindern und alle Pflichtserien auswerten? Die ersten beiden Fragen lassen sich bejahen. Für die dritte ergibt sich der folgende Konflikt. Die Rechnungen verwenden ps und normierte Spannungen, Ströme und Ladungen wie SW191.

## 1 · Eine unabhängige Konstruktion im vollständigen Gerät

Wähle die intakte [5-ns-Serie 6901](../sw181_sw190_v1_0/SW184.md) mit 36 000 IDs, allen fünf Leitungen, vollständigem Vor- und Nachlauf. Der Nullpunkt sei die erste START-Anforderung mit Index 23 oder 26, also bei 3750 oder 6750 ps relativ zum Beginn der ersten ID. Der bisherige Pegel ist b = 0 bzw. 1. Die nominale B-Basis mit 25 Ω und 40/ln(2) fF einschliesslich der ausgeglichenen Abgriffe besitzt die Zeitkonstante 1/ln(2) ps. Auf ±40 ps fehlt die Vorflanke oder sie liegt mehr als 500 ps zurück. Der Rest von v₀ gegenüber b hat Betrag und Variation unter ε = 2⁻⁵⁰⁰. Die tatsächliche RC-Lösung bleibt im Vergleich erhalten.

Wähle 0 < d ≤ 10⁻⁶ und a = 0,52. Für p(s) = a max(0, 1−|s|/d) setze Δ = (1−2b)p und v₁ = v₀ + Δ. Der Spannungsbereich bleibt gewahrt, die Seite von ½ bei s = 0 kehrt sich strikt um. Die Störung hat Fläche ad im Betrag und Variation 2a. Bei unverändertem Treiber ändert sich der Portstrom um −UΔ/(25 Ω). Ein einziger lokaler C-Fehler liefert U(C_D dΔ/dt + Δ/(25 Ω)) in SI-Einheiten und setzt nach echtem 00 die alte Schiene für b mit passendem Q. An Knicken gilt die integrierte Knotengleichung. Für jedes d ist der Strom endlich. Über die Familie darf seine Spitze wachsen. Die Wiederkehr ist exakt, auch im Zustand des Einpols. Masse, Gegenelektroden, optischer Träger, unabhängige Versorgung und äussere Anregung bleiben fest. Das Modell erzwingt weder einen zweiten Defekt noch eine Rückwirkung auf den Anschluss.

* Der Pegelwechsel endet vor 2 ps und damit vor den Qualifikationszeiten von F und J. J bei +16 ps sieht wieder das Plateau. Für V, L und M genügt die Flächenschranke ad geteilt durch 8 bzw. 32, für W durch 0,40, für R durch 0,24 nach partieller Integration. Die Endcodes beider Bezugshypothesen, beide W-Flags und beide R-Ruhecodes bleiben bestehen. Abschnitt 4 prüft sogar grössere Flächen.
* Bei SW181 sind die beiden Kopien von p disjunkt. Der Zusatz zu j ist betragsmässig höchstens a/τ. Einschliesslich des Restes gilt (a+ε)/0,18 < 5 auch **ausserhalb** des Fensters auf dem gesamten betroffenen Abschnitt. Eine Richtung liefert in jedem Teil oder im Ganzen höchstens ad/0,18 + ε vor Fehler und Totzone. Selbst mit +0,002 bleibt sie unter 0,005. Überlauf, Sättigung und alle Richtungscodes bleiben aus. Die Referenzen von C sind unverändert. Bei Nullfehler meldet C [0, 0,05] bzw. [0,95, 1]. Für das glatte narrow aus SW185 ist die Fläche 32ad/35. Auch mit dem dort verwendeten Faktor 1−2v₀ statt 1−2b gilt die gleiche obere Flächenschranke.
* Die übereinstimmenden Schienenwechsel bei +105 und +565, die E-Ereignisse bei −170, +125, +275, +425, +585 und die Rahmen bei −100, +200, +350, +600 ps sind zulässig. Uhren, Referenzen, Anforderung, Quittungen, Alarme, Originale, beide Abzüge und Rücklesung können bis zur Schlussprüfung identisch bleiben. Null Drift und nominelle Zeiten genügen als erlaubter Fall mit 1000 ps Abstand. Die übrigen Adressen bleiben unberührt. Die elektrische Zuordnung sowie die SW16-Zähler 5856 gegen höchstens 4174 bleiben erhalten. Nur das tatsächliche D an der gewählten Anforderung widerspricht der gespeicherten Schiene. Kein ID-Ausschluss ist zulässig.

## 2 · Unabhängige Schranke und Versuch, sie mit Spitzen zu brechen

Für die von null verschiedene Änderung der Spannung bezeichne μ ihre distributionelle Ableitung. Sie hat Gesamtmasse null und Totalvariation ≤ V. Aus der Darstellung des Filterunterschieds als Integral von h(s−u)−h(s) gegen μ folgt durch Integration des Betrags die im Plan geforderte Schranke. Der Absolutbetrag ist im Produktmass durch ein Integral ≤ 2V‖h‖₁ kontrolliert. Bei BV-Verläufen zählt die Ableitung als Mass einschliesslich allfälliger Randatome. Die hier benutzten Verläufe sind absolut stetig.

Ein zweiter Weg prüft den Grenzübergang ohne vorausgesetzte Rate. Approximiere h in L¹ durch eine endliche Summe f von Intervallindikatoren mit Koeffizienten cᵢ. Für ein Intervall [u,w] ergibt die Faltung mit Δ′ genau Δ(s−u)−Δ(s−w) fast überall. Damit gilt

    ‖h*Δ′‖₁ ≤ V ‖h−f‖₁ + 2 ‖Δ‖₁ Σ |cᵢ|.

Wähle erst die Approximation, danach d. Für beliebige solche Rückkehrverläufe gilt ‖Δ‖₁ ≤ 2dV. Kein Mindestabfall proportional zu d für allgemeines h wird benötigt. Der L¹-Unterschied der Spannung und des Portstroms verschwindet ebenfalls, bei vorgeschalteter L¹-Faltung höchstens mit deren Norm als Zusatzfaktor. Beschränkte Gewichte und gleichmässig Lipschitz-stetige Funktionen endlich vieler Kanäle kosten höchstens einen festen Faktor vor der Summe der Unterschiede. Jede Fensterteilung einschliesslich eines Schnitts bei null hält diese Schranke ein. Für SW172 liefert partielle Integration (‖k‖∞ + ‖h′‖∞)ad wegen beider Nullränder.

Die folgenden Stromkerne testen, ob dies auch Maxima kontrolliert. Alle sind ausserhalb ihrer angegebenen Träger null.

| Kern | Punkt oder Spitze des Zusatzes im Betrag | L¹-Norm des Zusatzes |
|---|---:|---:|
| 1 auf [0,1] | a bei 0 | 2ad |
| 1/√s auf (0,1] | 2a/√d bei 0 | 16a√d/(3√3) |
| max(0,1−∣s−1∣) | ad bei ½ | höchstens 2ad |

Die erste Zeile folgt aus den disjunkten Kopien. In der zweiten ist die Faltung bis auf den Faktor a/d die zweite Differenz F(s+d)−2F(s)+F(s−d) mit F(s) = 2√min(1,max(0,s)). Sie ist positiv von −d bis d/3 und danach nichtpositiv, ab d wegen Konkavität auf der positiven Halbachse. Integrieren bis d/3 und Verdoppeln liefert die Norm. Die Verschiebungsnorm des Kerns beträgt 4√d, da die überlappenden Kopien den kleineren Wert jeweils auf der unverschobenen Kurve haben. In der dritten Zeile ist die Ableitung des Kerns auf den zwei Hälften +1 bzw. −1. Bei ½ liegt die ganze Pulsfläche in der ersten Hälfte.

Die beiden ersten Kerne sind im Integralpfad erlaubt. Sie widerlegen eine Übertragung der Integralabschätzung auf beliebige Punktwerte. Auch ein nur rechtsseitig stetiger Beginn reicht nicht. Für Spitzen in F gilt auf der **ganzen** Zeitachse die gleichmässige Stetigkeit des Stromkerns. Durch Abzug von h(s) folgt die gleichmässige Schranke V sup_{|u|≤d,s∈ℝ}|h(s−u)−h(s)| → 0. Beschränkte Spannungs- und Portkerne kosten ihre Supremumsnorm mal den L¹-Eingangsunterschied. Die Lipschitz-Verarbeitung bewahrt das Verschwinden, auch beim Absolutwert. Die Differenz der Suprema ist höchstens der gleichmässige Unterschied auf demselben Fenster. Das gilt auch bei wechselnder Lage oder Mehrdeutigkeit des Maximums. Dessen **Zeitpunkt** wäre ein eigener Informationskanal.

## 3 · Ein Quader und ein vollständiger Pfad

Ein konkretes Gerät in F kann schon narrow bei 23 trennen. Dort ist v₀ vor der ersten START-Flanke null. Integriere die Spannung von −1 bis +1 mit Verstärkung 10⁶. Der Zusatz ist 416/875. Bei Fehlern bis 0,001 sind die beiden Beobachtungsintervalle disjunkt. Ein festes altes Profil allein beweist den Satz für F folglich nicht.

Fixiere stattdessen Leser, Gerät und ein internes Zufallsband. Auf dem intakten Pfad mit Zusatzfehlern null muss die Serie rechtzeitig nutzbar sein. Für genau dessen endliche Liste sämtlicher Abfragen bestimme die positiven Halbbreiten des gemeinsamen zulässigen Quaders. Die obigen Grenzwerte gelten einzeln bei den auf diesem Pfad festen Parametern. Wähle ein d, das alle Rohdifferenzen gleichzeitig strikt unter ihre jeweilige Halbbreite bringt. Bei leerer Liste entfällt diese Bedingung. Im gestörten Lauf kompensiert je der negative Unterschied die zugehörige Abfrage. Diese ganze Wahl ist vorab möglich. Ein korrekter Melder darf einen solchen spezifizierten Messfehler haben.

Gleiche vorherige Antworten, externe Daten und Uhrzeiten ergeben induktiv dieselbe nächste Frage, ihren Zeitpunkt, ihre Antwort und die nächste Wartezeit. Auch eine unstetige digitale Entscheidung, eine genaue Ausgabezeit oder ein Abbruch nach endlich vielen Meldungen ändern daran nichts. Es ist keine globale Obergrenze der Verstärkung über unerreichte Zweige erforderlich. Freigabe der intakten Serie erzwingt auf genau diesem Pfad die Freigabe mit falschem D. Die Garantie für jede interne Wahl erlaubt die Fixierung des Bandes. Es wird keine positive Eintrittswahrscheinlichkeit behauptet.

Das Programm prüft als Beispiel zwei Spannungsintegrale über [−1,1] bei 23 mit Fehlerhalbbreite 0,001. Die erste Ausgabe bei +10 hat Verstärkung 1. Bei Antwort null folgt die zweite bei +11 mit Faktor 10⁹, sonst bei +12 mit 10¹². Für d = 10⁻⁶ kann die zweite Messung den Puls trotz maskierter erster Antwort erkennen. Bei 10⁻¹⁴ stimmen beide Antworten und Zeiten mit dem intakten Lauf überein.

Bloss positive Einzeltoleranzen würden nicht genügen. Bei einem einzigen identischen Offset auf beiden Werten entfiele dieser durch Subtraktion. Die Differenz wäre bei festem zweiten Faktor G genau (G−1)ad. Diese diagonale Fehlermenge enthält keinen vollständigen Quader. Auch eine exakte analoge Querungszeit vor Fehlerzugabe, eine vom Rohwert abhängige Latenz, Gleichrichtung vor der Faltung mit Gesamtladung 2a, eine exakte Flächenmessung oder unendlich viele Messungen mit gegen null gehender Unsicherheit könnten das Paar trennen. Aktive Eingriffe können die erreichbaren Verläufe selbst verändern. Keiner dieser Einwände liefert ein Gerät innerhalb von F mit nachgewiesener Erfüllung aller Pflichten.

## 4 · Vierzig Spitzen, auch vor und nach dem Fenster

Setze T = 4/19, D = 0,004 und A = 0,53. Ersetze p durch die Summe g von Dreiecken der Höhe A und Halbbreite D bei kT für −20 ≤ k ≤ 19. Beim Vergleich mit dem RC-Verlauf gilt wieder die Orientierung 1−2b. Die Tabelle zählt den Zusatz bei 23. An 26 vertauschen die Stromrichtungen. Bei τ = T bleiben in g(s)−g(s−T) exakt die Dreiecke bei −20T und +20T mit entgegengesetzten Vorzeichen. Für δ = −0,005, L = δ−4, M = δ, H = δ+4 gilt daher

| Bereich | Variation von g je Richtung | Spitzenbetrag Δj in 1/ps | ∫ positive Δj | ∫ negative Δj im Betrag |
|---|---:|---:|---:|---:|
| vor L | 0,53 | 2,5175 | 0,01007 | 0 |
| L bis M | 10,07 | 0 | 0 | 0 |
| M bis H | 10,07 | 0 | 0 | 0 |
| nach H | 0,53 | 2,5175 | 0 | 0,01007 |

Von 21,20 je Richtung entfallen 20,14 auf das Gesamtfenster. Die wirklichen Ladungen im Fenster weichen davon um höchstens ε ab. Die externen Zusatzdreiecke sättigen nicht. Nach Totzone bleibt pro äusserem Dreieck AD/T · (1−0,001 T/A)² ≈ 0,010062. Ein gesondertes Zählfenster dort ergäbe selbst bei ±0,002 den Code 0,01. Ein F-Integral des positiven Stromanteils nach Filterung von −5 bis −4,1 ps erkennt die erste Spitze bei 23 mit Fehlerhalbbreite 0,001. Die SW181-Fenster erfassen diese Beiträge nicht. Ein pauschaler Schluss auf Gleichheit der ganzen analogen Vorgeschichte wäre falsch.

Da 4 = 19T gilt, treffen L, M und H dieselbe Phase. Die Stromdifferenz verschwindet für τ = T im ganzen zugelassenen Fensterbereich einschliesslich seiner Grenzen. Die Referenzen von C erfordern eine eigene Rechnung. Beide erfassen in den vorherigen 0,20 ps jeweils die gleiche Teilfläche. Ohne Messfehler ergeben sich folgende Werte.

| δ in ps | g an L, M und H | Zusatzmittel im Betrag | Referenzcode bei 23 / 26 |
|---|---:|---:|---:|
| −0,020 | 0 | 0,0106 | 0,01 / 0,99 |
| −0,005 oder −0,004 | 0 | 0 | 0 / 1 |
| 0 | 0,53 | 0,0053 | 0,01 / 0,99 |
| +0,004 oder +0,020 | 0 | 0,0106 | 0,01 / 0,99 |

Bei δ = 0 liegen drei Spitzen genau auf den Grenzen. Die Richtungsvariation pro Hälfte bleibt dieselbe, weil jedes Teilfenster genau 19 Perioden umfasst. C sieht jetzt eine Änderung im Referenzcode. Bei δ = −0,005 liegen beide Referenzen zwischen Dreiecken. Für |τ−T| ≤ 10⁻⁶ und −0,006 ≤ δ ≤ −0,0045 bleibt das so. Im gesamten Fenster gilt |j| ≤ (A·10⁻⁶/D + ε)/(T−10⁻⁶) < 0,001, weil die verzögerte Kopie im periodisch abgedeckten Abschnitt bleibt. Der klebende Alarm ausserhalb ist durch (A+ε)/0,18 < 5 ausgeschlossen, wo sich der Verlauf ändert. Bei nominellem τ = 0,20 und δ = 0 ergeben sich dagegen nach Totzone je Richtung und Hälfte rund 0,201248. A und B sperren, C liefert bei Nullfehler mit Richtungscode 0,40 die Hülle [0, 0,46] bzw. [0,54, 1]. Die genaue Abstimmung ist für die Aussage über **diese Folge** erheblich.

Für die alten Melder beträgt die Fläche höchstens 40AD = 0,0848. Damit bleiben V und L/M mit 0,0848/8 + 0,02 bzw. 0,0848/32 + 0,01 zuzüglich ε unter 0,25 bzw. 1/16. Jede W-Apertur enthält höchstens die Fläche von drei Perioden, jede Hälfte des R-Dreiecks höchstens zwei. Das folgt durch Ergänzung zur periodischen Folge und Verlängern auf 3T bzw. 2T. Es gilt 3AD/0,40 + ε < 0,20 und 2AD/0,24 + 2ε + 0,005 < 0,10 für die Differenz der nichtnegativen Teilflächen nach Division und Fehler. Jede Rückkehr verwirft den kurzen Flankenkandidaten. Die Protokollargumente aus Abschnitt 1 greifen auch hier. Die Folge ist eine lokale Zusatzprüfung, keine weitere gezählte Vollserie.

## Reproduktion

Die Gegenrechnung zerlegt beide Dreiecksfolgen an sämtlichen Knicken und Fenstergrenzen. Sie integriert den positiven Anteil jeder affinen Teilstrecke auch bei einem Schnitt durch die Totzone exakt. Alle Zahlen sind rational oder als Quadrat einer Norm gespeichert. Die Reihenfolge der vier Bereiche und beider Vorzeichen steht in den Daten. Im Studienverzeichnis mit Python 3 und Standardbibliothek ausführen.

```sh
python3 -IBS kritik194.py | cmp - kritik194.json
```
