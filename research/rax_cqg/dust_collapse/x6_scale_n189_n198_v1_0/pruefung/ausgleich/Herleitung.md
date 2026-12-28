# N192–193 · Drei neue Orte genügen und sind erforderlich

[Prüfung mit rationalen Intervallen](test.py) · [Protokoll](Lauf.txt) · [Gegenrechnung aus der Ordnung](../kontrolle/Herleitung.md)

Wir starten bei **78**, also unmittelbar nach h. Die bisherigen Zeiten und Gewichte bleiben fest. Jeder neue Ort ist bei seiner Geburt maximal und hat positives stationäres Gewicht unterhalb von 4096/z in den Einheiten der [Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5428f08fa50eff052308de6a4fbd88ded4eef495/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/pruefung/last/Herleitung.md). Ein Zeitwert nimmt entlang jeder strikten Ordnungsrelation zu. Die drei Reaktionen E, F, G beziehen sich auf **einen** der beiden ausgewählten Zweige der Variante II. Alle sechs sollen im selben Endzustand verschwinden.

## N192 · Konstruktion für beide Zweige

Für e, f, g, h sind die Zeiten relativ zu 13 gleich 0, x = 1/64, y ≈ 0,04855757580528 und t = 1/4. Die Vorserie bestimmt y durch 45 + xV − 9yW = 0. Die linke Seite fällt streng für positive y. Der Test schliesst die Nullstelle zwischen zwei rationalen Zahlen ein. Nach h betragen die Reaktionen je Zweig

    (Eₕ, Fₕ, Gₕ) ≈ (278,369554, −33,224133, −3340,625109).

Wir ergänzen in dieser Reihenfolge drei Orte. Die Elternliste ist jeweils vollständig. Die Zeiten in der Tabelle sind gerundet.

| Ort | direkte Eltern | Zeit ab 13 | Gewicht | Zwischenorte ab e, f, g je Zweig |
|---|---|---:|---:|---|
| k | h | v ≈ 2,379665445146 | K ≈ 63,455394 | 3, 2, 1 |
| p | beide e | u ≈ 2,496238120768 | P ≈ 372,420925 | 0, unvergleichbar, unvergleichbar |
| ℓ | k | w ≈ 2,530539961859 | L ≈ 117,645814 | 4, 3, 2 |

p ist zu h, k und ℓ unvergleichbar. A₇ und B₇ haben je zwei Zwischenorte bis p, nämlich die beiden e. A₆ und B₆ haben je drei. Alle älteren Beiträge zu P verschwinden. Mit den Schichtkoeffizienten 1, −9, 16, −8 ergeben sich

    K(v) = 137/2 + (v−t)² + 2[−9(v−y)² + 16(v−x)² − 8v²],
    P(u) = 137/2 + 2u² + 32(u+3)² − 16(u+4)² = 201/2 + 64u + 18u²,
    L(v,w) = 137/2 + (w−v)² − 9(w−t)² + 2[16(w−y)² − 8(w−x)²].

Beide Zweige haben dieselben Reaktionen. Die Gesamtwerte einschliesslich der Lasten aus Stand 78 sind

    E = Eₕ − 8vK + uP,
    F = Fₕ + 16(v−x)K − 8(w−x)L,
    G = Gₕ − 9(v−y)K + 16(w−y)L.

Die seitliche Verbindung p erhöht 3E+2F+G um 3uP je Zweig. Sie verletzt die Voraussetzung der reinen Fortsetzung über h aus N187. Der dortige Satz bleibt gültig.

### Existenz

