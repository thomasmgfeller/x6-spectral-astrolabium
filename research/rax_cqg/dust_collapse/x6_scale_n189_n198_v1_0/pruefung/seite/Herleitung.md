# Wie weit trägt eine einzige neue Schicht?

[Prüfung](test.py) · [Zahlenprotokoll](Lauf.txt) · [Ausgangszustand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5428f08fa50eff052308de6a4fbd88ded4eef495/research/rax_cqg/dust_collapse/x6_scale_n179_n188_v1_0/pruefung/last/Herleitung.md)

## N189–191 · Alle direkten Seitenanschlüsse an die beiden Ketten

Ab Stand 78 der Variante II mit h bleiben sämtliche bisherigen Zeiten und Gewichte fest. Ein neuer Ort hat als direkte Eltern eine nichtleere Antikette aus den beiden ausgewählten Dreierketten. Er ist mit h und allen weiteren neuen Orten unvergleichbar. Seine Zeit ist 13+u, später als die seiner Eltern. Auch die engere Forderung u>1/4 erfüllt jedes positive Beispiel hier. Unvergleichbare Orte dürfen gleiche Uhren haben. Jeder Ort lässt sich einzeln als maximales Element hinzufügen. Die neuen Orte beeinflussen die Gewichte der anderen neuen Orte nicht.

Je Kette bezeichnet die Tiefe 0,1,2,3 keinen Elternort, e, f oder g. Es gibt 15 geordnete Paare (a,b) ohne (0,0). Mit p=(0,x,y), x=1/64 und y≈0,04855757580528, c=(1,−9,16,−8,0,…) ergibt sich das normierte stationäre Gewicht

    M_ab = 137/2 + Σ_{r in (a,b)} Σ_{i=1}^r c_{r−i}(u−p_i)²
                 + 2 Σ_{j=0}² c_{a+b+j}(u+3+j)².

Die äussere Summe zählt beide Einträge mit Vielfachheit. Zur gemeinsamen Vergangenheit gehören 19 alte Orte und die a+b erfassten Kettenglieder. Von A₇ und B₇ aus sind a+b Zwischenorte zu zählen, von jedem weiteren Armvorgänger einer mehr. Ab A₄ und B₄ ist c null. Diese Zählung ist entscheidend für die gewichtszulässigen Fälle.

Bei z=1062/137 muss 0<M<B=4096/z≈528,392 gelten. Die Zeilen nach Stand 78 im Protokoll liefern a, b, quadratischen, linearen und konstanten Koeffizienten sowie M(5/4). Für 03,30,12,21 sind alle drei Koeffizienten negativ. Die übrigen **11 Typen** sind bei u=5/4 gleichzeitig zulässig. Die Formel mit der strikten Ungleichung beschreibt die gesamte Zeitauswahl für jeden Typ.

| Elternort je Kette | Δ(E,F,G) geteilt durch M | ΔD/M mit D=3E+2F+G |
|---|---|---|
| keiner | (0,0,0) | 0 |
| e | (u,0,0) | 3u |
| f | (−9u,u−x,0) | −25u−2x |
| g | (16u,−9(u−x),u−y) | 31u+18x−y |

Ein einziges weiteres Kind beider g mit u=5/4 erzeugt M≈93,960658 und hebt D auf beiden Zweigen von −2571,964713 auf **+1090,874728**. Der Wechsel des Vorzeichens benötigt mindestens einen neuen Ort, für beide Zweige zusammen mindestens zwei Elternkanten in dieser Klasse. Das Beispiel erreicht beides. D allein prüft keine drei Einzelgleichungen. Die Schranke von N187 gilt weiterhin für Anbauten ausschliesslich über h.

## N192–193 · Genau 148 direkte Seitenorte für sechs Nullreaktionen

