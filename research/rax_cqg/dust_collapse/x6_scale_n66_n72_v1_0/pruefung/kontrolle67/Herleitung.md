# Gegenrechnung N67 · Vom einzelnen Beitrag zur Parametergrenze

Diese interne Prüfung verwendet die Armstruktur aus [N62](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/pruefung/n62/Herleitung.md). Geprüft wird der synchrone Fünferstart mit einem angehängten Strang. Die Rechnung gilt für positive Lückenfaktoren r,s und die dort gewählte erste freie Geburt. Die beiden einfach und vier doppelt belegten Arme bleiben für Reaktionsänderungen offen.

## 1 · Einzelne Beiträge und unabhängige Rekonstruktion

Wir setzen die fünf Kinder einzeln bei 64 und für jeden Arm die letzten drei Orte bei 56, 48 und 32 an. Die Zeiten der vier Folgeorte sind 64 + d z für z = 1, 1+r, 1+r+s, X und d = 144/35. Für einen früheren Armort mit m ausgewählten Kindern und Tiefe k ab null ist der Index beim j-ten Folgeort m+k+j−1. Die Kinder haben Index j−1 und ein früherer Folgeort i den Index j−i−1. Nur die Indexwerte 0 bis 3 tragen mit den Koeffizienten (1,−9,16,−8) bei.

Jede Spalte liefert das 4096-fache Gewicht aus 531 plus 19/3528 mal der Summe der gewichteten Zeitdifferenzquadrate. Auf jeden früheren Ort buchen wir den Beitrag aus Koeffizient, Zeitdifferenz und skaliertem Gewicht. Der neue Ort erhält die Gegenbuchung. Jede einzelne Spalte hat so Reaktionssumme null. Beim Vergleich mit N67 sind Reaktionen zusätzlich durch d zu dividieren.

Wir lassen X für die Polynomprüfung frei. Die verbleibende Reaktion pro Kind sei h, die der vier neuen Orte seien pᵢ in der N67-Skalierung. Der negative Saldo der Arme P in Originaleinheiten erfüllt

    4096 P / d = 5h + Σᵢ pᵢ.

Nur nach der Freigabe h = 0 stimmt P mit der rechten Summe in Originaleinheiten überein. Da die vierte Spalte die Arme nicht mehr erreicht, hängt P nur von r,s ab. Alle Grössen haben höchstens Grad drei pro Variable. Die Auswertung auf {0,1,2,3}² × {0,5,10,20} mit exakten Brüchen beweist daher die algebraische Übereinstimmung der direkten Spalten und der ausgeschriebenen Kurzformeln. Ungeordnete und entartete Zeitwerte dienen ausschliesslich der Polynomprüfung.

## 2 · Der Bereich P ≤ Pmax

Die [Rechnung](test.py) rekonstruiert die Koeffizienten von P durch Lagrange-Interpolation der Armsalden. Schreibe P = Σ cᵢⱼ rⁱ sʲ. Die [Koeffiziententabelle](Lauf.txt) zeigt für positive r,s

    P > 65,82 + r L(r) + 8,73 s
    L(r) = c₁₀ + c₂₀ r + c₃₀ r².

Alle weggelassenen gemischten und reinen s-Terme sind nichtnegativ. Es gilt c₂₀ < 0 und c₃₀ < 0. Das zweite Gewicht ist für r > 0 streng fallend, denn sein variabler Anteil ist proportional zu r²−45(1+r)²−16(1+r+16/d)². Bei r = 8 ist es negativ. Aus der Positivität folgt r < 8 und damit L(r) > L(8) > 10. Für P ≤ Pmax < 68,30 ergibt sich zuerst r < 0,248 und dadurch L(r) > L(0,248) > 14,7.

    P ≤ Pmax  impliziert  147r + 87s < 24,8.

Das umschliessende Rechteck mit Seiten 9/50 und 15/50 enthält dieses Dreieck. Das Streichen eines abgeschlossenen Teilrechtecks mit linker unterer Ecke bereits oberhalb der Geraden verliert keinen solchen Punkt. Die Breite 1/50 in der festen Skalierung des geprüften N67-Programms ist bis Tiefe 12 ohne Rest halbierbar.

## 3 · Wurzeln, Freigabe und grosse Abstände

An den drei Kubikstützstellen 0, 5, 20 sind in den erfolgreichen N67-Boxen die Vorzeichen +, −, +. Der positive Leitkoeffizient sichert zusätzlich eine negative Wurzel. Damit liegen alle drei Nullstellen in getrennten Intervallen, auch wenn Extremstellen innerhalb der beiden positiven Klammern liegen. Die linke und rechte Bisektion verengen nur diejenige Seite, deren striktes Vorzeichen für die gesamte Parameterbox belegt ist.

In der reinen Kette seien die drei Lücken i,j,k von alt nach neu gegeben. Setze z = i+j+k, b = 8i−8j+k, K = (19/3528)d². Mit Abstand R vom ältesten Ort ist das skalierte Gewicht U−VR mit V = 2Kb. Der Vergleich mit den vollständigen vier Rückwärtsabständen auf 256 rationalen Eingaben prüft beide Darstellungen des Gewichts, die Freigabereaktion, die Reaktion des neuen Orts und die Momentenbilanz. Die Freigabe mit p > 0 lautet 8R(U−VR) = p. Für U > 0 und positive Diskriminante sei D = U + √(U²−Vp/2). Die kleine positive Lösung ist p/(4D), auch für V = 0. Nur bei V > 0 gibt es zusätzlich D/(2V). Beide müssen die Zeitordnung und die Gewichtsbedingung einhalten.

Ist die neue Lücke h = R−z mindestens 256 und mindestens 20(j+k), hat der nächste Schritt b′ = 8j−8k+h > 0. Sein skaliertes Gewicht fällt mit wachsender nächster Lücke. Bereits bei Lücke null liegt es höchstens bei

    531 + K[−9h² + 16(h+k)² − 8(h+k+j)²]
    ≤ 531 + K[−h² + 16hk + 8k²]
    ≤ 531 − 0,18 K h² < 0.

Das erlaubt das vorzeitige Verwerfen dieses Astes für die Frage nach unbegrenzter Fortsetzung. Ein solcher Ast kann seinen aktuellen Ort trotzdem erreichen. Ein interner Spurenzähler nach diesem Abschneiden ist deshalb keine Zählung aller möglichen Wege.

## 4 · Ausführungsumfang

Im Ordner kontrolle67 mit Python 3.12 ausführen.

    python -IBS test.py

Zusätzlich zu den Polynomidentitäten ruft der Prüfer für acht feste Punkte die erste Verzweigung von [N67](../n67/test.py) auf. Die Fortsetzung wird für diese Kontrolle durch das Aufzeichnen der Eingabewerte ersetzt. Die direkte Rechnung bestätigt mit exakten Vorzeichen 16 Klammern. Nach 30 weiteren rationalen Halbierungen pro Klammer liegen alle 64 direkt berechneten Reaktionswerte am jeweiligen Mittelpunkt in den vom Hauptprogramm gelieferten Intervallen. Das ist eine gezielte Implementierungsstichprobe. Die vollständige Intervallüberdeckung ist Aufgabe des Hauptprogramms. Es gibt keine neue astronomische Vorhersage und keine externe Replikation.
