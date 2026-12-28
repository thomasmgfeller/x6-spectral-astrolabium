# N252–254 · Was eine Abstimmung kostet

[Programm](test.py) · [Protokoll](Lauf.txt) · [Vorserie N238](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/pruefung/kontrolle/Herleitung.md)

## N252 · Mindestabhängigkeit der Kontakte

Die 18 Zielzweige erlauben alle Umbenennungen untereinander. Jede vorab bestimmte Kontaktkante hat den gesamten vollständigen Graphen als Bahn. Eine aus dieser Ausgangsordnung deterministisch und kovariant gewählte Kontaktliste mit drei getrennten Sechsergruppen ist damit unmöglich. Eine Zufallsregel, die die Symmetrie respektiert und eine solche Partition P sowie eine vollständige Paarung H ausgibt, muss beide einzeln gleichverteilt ziehen. Unabhängigkeit folgt daraus nicht.

Bei d = 5,50 und den übrigen N237-Zeiten verlangt die Gewichtsbedingung mindestens eine vollständig intern gepaarte Gruppe. Sonst sind die drei Gruppen verbunden. Eine Rekursion fixiert den jeweils ersten freien Zweig und zählt seine möglichen Partner nach Restgrössen und bereits überkreuzten Gruppen. Für jedes P sind 461 025 von 34 459 425 Paarungen möglich. Umgekehrt gehören zu jedem H genau 38 248 der 2 858 856 Partitionen. Das folgt aus der gleichen Anzahl je H durch Umbenennung und Doppelzählung. Für eine sicher zulässige gemeinsame Wahl gilt in Bit

    I(P,H) = Entropie(H) − Entropie(H | P) ≥ log₂(51 051 / 683).

Denn H kennt bei festem P höchstens 461 025 Möglichkeiten. Gleichverteilung auf den zulässigen Kombinationen erreicht die Grenze, da jede Zeile und jede Spalte gleich viele zulässige Einträge wie jede andere Zeile bzw. Spalte hat. Fordert man drei rein interne Abschlüsse, erhöht sich die Grenze auf log₂(51 051 / 5). Mit d = 5,48 fällt sie für blosse Gewichtszulässigkeit auf null, da dann auch die verbundene Gruppe zulässig ist. Das quantifiziert erforderliche statistische Abhängigkeit. Ein gemeinsamer Zufallsvorrat könnte sie erzeugen. Die Grösse misst weder ausgetauschte Nachrichten noch Energie. Erzeugung solcher Vorräte aus der Ordnung bleibt offen.

## N253 · Sechs lokale Zusagen

Zwei Anträge auf denselben Seitenbestand kommen an sechs Registern an. Jedes Register bindet seine Einheit unwiderruflich an den ersten Antrag. Wiederholung desselben Zugriffs zählt nicht doppelt. Jeder Antrag erzeugt genau eine Ausgabe, sobald er q verschiedene Zusagen erhält. Ein q unter sechs würde die ursprüngliche Vollabnahme lockern und dient nur als Gegenprobe.

Von den 64 vollständigen Erstmusterfolgen liefern bei q = 3 genau 20 eine Doppelausgabe. Bei q = 4 bleiben genau diese 20 ohne Abschluss. Beide Aussagen betreffen die 3:3-Aufteilung, die für **jedes** gemeinsame q entweder zwei oder null Ausgaben liefert. Bei voller Abnahme q = 6 bleiben 62 Muster ohne Abschluss. Mit fehlenden Antworten bleibt die Sicherheit für q ≥ 4 erhalten und der Fortschritt kann ebenfalls scheitern. Der Prüfer durchläuft alle 729 Muster mit Ausfällen und alle 720 Umbenennungen eines Konflikts mit Wiederholungen. Keine Wahrscheinlichkeit für Reihenfolgen wird vorausgesetzt.

Das Argument schliesst diese einstufige symmetrische Zusageregel aus. Verhandlungen, eine gemeinsame Vorentscheidung oder veränderliche Register fallen ausserhalb der Klasse. Schon die exklusive Erstbindung und eine Einmalausgabe pro Antrag sind hier gesetzt.

## N254 · Echte Zwischenorte vor h

Wir ändern die Planung ab Stand 77 im N216-Versuch nur beim ersten Paar. Alle zusätzlichen Orte folgen beiden g, liegen vor h und haben ausser diesen beiden g und den neuen Orten keine weiteren direkten Eltern. Alle Zeiten gelten ab 13. Die alten Zeiten und p bleiben unverändert. Die Zusatzorte sind vollständige Spalten der Wirkung. Eine physische Realisierung ist offen.

### Untergrenze

Bei nichtleerem Einschub zähle h mit. Sei n die Zahl gemeinsamer Zwischenorte nach g vor einer betrachteten Spalte. Von e aus sind es n + 2. Deshalb erreichen e neben p nur die Klassen n = 0 und 1, auch k ist zu spät. Mit x = 1/64, g-Zeit y > 0,048 und A = 68,5 ergibt sich für n = 0 bei Zeit a und n = 1 bei Zeit b nach dem einzigen Zwischenort bei a

    X = A + 2[(a−y)² − 9(a−x)² + 16a²] > A,
    Y = A + (b−a)² + 2[−9(b−y)² + 16(b−x)² − 8b²] < 71.

