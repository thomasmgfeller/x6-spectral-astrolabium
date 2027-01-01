# SW162 · Welche Schranken genügen am belasteten Eingang?

[Vorabplan](Pruefplan.md) · [Eigenständiges Programm](gegenrechnung162.py) · [Rechenergebnisse](gegenrechnung162.json) · [Vorgänger SW152](../sw151_sw160_v1_0/SW152.md)

Unabhängige Gegenrechnung im Modell, ohne Bauteildaten. Zeiten in ps, Kapazitäten in fF, R in Ω. Spannung v und Ansteuerung u in Anteilen des Logikhubs U. Ströme je Volt U in mA/V, Ladungen je Volt U in fC/V. In diesen Einheiten entspricht der Nettostrom genau C_D v′.

## 1 · Strompfade und reguläre Last

Im Nettostrom addieren sich Portstrom, alle lokalen Zu- und Abflüsse mit Vorzeichen und die Beiträge der Gegenelektroden. Dazu gehört C_k x′ für die Nachbarleitung. Ein gemeinsamer Wechsel von Bezug und allen übrigen Elektroden verändert ihre relativen Spannungen nicht. Bewegen sich die Elektroden unterschiedlich, muss jeder relative Beitrag erfasst werden. Für den Betrag der Gesamtstörung genügt als obere Schranke die Summe aller Beträge ausser dem regulären Port. Für Aufbau C zählt zusätzlich der Betrag des Ports. Bezeichne Q den Betragssummen-Durchsatz im Quotenintervall. Dann gilt dort

    Q / (U C_D) ≥ ∫ |v′(s)| ds ≥ |v(Ende)−v(Beginn)|.

Das mittlere Integral ist die gesamte Spannungsvariation. Bei Abweichung h vom Plateau und vollständiger Rückkehr innerhalb desselben Intervalls ist sie mindestens 2h. Ein Signal knapp über der halben Höhe erreicht so Werte nur knapp über 1. Das allein erzwingt bei der kleinsten Quote 1,10 noch kein Veto. Bei Aufteilung über eine Intervallgrenze gilt die Schranke getrennt für die jeweiligen Teilwege. Aus der Variation folgt keine obere Schranke für die Steigung. Bei intaktem Abstand m zur Entscheidungsschwelle erfordert eine Bitänderung mindestens m C_D U Unterschied der momentanen Ladungen gegenüber dem intakten Eingang. Bei regulären Übergängen nahe t kann m beliebig klein sein.

Der Koppelanteil C_k steckt bereits in der Zusatzlast. Ein einzelner Wechsel von x um einen Hub verschiebt im schnellen rein kapazitiven Grenzfall v um höchstens 0,004695. Trotz dieses kleinen Betrags kann er nahe der Entscheidungsschwelle relevant sein. Die Höhe des momentanen Stroms C_k x′ ist bei unbekannter Flankendauer aus diesem Verhältnis nicht ableitbar.

Für u zwischen 0 und 1 und intakten Port gilt |i_Port|/U ≤ 1000/R ≤ 50. A clippt bei regulärer Ansteuerung damit keinen Strom. In B tritt an die Stelle des ursprünglichen Treibers der Empfangstreiber. Bei C reicht die Quote für einen isolierten monotonen Einheitssprung. Bis zu einer eventuellen Sperre ist die reguläre Zeitkonstante τ = R C_D / 1000.

| Grösse | Minimum | Maximum |
|---|---:|---:|
| C_D | 21,30 | 139,85 |
| τ | 0,426 | 4,1955 |
| Ladung zum halben Hub ab Plateau je Volt | 10,65 | 69,925 |
| Halbwertszeit τ ln 2 | 0,295281 | 2,908099 |
| Zusätzliche Halbwertszeit A, C | 0,004159 | 0,017675 |
| Zusätzliche Halbwertszeit B nach Zeitabgleich | −0,005841 | 0,027675 |

Der Zuschlag gegenüber SW131 beträgt R (C_W + C_Zusatz) ln(2) / 1000 plus bei B die Differenz zur mitverzögerten 25-ps-Referenz. Die alte feste 1-ps-Kompensation wird einmal berücksichtigt und fällt in der Differenz weg. Die analytischen Extremwerte folgen aus Monotonie. Das Programm prüft 2048 Kombinationen aller Last-, Kopplungs-, Widerstands- und Laufzeitecken. Beim isolierten Sprung erhält man mit der **bedingten** SW131-Hülle 49,9676753 ps für A und C sowie 49,9776753 ps für B.