Das Minimum gilt nur in der obigen Klasse ohne weitere Vertiefung. Gezählt werden Orte, nicht verschiedene Uhren oder Elternpaare. Ausgangswerte je Zweig sind E≈278,370, F≈−33,224, G≈−3340,625. Die Intervallrechnung liefert

    L = E+9F+65G < −217161,     −F−9G > 30098,    3340 < −G < 3341.

Für die Endgleichungen fassen wir die Beiträge je Zweig nach direktem Elternort zusammen. S_e ist die Summe von uM bei e, S_f die von (u−x)M bei f, S_g die von (u−y)M bei g. W_f,W_g zählen dieselben Gewichte ohne Zeitfaktor. Dann ist zwingend

    S_g = −G,
    S_f = −F−9G + 9(y−x)W_g,
    S_e = −L + 9x W_f + (65y−81x)W_g.

Alle Korrekturen rechts sind positiv. Wir teilen die neuen Orte nach Typ auf. Vertauschte Paare sind mitgemeint.

| Anzahl | Typen | Obergrenzen pro Ort |
|---|---|---|
| a | ee, e0 | Beitrag zu S_e je Zweig <1803 |
| b | f0, ff | Beitrag zur Summe beider S_f <2284, davon bei ff <414 |
| c | eg, fg, gg | gg liefert je Zweig <3340 zu S_g |

Die Grenzen folgen aus den Gewichtsquadraten. Für ee, f0, gg liegen die Zeiten unter 3,412 bzw. 4,337 bzw. 6, da M dort B überschreitet und weiter wächst. Die fallenden Gewichte für e0 und ff sind bei 2 bzw. 3 negativ, bei ff gilt stets M<69.

**Zählargument.** Summiere über beide Zweige. Jeder eg-Ort trägt zum e-Bedarf genau seinen g-Beitrag plus yM bei, jeder fg-Ort zum f-Bedarf seinen g-Beitrag plus (y−x)M. Die Zusatzterme sind kleiner als die jeweiligen W_g-Korrekturen. Also folgen einzeln und gemeinsam

    2·217161 < 3606a + 6682,
    2·30098  < 2284b + 6682,
    2·(217161+30098) < 3606a + 2284b + 6682.

In der dritten Zeile zählt jeder g-Beitrag höchstens einmal. Damit a≥119 und b≥24. Auch c≥2, weil ein einzelnes gg zu wenig liefert und die anderen Typen nur ein g treffen.

Angenommen, a+b+c≤147. Falls a=119 oder 120, muss jeder Zweig ein e aus eg erhalten, denn 120·1803<217161. Bei c=2 bleiben dann keine fg und b≤26 liefert weniger als 2·30098. Bei c≥3 widerspricht b≤144−a der dritten Zeile für beide a. Es bleibt einzig (121,24,2).

In diesem Fall kann es kein ff geben, da 23·2284+414<53514. Die zwei Orte der letzten Gruppe müssen beide fg sein. Ein einzelnes gg zusammen mit einem anderen Typ lässt ein g unterversorgt. Zwei gg lassen zu wenig S_f. Bei zwei einzeln getroffenen g erhält jeder Zweig höchstens einen fg-Beitrag zu S_f von weniger als 3341+(y−x)B<3359. Somit braucht jeder mindestens zwölf private f-Orte, denn 11·2284+3359<30098. Zwölf allein reichen ebenfalls nicht, also ist je ein fg in jeder Richtung nötig.

Die Zeit eines solchen fg liegt unter 44,5, weil (u−y)M_fg bereits dort über −G liegt und steigt. Also ist die Summe beider W_g grösser als 6680/44,5. Die privaten f liefern zusammen mehr als 53514 zu S_f und haben u−x<4,322. Die nötige Summe beider S_e ist daher grösser als

    2·217161 + 9x·53514/4,322 + (65y−81x)·6680/44,5 > 436346.

Verfügbar sind höchstens 121·3606=436326. Damit scheidet auch dieser Fall aus.

