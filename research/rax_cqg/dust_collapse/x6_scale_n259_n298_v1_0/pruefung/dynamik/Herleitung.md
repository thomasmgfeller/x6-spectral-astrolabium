# N279–N288 · Welche Störungen bleiben lokal?

[Programm](test.py) · [Lauf](Lauf.txt) · [Intervallkern](../grad/kern.py) · [Vorserie N250](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/pruefung/tiefe/Herleitung.md) · [Normierung N255–256](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/pruefung/kontrolle/Herleitung.md)

Zwei verschiedene Ordnungen kommen vor. N279–281 und N288 untersuchen die tiefen Zeugenschichten von N250. N282–287 untersuchen die neuen Stämme mit sechs Zweigen und paarweisen maximalen Brücken bei 4,8. Die Variation erfolgt bei fester Ordnung. Ein Ausfall bedeutet jeweils eine neu aufgebaute Ordnung, in der der betreffende Ort von Anfang an fehlt.

Für eine freie Spalte j ist der veränderliche Teil der normierten Wirkung −Mⱼ²/4, mit Mⱼ = A + Σ c Δ² und A = 68,5. Die Normierung entspricht N255. Gewichte werden nachgeführt. R ist der Gradient und H die Hesse-Matrix in den jeweils freigegebenen Uhren. Die Tests verwenden rationale Einschliessungen, bei den isolierten Schichtformeln exakte Brüche. Dezimalergebnisse sind gerundet.

## N279 · Spektrum zweier beweglicher Lagen

Auf den Ebenen s³ und s⁴ werden alle zwölf Uhren freigegeben. s² und s⁵ bleiben fest. Jeder Zeuge hat alle Eltern der vorigen Ebene ausser der gleich nummerierten Uhr. Wegen mindestens vier Zwischenorten zu jedem Grosselternort überlebt ab Ebene drei nur der direkte Beitrag. Der Abstand ist d = 0,1, der Spaltenwert M = 68,55. Eingehend und ausgehend kompensieren sich je fünf Beiträge im Inneren.

Für die Nachbarschaftsmatrix B mit Einsen ausser auf der Diagonalen gilt B u = λu mit λ = 5 für die gemeinsame Verschiebung und λ = −1 auf dem fünfdimensionalen Summennullraum. Bei einer Richtung z, Kantendifferenzen a und Zeitabständen Δ ist der Krümmungsbeitrag jeder Spalte

    −M Σ c a² − 2(Σ c Δ a)².

Der erste Term gibt auf beiden Lagen die Diagonale −10M und die Kopplung Mλ. Im zweiten Term werden je Zeuge die Differenzen über die Eltern summiert. Das ergibt die zusätzliche Diagonale −2d²(25+λ²) und Kopplung 10d²λ. Die Richtungen (u, ±u) haben also die Eigenwerte

    −10M − 2d²(25+λ²) ± (M+10d²)λ.

Der Prüfer extrahiert sie nochmals aus den quartischen Spalten mittels exakter Fünfpunktformel mit Schritt eins. Die Hilfswerte dienen nur zur Koeffizientenbestimmung. Ergebnis je einmal −343,25 und −1029,75 sowie je fünfmal −754,67 und −617,37. Das innere Maximum setzt den festen Rand voraus.

## N280 · Vier Schritte und zwei Schrittweiten

Wir prüfen die frei gewählte synchrone Iteration t_neu = t + ηR. Für gegensinnige Verschiebung (x,−x) ganzer Ebenen bleibt die Gegenmode exakt erhalten. Es gilt mit F(u) = 5u(A+5u²)

    x_neu = x + η [F(d−2x) − F(d+x)].

Für η = 0,002 ist der lineare Faktor einer isolierten gleichförmigen Lage −0,373. Der gekoppelte Faktor ist −1,0595. Ab x = 0,001 ergibt die volle kubische Regel nach vier Schritten x ≈ 0,001260105928. Bei η = 0,001 bleiben etwa 0,000000000783. Beide Versuche halten Gewichte und Ordnung ein. Keine exakte Vier-Schritt-Rückkehr. Die Iterationsschritte sind keine physikalischen Takte.

## N281 · Lokale Konvergenz mit festem Rand

Für m ≥ 1 innere N250-Lagen ab s³ fixieren wir beide Nachbarlagen. Die euklidische Gesamtnorm der 6m Abweichungen sei höchstens 0,01. Jeder direkte Abstand liegt zwischen 0,08 und 0,12. Die Gewichte bleiben zulässig. Sei E(z) die Summe der quadrierten Kantendifferenzen einschliesslich der Kanten zum festen Rand. Aus der Krümmung in N279 und Cauchy-Schwarz je Fünferliste folgt

    A E(z) ≤ −zᵀHz ≤ (A + 15·0,12²) E(z).

