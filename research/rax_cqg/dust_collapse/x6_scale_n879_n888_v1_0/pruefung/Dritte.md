# N886 · Die dritte Stufe verstärkt, die Nullanzeige scheitert

Nach [N883 PASS](N883.md) · [Prüfplan](Pruefplan.md) · [Rechner](dritte.py) · [Daten](dritte.json)

**Widerlegt ist die Wiederholung mit unveränderter Fehlerspezifikation des zeitabhängigen Lesers.** Die mechanische Weitergabe gelingt für die geprüften Nennfälle. Am dritten Empfänger L bewegt sich aber die gemeinsame Nullbahn so schnell, dass allein der erlaubte Zeitversatz die neutrale Anzeige verletzen kann. Das ist ein Gegenbeispiel für die verlangte Gesamtspezifikation. Es schliesst weder andere Leser noch andere Dynamiken aus.

## Aufbau mit beidseitiger Last an Y

Zu den 216 Orten kommen drei geteilte Anschlüsse mit Startwert T + 0,63 nach Y und ihr gemeinsamer Nachfolger L bei T + 0,65. Je Anschluss startet der Schieber g mit Trägheit 1000 am gleichen Ort wie der Ausgang f mit Trägheit eins. L hat Trägheit eins. Alle neuen Translationen beginnen aus Ruhe. Beide Wandler gemäss [N881](Algebra.md) arbeiten zugleich an W–Y und Y–L. Jeder hat seine eigene freie Gegenmasse, den mit Energie 50 vorbereiteten Rotor und einen leeren Wärmespeicher. Die 198 Stammhalter bleiben bestehen.

Die Abstände verwenden Uhren relativ zu T. Mit r als Ausgang der zweiten Zwischenorte, l als Uhr von L und A = 68,5 folgen aus den Schichten

    m_g = A + (g−y)² − 27(g−r)²       F_g = g−y − 27(g−r)
    m_l = A + 3(l−f)² − 8(l−y)²       F_l = 3(l−f) − 8(l−y).

Der zweite Wandler verwendet a₂ = y′−c₂ und b₂ = l′−c₂. Im Vergleich zu den rechten Seiten der zweistufigen Gleichungen kommen die folgenden Terme hinzu.

    r″     zusätzlich −27 m_g (g−r)
    y″     zusätzlich 3 m_g (g−y) − 8 m_l (l−y) − a₂
    1000 g″ = −m_g F_g                 f″ = m_l (l−f)
    l″ = −m_l F_l − 160 a₂ Ω₂
    1000 c₂′ = (1+160 Ω₂) a₂           Ω₂′ = 160 a₂ b₂
    Wärme₂′ = a₂²

Der Motor des ersten Wandlers wirkt weiterhin auf Y. Die neuen Graphkräfte summieren sich unter Berücksichtigung der dreifachen Anschlüsse zu null, ebenso die Zusatzkräfte mit Gegenmasse. Die Zusatzleistung der Translationen beträgt −a₂²−160 a₂ b₂ Ω₂. Sie wird durch Wärmefluss und Rotorleistung ausgeglichen. Beide Rotoren dürfen Energie aufnehmen und abgeben. Die Ausgangsdynamik ab vorgegebenem Z bleibt für alle Unterbauten identisch. Durch Eindeutigkeit gibt es eine gemeinsame aktive Nullbahn der **belasteten** Schaltung.

## Abdeckung und Einschluss

`python -IBS dritte.py` integriert alle drei Profile mit den vier Vorgaben und freiem Z einschliesslich beider Wandler. Die Auswertung erweitert die [Taylorrechnung](Einschluss.md) mit demselben Intervallkern. Für jeden der 16 Schritte prüft sie den strikten Einschluss in der erweiterten Box, berechnet die Koeffizienten bis Grad sieben am Schrittanfang und schliesst den Rest achten Grades über die ganze Box ein. Damit sind Existenz und eindeutige Fortsetzung ab Start und die ununterbrochene Abdeckung des geschlossenen Fensters gesichert. Die Koeffizienten der Differenzen und Summen werden vor der Zeitauswertung gebildet.

Der vollständige Graph wird für alle 296 anwendbaren Dreierwahlen der 55 Matrizen mit den jeweiligen Bewegungshüllen erneut aufgebaut. Wie in N882 werden 332 640 transportierte Wahlen kontrolliert. Die Kopien zählen einzeln. Die strikte Ordnung umfasst Schieber und Ausgänge, die Gewichte bleiben auch in der Ausgangsdiagnose im Inneren. Schutz 118/36/2 bleibt erhalten. Der höchste Reaktionsbetrag einschliesslich der Halter liegt unter 22 325. Die beiden Rotoren bleiben zwischen 9,945 und 10,001, beide Wärmemengen unter 0,000063. Der grösste Betrag unter den Wandlerkräften, Gegenkräften und resultierenden Kräften an W, Y und L liegt unter 338. Die Z-Vorgaben verlangen weniger als 361 an Zusatzkraft.