Es gibt mindestens einen Ort mit n = 0. Bei höchstens sieben Orten mit n = 1 folgt wegen b ≤ 1/4 somit R_e > 942 + 16·0,048·68,5 − 8·7·71/4 > 0. Mindestens acht Orte der Klasse n = 1 sind erforderlich. Eine lineare Kette scheitert. Für die folgende Konstruktion wird keine Minimalität behauptet.

### Konstruktion mit 42 zusätzlichen Orten

Vier gemeinsame X tragen je vier Y. Jedes Y erhält ein Z als Kind. Eines der Y erhält sechs weitere Z. Alle 22 Z zusammen tragen h. Dies sind gesetzte Anzahlen, inklusive einer hervorgehobenen Verzweigung. Der Index null benennt im Test die vorbereitete Verzweigung. Eine Regel, die diese aus den identischen Y auswählt, liegt nicht vor. Für die drei verschiedenen Zeiten a, b, c gelten die obigen Spalten und

    Z = A + (c−b)² − 9(c−a)² + 2[16(c−y)² − 8(c−x)²].

Ab h haben alle Nachfolger mehr als drei Zwischenorte zu g. Mit V und W als normierten Spalten von f und g sowie T als Beitrag von p je e lauten die drei Zielreaktionen je betroffenem Zweig

    E = T + 64aX − 128bY,
    F = (6+x)V + (y−x)W − 36(a−x)X + 256(b−x)Y − 176(c−x)Z,
    G = −(32−x+8y)W + 4(a−y)X − 144(b−y)Y + 352(c−y)Z.

Die Lösung liegt bei a ≈ 0,15249364618, b ≈ 0,18416055004 und c ≈ 0,24114075754. Die Suche variierte Anzahlen und löste die Gleichungen numerisch. Der Existenznachweis verwendet ausschliesslich die im Prüfer angegebenen rationalen Zentren.

### Zertifikat und Grenzen

Das Programm übernimmt die Würfelgrenzen aus N218 für v, w und u, bestimmt y durch rationale Halbierung und berechnet das System F₃ = (E,F,G) auf dem Würfel mit Radius 10⁻¹⁹ um die gespeicherten Zentren. Es verwendet rationale Mittelpunktsintervalle mit vollständigem Produktfehler. Das System ist je Koordinate höchstens kubisch. Das Vierpunktverfahren mit Schritten −2, −1, 1, 2 und Faktoren (1, −8, 8, −1)/12 liefert daher die Jacobi-Matrix ohne Rest. Die Hilfspunkte dienen nur der Polynomauswertung. Mit C als Inverser der Mittelpunktsmatrix ergibt sich in Maximumsnorm

    ‖C F₃(Mitte)‖ < Radius / 100,    ‖I − C F₃′(Würfel)‖ < 10⁻¹⁰.

Damit ist die Abbildung z ↦ z − C F₃(z) eine Kontraktion des Würfels in sich. Die exakten Nullstellen folgen hieraus und aus der Symmetrie. Der vollständige Aufbau aus den Elternlisten prüft alle Zeitordnungen, Gewichte, Einzelwirkungen, Reaktionen und 59 alten Vergleichswerte. Der Test wiederholt die Rechnung unter einer vollständigen Umnummerierung mit umgekehrter Einlesereihenfolge. Für z = 1062/137 und D = M − A gilt pro Spalte mit Gewicht r die Wirkung 1024(r − 1/8)² − r(19 + zD)/2. Zum früheren Ort geht c(n)·Δt·4096r/z und zum späteren der Gegenwert. Die ersten vier Gewichte bleiben 1/8. Der Lauf druckt die gerundeten Mitten, die errechneten Radien der ausgegebenen Spalten sind kleiner als 10⁻¹⁰.

| Fall | Orte | volle Wirkung | Zielnullen |
|---|---:|---:|---:|
| Referenz | 100 | −646,736568 | 18 |
| Verzweigung | 142 | −2523,244465 | 18 |
| Ein zusätzliches Z am ausgezeichneten Y um 0,001 verzögert | 142 | −2522,947976 | 14 |
| Eines dieser Z fehlt | 141 | −2310,973784 | 14 |
| Eines dieser Z doppelt | 143 | −2751,251732 | 14 |

Alle fünf Fälle halten die Gewichtsgrenzen ein. Bei allen drei Störungen bleiben die e entlastet, an beiden f und g geht die Entlastung verloren. Der empfindliche Fall mit 142 Orten umfasst **sechs** Zweige.

**Ressourcenpreis.** Auf jeder direkten Verbindung des Einschubs sei ein strikt positiver ganzzahliger Fluss ohne Quellen oder Vorräte zwischen g und h verlangt. Allein die 22 Kanten Z → h verlangen 22 Einheiten. Diese Schranke ist erreichbar. Von jedem g gehen 5, 2, 2, 2 an die vier X. Die X leiten jeweils die Zahl der Z-Kinder an jedes zugehörige Y, jedes Z erhält und liefert eins. Die in N224 gesetzten zwei Zweigeinheiten pro Paar genügen also nicht. Bei beliebiger Teilbarkeit reicht Division aller Flüsse durch elf. Es handelt sich um eine Zusatzbilanz allein für dieses Teilnetz. Der Reaktionsfluss R ist davon verschieden.

Der Versuch zeigt, dass sich die Rückwirkung real eingefügter Orte an den Zieluhren kompensieren lässt. Er setzt das gemeinsame g-Paar bereits voraus. Ein kausaler Auswahlmechanismus, eine Ausführung mit ursprünglichen ganzen Einheiten sowie eine physische Deutung der Träger bleiben offen.
