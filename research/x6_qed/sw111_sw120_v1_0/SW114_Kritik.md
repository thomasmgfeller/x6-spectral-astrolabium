# SW114 · Kann eine richtige Quittung ein falsches Bit bestätigen?

[Vorabplan](Pruefplan.md) · [Unabhängige Rechnung](kritik114.py) · [Resultate](kritik114.json) · [Vorgängerkontrolle SW104](../sw101_sw110_v1_0/SW104_Kritik.md)

## Drei Verläufe derselben ersten Probe

Sei x der vorherige, intakte Wert einer Leitung, der in der nächsten Probe korrekt zu wiederholen wäre. Die Abtastanforderung trifft unverändert zu t ein. Der Zugriff auf die Schienen ist von diesem Zeitpunkt zu unterscheiden. Alle Zeiten in ps.

| Verlauf | D zur Anforderung | Leerprüfung | Bestätigtes Setzen | Beobachtung |
|---|---:|---|---|---|
| A, korrekte Wiederholung | x | 00 | Code von x | E quittiert frisch |
| B₁, stehen gebliebene Schiene | 1−x | Code von x | kein neuer Übergang | Leerprüfung scheitert |
| B₂, nach Reset kein Schreiben | 1−x | 00 | kein Übergang | 00 nach Frist, kein gültiger Beleg |
| C, falsche Setzrichtung | 1−x | 00 | Code von x | E quittiert frisch |

Im Fall C wird genau bei dieser Anforderung die Schienenwahl auf den gesunden Zielcode festgelegt. Der Treiber darf z. B. nur die Eins-Schiene ansteuern, obwohl D im Abtastmoment null ist. Es erfolgt ein wirklicher neuer Schreibvorgang. Ein unzulässiger Restzustand ist für C unnötig. Die lokale Suche prüft bei korrektem Reset alle vier Schienencodes. Genau einer ergibt dasselbe gültige E-Protokoll wie A. Bei 11, zweitem bestätigtem Wechsel, fehlendem Setzen oder altem Anfangszustand scheitert die jeweilige Kontrolle. Korrektes Setzen aus dem gestörten D ändert den Übergabewert gegenüber A.

Das Fehlermodell gestattet den kurzzeitig veränderten D-Pegel und die falsche Schienenwahl als zwei interne Wirkungen desselben beliebig gestörten C-Zweigs. **Kein Bestandteil der Quittung muss verfälscht werden.** E sieht die tatsächliche Schiene, liest deren Übernahme zurück und quittiert ehrlich. Q bleibt intakt. Der Nachweis beansprucht keine Realisierung durch einen einzigen elementaren Transistordefekt. Gemeinsamer Ersatz von C und E oder C und J wäre eine andere, ausgeschlossene Fehlerklasse.

## Zwei Polaritäten bei Offset 5 ns

Wir verwenden die abgeleitete Pflichtkontrolle aus 6901 mit START durchgehend bei 5 ns, einschliesslich ID 25 824. Der kürzeste Ruheabstand je Leitung ist 47 ns. Die Beispiele liegen in der ersten ID und werden getrennt ausgeführt. Zeiten ab ID-Beginn, nach Abzug des 20-ns-Vorlaufs. P, Q und E nominell, J konstant +16, alle lokalen Fehler null, kein Drift, gültige Versorgung und Referenzmeldungen. Die Wahl liegt im Vertrag.

| Adresse | D in C abweichend | t | D in A | D in C | J-Probe | Code in A und C |
|---|---|---:|---:|---:|---:|---|
| 26 | [6740, 6760) tief | 6750 | 1 | 0 | 6766 | 10 |
| 23 | [3740, 3760) hoch | 3750 | 0 | 1 | 3766 | 01 |

Die D-Querungen des ungestörten START liegen bei rund 5191,102449 und 8187,953298. Der Gegenpegel dauert 20 und damit weniger als die Qualifikation 40 von J. J meldet für A und C dieselben Flanken bei 5210 und 8200. Die nächste J-Pegelprobe trifft 6 nach dem Ende der Störung ein. Die übrigen Pegelproben liegen ausserhalb, die beiden regulären Marken haben mindestens 450 Abstand zur Sollprobe. R, alle analogen Eingangsbeobachtungen und die bisherige Zuordnung bleiben unverändert.

| Adresse | E leer | E bestätigt Setzen | Übergabe gelesen | E quittiert | E leer bestätigt |
|---|---:|---:|---:|---:|---:|
| 26 | 6580 | 6875 | 7025 | 7175 | 7335 |
| 23 | 3580 | 3875 | 4025 | 4175 | 4335 |