## Wiederherstellung der mechanischen Kontraste

Kleinste gesicherte Beträge über alle Nichtnullversuche von 0,005 bis 0,010, jeweils nach unten abgerundet.

| Grösse | W | Y | L |
|---|---:|---:|---:|
| Uhrkontrast in Millionsteln | 1,28739 | 2,05707 | 2,74050 |
| Geschwindigkeitskontrast | 0,00103035 | 0,00205742 | 0,00328827 |

Für den zeitgleichen Betragszuwachs von W zu Y und von Y zu L liefern die Summen entgegengesetzter Kontraste mehr als 0,7696 bzw. 0,6834 Millionstel. Beim Geschwindigkeitskontrast sind es mehr als 0,001027 bzw. 0,001230. In C sind W und L positiv bei 232 Nein und negativ bei 48 + 16 Ja, Y jeweils umgekehrt. Die Geschwindigkeitskontraste besitzen die gleichen Vorzeichen wie die Uhrkontraste. ΔZ bleibt bei allen Nichtnullversuchen im Betrag über 0,001128. Die Vorgaben +50 und +100 unterscheiden sich bei gleicher Zeit an W, Y und L um mehr als 1,426, 2,278 und 3,035 Millionstel. Damit bleiben alle Nichtnullentscheidungen unter den nachstehend eingeschlossenen Fehlern robust.

## Ein Gegenbeispiel im Nullversuch

Die gemeinsame Referenz hängt an jedem Abgriff nur vom gemeldeten Zeitpunkt ab. Beide wirklichen Zeitpunkte 0,0099994 und 0,010 dürfen mit dem Wert 0,0099997 gemeldet werden. Die Differenz der tatsächlichen L-Anzeigen der Nullbahn liegt durch Auswertung des letzten Taylorintervalls an beiden Zeiten in

    [5,581497886 · 10⁻⁷ / 5,583063103 · 10⁻⁷].

Jeder einzelne Referenzwert für diese Zeitmeldung hat nach der Dreiecksungleichung an mindestens einem der beiden Zeitpunkte einen absoluten Fehler von mindestens 2,790748943 · 10⁻⁷. Bereits mit Anzeige- und Rechenfehler null überschreitet das die Neutralgrenze 2 · 10⁻⁷. Der Unterschied folgt aus der Dynamik der Referenz. Eine genauere Auswertung derselben Zeitmeldung behebt ihn nicht.

Zur Abgrenzung berechnet `reference` zusätzlich obere Fehlerschranken. Als einheitliche Näherung dienen auf jedem Schritt die Mittelpunkte der Koeffizientenintervalle der Nullbahn einschliesslich des Restintervalls. Bei Schrittweite d ist die Abweichung durch die Summe der Intervallradien mal d hoch dem jeweiligen Grad begrenzt. Innerhalb der Laufzeit gilt für den Versatz die Geschwindigkeitshülle der exakten Referenz. Reicht das gemeldete Argument über 0,010 hinaus, wird nur das letzte Referenzpolynom weiter ausgewertet. Für diesen Anteil gilt die Betragssumme seiner abgeleiteten Terme bei d + 3 · 10⁻⁷. Das Maximum der beiden Geschwindigkeitsgrenzen mal 3 · 10⁻⁷ zuzüglich Näherung, 10⁻⁷ Anzeigefehler und 10⁻⁸ Rechenfehler ergibt Obergrenzen unter 1,155 · 10⁻⁷ für W, 1,519 · 10⁻⁷ für Y und 3,892 · 10⁻⁷ für L. Die letzte Zahl ist eine Fehlerschranke, keine Änderung der zulässigen Toleranz.

## Datenfolge

`profiles` ist nach null, einem und zwei gemeinsamen Eltern geordnet. `signal` enthält ΔZ, die drei Uhrkontraste, deren drei Ableitungen, die beiden benachbarten Uhrkontrastsummen und die entsprechenden Ableitungssummen. `end` enthält x,z,v,u,w,s,r,y,g,f,l, die elf Geschwindigkeiten und je Wandler c, Ω und Wärme. `tube` schliesst dieselben Grössen ab Start ein, danach Z-Innenkraft und Z-Steuerung, pro Wandler Dämpfung, Antrieb, Gegenkraft und Drehmoment, schliesslich die Gesamtkräfte auf W, Y und L. `reference` enthält die Fehlerrechnung, den Abstand der positiven Vorgaben und das Nullgegenbeispiel.
