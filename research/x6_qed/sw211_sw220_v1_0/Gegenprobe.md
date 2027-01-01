# SW214 · Ein zusätzlicher Dreieckstest bei korrektem Leitwert

[Exakte Rechnung](gegen214.py) · [Bruchwerte](gegen214.json) · [Versuchsplan](Pruefplan.md)

Diese unabhängige Prüfung importiert keine Projektfunktionen. Sie berechnet zwei zusätzliche lokale Varianten, getrennt von den 16 Profilversuchen. Sie vergleicht deren Codes mit archivierten vollständigen Modellserien. Der Nachweis bezieht sich auf die Nennlage mit fehlerfreien Beobachtern.

## Zwei spiegelbildliche Fälle

Verwende die [5-ns-Kontrolle 6901](../sw131_sw140_v1_0/SW134_Kritik.md), P nominal, J bei +16 ps. Pro Versuch ist nur ein START betroffen, entweder Adresse 23 mit intakter Null oder Adresse 26 mit intakter Eins. Zwischen −500 und +500 fs ist der Schalter tatsächlich durchgehend offen. Der unabhängige Leitwertbericht stimmt einschliesslich beider Flanken und Wiederanschluss. Die Schaltzeiten relativ zu P, der optische Träger, die externe Zuordnung und die Versorgung sind gleich.

Sei b der intakte Wert. Addiere zum ruhenden, normierten D bei Zeit x in fs relativ zu P den Verlauf

    (1−2b) · (3/4) · max(0, 1−|x|).

Ein einziger [C-Fehler](../sw111_sw120_v1_0/Pruefplan.md) wirkt lokal hinter der Trennung und setzt nach korrektem Reset frisch die Schiene für b. Q bleibt gleich. Tatsächlich liegt D bei P auf der anderen Seite der Schwelle. Ab +1 fs ist D exakt auf den intakten Haltewert zurückgekehrt. Auch die gesamte spätere Dynamik im H211-Paar stimmt damit überein. Bei konstanter Last von 40/ln(2) fF erfordern die beiden Flanken je 30/ln(2) fC/V in 1 fs, rund 43,28 A/V mit wechselndem Vorzeichen. Diese ideale Modellquelle ist physisch unbelegt. Über den offenen Port fliesst dabei kein Strom.

## Welche Angaben erreichen den Leser?

Alle Bruchwerte gelten am idealen Rail. Das Dreieck hat eine normierte Fläche von 3/4 fs. Der Gegenpegel hält 2/3 fs. D bei P beträgt 3/4 bzw. 1/4.

* [J](../sw101_sw110_v1_0/Pruefplan.md) sieht bei +16 ps das Plateau. Die 40-ps-Qualifikation von J und F sowie das früheste F-Meldealter von 2 ps werden verfehlt. Die reguläre Flanke liegt weit entfernt. E beobachtet die unveränderte Schiene, ihre Zeiten und die Rücklesung.
* [V und L](../sw131_sw140_v1_0/Pruefplan.md) bleiben wegen der Flächenschranken (3/4)/8000 und (3/4)/32000 in den Endcodes. Für beide Referenzen des [Betragsvergleichs M](../sw141_sw150_v1_0/SW143.md) gilt dieselbe zweite Schranke. [W](../sw151_sw160_v1_0/Pruefplan.md) weicht höchstens um (3/4)/400 vom Plateau ab. Beide Flags bleiben gleich.
* Beim [Richtungspaar R](../sw171_sw180_v1_0/Pruefplan.md) beträgt das mittlere Dreiecksgewicht auf jeder Flanke 1/500. Die Werte ±3/2000 und ∓3/2000 liegen im Ruheband. Der kombinierte Code ist 1.
* Für [Gerät C](../sw181_sw190_v1_0/Pruefplan.md) liefert die Differenz über 200 fs getrennte Dreiecke mit Betragsspitze 3,75 pro ps, unter der Sättigung 5. Nach Abzug der Totzone 0,001 pro ps und Integration ergibt jede Richtung (3,75−0,001)²/(3,75·1000), weniger als 0,005. Das Programm integriert zusätzlich durch Zerlegung an den Nullstellen. Kein Überlauf. Beide Ladungscodes sind null. Die Referenzen bei ±4 ps bleiben auf dem Plateau. Das gemeldete Intervall beträgt [0, 0,05] bzw. [0,95, 1].
* Vor P liegt die halbe Fläche. Der neue 130-fs-Mittelwert ist 3/1040 bzw. 1037/1040, also Code 0 bzw. 100. Höchstens 4/3 fs im mittleren Band reichen selbst bei einer Grenze von 40 fs nicht aus.

Der [Plateaurest](Zeitpruefung.md) an diesen beiden Adressen bleibt auch in der längsten relevanten Vorgeschichte unter 2⁻⁹⁰. Die letzte reguläre Flanke liegt mehr als 1400 ps zurück oder die Leitung ruht seit Beginn. Jede Mittelwertänderung durch diesen Rest ist höchstens 2⁻⁹⁰. Für die C-Ladung gilt selbst bei 8 ps Fenster die Schranke 8 · 10 · 2⁻⁹⁰ aus der Differenzbildung und der Lipschitzkonstante eins der positiven Teilfunktion. Die Banddauer bleibt unter 2 fs, auch falls die Spitze das obere oder untere Bandende knapp überschreitet. Die Codes bleiben unverändert.

## Reichweite der Gegenrechnung

Die eindeutigen Vergleichszeilen für SW155_short und narrow in [SW184](../sw181_sw190_v1_0/serien184.json) und [SW204](../sw201_sw210_v1_0/serien204.json) haben dieselben gespeicherten Seiten, R-, C- und Spannungscodes, kein Verweilveto und vollständige 36 000 IDs mit strengem SW16 (5856 > 4174). Die analogen Pulsformen unterscheiden sich. Beim Austausch gegen das 1-fs-Dreieck ändern sich im H211-Paar auch die gebundenen Zeiten, Abzüge und die Schalterdaten nicht. Damit überträgt sich die Entscheidung der intakten Serie bei unveränderten Leserregeln. Dies ist eine lokale Substitutionsrechnung, kein zusätzlicher Vollserienlauf oder Häufigkeitstest.
