# N174–177 · Was passiert beim nächsten Schritt?

[Rechnung](test.py) · [Protokoll](Lauf.txt) · [Lokale Gleichung](../lokal/Herleitung.md) · [Gegenprobe auf der Ordnung](../verband/Herleitung.md)

Die Ausgangsdaten sind die [drei Matrizen der Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt). Zeilen und Spalten stehen für die Elternränge 5 bis 9. Der Rang 10−a auf Arm A und 10−b auf B gibt die Abstände a,b zur Spitze e. Hinter jedem der 18 e gibt es die eigene Kette f,g aus N160 mit Abständen x,y zu e. Wir variieren x im gemeinsamen offenen Bereich von N170. Die 77 Zeiten bleiben beim Anbau fest. Gewichte stehen hier in Einheiten z/4096 mit z=1062/137, Reaktionen in Einheiten z²/4096. Wir prüfen als Erstes den bei einer Wiederholung unvermeidlichen nächsten Zwischenschritt.

## N174 · Eine einzelne Kette bricht ab

Setze einen einzigen neuen Ort h mit alleinigem direktem Vorgänger g bei Zeit 13+t mit t>y. Setze d=y−x und r=t−y. Die einzigen Beiträge zum normierten neuen Gewicht H ausser der Konstante sind von g,f,e und den beiden Eltern von e. Direkt aus den Schichtzahlen folgt

    H = 137/2 + (t−y)² − 9(t−x)² + 16t² − 8[(a+t)²+(b+t)²]
      = 137/2 − 8(a²+b²) − 16(a+b)t − 9d² − 18dr − 8r².

Für a²+b² ≥ 9 ist H negativ. Für (2,2) ist y > 1/10, weil B(0,1/10)>0 und y mit x steigt. Damit ist auch hier H < 4,5−6,4 < 0. Nur (1,1), (1,2), (2,1) bleiben übrig. Für diese drei liefert t=1/4 ein positives Gewicht unter eins. Keines dieser Paare kommt in I, II oder III vor. **0 von 54 belegten Spitzen** erlauben diesen Einzelanbau, bei beliebiger Wartezeit und jedem gemeinsamen zulässigen x. Die 54 sind drei getrennte Fälle mit je 18 Spitzen.

Selbst ein anderer einzelner neuer Ort über e kann e nicht frei lassen, wenn er ein positives Gewicht hat. Die bisherigen strikten Nachfolger von e sind ausschliesslich f,g. Im neuen Intervall liegen also null, einer oder zwei Orte und der Zusatz zur Reaktion ist Ht mal 1, −9 oder 16. Jeder Wert ist ungleich null. Weitere direkte Eltern ändern diese Aussage nicht. Das ist eine Sperre für exakte Stationarität **nach jeder Einzelgeburt**. Bewegliche Zeiten, zusätzliche Terme oder eine vorübergehende Belastung zwischen zwei Gleichgewichten bleiben offen.

## N175 · Darf ein Nachfolger mehrere Eltern haben?

Eine stabile Generationenfolge nach der Einzelregel endet bereits hier. Als Gegenversuch bekommt h eine beliebige nichtleere Teilmenge M der 18 g als direkte Eltern, sonst keine. Setze t=1/4 als zusätzlichen Testwert. Für jeden ausgewählten Zweig j kommen g,f,e je einmal mit den Koeffizienten 1,−9,16 vor. Auf jedem Arm kann nur der höchste unter den beteiligten alten Elternrängen beitragen. Liegt er in genau einem gewählten Zweig, zählen wir dort drei Zwischenorte. Bei Mehrfachbelegung sind es mindestens sechs. Alle tieferen Ränge haben mindestens vier. Mit A und B als minimalen gewählten Abständen a und b und I_A,I_B als Indikatoren für ein jeweils einmaliges Minimum folgt

    H = 137/2 + Σⱼ [(t−yⱼ)²−9(t−x)²+16t²] − 8 I_A (A+t)² − 8 I_B (B+t)².

Für eine Zelle der Multiplizität m hat die Auswahl von r Exemplaren den Faktor binom(m,r). Das Programm rechnet mit diesen Faktoren und schliesst die Wurzeln auf einem 10⁻¹⁰-Raster ein. Es prüft jede Summe für x=1/64 und 1/128. Die zweite Rechnung benutzt jede Elternmenge einzeln für x=1/64.

