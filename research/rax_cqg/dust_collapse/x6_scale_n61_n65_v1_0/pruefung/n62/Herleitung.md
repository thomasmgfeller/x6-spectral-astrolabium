# N62 · Zwei kurze Anfangslücken verschieben die Grenze

## Welche Daten genügen?

Wie in N58 und N59 hat ein vorgegebener Strang fünf gleichzeitige Vorgänger bei 64. Zwei der sechs Arme tragen je ein ausgewähltes Kind, vier je zwei. Nur dieser eine Strang wird angehängt. Wir bilanzieren seine Änderungen an den älteren Reaktionen. Die Armreaktionen sind offen. Eine Auswahl des Strangs aus der Geometrie setzen wir voraus.

Die erste freie Uhr erfüllt bei ihrer Entstehung Σ c(u₁−uᵢ) = 0. An den Kindern ist c = 1. An den zwei einfach belegten Armen haben die Orte bei 56,48,32 die Koeffizienten −9,16,−8. An den übrigen vier Armen tragen 56,48 die Koeffizienten 16,−8. Daher ist Σ c = 35 und Σ c(uᵢ−64) = 144. Die erste Lücke beträgt d = 144/35. Die nächsten Lücken sind r d und s d. Jedes feste Paar r,s verwendet nur diesen lokalen Massstab. Die Wahl seiner Faktoren folgt nicht aus der Wirkung.

## Spalten und Bilanz

Wir rechnen in x = (u−64)/d und in Reaktionen p geteilt durch d wie N59. K = (19/3528)d². Setze C = (1,−9,16,−8), gezählt ab null, sonst null. Für die neue Spalte nach n Folgeorten trägt der k-te Folgeort vom jüngsten aus gezählt C[k−1] für k ab 1. Jedes Kind trägt C[n]. An einem Arm mit m ausgewählten Kindern trägt der j-te Ort von oben C[n+m+j], hier j ab null. Daraus folgen für jede Spalte

    w(x) = (531 + K Σ cᵢ(x−xᵢ)²)/4096
    Δpᵢ = cᵢ w(x)(x−xᵢ)       und       p_neu = −Σ Δpᵢ.

Die Summen zählen alle Vielfachheiten. Δp summiert sich einschliesslich des neuen Orts zu null. Das erste Moment ist −w(x) Σ cᵢ(x−xᵢ)². Alle bereits erzeugten Gewichte bleiben unverändert, da ihre eingehenden Intervalle feststehen. Keine neue Spalte jenseits der vierten erreicht die Kinder. Bei jedem späteren Schritt fällt genau die älteste der vier offenen Uhren aus der Reichweite der nächsten Spalte.

## Vollständigkeit im Raster

Mit x₁ = 1, x₂ = 1+r und x₃ = 1+r+s wird bei x₄ die Reaktion jedes Kindes auf null gesetzt. Der gesuchte Wert ist eine Nullstelle der Kubik

    f(x) = 4096 [w₁ − 9 x₂ w₂ + 16 x₃ w₃ − 8 x w(x)].

Ihr Leitkoeffizient ist 256 K. Der Test zeigt f(−100) < 0 < f(0). Die Diskriminante ist für alle Eingaben strikt von null getrennt. Bei negativem Vorzeichen ist die einzige reelle Wurzel negativ. Andernfalls sichert der Test zwei weitere disjunkte positive Nullstellenintervalle per Vorzeichenwechsel. Damit sind alle drei Wurzeln erfasst.

Ab x₅ gilt Σ cᵢ = 0. Mit v als ältester offener Zeit und a = −2 K Σ cᵢ xᵢ / 4096 folgt w(x) = w(v) + a(x−v). Beide Lösungen von 8(x−v) w(x) = p_v werden geprüft, sofern reell. Weder der quadratische Koeffizient noch die Diskriminante überlappen null. Strikte Vorzeichenwechsel an disjunkten Klammern sichern die beiden reellen Lösungen, auch unter den Einschliessungen der Vorgeschichte. Für alle Kandidaten entscheiden strikte Intervallgrenzen über die Verletzung der Ordnung oder die Zulässigkeit mit 0 < w < 1. Für freigegebene Reaktionen beweisen die Gleichungen an den eingeschlossenen Wurzeln die Null. Die zusätzlich geprüften Intervalle um null sind Konsistenztests.

Dezimalarithmetik liefert nur Vorschläge. Alle Prüfgrenzen sind ganzzahlige Vielfache von 10⁻²⁵⁰, Produkte und rationale Eingaben werden nach aussen gerundet. Im technischen Probelauf reichte der erste Ansatz zur Aufweitung der Klammern bei einer grossen negativen Wurzel nicht. Die erhöhte Rechengenauigkeit und breitere Klammern betreffen nur die Absicherung. Raster, Verzweigung, Abbrüche und Auswertung blieben fest.

## Befunde

| Letzte besetzte Schicht | Anzahl Regeln |
|---|---:|
| 3 | 30 |
| 6 | 9 |
| 7 | 23 |
| 8 | 2 |

Für (r,s) = (1,1) entstehen ab Schicht vier 2,3,1,2,0 Wege wie in N59. Für (1/4,1/4) ergeben sich 2,3,1,2,1,0 und für (1/4,1/2) genau 2,2,1,2,1,0. Die normierten achten Zeiten betragen rund 1’055,24 bzw. 3’477,47. Die grossen Abstände erfüllen das Ordnungskriterium. Die Rechnung garantiert keine physikalisch geeignete zeitliche Auflösung. Die neun Abbrüche wegen komplexer quadratischer Wurzelpaare betreffen einzelne Wege.

In Lauf.txt stehen vor dem Trennzeichen die Zähler 4r und 4s, danach die Anzahlen ab Schicht vier bis einschliesslich der ersten leeren Schicht. Für beide Wege bis acht enthält die Datei zusätzlich alle Zeiten und Gewichte sowie die Reaktionsänderungen je Ort. Deren Reihenfolge ist einfach belegter Arm bei 56,48,32 (je zweimal), doppelt belegter Arm bei 56,48 (je viermal), Kind (fünfmal), danach die acht Folgeorte einzeln. Die Werte sind gerundet. Alle übrigen Änderungen an alten Orten sind null.

Keines der 64 Paare erreicht Schicht neun. Der Horizont 24 bindet somit nicht. Ein zusätzlicher Schritt gegenüber N59 widerlegt eine starre Grenze bei sieben für alle lokalen Anläufe. Das Raster entscheidet weder über andere Faktoren noch über ein autonomes Auswahlgesetz.