Betrachte die drei stetigen Funktionen E, S = 2F+G und G in den Variablen u, v und w. Im Test stehen die rationalen Mittelpunkte mit 48 Nachkommastellen. Die Radien sind (5,1,5) mal 10⁻⁴⁰. Die Zeilen u− und u+ im Protokoll schliessen E auf den beiden gegenüberliegenden u-Flächen ein, analog v± für S und w± für G. Alle übrigen Variablen durchlaufen ihre jeweiligen ganzen Intervalle. Der obere Rand jedes Minusintervalls ist negativ, der untere Rand jedes Plusintervalls positiv. Nach dem Satz von Poincaré–Miranda existiert im Quader eine gemeinsame Nullstelle. Daraus folgt auch F = 0. In diesem gesamten Quader gelten t < v < u < w und alle Gewichtsgrenzen strikt. Die exakten Aussagen beziehen sich auf die Nullstelle, nicht auf die gerundeten Tabellenwerte.

### Eindeutigkeit für diese Elternlisten

Jede zulässige Lösung erfüllt v > t, w > v und u > 0. Aus Fₕ < 0 und F = 0 folgt L < 2K. Quadratische Ergänzung gibt K < 69 und

    L = C + (w−v)² + 7w² + Dw,   C > 68,  1 < D < 2.

Also gilt 1/4 < v < w < 16/5. Im konvexen Dreieck dieser Werte gilt

    S = 2Fₕ + Gₕ + (23v−32x+9y)K − 16(y−x)L,
    Sᵥ > 800,   |S_w| < 31,   |Gᵥ| < 1000,   G_w > 1000.

Die Prüfung verwendet K = A + Bv − v², 68 < A < 68,6, 0 < B < 1/4, Lᵥ = 2(v−w) und L_w = 16w−2v+D > 0. Insbesondere ist G_w ≥ 16L > 1088. Durch Integration der Ableitungen entlang der Verbindungsstrecke zweier Lösungen folgen 800|Δv| ≤ 31|Δw| und |Δw| ≤ |Δv|. Damit stimmen v und w überein. Da uP(u) für u > 0 streng wächst, ist auch u eindeutig. Andere Elternlisten bleiben möglich.

### Nebenreaktionen und Mittel

p verändert A₇ und B₇ um je 16(u+3)P ≈ +32750,625388, A₆ und B₆ um je −8(u+4)P ≈ −19354,680097. An h, k, p, ℓ bleiben ebenfalls Reaktionen. Alle übrigen alten Orte ausserhalb der sechs Zieluhren und der hier genannten Orte behalten ihre bisherigen Reaktionen. Das lokale Nullergebnis liefert kein globales Gleichgewicht.

### Ein Mittel mit zwei Geburten je Geschichte

Ein zweiter Versuch beginnt ebenfalls bei 78, verwendet aber **andere** Zeiten. Alle Geschichten teilen den Anbau k bei v ≈ 2,361089354636. Dann folgt mit dem extern gesetzten Anteil 3/5 nur p bei u ≈ 3,171167219650 und mit Anteil 2/5 nur ℓ bei w ≈ 3,945620024875. In den drei Reaktionsgleichungen für das Mittel wird deshalb P durch 3P/5 und L durch 2L/5 ersetzt. Die Gewichtsgrenzen gelten für die vollen Einzelgewichte. Die Zeilen »mix« prüfen wiederum die sechs Flächenvorzeichen für E, 2F+G und G. Das liefert eine exakte gemeinsame Nullstelle der Mittel.

Nach k betragen die drei Reaktionen rund −921,80, +2351,23 und −4663,05. In der Geschichte mit p bleiben F und G unverändert. In der Geschichte mit ℓ bleibt E unverändert. Keine der beiden erreicht das Ziel allein. Das Ensemble belegt weder Verweildauern noch eine autonome Wahrscheinlichkeitsregel.

Für diese Mittel ist die Zahl zwei minimal, sofern alle neuen Zeitabstände ab 13 höchstens 400 betragen. Dieser grosszügige Rechenbereich ist eine Zusatzannahme. Schon vor jeder weiteren Geburt gilt Eₕ + 9Fₕ + 65Gₕ < −400·4096/z. Bei einer einzelnen Geburt mit Zeitabstand s ist der Zuwachs je Gewicht nach dem letzten alten Kettenort (keiner, e, f, g, h) gleich

    0,   s,   −9x,   81x−65y,   −449s−144x+585y.