**Gegenprobe mit zwei Pulsen.** Im Anschlussmodell aus [SW152](../sw151_sw160_v1_0/SW152_Gegenrechnung.md) erzeugen zwei 3-ns-Impulse aus Ruhe mit Pause 189,3943068363 ps eine Treiberlücke von 2,891 ps. Das Programm bestimmt die Pause durch Intervallhalbierung aus den beiden 250-mV-Querungen. Bei maximaler alter Last und 30 Ω ist das Minimum ungefähr exp(−2,891/4,17) = 0,49993091, bei neuer Maximallast exp(−2,891/4,1955) = 0,50204194. Der Restfehler der vorangehenden mehr als 2900 ps langen Aufladung ist kleiner als exp(−2900/4,1955). Die frühere Querung entfällt. Im B-Fall genügt der zulässige feste Abgleich ohne Zusatzfehler. Der lokale Rückweg mit nachfolgender Erholung benötigt bei C ungefähr 0,99591613 der Einheitsladung als Betragssumme. Das ist eine Grenze der Übertragung der Sprungrechnung auf Folgen. Die tatsächliche Serienentscheidung ist damit noch offen.

## 2 · Zeitrechnung unabhängig vom Signal

Für benachbarte Referenzen bei a und b gilt mit L = 16 am Anfang und 22 im Inneren

    |Phase(s)| ≤ min(L + (s−a)/10⁶, 22 + (b−s)/10⁶).

Die beidseitige Schranke gilt auch bei Driftumkehr. Die stetigen Maxima betragen bei 32 µs Abstand zu Beginn 35, im Inneren 38 und im letzten 60-ns-Abschnitt 22,03. Für nur eine ID genügt vom Anfang her 16,14. Der unabhängige Rasterlauf verwendet ganzzahlige Schritte von 10⁻⁶ ps und das volle bedingte lokale P-Budget 11,95 + 0,05 = 12.

| Fall | Rasterpunkte | Marken | P-Maximum | Überschreitungen |
|---|---:|---:|---:|---:|
| Eine ID | 140 | 2 | 28,139750 | 0 |
| 36 000 IDs | 2 880 060 | 92 | 49,999750 | 0 |
| Gegenkontrolle SW75 mit 40 µs und lokal 9 | 2 880 060 | 74 | 50,999750 | 142 000 |

Stetig bleiben unter dieser Bedingung höchstens 50. Gegen Q fällt die gemeinsame Phase weg, der relative Betrag ist höchstens 23. Bei J mit eigener Phase sind es höchstens 93. Für eine E-Marke bleiben einschliesslich unabhängiger Phase, örtlichem Fehler und Rundung 50 + 38 + 4 + 0,5 = 92,5 innerhalb der 93. W nutzt die tatsächliche P-Anforderung mit relativ bis zu 4 ps Versatz. In B sind alle Vergleiche auf die mitverzögerte Referenz bezogen. Die gemeinsame Transportzeit ist physisch weiterhin vorhanden.

Die kleinste Probenfolgezeit beträgt 1000 − 0,001 − 24 = 975,999. Auch bei entgegengesetzten relativen Melderfehlern bleiben 967,999 und damit mehr als 900. Aus [SW132](../sw131_sw140_v1_0/SW132.md) folgen nach der Erholung wenigstens 45,999 bis zur nächsten Leerprüfung der Zelle und 105,999 bei den Meldern. A und B haben ab letztem benötigtem Wert bis zur frühesten Ausgabe nach Transport mindestens 190 − 20 − 64 = 106, C hat 190 − 100 − 64 = 26. Ein C-Akkumulator hat nach Schliessen bis zu seiner erneuten Nutzung mindestens eine volle Probenfolgezeit, mehr als 150 für die Erholung. Der erste ±20-ps-Wert liegt frühestens 680 nach Vorlaufbeginn, das erste C-Intervall beginnt bereits dort am Vorlaufbeginn. Der letzte C-Schnitt liegt mindestens 250 − 50 − 100 = 100 vor Schluss. Restintervall, Abschlussmarke, externe Prüfung und Sperre bis mindestens 2 µs nach Ende bleiben erforderlich.

