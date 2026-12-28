# N198 · Gegenrechnung aus der Ordnung

[Programm](test.py) · [Prüfprotokoll](Lauf.txt) · [Vorserie N188](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5428f08fa50eff052308de6a4fbd88ded4eef495/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/pruefung/kontrolle/Herleitung.md)

Die interne Gegenrechnung übernimmt die Wirkung, die Gabel und die Schablonenmethode aus N188. Die Lösung mit drei neuen Orten entstand im Austausch mit der Teilrechnung zum Ausgleich. Die Anschlussmuster und ungefähren Zeiten waren bekannt. Das Programm leitet alle aktiven Schichten aus der Ordnung ab, liest keine Ergebnisdateien und benutzt zur Nullstellensuche weder die expliziten Lastpolynome noch die Lösungen der anderen Programme. Dies ist eine methodisch getrennte, offene Kontrolle innerhalb desselben Projekts.

## Eingang und N187

Auf den Stammzeiten −5/4, 0, 1, 2 und der Gabelzeit 3 stehen die beiden Arme A und B mit Zeiten 4 bis 12. Für Elternränge 5 bis 9 belegt Variante II die Zeilen 00020, 02002, 00600, 20020, 02000. Jeder der 18 Orte e bei 13 trägt f und g bei Abständen x = 1/64 und y. Bei gleichen Eltern verwenden wir denselben Wert von y. Aus der Vereinigungsmenge der Vergangenheiten und der Eltern entsteht die strikte Vergangenheit eines neuen Ortes. Die Anzahl der Orte darin, die i in ihrer eigenen Vergangenheit enthalten, liefert die Schicht nᵢⱼ und damit c(n) = 1, −9, 16, −8, 0, … .

Mit z = 1062/137 gilt für freie Gewichte

    Mⱼ = 531/z + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²,    wⱼ = z Mⱼ / 4096.
    S* / (z²/4096) = Konstante − Σⱼ Mⱼ² / 4.

Alle freien Gewichte werden bei jeder Variation neu eingesetzt. Die vier vorgegebenen Stammgewichte sind von den geprüften Variationen unberührt. Für geordnete Prüfkandidaten kontrolliert das Programm 0 < wⱼ < 1 und alle strikten Zeitvergleiche entlang der Ordnung. Die beiden ausgewählten Zweige sind die ersten zwei der sechs Einträge für A₇ und B₇. Die Zeiten y liegen je Elternpaar durch 168 Halbierungen einer Vorzeichenklammer für die e-Reaktion fest. Für die Auswahl ergibt sich y ≈ 0,04855757580528.

Vor h ergibt sich D = 3E + 2F + G ≈ −3127,499346. Mit h bei Abstand 1/4 und seinen 25 Vorgängern ergibt sich je Zweig D ≈ −2571,964713. Für einen weiteren Ort j ausschliesslich über h mit d Zwischenorten ab h besitzen die Intervalle ab e, f, g die Längen d+3, d+2, d+1 in Zwischenorten. Dies hängt nur von d ab, denn alle neuen Zwischenorte liegen über h. Der Prüfer erzeugt deshalb je einen Vertreter in einer Vergleichskette. Pro positivem Mⱼ ist der D-Zuwachs affin in der neuen Zeit. In den ersten drei Fällen d = 0, 1, 2 ist der Wert bei der h-Zeit negativ, die Steigung ist −1, 0 bzw. −8. Ab d = 3 verschwinden alle drei Koeffizienten. Das bestätigt die Schranke −2571 samt Erhalt unter konvexer Mittelung. Die Vergleichskette dient nur zur Bestimmung der Schichten.

## Direkte Ableitungen und Existenz

Auf einer festen Ordnung ist die reduzierte Wirkung höchstens quartisch. Das Programm wertet sie entlang einer Verschiebung an den fünf Stellen −2, −1, 0, 1, 2 aus. Das Skalarprodukt mit (1, −8, 0, 8, −1)/12 liefert exakt die erste Ableitung bei null, mit (−1, 16, −30, 16, −1)/12 die zweite. Probeauswertungen verwenden die polynomiale Fortsetzung auch ausserhalb zulässiger Zeiten. Eine zweite Anwendung der ersten Schablone auf die drei Reaktionen ergibt die vollständige Jacobi-Matrix J der Reaktionen R = (E,F,G) des ersten Zweigs bezüglich der drei neu zu bestimmenden Zeitabstände. Der Zweigtausch ist eine Symmetrie einschliesslich aller Zeiten und Gruppengrössen.