| Belegung | Gewicht zulässig | negativ | zulässig bei genau zwei Eltern | kleinstes k, ab dem alle Mengen zulässig sind |
|---|---:|---:|---:|---:|
| I | 260330 | 1813 | 58 von 153 | 11 |
| II | 259829 | 2314 | 57 von 153 | 11 |
| III | 260074 | 2069 | 56 von 153 | 11 |

**Robustheit.** Für jedes M ist im Test |H| > 6,9. Nach N170 gilt 0 < y′ < 1/9. Pro Summand liegt die Ableitung 18(t−x)−2(t−y)y′ zwischen 0 und 4,5. Somit ändern sich die Werte über das gesamte gemeinsame x-Intervall um weniger als 18·4,5·0,021 = 1,701. Das Vorzeichen bleibt erhalten, |H| > 5. Auch die Obergrenze bleibt sicher, weil jeder Summand höchstens 17/16 beträgt und (68,5+18·17/16)z/4096 < 1. Bei positivem Gewicht beträgt die neue Reaktion an jedem beteiligten e somit 16tH = 4H > 20. Keine der positiv gewichteten Wahlen erhält die frühere Entlastung. Eine zweite vollständige Generation und ihre Stabilität sind unter dieser Vorschrift ausgeschlossen. Eine physische Langzeitsimulation wurde deshalb abgebrochen. Zur bedingten Ressourcenschranke siehe [N173](../dynamik/Herleitung.md).

## N176 · Was kostet die Wahl einer Elternmenge an Wahrscheinlichkeit?

Wir vergleichen zwei vorgegebene Gesetze der transitiven Perkolation aus [N166](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/wachstum/Herleitung.md). Jeder bisherige Ort wird unabhängig mit Wahrscheinlichkeit p gewählt, dann wird die Vergangenheit nach unten abgeschlossen. Für k gewählte g hat die Vergangenheit v=5+(10−A)+(10−B)+3k Orte. Genau die k Maxima müssen gewählt sein, alle 77−v Aussenorte ausgeschlossen. Die übrigen Vorgänger sind beliebig. Die Ereignisse für verschiedene M schliessen sich gegenseitig aus. Wir summieren daher pᵏ(1−p)^(77−v) über alle gewichtszulässigen M, ohne die Verteilung auf diese Klasse einzuschränken.

| p | I | II | III |
|---|---:|---:|---:|
| 1/2 | 0,000203366 | 0,000203366 | 0,000203366 |
| 1/4 | 0,000596173 | 0,000594557 | 0,000595622 |

Die gerundeten Werte der ersten Zeile unterscheiden sich in der exakten Rechnung. Angegeben ist die Chance der Elternwahl aus dem jeweiligen **vorgegebenen 77er-Zustand** mit anschliessendem Test bei festem t. Das Gesetz erzeugt keine Uhrzeit. Fordert man zusätzlich die Entlastung aller alten e, ist die Zielmenge leer.

Beide p liefern beim früheren Übergang ab 23 Orten I zu II gleich 720 zu 1. Die Folgeanzahl ist 18! geteilt durch das Produkt der Zellfakultäten. Die drei Klassen haben jeweils 36 direkte neue Kanten und 225 neue unvergleichbare Paare. Die Summenwahrscheinlichkeit ist bei p=4/29 maximal und kleiner als 3,6020·10⁻³². Die allgemeinere Schranke 3,91·10⁻²⁹ aus N166 betrifft die dortige grössere Klasse und dasselbe frühere Fenster. Keine der beiden Schranken ist die Wahrscheinlichkeit des 77er-Zustands. Das alte Chancenverhältnis identifiziert das neue Gesetz nicht.

## N177 · Ereigniszahl und physische Dichte

Eine gemittelte Zahl von zwei Ergänzungen über die Modellzeit y würde den Wert 2/y liefern. Bereits dieser Wert variiert wegen y′>0 mit dem freien x. Eine Volumendichte hätte zusätzlich ein physisches Volumen im Nenner. Als externe Kalibrierprobe nehme man für dieselben Daten eine Zelle mit Kantenlänge L und Zeitdauer T an. Bei festem T und L → λL ändert sich die Rate pro Volumen um λ⁻³. Der Prüfer rechnet λ=1,2,4,8 durch. In den Gleichungen dieses Versuchs steht weder L noch eine Vorschrift zur Volumenbestimmung. Diese Einheitenprobe konstruiert keine Einbettung mit unveränderter Metrik. Eine intrinsische vierdimensionale Dichte, ein Kontinuumslimes und eine kosmologische Aussage folgen daraus nicht.