Bei isolierten 5-ns-Kontrollen genügt wie in SW152 eine Einschwingzeit von 330 ab der regulären Flanke vor den Messfenstern. Der Rest ist höchstens exp(−330/4,1955). Die Höchstdauer eines regulären Quotenintervalls von 1024,001 ist kleiner als der reguläre Abstand der Flanken dieser Kontrollen. Der Beitrag einer früheren, über 2900 ps zurückliegenden Flanke bei 3-ns-Impulsen ist schon am Anfang eines Intervalls mit der nächsten Flanke höchstens exp(−(2900−1024,001)/4,1955). Der Zuschlag zur monotonen Einheit bleibt weit unter 0,10. Diese Argumente gelten für die genannten Kontrollen. Enge Folgen müssen getrennt betrachtet werden.

## 3 · Grenze eines idealen Nettostrombegrenzers

Für das gespeicherte Bit p sei y = |v−p|. Ein falsch übergebenes Bit erfordert y(0) ≥ 1/2 bei der Anforderung. Bei |v′| ≤ S folgt y(s) ≥ max(0,1/2−S|s|). Die Entfernung des gleitenden Spannungsmittels vom Plateau p ist das Mittel von y. Bei Fensterbreite a und Mitte r ist die integrierte untere Schranke

    G(a/2−r) + G(a/2+r),    G(z) = (1/4−max(0,1/2−Sz)²)/(2S).

Für S > 0, |r| ≤ 0,1 und a in [0,4, 0,6] ist G konkav. Das Integral abzüglich 0,25a erreicht sein Minimum daher an einer Ecke. Bei r = ±0,1 und a = 0,6 ergibt Gleichheit 4S² + 10S − 25 = 0, bei a = 0,4 bleibt die Differenz positiv. Für S strikt unter S* = 5(√5−1)/4 ergibt Stetigkeit mehr als 0,20 ps über der Schwelle. Für S = 0 folgt dies unmittelbar. Das Programm löst die Grenze per Intervallhalbierung über 2001 Fensterbreiten erneut.

Eine von der Bestückung unabhängige hinreichende Nettostromgrenze müsste für diesen Beweis unter 21,3 S* = 32,91031 mA/V liegen. Bei festem Limit 55 genügen für diese Bedingung erst C_D > 35,59675 fF. Selbst wenn der A-Begrenzer *sämtliche* Knotenströme auf 50 beschränkte, erlaubte die reine Stromgrenze an 21,3 fF ein Dreieck mit Spitze 0,501 und Steigung 2,30 je ps. Sein Nettostrom beträgt 48,99 mA/V, die Breite jenseits der Schwelle 0,000869565 ps und das höchste Mittel bei a = 0,6 nur 0,181885. Das Beispiel betrifft einen begrenzten Nettostrom bei ansonsten beliebigen lokalen Antrieben. Mit intakter Einpolansteuerung ohne solche Antriebe gilt die stärkere Bewegungsgleichung unten.

Bei Treiberkurzschluss vor dem intakten A-Port und ohne lokalen Strom erfordert schon der halbe Hub aus Ruhe mindestens 21,3/(2·55) = 0,193636 ps. Diese Untergrenze betrifft die Bewegung zur Schwelle, nicht die Aufenthaltsdauer jenseits der Schwelle. Wird der Begrenzer versuchsweise auf den festen Wert 32,91031 mA/V gesenkt, verzögert sich der reguläre Sprung bei R = 20 und C_D = 139,85. Bis v = 1−z mit z = 32,91031/50 gilt konstanter Strom, danach die gewöhnliche Exponentialantwort. Weil 1/2 < z < 1 ist der Zeitverlust gegenüber derselben unbelimitierten Last τ (1/z−1+ln z) ≈ 0,28262 ps. Bereits dieser Anteil übersteigt 0,05 ps. Das betrifft nur ein unverändertes festes Limit und die bisherige Kompensation.

## 4 · Alternative Stromschranke am intakten Einpol

