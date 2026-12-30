# N866 und N867 · Was leisten die Stützen?

Nach [N863](N863.md) · [Gleichungen](Algebra.md) · [Rechnung](bilanz.py) · [Einschlüsse](bilanz.json)

## N866 · Freigabe der drei U scheitert

Wir entfernen gleichzeitig alle drei U-Stützen ab Ruhe und behalten Anschlüsse, Startwerte, Stammbindung, Gewichtsvariation, Referenz und Fenster bei. Durch Eindeutigkeit laufen die U weiter untereinander gleich. In den Gleichungen von N861 wird u variabel und erfüllt u″ = RU. Wir prüfen den konstanten Z-Verlauf aus A und den freien Z-Verlauf aus C. Schon der konstante Verlauf widerlegt die geforderte Isolation.

Bei konstantem z und f = −mW FW gelten für die gemeinsame Verschiebung aller drei U

    ∂ᵤ f = 3mW + 6(y−u) FW
    y⁽⁴⁾(0) = [(5mW−2FW²) RW + (∂ᵤ f) RU] bei λ = 0.

Alle Anfangsgeschwindigkeiten verschwinden. Der erste Summand ist für alle Profile gleich, der Faktor vor RU positiv. RU hängt über mU und FU vom Unterbau ab. Somit unterscheiden sich die W-Bahnen schon in vierter Ordnung bei identischem Z. Die direkte Abschirmung der W-Spalte bleibt wahr.

| s | RU(0) je U | y⁽⁴⁾(0) bei festem Z | 10⁶ ΔW bei festem Z | 10⁶ ΔW bei freiem Z |
|---:|---:|---:|---:|---:|
| 0 | 705,036 | 152 783,49 | [294,848 / 295,188] | [296,996 / 297,517] |
| 1 | 788,695 | 169 967,22 | [295,277 / 295,654] | [293,937 / 294,417] |
| 2 | 868,640 | 186 388,12 | [295,688 / 296,099] | [292,766 / 293,403] |

Die ersten beiden Zahlenspalten sind gerundet. ΔW ist die Änderung seit Start am **vorgegebenen Fensterbeginn** 1/200. Die ursprüngliche gemeinsame Referenz liegt dort in denselben Millionsteln in [291,234 / 291,272]. Im Nullversuch liegen drei getrennte Antworten vor. Bei freiem Z liefert die ursprüngliche Regel bereits hier stets Nein, auch für alle 64 Ja-Eingaben. Ein einziger Gegenwert widerlegt die Forderung für das ganze Fenster.

Zusätzlich geht die Zeitordnung verloren. Am Fensterbeginn ist y−u positiv. Die eindeutig fortgesetzte polynomiale Rechnung liefert am Fensterende sowohl bei konstantem als auch bei freiem Z für alle Profile y−u < −0,0129. Daher erreicht u die W-Uhr vorher. Die Fortsetzung nach dem ersten Gleichstand dient allein dem Widerspruchsbeweis. Die Einträge `formal_end` sind keine zulässigen Messungen.

### Kontrolle

Die Rechnung verwendet 100 gleiche Schritte der Länge 1/10 000. Die vier Verschiebungen betreffen ein ausgewähltes X, Z, ein U und W mit Vielfachheiten (3,1,3,1). Über einer Startbox für Ort und Geschwindigkeit wird die Beschleunigung auf einer um den Radius ρ erweiterten Ortsbox eingeschlossen. Die Prüfung |v|Δ + |a|Δ²/2 < ρ je Koordinate verhindert ein erstes Verlassen innerhalb des Schritts. Zweimaliges Einsetzen der engeren Zeitröhre aus der integrierten Beschleunigung verfeinert die Schranken. Alle Operationen verwenden nach aussen gerundete Intervalle. Das Polynom bleibt auch jenseits der Ordnungsgrenze definiert.

Für beide Freigabeversuche bis einschliesslich 1/200 prüft der volle Graph mit der gemeinsamen Hülle beider Röhren alle 296 Eingaben auf Ordnung, innere Gewichte, Schutz und Last. Die Kontrolle der Z-Steuerung erfolgt zusätzlich im reduzierten System. Die Umbenennungen aus N862 wirken unverändert, da die drei U identisch freigegeben werden. Für eine Widerlegung ist keine neue Festlegung eines kürzeren Fensters erforderlich. Über andere Anordnungen oder Präparationen entscheidet dieser Test nicht.

## N867 · Impuls, Energie und Information