Die beobachtete Schiene wechselt physisch im Modell bei t+105 und t+565. Die 20 ps Bestätigung durch E liefern t+125 und t+585. Der gesetzte Zustand dauert 460. Erst nach der Quittung bei t+425 beginnt der Löschvorgang. Vom bestätigten Löschen bis zur nächsten Leerprüfung bleiben 245, gegenüber 150 geforderter Erholung. Die Quittungen tragen jeweils die richtige Serie, Leitung, Adresse und den zurückgelesenen Code. Bei A und C sind alle fünf Zeiten und Zustände, die Anzahl der Wechsel und beide Abzüge gleich. Die Zeitfenster von E sind im Inneren getroffen.

## Kürzere Störungen und Belastung

Für jedes 0 < w < 32 wähle den abweichenden D-Pegel im Intervall [t−w/2, t+w/2). Der Sollwert am Zeitpunkt t ändert sich strikt. J liegt bei t+16 sicher ausserhalb und w < 40. E sieht exakt dieselben beiden Schienenverläufe wie zuvor. Die Aussage gilt im Modell gelieferter D-Intervalle bis zu beliebig kleinen positiven Breiten. Sie setzt keine Realisierbarkeit beliebig kleiner Zeitunterschiede im Labor voraus.

Für eine gesonderte Einpolrechnung wählen wir 25 Ω, 15 fF für J, 7,5 fF für die neue Setzlogik und eine Altlast (40 / ln 2 − 22,5) fF ≈ 35,207802 fF. Die Zeitkonstante beträgt τ = 1 / ln 2 ps. Der isolierte Halbwertsprung braucht exakt 1 ps und wird kompensiert. Die Zusatzverzögerung der Setzlogik ist 0,1875 ln 2 ≈ 0,130 ps. Für eine Gegenansteuerung der Dauer L > 1 aus der Ruhelage dauert die Gegenphase am belasteten Knoten

    w = τ ln(exp(L/τ) − 1),     L = τ ln(1 + exp(w/τ)).

Damit entsprechen 20 ps am Treiber rund 19,999998624 ps an D. Rund 20,000001376 ps treiben einen D-Puls von 20 ps. Die symmetrische Rechnung gilt für die andere Polarität. Die nächste reguläre D-Querung liegt in beiden Fällen mehr als 1400 ps vom Zusatzpuls entfernt. Nach 1400 ps fällt ein Restfehler höchstens auf 2⁻¹⁴⁰⁰ der Anfangsabweichung. Die resultierende Änderung der nächsten Halbwertzeit ist kleiner als 2τ·2⁻¹⁴⁰⁰ und beeinflusst weder die gerundeten Marken noch eine Probe. Für die isolierten Ausgänge zu E wählen wir je 25 Ω und 15 fF. Die Halbwertzeit von rund 0,260 ps ist im Übergang zu t+105 bzw. t+565 enthalten. Beide Verläufe treiben diese Last gleich.

## Unabhängiger Abgleich

Das Programm trennt die Berechnung von D und J von der lokalen E-Funktion. Diese erhält nur die Adresse und die physisch gesetzten Schienen. Sie bekommt keine simulierte Wahrheit. Das ergänzende Raster variiert den Beginn −a und das Ende b relativ zu t für positive ganze a,b mit a+b ≤ 80 und die J-Phase von −16 bis +16. Je Richtung entfallen 2288 Grenzgleichheiten. Von 101 992 strikten Lagen sind bei falscher Setzrichtung 8000 lokal unsichtbar. Zur Kontrolle ergibt die Summe 2·Σ(16−k)(39−k) für k von 1 bis 15 denselben Wert. Für positive J-Phase ist k = b, für negative Phase k = a. Es bleiben jeweils 16−k strikt ausserhalb liegende Phasen und 39−k zulässige Breiten unter 40 ps. Die Anzahl ist keine Fehlerrate. Das Raster bewertet die lokale Gleichheit, die separate Serienprüfung den vollständigen Leser.

Die unveränderten gesunden Daten vor und nach dem betroffenen Index vervollständigen A und C. Alle sichtbaren Belege, Alarme und Bindungen stimmen bei unveränderter Zuordnung überein. Eine Entscheidung ausschliesslich auf diesen Daten kann C nur zusammen mit der vorgeschriebenen Kontrolle A verwerfen. Die Aussage betrifft die vorgeschriebene Bitübernahme und die Beobachter in SW111. Sie sagt weder eine falsche SW16-Wertung voraus noch gilt sie für jede denkbare Architektur.

Reproduzierbar im Studienordner mit Python 3.12 und Standardbibliothek über `python3 -IBS kritik114.py | cmp - kritik114.json`. Der Test ist deterministisch und importiert keinen der früheren oder neuen Leser.
