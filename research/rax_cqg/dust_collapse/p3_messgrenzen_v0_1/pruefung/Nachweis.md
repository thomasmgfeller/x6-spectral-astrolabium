# Was die gerundeten Randmessungen bestimmen

## 1. Zwei unterschiedliche Aussagen

Es gelten die stationären Gleichungen, die festen Daten, die Ordnungen und die Nebenbedingungen aus old/Nachweis.md. Die Parameter θ = (κ,m,a,b,c) bleiben innerhalb jeder Geschichte über W konstant. Ziel ist D = w₉−w₈ bei W = 2051. Es geht um die Reihenfolge der Gewichte, nicht um eine gemessene Masse.

**Unmöglichkeitsaussage.** Bereits bei bekanntem N gibt es für N25 und N26 je zwei zulässige Geschichten mit gleichem exaktem w₄ bei 2042, denselben acht auf 13 Nachkommastellen gerundeten Kräften und verschiedenen Zielvorzeichen. Die Zeugen reichen zur Widerlegung der allgemeinen Garantie im Modell. Dafür braucht man keine Vollständigkeit der unten verwendeten Suchgebiete.

**Bedingte Entscheidung.** In einem ausdrücklich begrenzten Gebiet G liefern wir für jede der 47 untersuchten Meldungen äussere Intervalle für θ und D. Sie umfassen jede kompatible Lösung in G, unabhängig von der Anzahl der dortigen Zweige. Ein Intervall mit null führt zur Enthaltung. Die Existenz wird anhand getrennter Zeugen geprüft. Leere Mengen können beim Ausschlussverfahren als Kandidaten verbleiben. Die Rechnung setzt keine Eindeutigkeit der Anpassung voraus.

## 2. Konstruktiver Gegenbeweis bei exakt gleichem Gewicht

Im Folgenden sind − und + an den Kräften die Stellungen W = 2042 und 2054. Kraftreihenfolge je Stellung ist 15, 17, 20, 22. Die acht gemeinsamen Rundungen in Einheiten von 10⁻¹³ sind

| Ordnung | vier Werte bei 2042 | vier Werte bei 2054 | exaktes w₄ |
|---|---|---|---|
| N25 | −148608, −413071, −413071, 841805 | 38558, 128007, 128007, −249135 | 0,010668979 |
| N26 | −147329, −408741, −408741, 809005 | 38401, 126660, 126660, −270272 | 0,010485872 |

Sei s = ±0,499. Aus diesen Mittelpunkten erhält man die fünf exakten Vorgaben P₁₅⁻, P₁₇⁻, P₂₂⁻, P₂₂⁺ und w₄⁻. P₁₅⁻ und w₄⁻ bleiben unverändert. In den obigen Krafteinheiten ändert sich P₁₇⁻ um −0,06+0,71s für N25 bzw. −0,10+0,71s für N26. P₂₂⁻ ändert sich um −s und P₂₂⁺ um +s. Die volle Rechnung prüft auch die vier übrigen Rundungen. Das kleinste abgesicherte Distanzmass zu einer Kraftzellengrenze ist grösser als 9,99·10⁻¹⁷ in absoluten Krafteinheiten.

Die Zustände bei vier Stellungen und der gemeinsame transformierte Parametervektor z = (κ,H,Ha,Hb,Hc) mit H = κm bilden zusammen 169 bzw. 177 Variablen. Die vier Gleichgewichtssysteme und fünf exakten Vorgaben bilden ebenso viele Gleichungen F = 0. Die Umparametrisierung ist bei positivem κ,H invertierbar. In ihr hat F Grad höchstens zwei, da die Quellen linear und die übrigen Feldkräfte Produkte aus κ oder H und einer affinen Form sind.

Sei R eine gerundete Inverse der Matrix A am vorgeschlagenen Zentrum. Die Maximumsnorm und die maximale absolute Zeilensumme werden benutzt. Als Lipschitzkonstante der Jacobi-Matrix genügt L = 10⁶. Der Volumenanteil liefert weniger als 640 wie in #541. Jede der vier Feldstufen hat drei lineare Formen mit Einsnormen bis 2, 3 und 256. Die Produkte mit κ oder H tragen je Zeile höchstens 2·4·(2²+3²+256²) bei. Die linearen Messzeilen ändern sich nicht. Die Zustandsblöcke teilen die Parameter, die einzelnen Zeilen eines Blocks beziehen sich jeweils auf genau einen Zustand.

Für ρ = 10⁻³⁸ prüft fixed.py über den rationalen Zahlen

    ‖I−RA‖ < 10⁻⁴⁵
    c = ‖I−RA‖ + ‖R‖ L ρ < 10⁻¹²
    ‖R F(Zentrum)‖ + c ρ < ρ.