Fünf Newton-Schritte auf Intervallmitten mit rationaler Rundung auf 44 Stellen erzeugen nur den Vorschlag a. Entscheidend sind die folgenden Schranken in der Maximumsnorm auf dem Würfel X um a mit Radius r = 10⁻³². C ist die exakt berechnete Inverse der komponentenweisen Intervallmitte von J(a).

    ‖C R(a)‖∞ < r/100,      ‖I − C J(X)‖∞ < 1/100.

Die zweite Schranke verwendet die maximale absolute Zeilensumme. Die Abbildung b ↦ b − C R(b) führt damit X in sich und ist kontrahierend. Ihr eindeutiger Fixpunkt in X liefert wegen der Invertierbarkeit von C eine exakte gemeinsame Nullstelle, für jede feste zulässige Wahl der alten Wurzel in ihrer Klammer. Die Intervalle der Einzelreaktionen sind zusätzliche Kontrollen. Dass sie null enthalten, wäre für sich genommen zu schwach.

## Drei neue Orte ab 78

k folgt auf h, p folgt auf beide e, ℓ folgt nur auf k. In dieser Reihenfolge liegen die Abstände ab 13 bei rund 2,379665445146, 2,496238120768 und 2,530539961859. Die sechs Reaktionen an e, f, g verschwinden. Für gleichläufige und gegenläufige Verschiebung beider f um jeweils eine Einheit in der Richtung ergeben sich als zweite Richtungsableitungen −13930,481276 und +789,042067. Hier bleiben alle anderen Zeiten fest. Die entgegengesetzten Vorzeichen belegen den Sattel bereits auf diesem Teilraum.

| Ort | Änderung seit 78 je Ort | Endwert je Ort |
|---|---:|---:|
| A₆, B₆ | −19354,680 | 2969,333 |
| A₇, B₇ | +32750,625 | 50794,267 |
| h | −2279,525 | −2570,709 |
| k | neu | +160,882 |
| p | neu | −28651,193 |
| ℓ | neu | −2213,013 |

Kein weiterer alter Ort ausser den sechs Zieluhren und den fünf hier aufgeführten alten Uhren ändert seine Reaktion. Dies folgt aus dem Träger der drei neuen Summanden, der unter den Zeilen mit Kennung c protokolliert ist. Die Summe aller Reaktionsänderungen einschliesslich der neuen Orte ist null, da jeder Zusatzterm unter gemeinsamer Zeitverschiebung invariant ist. Die Zahlen messen normierte Wirkungsableitungen. Die Summenregel ist keine physikalische Energiebilanz.

## Zwei weitere Kontrollen ab demselben Stand 78

Ein einzelner weiterer Ort über beiden g bei Abstand 5/4 bringt D auf +1090,874728, während G unter −3227 bleibt. Im zweiten Versuch werden 122 Orte über beiden e, je zwölf über nur einem f und je einer über f und dem g des jeweils anderen Zweigs angebracht. Diese 148 neuen Orte sind untereinander unvergleichbar. Jede Gruppe gleicher Eltern und Zeiten wird durch einen Summanden mit Vielfachheit vertreten. Die Identität ist exakt, da keine Kopie in der Vergangenheit einer anderen liegt. Verschiebung aller Zeiten einer Gruppe und anschliessende Division durch die Vielfachheit ergibt die Reaktion je Kopie.

Die drei Abstände in der genannten Reihenfolge betragen rund 3,399546370923, 4,289634324590 und 44,417934176980. Der Kontraktionstest bestätigt erneut den gemeinsamen Ausgleich auf den sechs Zieluhren. A₆ und B₆ ändern sich jeweils um etwa −4 630 435, A₇ und B₇ um +8 033 441. An h bleibt die Reaktion unverändert. Diese Kontrolle zeigt die Existenz des zweiten Beispiels. Die untere Schranke für die Zahl der Anbauten ist eine separate Frage der [seitlichen Anschlussklasse](../seite/Herleitung.md).