Die obere Schranke E(z) ≤ 20 ‖z‖² folgt aus zehn Kanten je freier Uhr. Für die untere Schranke verbindet B benachbarte Lagen. Mit ‖B‖ = 5 und uⱼ = ‖zⱼ‖ pro Lage gilt E(z) ≥ 5 Σ(uⱼ₊₁ − uⱼ)², u₀ = uₘ₊₁ = 0. Durch Einsetzen der Sinusvektoren sin(jkπ/(m+1)), k = 1,…,m, erhält man als kleinsten Eigenwert der skalaren Differenzenform 2 − 2cos(π/(m+1)). Damit liegt das Spektrum von −H in

    [5A(2−2cos(π/(m+1))), 1374,32].

Für η = 0,001 hat I + ηH auf der ganzen Kugel Operatornorm strikt kleiner als eins, mit gemeinsamer Schranke für festes m. Das Integral der Ableitung auf Verbindungsstrecken beweist Kontraktion. Da die Mitte fix ist, bleibt die Kugel invariant. In der gleichförmigen Lagenrichtung hat −H an der Mitte den kleinsten dortigen Eigenwert 343,25·(2−2cos(π/(m+1))). Dieser geht gegen null. Die Rate ist daher nicht uniform in der Tiefe. Offen bleiben eine physikalische Kinetik und die Zulässigkeit der Veränderung bereits gesetzter Zeiten.

## N282 · Der Zielraum der neuen Stämme

Am Pfad aus drei Sechserstämmen werden beim ersten Zweig eines Endstammes und des Mittelstammes e, f, g variiert. Jede Spalte wird aus der transitiven Hülle rekonstruiert. Das Programm berechnet die beiden Terme der Krümmung mit allen Zwischenorten. Die vier festen Gewichte je Stamm betreffen keine der variierten Spalten. Am stationären Ziel ergeben sich H[6e−g] ≈ 17 762,09266836 und H[f] ≈ −2 211,90495364. Diese Werte sind Richtungsformen ohne Normdivision. Die Brücken sehen die drei Zieluhren nur mit verschwindendem Koeffizienten. Die Vorzeichen bleiben in jedem Stamm dieser Familie erhalten. Der Sattel verhindert die Übertragung der Kontraktion aus N281 auf diese Zielzeiten.

## N283 · Vergleich mit der unveränderten Präparation

Wird am linken Ende des Dreierpfades nur das erste e um h = 0,001 verlegt, hat dessen Spalte M_e = 22,5 − 4h. A₄ erhält von diesem Zweig nur den e-Beitrag. Also

    ΔR(A₄) = −8[(6+h)(22,5−4h) − 6·22,5] = 0,012032.

Die beiden vollständigen Ordnungen liefern acht sicher verschiedene Altreaktionen sowie eine Verletzung der Zielgleichungen. Alle Gewichte bleiben zulässig. Die 59 Vergleichswerte beziehen sich auf eine feste Ausgangspräparation. Ein Vergleich jeweils nur mit der eigenen verschobenen Basis würde den Effekt verdecken.

## N284 · Unabhängige Zeitfehler an q, r und b

Pro Brücke b sind d = 4,80, sechs qᵢ = 1,7 und sechs rᵢ = 1,8 jeweils unabhängig bis ±ε gestört. Die übrigen Uhren bleiben exakt. Sei u die Seitenzeit p, v die k-Zeit und ℓ die Uhr beider parallelen Nachfolger je Paar. Für jede Brücke gilt

    M = A + 2(d−u)² + Σᵢ [(d−rᵢ)² − 9(d−qᵢ)² + 32(d−ℓ)² − 16(d−v)²]
    P = 2(d−u) + Σᵢ [(d−rᵢ) − 9(d−qᵢ) + 32(d−ℓ) − 16(d−v)]
    R_b = −M P.

Bis ε = 0,041 bleiben die Zeitordnungen streng. P steigt mit d und jedem qᵢ und fällt mit jedem rᵢ. Der Test schliesst sein Minimum positiv ein. Somit wächst M mit d wegen M′ = 2P, wächst mit qᵢ und fällt mit rᵢ. Beide Extremwerte von M liegen strikt in (0,L). Der grösste Betrag von R_b entsteht bei spätem b, späten q und frühen r. Bei ε = 0,001 ist er rund 21 610,971671491.