Damit hat die Abbildung X ↦ X−R F(X) in der abgeschlossenen Kugel genau einen Fixpunkt. R ist invertierbar, denn ‖I−RA‖ < 1. Folglich ist der Fixpunkt eine Nullstelle. Insbesondere ist die Gleichheit von w₄ eine der gelösten Gleichungen. Das Überlappen zweier Näherungsintervalle hätte dafür nicht genügt. Die Eingabewerte aus fixed.json sind Zentren, keine Definition zweier exakt fixierter Originalparametervektoren. Einschliesslich des Radius gelten die Zeitordnung, alle Gewichtsvorgaben, 50 < κ < 160, 2 < m < 6 und die Kraftgrenze 10⁻⁷ an allen vier Stellungen. D hat Fehler höchstens 2ρ gegenüber dem ungerundeten Zentrum. Für die Stellkräfte genügt 2Kρ mit K = 2²¹.

Die Zielwerte haben jeweils das Vorzeichen von s und |D| > 3,712·10⁻¹². Ein Leser, der stets ein Vorzeichen aus den acht Rundungen und exaktem w₄ ausgibt, muss pro Paar mindestens eine Fehlentscheidung treffen. Die idealen vier Rohwerte der starren Sonde stimmen innerhalb des Paars ebenfalls exakt überein. Am Ausgangspunkt sind die freien Kraftgleichungen erfüllt. Die beiden Kraftpaare sind also ±h w₄ und ±d. Die Aussage umfasst nicht beliebige andere Messungen.

Die älteren, getrennt konstruierten Gegenpaare in pair/Nachweis.md liefern für nur auf neun Stellen gerundetes w₄ den stärkeren Fehlerbetrag |D| > 2,378·10⁻¹¹. Sie benutzen in jeder Ordnung dieselbe Anfangsmeldung wie die beiden neuen Zeugen. Damit teilen sich vier verschiedene Geschichten pro Ordnung die Ausgangsmeldung.

## 3. Suchgebiet für die bedingte Entscheidung

Die 31 ursprünglichen Meldungen plus zwei neue Ausgangsmeldungen werden jeweils für beide Ordnungen angepasst. Newton startet wie in #541 bei der Kalibrierung (105,4) und benutzt nur die fünf beobachteten Komponenten aus Abschnitt 2. Die Lösung für 2051 wird anschliessend mit den vorgeschlagenen Parametern berechnet. Referenzwerte für D gehen in keinen Fit ein. Die Wahl der beiden neuen Messungen erfolgte in Kenntnis des Modellverhaltens.

x bezeichnet jeweils nur freie Zustandskomponenten. G ist die Vereinigung der 66 in boxen.json definierten abgeschlossenen Quader, geschnitten mit 50 < κ < 160 und 2 < m < 6. Um jedes gespeicherte Zentrum gelten folgende Radien.

| Koordinaten | Radius je Komponente |
|---|---|
| x⁻, x⁺−x⁻, x bei 2051 minus x⁻ | 10⁻⁵ |
| κ | 0,1 |
| H, Ha, Hb, Hc | 2 |

Ein zusätzlicher Gleichgewichtszustand bei 2048 kann die kompatible Menge nur verkleinern. Er ist in den Zeugen überprüft und für die Aussenschranke weggelassen. G ist aus den Messfällen konstruiert und beschränkt auch unbeobachtete Zustandskomponenten. Ein unbekannter Versuch liegt daher nicht schon wegen passender Anzeigen in G. Es gibt keine Erschöpfung des gesamten physikalisch zulässigen Bereichs. Die Zahl 66 zählt Suchbereiche, keine voneinander isolierten Zweige.

## 4. Exakte quadratische Auswertung

Der erste Block des Systems enthält F⁻, der zweite F⁺−F⁻, der dritte F bei 2051 minus F⁻. Die restlichen fünf Zeilen sind die Messgleichungen. Die Differenzkoordinaten erhalten die Korrelation der nahe beieinanderliegenden Antworten. Für die Verschiebung v um ein gespeichertes Zentrum gilt exakt

    g + A v + Σ Bᵢⱼ vᵢvⱼ = E(δ+e).

E setzt fünf Einträge an das Ende. δ ist die Verschiebung vom Messmittelpunkt des jeweiligen Quaders zum geprüften Mittelpunkt. e umfasst Rundung und den zugelassenen Messfehler. Alle Kräfte haben nur den halben Rasterschritt als Unsicherheit. Für w₄ kommt der absolute Sondenfehler 1,117·10⁻¹¹ hinzu. Die Kalibrierannahmen und die Gegenprobe bei gelöster Halterung stehen in caltest/Nachweis.md. Der ganze Suchbereich erfüllt 0 < w₄ < 0,012. Die Hebel verschieben die betroffenen Zeiten innerhalb der Ordnungsgrenzen. Die physische Verfügbarkeit des Eingriffs ist offen.