Mit intaktem Widerstand, u in [0,1] und |R i_Störung/U| ≤ λ ist das effektive Ziel für y zwischen −λ und 1+λ. Alle lokalen und kapazitiven Störbeiträge sind einzuschliessen. Für beliebig viele Richtungswechsel folgt aus der schnellsten Annäherung von links und der schnellsten Rückkehr nach rechts mit T = 0,426 und H = 1/2+λ die untere Hülle

    y(s) ≥ max(0, 1+λ−H exp(−s/T))    für s ≤ 0,
    y(s) ≥ max(0, H exp(−s/T)−λ)       für s ≥ 0.

Eine grössere Zeitkonstante verlangsamt beide Bewegungen. Für die Prüfung des vorhandenen W wählen wir nun die Fenstermitten r in [0, 0,20] statt symmetrisch um null. Alle zugehörigen Messzeiten r+a/2 liegen zwischen 0,20 und 0,50 und damit in jedem erlaubten Messfenster. Jede Apertur enthält null. Das Integral der Hülle ist eine Summe zweier konkaver Stammfunktionen der Seitenlängen, da beide Höhen mit dem Abstand abnehmen. Wieder reicht der Vergleich mit 0,25a an den vier Ecken.

Für L = min(a/2−r, 0,24) und B = a/2+r ist selbst unter Verzicht auf den Rest links eine untere Integralschranke

    (1+λ)L − λB + H T [2−exp(L/T)−exp(−B/T)].

Hier darf man die beiden Maxima mit null weglassen, da das die Schranke nur verringert. Die Eckwerte werden im Programm rational nach unten abgesichert. Für den positiven Exponenten wird der Taylorrest nach Ordnung 12 durch eine geometrische Reihe begrenzt, für den negativen durch das Vorzeichen des Restes. Jede untere Mittelwertschranke übertrifft 0,26335 für λ = 0,05 und λ = 0,15. Zusätzlich prüft eine Mittelpunktquadratur je 40 401 Kombinationen. Damit genügen sowohl die früheren 1,6556 als auch **5 mA/V** zusätzlicher Gesamtstörstrom bei 30 Ω als ungünstigstem Widerstand für λ. Dies ist eine lokale Vetogarantie unter Zusatzannahmen. Die zweite Zahl nutzt ein anderes Teilintervall derselben W-Messung.

### Numerische Gegenprüfung mit gekoppeltem R

Bei festem Störstromlimit J in mA/V sind die betragsmässigen Richtungsgrenzen für Aufstieg und Rückkehr

    y′ ≤ [1000(1−y)/R + J]/C_D,    −y′ ≤ [1000 y/R + J]/C_D.

Beide rechten Seiten sind für jedes y in [0,1] maximal bei R = 20, C_D = 21,3. Man darf also T = 0,426 mit λ = 0,020 J gleichzeitig einsetzen. Die unabhängige Quadratur verwendet 0,000025 ps Schrittweite, direkte Summation der Hülle und lineare Interpolation an beiden Querungen bei a = 0,6. Bei Spitzenhöhe h gelten links H = 1+λ−h und rechts H = h+λ. Dadurch sind beide Hälften an der Spitze stetig verbunden.

| J | Spitze | Mittel bei r = −0,01525 | Mittel bei r = +0,18475 | Dauer über 0,25 |
|---|---:|---:|---:|---:|
| 10,315 | 0,5 | 0,2500014143 | 0,2500003251 | 0,200006199 |
| 10,316 | 0,5000001 | 0,2499964783 | 0,2499933163 | 0,199971031 |

Auch die beiden Eckwerte bei a = 0,4 sind in den [Daten](gegenrechnung162.json) enthalten. Die Tabelle ist die numerische Gegenprobe zur engeren Schranke. Die kritische Dauer im zweiten Fall ist bei maximal erlaubter Dauergrenze zu kurz. Keine der untersuchten Architekturen darf die Begrenzung aller lokalen Beiträge oder den intakten Ausgangswiderstand im beliebig defekten Zweig voraussetzen.

Reproduktion mit Python 3.12.16, Standardbibliothek, ohne Zufallsauswahl.

```sh
python3 -IBS gegenrechnung162.py | cmp - gegenrechnung162.json
```