**Erreichbarkeit.** Wähle je einmal fg und gf zur Zeit r, je zwölfmal f0 und 0f zur Zeit s und 122-mal ee zur Zeit v. Für R=M_fg(r), S=M_f0(s), U=M_ee(v) lösen wir nacheinander

    G + (r−y)R = 0,
    F + 12(s−x)S − 8(r−x)R = 0,
    E + 122vU − 108sS + 7rR = 0.

Rationale Vorzeichenwechsel für 44 < r < 44,5, 4,28 < s < 4,30 und 3,39 < v < 3,411 sichern echte Nullstellen durch Stetigkeit. Jeder Folgeschritt schliesst die Unsicherheit der früheren Nullstellen ein. Das ergibt r≈44,417934, s≈4,289634, v≈3,399546 mit R≈75,291, S≈522,110, U≈526,095. Alle drei Gewichte liegen strikt zwischen 0 und B. Symmetrie liefert die anderen drei Gleichungen. Die Orte können zeitlich aufsteigend angefügt werden. Diese Konstruktion mit vorgegebenen Zeiten belastet insbesondere die alten Armuhren und löst kein globales Gleichgewicht.

## Mittlere Reaktionen

Die ganzzahlige Fallunterscheidung oben gilt für Einzelzustände. Für ein konvexes Mittel verwenden wir stattdessen J=E+10,6F+77,8G, anfangs beidseits zusammen kleiner als −519800. Die Änderungen pro Gewicht bei e, f, g sind u, 1,6u−10,6x und −1,6u+95,4x−77,8y. Damit liefern eg, fg und gg negative Summen, ee und e0 weniger als 3606. Für f0 gilt (1,6·4,337−10,6x)B<3606, für ff reicht 2·1,6·3·69<3606. Folglich muss die mittlere Anzahl grösser als 519800/3606≈144,15 sein. Bei höchstens 144 Orten in jedem Zustand gelingt kein gemeinsamer mittlerer Ausgleich. Mindestens ein Zustand braucht 145 oder mehr.

### 145 als kleinste maximale Anzahl in der Mischung

Der Vorschlag aus der internen Gegenprüfung erreicht genau diese Grenze. Wir verwenden sechs alternative Endzustände. Einer ist Stand 78. Jeder der fünf anderen enthält 145 untereinander unvergleichbare neue Orte desselben Typs. Für fg und gf verwenden wir r=1000, für f0 und 0f s=4,33, für ee v=3,41. Die neue lange Zeit ist hier zulässig, da in M_fg die quadratischen Terme wegfallen. Es gibt im Versuch keine weitere Zeitschranke. Die Gewichte R, S und U wie oben liegen bei 221,385, 527,476 und 528,046, alle strikt unter B.

Seien a, b und c jetzt die **erwarteten** Anzahlen je Typ, mit a für jede der beiden Orientierungen von fg, b für jede von f0 und c für ee. Durch Linearität der Reaktionen in den Anzahlen ergibt sich für verschwindende Mittel

    a = −G / ((r−y)R),
    b = (8(r−x)Ra−F) / ((s−x)S),
    c = (9sSb−E−7rRa) / (vU).

Rationale Intervallrechnung bestätigt a≈0,01509038, b≈11,75847183, c≈121,09068376 und 2a+2b+c≈144,63780819. Gib jedem reinen Zustand das Gewicht der entsprechenden erwarteten Anzahl geteilt durch 145. Der Rest von rund 0,002498 entfällt auf Stand 78. Damit verschwinden alle sechs mittleren Zielreaktionen exakt. Die einzelnen Zustände erfüllen die sechs Gleichungen nicht. Die minimale **maximale** Zahl im Träger der Mischung ist also 145. Für die kleinste erwartete Zahl bleibt ein Intervall zwischen der unteren Schranke und der hier erreichten Zahl. Die Mischung ist extern gewählt und belegt kein Zeitmittel einer einzelnen Wachstumsgeschichte.