cells.py berechnet die Koeffizienten der Volumenprodukte direkt und die Feldprodukte über Differenzen der Hesse-Matrizen bei (κ,H) = (0,0),(1,0),(1,1). Diese Hilfswerte dienen allein der Koeffizientenbestimmung. audit.py vergleicht an beiden Ordnungen die Änderungen des gesamten Jacobis und des Residuals bei Verschiebung entlang jeder der 128 bzw. 134 Koordinaten mit der direkten Modellrechnung. Dies erfasst auch die gemischten Terme. Zwei weitere rationale Richtungen pro aktivem Quader und die linearen Zielfunktionale werden gesondert geprüft.

Für eine angenäherte Inverse R gilt ‖I−RA‖ < 10⁻⁵⁰. Jede kompatible Lösung erfüllt

    v = RE(δ+e) − Rg + (I−RA)v − Σ RBᵢⱼ vᵢvⱼ.

Für jede Koordinate sowie D und die vier Kontrollkräfte wird zuerst die entsprechende Zeile l mit R kombiniert. Mit |vᵢ| ≤ tᵢ und |e| ≤ b lautet die äussere Schranke

    |lv − lREδ| ≤ |lRE| b + 10⁻³⁴ + Σ |lRBᵢⱼ| tᵢ tⱼ.

Der konstante Zuschlag deckt |lRg| < 10⁻⁴⁰ und den Defekt mit ‖l‖₁ < 10⁷ und ‖v‖∞ ≤ 2. Die absoluten Koeffizienten werden auf Vielfache von 10⁻²⁶ aufgerundet, alle äusseren Intervallgrenzen auf 10⁻³⁴ nach aussen. Der nächste Radius ist das Minimum aus dem bisherigen Radius und der Summe aus Betrag der Verschiebung und Fehlerschranke. Bei disjunkten Koordinaten- oder Kontrollintervallen darf der Quader für die betreffende Meldung verworfen werden. Nach höchstens 15 Schritten bleibt die Aussage auch ohne Konvergenznachweis gültig, weil jeder Schritt eine notwendige Bedingung verwendet. Bei der Rücktransformation der Parameter werden alle vier Endpunktquotienten mit positiven Nennern eingeschlossen.

Die Intervallhülle aller verbleibenden Quader einer Meldung ist in intervalle.json gespeichert. Unter 47·66 = 3102 Vergleichen entfallen 752 wegen der Materialgrenzen, 1904 wegen w₄, 203 wegen disjunkter Koordinaten und 135 wegen einer Kontrollkraft. Es verbleiben 108 Kombinationen. Überlappende Bereiche zählen mehrfach. Bei allen Meldungen verbleibt jeweils eine Ordnung. Für die 31 Archivmeldungen liegt die kleinste Distanz der D-Intervalle zur Null über 1,2405·10⁻¹⁰, die grösste halbe Breite unter 2,548·10⁻¹¹.

## 5. Prüfung der Entscheidungsfolge

Die 47 Meldungen umfassen 31 Archivmessungen, zwei gemeinsame Anfangsmeldungen, vier mögliche benachbarte Rundungen der ersten Gegenpaare, sechs Verfeinerungen von w₄ und vier Verfeinerungen beider P₂₂. Bei fehlerfreier Auslese und Rundung liegen 31 Entscheidungen auf der ersten, vier auf der zweiten und vier auf der dritten Stufe. Bei zulässigem Sondenfehler können die ersten Gegenpaare bereits unterschiedliche Neun-Stellen-Meldungen erzeugen. Auch diese vier Nachbarfälle wurden abgedeckt. Die Prüfungen schliessen die Referenzen mit ihrem gesamten jeweiligen Einschlussradius ein. Die zusätzlichen vier Fälle mit exakt gleichem w₄ benötigen für die Sondenfehlerrechnung nur die analytische Formel und die bewiesene Gebietsschranke.

Die Zuordnung der 39 Prüffälle ist eine interne Kontrolle. Sie liefert keine statistische Erfolgswahrscheinlichkeit und keine allgemeine Mindestauflösung. Für beliebige neue Meldungen oder Modellzweige ausserhalb von G bleibt der Entscheid offen. Zur Freigabe von P3 fehlen insbesondere eine vom Ziel unabhängige Begründung der Gebietsabdeckung und ein kausal realisierbarer Messweg ohne äussere Fixierung. Die Arbeit leitet keine Materialkonstanten her und simuliert keinen dynamischen Kollaps.
