# Interne Gegenrechnung zu N72–N74

Die Kontrolle verwendet die Gabel mit linker Randzeit −5/4 aus N68 und die beiden Vergleichsfälle von N71. Fall A hängt die erste Sonde an den ersten Ort von Arm A zur Zeit 4. Fall B hängt sie an die Gabeluhr zur Zeit 3. Die weiteren Sonden folgen nur ihrer unmittelbaren Vorgängerin. Alle alten Felder bleiben fest. In beiden Fällen wird derselbe streng steigende Zeitplan mit erster Zeit 5 eingesetzt. Jeder Sonde wird ihr stationäres Gewicht zugewiesen. Die Rechnung lässt sogar beliebige äussere Lasten an den neuen Uhren zu.

## Direkte Variation

Der Prüfer baut beide vollständigen Ordnungen bis Armzeit 10 auf. Er bestimmt für jeden Vorgänger die Zahl der Zwischenorte aus der transitiven Vergangenheit. Bei festem Gewicht w ist der von Uhrzeiten abhängige Anteil der skalierten Wirkung je Spalte gleich −wD/2 mit D aus N68. Die zentrierte Differenz bei fester Ordnung gibt die exakte Ableitung, da das Polynom quadratisch ist. Die Variation erfolgt partiell vor einer erneuten Gewichtsbestimmung. In beiden Fällen prüft das Programm die Reaktionssumme null und das Gesamtmoment −Σ wD samt den alten Randbeiträgen. Für N72 reproduziert es jeden einzelnen Beitrag. Eine positive Reaktionsänderung ist hier eine Ableitung der Wirkung. Die Rechnung gibt ihr keine Energieeinheit.

## Differenz zweier alter Uhren

Seien K = 1062/(137·4096), x, y und u die Zeiten der zweiten bis vierten Sonde abzüglich 3, jeweils soweit vorhanden. Es gilt 2 < x < y < u. Aus 531·137/1062 = 68,5 folgt w/K = 68,5 + D. Jede neue Spalte hat die vier letzten Vorgänger mit Koeffizienten 1, −9, 16, −8, vom jüngsten rückwärts gezählt. Entsprechend entstehen für A und B diese Gewichte in Einheiten K.

| Sonde | A | B |
|---|---|---|
| 1 | 49,5 | 47,5 |
| 2 | 55,5 − 2x | 56,5 − 4x |
| 3 | a = 48,5 + 4y − y² + (y−x)² | a + 16y − 24 |
| 4 | b = 68,5 + (u−y)² − 9(u−x)² + 16(u−2)² − 8(u−1)² | b − 16u + 8 |

Betrachte jeweils die höchste alte Vorgängeruhr. Ihre Ausgangsreaktion ist null. In der Differenz (R_B(3) − R_A(4))/K liefert jede vorhandene Sonde einen der folgenden Summanden, spätere liefern null.

1. 45,5.
2. 9(2x²+x−55,5) > −409,5.
3. 16[15y²−20y+48,5+(y−x)²] > 1096.
4. 8[7u²+40u−124,5+u²−(u−y)²+9(u−x)²] > −100.

Die Schranken folgen durch Ausmultiplizieren und Monotonie der jeweiligen Einzelpolynome ab 2. Im vierten Term gilt zusätzlich u²−(u−y)² ≥ y² > 4. Bei drei Sonden übersteigt die Differenz 732, ab vier übersteigt sie 632. Die Grenzwerte werden für feste endliche Länge angenähert, wenn alle Sondenzeiten gegen 5 zusammenrücken. Dabei bleiben beide Gewichtssätze zulässig. Das ist eine Schärfeaussage für die Differenz bei vorgeschriebenen Zeiten.

Bei zwei Sonden verlangt positives Gewicht im Fall B die zusätzliche Grenze x < 113/8. Daher gilt im Fall A

    R_A(4)/K = 49,5 − 9(55,5−2x)(x−1) < −414,
    R_A(3)/K = −891 + 16(55,5−2x)x > 757.

Beide in den Produkten auftretenden quadratischen Funktionen sind konkav und haben am linken Intervallende den kleineren Wert. Schon die erste Ungleichung genügt. Bei einer Sonde sind die höchsten Beiträge 49,5 und 95. Somit ist der grössere Betrag an den beiden höchsten Orten stets mindestens 95 K, mit Gleichheit bei einer Sonde. Bei mindestens drei Sonden folgt dies aus der halben Differenz. Das schliesst die gleichzeitige Freigabe beider Varianten unter demselben Zeitplan aus. Unterschiedliche, aus einer gemeinsamen Dynamik entstehende Zeiten, neue Armkontakte oder eine Neulösung alter Felder unterliegen diesem Vergleich nicht.

## Umfang

Die 67 zusätzlichen Zeitpläne bestehen je Länge aus sämtlichen passenden Auswahlen aus 5,1 bis 5,6 in Zehntelschritten und einer sehr engen Folge mit Schritt 1/1000. Es sind interne Kontrollen an vorgegebenen Zeiten. Die allgemeine Folgerung beruht auf den Ungleichungen oben.