Zur Kontrolle aller anderen Orte rechnet das Programm zuerst den vollständigen Stamm ohne Brücke mit dem Fehlerband 0,041. Danach werden sämtliche aktiven Rollen p, r, q, ℓ, k mit dem jeweiligen Brückenbeitrag c(d−t)M für null bis zwei Anschlüsse eingeschlossen. Sämtliche Nichtbrücken liegen im Betrag unter 22 609. Die alten Orte und Zielnullen bleiben durch die Abschirmung erhalten. Dies gilt für jeden endlichen Kontaktgraphen dieser Klasse mit Maximalgrad zwei.

## N285 · Scharfe Grenze des gemeinsamen Fehlerradius

Bei mindestens einer Brücke verlangt die Garantie für **alle** unabhängigen Fehler die strikte Schranke M P < 25 000 an der oberen Ecke von N284. Das Produkt wächst dort streng mit ε. Die Belegung aller q spät, r früh, b spät ist simultan realisierbar. Die Bisektion mit rationalen Endpunkten liefert für die kritische Gleichheit

    0,040747363990 < ε* < 0,040747363991.

Links ist der Eckbetrag rund 24 999,9999999179, rechts 25 000,0000000062. Die Garantie gilt genau für 0 ≤ ε < ε* bei fest gewählter Wurzel der Grundgleichungen. Grössere Fehlerwürfel enthalten den Grenzfall. Die 25 000 sind eine Testvorgabe. Der Radius gilt weder für zusätzliche Fehler an p oder e noch für Messkosten oder dynamische Stabilität.

## N286 · Fehlende Pfadbrücken

Bei sechs Stämmen prüfen wir alle 1 + 5 + 10 Teilordnungen mit null, einer oder zwei fehlenden Pfadbrücken. Schwache Zusammenhangskomponenten werden durch Vereinigung sämtlicher vergleichbaren Paare bestimmt. Alle Fälle haben 108 Zielnullen, 354 unveränderte Altwerte, zulässige Gewichte und Lastspitze zwischen 22 324 und 22 325. Ein Ausfall erzeugt zwei Komponenten, zwei Ausfälle erzeugen drei. Denn jede fehlende Brücke trennt den zugrunde liegenden Pfad. Dieser Zusammenhang prüft keine Richtung der Übertragung.

## N287 · Fehlende Ringbrücken

Auf dem Sechserring prüfen wir alle 1 + 6 + 15 Fälle analog. Nach einem Ausfall bleibt ein Pfad, nach zwei Ausfällen stets zwei Komponenten. Der Verlust jeder tatsächlich berührenden Brücke senkt die ℓ-Reaktion um 16(d−ℓ)M ≈ 10 578,942176963, bei unverändertem Gesamtmaximum. Das Programm vergleicht in beiden Topologien den ersten ℓ-Ort jedes Stamms mit der vollständigen Referenz. Die übrigen ℓ desselben Stammes sind symmetrisch. Jeder zusammenhängende einfache Graph mit mindestens drei Stämmen und höchstens zwei Anschlüssen pro Stamm ist Pfad oder Ring. Damit ist unbedingte Robustheit gegen zwei beliebige fehlende Brücken in dieser Klasse ausgeschlossen. Dynamischer Ersatz und zusätzliche Verbindungstypen liegen ausserhalb der Rechnung.

## N288 · Doppelausfall in einer inneren Schicht

Im N250-Sechsernetz lassen wir die Zeugen 0 und 1 der Ebene s⁴ von Beginn an weg. Das Netz endet bei s⁵. Das Programm rekonstruiert die benötigten Intervalle ab s². Die eigenen Spalten von s² dienen hier nur als Rand und werden nicht für eine Gesamtbilanz benutzt. Von s¹ und früher zu s³ gibt es mindestens vier Zwischenorte. Bis s⁵ haben selbst nach dem Ausfall alle s² mindestens vier Zwischenorte. Nur die Spalten ab s³ sind für R(s³₀) relevant.

Die sechs s⁵-Spalten haben nun zweimal M = 67,26 und viermal M = 69,49. Statt der Nullreaktion des vollständigen Netzes folgt

    R(s³₀) = −0,1·68,55 − 4·8·0,2·69,49 = −451,591.

Für die vier letztgenannten s⁵-Orte liegen zu s³₀ nur noch drei Zwischenorte vor. Die zuvor verschwindenden Beiträge dieser Paare werden damit wieder aktiv. Alle untersuchten Gewichte bleiben zulässig. Dieses Beispiel betrifft eine innere Zeugenreaktion und lässt die früheren e-, f-, g-Ziele unberührt. Eine physikalische Löschung eines bereits vorhandenen Ereignisses wird nicht modelliert.