Beim letzten Ausdruck gilt s > t. Der Zuwachs ist also auch im konvexen Mittel zu klein. Die folgende Untergrenze für **exakten** Ausgleich benötigt diese Beschränkung des Zeitbereichs nicht.

## N193 · Warum zwei Geburten für exakten Ausgleich nicht ausreichen

Die Untergrenze gilt schon für **einen** der beiden Zweige, ohne Symmetrieannahme oder Einschränkung der weiteren Eltern auf diesen Zweig. Die einzige alte Zukunft seines e bei Stand 78 besteht aus f, g und h. Daher ist für jeden neuen Ort der Anteil der Kette e < f < g < h an seiner Vergangenheit ein Anfangsstück. Nummeriere dessen letztes Element mit 0,1,2,3 und die leere Auswahl mit −1. Andere alte Eltern sind zulässig. Sie können das Gewicht ändern, aber keinen weiteren alten Zwischenort oberhalb dieses e liefern.

Für zwei Geburten a und b in dieser Reihenfolge gibt es 25 Indexpaare bei Unvergleichbarkeit und 15 bei a < b, denn dann ist der erste Index höchstens so gross wie der zweite. Die 40 Muster bilden eine Obermenge der tatsächlich zulässigen Fälle. Ein Index −1 ohne Beitrag deckt auch ausgelassene Geburten ab.

Für das Ziel i = 0,1,2 mit Zeit τᵢ = 0,x,y sei k der letzte alte Index unter dem neuen Ort. Für i > k gibt es keinen Beitrag. Sonst ist die Intervallzahl

    nᵢ = k−i + 1{der erste neue Ort liegt strikt zwischen i und dem zweiten}.

Setze c = (1,−9,16,−8,0). Pro positivem Gewicht ändert sich die Reaktion um c[nᵢ] · (s−τᵢ) bei neuer Zeit s. Für jedes Muster findet der Test ein lineares Funktional mit positivem Anfangswert und nichtnegativen Änderungen bei beiden Geburten. Die Nummern der Zeilen »cut« im Protokoll beziehen sich auf diese Liste in Reihenfolge

    E, −F, −G, −3E−2F−G, −E−9F, E−10G, −E−G.

Die Zeilen enthalten nach dem Vergleichbarkeitsbit und dem ersten Index die fünf Nummern für die zweiten Indizes −1 bis 3. Die Prüfung testet je Änderung nur Steigung und Wert bei der unteren Zeitschranke, weil der Ausdruck pro Gewicht affin ist. Zum Beispiel liefern zwei unvergleichbare Anschlüsse mit Indizes 1 und 2 für −E−9F die Zuwächse 9x und 65s−81x pro Gewicht. Beide sind positiv, da im zweiten Fall s > y > 3x.

Ein Sonderfall erfordert eine engere Zeitschranke. Bei a < b mit beiden Indizes 2 hat a ab g den Koeffizienten 1 und b den Koeffizienten −9. Wäre die Zeit von a höchstens t, könnte der positive Beitrag höchstens t·4096/z betragen und Gₕ < −3340 bliebe unkompensiert. Bei hypothetischem Ausgleich muss daher auch b später als t liegen. Ab dort ist die Änderung von E−10G durch b pro Gewicht 82s−90y > 0.

Das positive Funktional widerspricht in jedem Muster E = F = G = 0. Die Konstruktion erreicht daher das **Minimum von drei zusätzlichen Orten** für den exakten Zielausgleich ab 78. Verschiedene Muster verwenden verschiedene Funktionale. Der Ausschluss überträgt sich nicht automatisch auf Mischungen mehrerer Muster. Er liefert auch keine Mindestzahl räumlicher Dimensionen.