Im [Protokoll](Lauf.txt) stehen ganzzahlige Intervallgrenzen in Einheiten von 10⁻¹². Die Zeilen „Mitte“ verwenden den gesonderten Nenner 10⁴⁴ und bezeichnen die Würfelzentren. Alle Zeitabstände beziehen sich auf 13. Die unterschiedlichen Ordnungen sind konstruierte Versuche, keine autonome Entwicklung.

## Zusatzprobe zum Mittel · Ein neuer Ort je Alternative genügt bei weiteren Eltern

Im Anschluss an die beiden Konstruktionen haben wir die Elternwahl erweitert. Ein neuer Ort darf auch andere alte Zweige der Variante II erreichen. Verglichen werden vier getrennte Endzustände mit je **genau einer** Geburt ab 78. Alle vier neuen Orte sind jeweils unvergleichbar mit h. Nur das Mittel der sechs Zielreaktionen soll verschwinden. Die übrigen Reaktionen bleiben unbeschränkt.

In der Tabelle steht e770 für e mit Eltern A₇ und B₇ und laufender Nummer 0. Die Kennungen f und g beziehen sich jeweils auf dieselbe Kette. Setze Q = {e580, e581, e850, e851, e880, e881}.

| Zustand | Direkte Eltern des neuen Ortes | Abstand ab 13 | M gerundet | Mischanteil gerundet |
|---|---|---:|---:|---:|
| Zg | g770, g771, f772, f773 | 500 | 221,385658 | 0,0301821681 |
| Zf | Q sowie e772, e773, f770, f771, g774 | 2000 | 311,770346 | 0,0482744209 |
| Ze | Q sowie e770, e771, f772, f773, g774 | 2000 | 311,770346 | 0,3482948782 |
| Z0 | g772, g773 | 1 | 84,868591 | 0,5732485328 |

Alle direkten Eltern bilden jeweils eine Antikette. Für Zf und Ze liegen schon über A₈ und B₈ je vier Mitglieder von Q. Ein älterer Armort mit einer Wirkung auf die neue Geburt bleibt daher nicht übrig. Bei Zg und Z0 genügen die Zwischenorte über A₇ und B₇ dafür ebenfalls. Das Programm zählt diese Schichten direkt und protokolliert alle nicht verschwindenden Koeffizienten. Die grossen Uhrabstände sind absichtlich gewählt. Bei Zg verschwinden die quadratischen Terme in M wegen 2·8 + 2·(−8) = 0, bei Zf und Ze wegen 8·1 + 2·(−8) + 8 = 0. Diese Art der Kompensation nutzt die zusätzlichen Eltern. Sie erfordert keine Gleichheit der alten y verschiedener Elternpaare, da der neue Ort aus Q nur e-Uhren sieht.

Setze r = 500, s = 2000, R = M(Zg) und U = M(Zf) = M(Ze). In beiden Zielzweigen lauten die Änderungen je Alternative

    Zg   (16r, −9(r−x), r−y) R
    Zf   (−9s, s−x, 0) U
    Ze   (s, 0, 0) U
    Z0   (0, 0, 0).

Aus den Werten E, F, G bei 78 ergibt sich das Dreieckssystem für die exakten Mischanteile

    a = −G / ((r−y)R),
    b = (−F + 9a(r−x)R) / ((s−x)U),
    c = (−E + 9bsU − 16arR) / (sU),
    d = 1 − a − b − c.

Durch Einsetzen verschwinden alle sechs Mittel. Die Intervallprüfung verwendet die direkten Wirkungsableitungen und belegt strikt positive Nenner, Gewichte und Mischanteile. Ohne Geburt wäre allein der belastete Stand 78 verfügbar. Somit liegt die kleinste mögliche maximale Zahl neuer Orte je Alternative **bei eins**. Das Minimum von drei für den exakten Ausgleich im Einzelzustand bleibt bestehen. Die enger gefasste Seitenschicht erlaubt keine der vier Elternlisten. Die Mischanteile sind vorgegeben, und eine zusätzliche obere Zeitschranke könnte dieses Beispiel ausschliessen. Aus der Konstruktion folgen weder eine physische Rate noch ein autonomes Zeitmittel.
