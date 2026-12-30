# N842 · Wie viel verrät die Auswahl?

[Prüfplan](Pruefplan.md) · [Unabhängige Zählung](auswahl.py) · Stand 30. Dezember 2026

## Vollständigkeit der festen Anschlussregel

Die 55 Tabellen entstehen durch Verteilen der je drei rechten A-, B- und C-Enden auf neun Plätze mit festen linken Enden AAA BBB CCC. Das Sortieren innerhalb einer Zeile fasst gleiche Tabellen zusammen. Die neun Kontakte bleiben verschiedene Orte. Die Prüfung nimmt je Tabelle alle 84 Dreiermengen vor Kenntnis ihres Zielwerts.

Sei k der Eintrag CC. Die beiden C-Linien berühren 6−k Kontakte. Die verbleibenden 3+k Kontakte sind genau die anwendbaren, weil die beiden zusätzlichen r direkte Eltern von Z bleiben müssen. Für k = 0, 1, 2, 3 liegen 20, 19, 12, 4 Tabellen vor. Somit gibt es 20·1 + 19·4 + 12·10 + 4·20 = **296 anwendbare Eingaben** unter 4 620. 4 324 verletzen die Vorgabe der direkten Eltern. Unter den 296 Eingaben haben 232 keinen, 48 einen und 16 zwei gemeinsame Elternorte. Die letzten beiden Gruppen tragen dasselbe Zielbit eins.

Das Programm prüft für beide Stämme je alle sechs Zweigpermutationen und beide Stammreihenfolgen. Es transportiert die beiden Zusatzanschlüsse mit den drei gewählten X. Das liefert 332 640 Prüfungen einschliesslich der unanwendbaren Masken. Beim Sortieren bleiben Kopien durch ihre Rangfolge unterscheidbar. Jede andere Zuordnung gleicher Kopien permutiert Vertreter mit identischer Elternmenge, gleicher Ausgangsuhr und gleichem Ausgangsgewicht. Sie ändert keine Schichtbeiträge. Die 72 Umbenennungen sind keine zusätzlichen unabhängigen Versuche.

## Kontrolle mit denselben drei Positionen

Die Zeilen und Spalten heissen A, B, C. Bei zeilenweiser lexikographischer Sortierung bleiben die gewählten Indizes 0, 1, 3 und die zwei C-Enden fest.

| Matrix in Zeilenschreibweise | Drei Kontakte | Gemeinsamer Elternort |
|---|---|---|
| 201 / 021 / 111 | AA, AA, BB | keiner |
| 201 / 111 / 021 | AA, AA, BA | rechtes A |

Beide Matrizen haben D = 2, k = 1 und dieselbe unmarkierte Grundordnung. Sie liegen ausserhalb des Vorprobenorbits mit D = 5. Die beiden ersten Kontakte sind jeweils verschiedene AA-Kopien. Die Anschlusszahlen, die Einträge CC, die Indexmaske und das Kopiermuster stimmen überein. Die beiden Dreiergruppen verwenden verschiedene Elternmengen. Der Unterschied entsteht durch eine Änderung an den Eingängen. Eine blosse Umbenennung mit sämtlichen mitgeführten Anschlüssen könnte das Zielbit nie ändern.

Die festen Positionen sind ein Kontrollversuch, keine Vorschrift zur Auswahl durch das System. Die Sortierung der Kontakte nach Eltern enthält selbst Information. Von den 84 Indexmasken kommen 12 bei beiden Schnittgrössen 0 und 1 vor, sechs nur bei 0, zwei nur bei 1 und 64 bei keiner der beiden. Eine Übergabe der Maske an die Auswertung wäre daher unzulässig. Die vollständige Aufzählung verwendet jede Dreiermenge gleich oft und trennt die Indizes von der lokalen Ausgabe. Bei beliebiger Umnummerierung der neun Kontakte gehören zu jeder festen Dreiermaske und jeder bestimmten Dreiermenge genau 3!·6! Bijektionen. Die Nummern sind entbehrlich.

## Eine eigene Kontrolle der Abdeckung

Bei drei gleichen Elternpaaren treten zwei dreifach genutzte Zweige und die zwei C-Enden auf. Schreibe T für die alte Kontaktzeit und M für den alten Spaltenkoeffizienten eines X. Die frei stationären gelesenen Kontakte müssten bei positiven Gewichten dieselbe positive Verschiebung h haben, weil ihre Zeitgleichungen bei festem Z dieselbe streng wachsende linke Seite besitzen. Der zeitliche Abstand g von den verschobenen Kontakten zu Z folgt aus der freien Zeitgleichung von Z. Die Beiträge der C-Enden zum halben Zeitableitungsterm sind zusammen 16(tZ−T), die der beiden dreifach genutzten Zweige −16(tZ−r). Also gilt exakt

    0 = 3g − 16(T−r)
    mZ = M + 3g² + 16(h+g)² − 16(T−r+h+g)²
       = M − 16(T−r)² − 3g² − 32(T−r)h.

Mit den Einschlüssen aus [kern.py](kern.py) ist schon der Wert bei h = 0 kleiner als −33. Für h > 0 sinkt er weiter. Die 16 anwendbaren Dreiermengen dieser Art besitzen daher keine zulässige stationäre Ausgabe. Die Abdeckung aller anwendbaren Eingaben ist widerlegt.

## Reichweite

Für den Kontrast sind die beiden verbleibenden Gruppen vollständig auf Lasten, Wurzelwahl und Trennung zu prüfen. Ihre möglichen Ausgaben dürfen ausschliesslich aus Uhr und Gewicht bestehen. Die fehlenden 16 Ausgaben betreffen nur das Zielbit eins. Eine Erfolgsquote über beide Klassen ohne Angabe dieser einseitigen Ausfälle wäre irreführend. Ein bedingter stationärer Kontrast kann weder die Bereitstellung der drei Eingänge noch die physikalische Auslese bestätigen.