Die Rechnung gilt bei festen Ordnungen für A, B und C sowie bei Freigabe bis zur Zulässigkeitsgrenze. In den Bezeichnungen von N861 sei h die Verschiebung je ausgewähltem X. Schreibe GS für die Summe der 198 äusseren Stammkräfte. Aus der paarweisen Aufhebung der inneren Reaktionen folgen

    GS = 3RX + RZ + 3RU + RW
    P = 3h′ + z′ + 3u′ + y′
    P′ = GS + 3GU + GZ.

Je gehaltenem U ist GU = −RU, je freiem U null. Bei vorgegebenem z ist GZ = 2b−RZ, sonst null. Die Terme in RX und RZ aus U und W bleiben auch bei festem u erhalten. Gleiche W-Bahnen in A bedeuten somit keine gleichen Stützkräfte.

Wie in N857 sei V = −L²S/4096. Die freie Gewichtsvariation liefert je veränderlicher Spalte Vⱼ = mⱼ²/4 − L²/256. Die acht fest gewichteten Stammspalten ändern sich nicht. Mit R = −∇V folgt

    K = (3h′² + z′² + 3u′² + y′²)/2
    ΔV = [3Δ(mX²) + Δ(mZ²) + 3Δ(mU²) + Δ(mW²)]/4
    K + ΔV = ∫ GZ z′ dλ    ab Ruhe.

Die 198 gehaltenen Stammuhren und die gehaltenen U haben Geschwindigkeit null. Ihre idealen Kräfte leisten deshalb keine mechanische Arbeit, obwohl sie Impuls aufnehmen oder abgeben. Die drei U-Gewichte ändern das Potential auch bei gehaltenen U. Die Z-Steuerung kann Arbeit zuführen oder entnehmen. Bei b = 0 und in C verschwindet ihre Arbeit. Die Rechnung integriert die drei äusseren Kraftsummen sowie die Z-Leistung über die Zeitröhren und prüft die Verträglichkeit beider Identitäten an jedem Schrittende. Die Gleichheiten folgen aus den Differentialgleichungen.

| s | K am Ende von C, U gehalten | Stammimpuls | Impuls aller U-Stützen | Z-Arbeit bei b = −50, U gehalten |
|---:|---:|---:|---:|---:|
| 0 | [8,295 / 8,310] | [13,238 / 13,251] | [−21,069 / −21,062] | [−0,291 / −0,284] |
| 1 | [10,091 / 10,109] | [17,075 / 17,090] | [−23,577 / −23,569] | [0,935 / 0,955] |
| 2 | [14,688 / 14,714] | [19,404 / 19,422] | [−25,976 / −25,967] | [1,464 / 1,495] |

Beide Impulsspalten beziehen sich auf C bis 1/100. Die Impulse sind auf das System gerichtet. Die vollständigen Einschliessungen der fünf gestützten Versuche stehen in der Datendatei.

### Grenzen der Bilanz

- **Aufbau.** Beim formalen Wechsel von 208 auf 212 Orte am ruhenden Start beträgt die Potentialänderung (3mU²+mW²)/4 − 4L²/256. Gerundet ergibt das −2 984,865, −2 923,237 und −2 853,527 Hilfseinheiten. Eine additive Konstante je Ort verändert diesen Vergleich. Aufbauarbeit, Befestigung und Herstellung der Präparation bleiben physikalisch offen.
- **Halten und Referenz.** Die Hilfsmechanik enthält keinen Aufwand für Regelgeräte. Die gemeinsame Referenz kann einmal mit festem Z und gehaltenen U berechnet werden. Bei mechanischer Wiederholung gelten die Bilanzen von A mit b = 0. Bereitstellung, Speicherung und Synchronisation mit der geforderten Genauigkeit bleiben externe Leistungen.
- **Information und Auslesen.** Bei gehaltenen U liefert der binäre Leser in C 232 Nein und 64 Ja. Für ein Eingabemass mit Ja-Wahrscheinlichkeit p beträgt die Information des fehlerfreien Bits −p log₂ p − (1−p) log₂(1−p), höchstens ein Bit. Die Fallzahlen bestimmen kein physikalisches Mass. Weder einzelne Anschlüsse noch Paarüberlappungen werden rekonstruiert. Der Leser belastet die Modellbahn nicht. Ein reales Messgerät samt Rückwirkung fehlt.
- **Rücksetzen.** Ein sofortiger Stopp bei festen Endkoordinaten erfordert Abfuhr oder Speicherung von K. Die Rückstellung ändert das Potential um −ΔV. Speicherlöschung, Verluste und Rückgewinnung sind unbestimmt. Ein geschlossener Zyklus oder autonome Weitergabe ist damit nicht belegt.
