# Was die Faktorisierung über den stationären Rang entscheidet

10. Dezember 2026 · Theorieprüfung der gespeicherten Ergebnisse

**Alle 32 stationären Rangfragen bleiben offen. Der feste Zeuge ist in jedem Fall genau dann null, wenn y5=y6 gilt.** Diese Äquivalenz betrifft jeweils denselben festgelegten Minor. Sie ist keine Äquivalenz zwischen y5=y6 und einem Rangabfall der Gesamtmatrix.

## Geprüfte Identität und Vorzeichen

Die [Faktorquelle N25](../Arbeit/Faktor_N25.json) und die [Faktorquelle N26](../Arbeit/Faktor_N26.json) liefern in der ursprünglichen Zeilenauswahlfolge dieselbe Folge von fünf primitiven Faktoren mit jeweils einfacher Vielfachheit. Mit der Abkürzung

    Q = 9 y8 y9 − 32 y7 y9 + 23 y7 y8 + 23 y11 y9 − 32 y11 y8 + 9 y11 y7

lautet die Identität für die gespeicherten Zeugen der nach der Differentiation eingeschränkten Matrix

    D_N = γ_N Q (y5−y6) (y10−y14) (y12−y13) W
    γ_25 = −41472,    γ_26 = −131072.

Der [Symbolvergleich](../Arbeit/Vergleich_symbol.json) dokumentiert zehn Multiplikationen mit den Zwischenlängen 6, 12, 24, 48, 48 je Ordnung. Für insgesamt 276 gespeicherte Zwischenkoeffizienten und die 96 Endkoeffizienten beider Zeugen stimmen die beiden Rückexpansionen überein. Die Endprodukte gehören zu den vorab festgelegten Quellreferenzen. Die Aussage setzt keinen Nachweis der Irreduzibilität voraus.

Der [Intervallvergleich](../Arbeit/Vergleich_interval.json) weist für N25 und N26 in allen je 16 Fällen dieselben Vorzeichen der fünf Faktoren aus.

| Index | Faktor | Einschliessung in jedem Fall |
| ---: | --- | --- |
| 0 | Q | strikt negativ |
| 1 | y5−y6 | untere Grenze negativ, obere positiv |
| 2 | y10−y14 | strikt positiv |
| 3 | y12−y13 | strikt positiv |
| 4 | W | strikt positiv |

Jedes der 32 neuen Produktintervalle liegt strikt im zugehörigen alten Intervall und enthält null im Inneren. Je Implementierung dokumentiert der Vergleich 160 Faktorbewertungen, 416 Termdatensätze, 608 Variablenpotenzen, 32 Produktfolgen und 6400 Intervallendpunkte. Es gibt keine Abweichung. Diese Prüfung liest die gespeicherten Register und leitet daraus die Konsequenzen ab. Sie löst keine weitere Gleichung.

## Logischer Schluss

Auf jeder vollständigen Originalbox X_c ist γ_N Q (y10−y14) (y12−y13) W strikt positiv. Daher gilt für jeden Punkt x in X_c

    sgn D_N(x) = sgn(y5(x)−y6(x)),
    D_N(x)=0   ⇔   y5(x)=y6(x).

Auf der stationären Lösungsmenge S_c gilt zusätzlich die bereits bewiesene Gleichheit y4=y5. Somit repräsentiert D_N dort den ursprünglichen ausgewählten Minor von C. Für jeden stationären Punkt mit y5≠y6 haben C und unter der übernommenen M-Regularität auch D_q u Rang sechs. Gilt dagegen y5=y6, ist lediglich dieser Zeuge null. Andere Minoren der Matrix sind dadurch nicht entschieden. Ein offener Fall ist kein Gegenbeispiel zu Rang sechs.

Als gesonderte analytische Folgerung ist die Spanne von y5−y6 auf X_c exakt. Die verschiedenen kartesischen Koordinaten erlauben die Endpunktpaare (l5,u6) und (u5,l6). Die Verbindungsstrecke bleibt in X_c und die lineare Differenz nimmt darauf alle Zwischenwerte an. Die gespeicherte beidseitige Nullüberschreitung ist somit auf der Box für diesen Faktor erreichbar. Die Vorzeichenäquivalenz überträgt beide Vorzeichen und das Vorkommen von null auf D_N. Dies bestimmt weder den genauen Wertebereich des Produkts noch die Erreichbarkeit irgendeines dieser Fälle durch stationäre Lösungen. Insbesondere wäre eine ausschliesslich auf Nullfreiheit dieses D_N auf ganz X_c gerichtete Wiederholung aussichtslos. Die nächste Frage muss die Stationarität ausnutzen.

## Geltungsbereich

Diese Prüfung betrifft die beiden festgelegten Zeugen des endlichen modifizierten Modells archived_pairs. Die einschliessenden Boxen, die stationären Voraussetzungen und die bisherigen Studien bleiben unverändert. Es gibt keine neue Rangrechnung, keinen Nachweis einer physikalischen Eichreduktion und keine Ableitung einer Singularitätsauflösung. P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Der [Anschlussvertrag](../Anschlussvertrag.md) legt den nächsten, noch nicht ausgeführten Versuch fest.
