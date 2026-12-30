# Kritische Prüfung vor N923 · 30. Dezember 2026

**Empfehlung PASS für die einmalige Übergabe im Modell des [Prüfplans](Pruefplan.md) vom Commit 77d9eec5.** Die nachweisbare Eigenschaft ist die gemeinsame mechanische Eingangsbox am neuen Paar B unter den festgelegten idealen Schaltannahmen. Der Beschluss zu N923 ist gesondert zu fassen.

## Prüft der Empfänger die wirkliche Quelle?

In [kontakt.py](kontakt.py) bestimmt der mechanisch eingeschlossene Y-Bereich den Code. [vergleich.py](vergleich.py) setzt dagegen die Quellintervalle je Richtung voraus. Daher habe ich auch die Zuordnung aller drei Profile und fünf Betriebsarten aus [vorstufe.json](vorstufe.json) und [messung.json](messung.json) kontrolliert. Erst die Verbindung mit diesen Rechnungen rechtfertigt die jeweilige Quellrichtung. Die Testtabellen allein wären zirkulär.

Für jeden Ort habe ich aus beiden Dateien das grösste neutrale Betragsmaximum N und die kleinste gerichtete aktive Untergrenze S bestimmt. Orientierungen sind (−,+,−) bei C1, C2 und positiver Vorgabe sowie die Gegenrichtungen bei C0 und −50. In Millionsteln gilt mit den rationalen Quadraten aus [norm.json](norm.json) jeweils

    (10⁶ N + 1)² < 199² g²
    10⁶ S > 1 und (10⁶ S − 1)² > 201² g².

| Ort | N höchstens | S mindestens |
|---|---:|---:|
| W | 0,000102673365 | 0,003365118080 |
| Y | 0,000945887047 | 0,009422475115 |
| L | 0,005407878724 | 0,019404426927 |

Die Hüllen enthalten die alten Puls-, Versatz- und Ablesefehler. Die mechanischen Y-Geschwindigkeiten sind durch die zulässige Wahl von null Ablesefehler erfasst. Die obere aktive Betragsgrenze liegt unter 0,024715. Alle Abstände +100 gegen +50 sind vor der Regeneration positiv. Bei identischer Z-Bahn und identischer nachgelagerter Präparation stimmen die nachgelagerten Gleichungen und lokalen Schaltflächen überein. Die Steuerung an B erhält weder diese Bahn noch eine früher verfügbare L-Anzeige.

Die 55 Zeichenketten zu je 84 Auswahlen in beiden Kontaktdateien stimmen stellenweise überein, wenn man die Zeichen −, 0, 1, 2 aus den Vergleichsrouten in Punkt, Minus, Plus, Plus übersetzt. Von 4620 Positionen bleiben 296 anwendbar, darunter 232 Nein und 48+16 Ja. Die mehrfachen Kanten bleiben unterscheidbar. Die jeweils 4440 Kombinationen mit Betriebsart und Verdrahtung verwenden gemeinsame analytische Hüllen, keine Stichproben.

## Unabhängigkeit und Rückwirkung

Die belastete Vorstufe wird einmal in 160 Schritten mit Integralhüllen und Bernstein-Koeffizienten geprüft. Die [Gegenrechnung](Vorstufe.md) benutzt 16 Taylor-Schritte auf glatten Hilfsbahnen. Die Intervallableitung schliesst indirekte Lastwirkungen über alle Teilzeiten ein. Eine Taylorentwicklung durch eine Schaltstelle wäre hier unbegründet. Beide Rechnungen überdecken einen vollen Messimpuls in jedem Schritt. Die bewegte Vergleichsmitte und beide Arme bleiben enthalten. [Spaltenaufbau](spalten.py) und [Graphdurchlauf](graph.py) prüfen die Lasten über 16 Häufigkeitslisten bzw. alle anwendbaren Tripel. Die Spitze einschliesslich Zuschlag bleibt unter 22 349. Gewichte, Ordnung, Schutz 118/36/2, Nichtnullabstand von Z, Rotoren und Wärmen halten die bisherigen Grenzen ein.

Der [Wegvergleich](Geometrie.md) bestätigt die N916-Ausgabe und die Obergrenze 4,0125 je Einzelgeschwindigkeit vor Kontakt. Das Senderzentrum darf schnell laufen. Alle neun beziehungsweise zwei Federfolger gemeinsam bleiben innerhalb der alten Momentbudgets. Die absoluten Zeitintervalle von Trennung und Einschalten überlappen, doch auf demselben Rotor bleibt der Vorsprung über 0,00001972. Insbesondere ist die zentrale Dämpfung bei den neutralen Fällen vor dem ersten Kontakt entfernt. Die erreichte Potentialhöhe bleibt gespeichert. Die beiden Übertragungswege tauschen jeweils gleiche und entgegengesetzte Impulse aus. Der Energieverlust pro Weg geht in dessen Wärmespeicher. Auch vertauschte Anschlüsse verändern bei festgehaltenen Parametern weder die vorgelagerten Bahnen noch die Schaltsteuerung.

## Belastungsprobe der gemeinsamen Lage

Eine Rechnung nur mit halber Differenzgeschwindigkeit würde bei versetzten Schaltzeiten die gemeinsame Bewegung verlieren. Zusätzlich bleibt vom früheren Ausschalten bis zur Übergabe ein kleiner Restschlupf erhalten. Beide Endfassungen zählen diesen freien Abschnitt mit. Zur Kontrolle erweitere ich die Kontaktdauern auf [0,9 bis 1,5]·10⁻⁶ und den Versatz auf 0,3·10⁻⁶. Mit D = 4,02001 und c = 4·10⁷ sinkt der Betrag des Anfangsschlupfs über 36 Stücke der Länge 1/c je auf höchstens die Hälfte. Der Rest R ist somit höchstens D/2³⁶ < 6·10⁻¹¹. Das Integral des Schlupfbetrags während Kontakt ist höchstens D/c. Die halbe Summe der beiden Integralschranken erfasst beide Anschlüsse.

    |q₂| ≤ 2,2·10⁻⁶ + D·0,3·10⁻⁶/2 + 0,01011·1,55·10⁻⁶
            + D/c + R·0,35·10⁻⁶ < 2,920·10⁻⁶.

Dies gilt beim späteren Ausschalten und für jeden zulässigen Nachlauf. Zugleich weicht u₂ von der halben gerichteten Anfangsdifferenz höchstens um 10⁻⁵ + R ab. Damit sind aktive Beträge zwischen 0,00988999 und 0,01011001 und neutrale Beträge unter 0,00021001 gesichert. Die Geschwindigkeitsreserve übertrifft 10⁻⁶. Die kleinere **Lagereserve** wird separat gegen die vorgegebene Box geprüft. Bei gekreuzten Anschlüssen wechselt der aktive Beitrag das Vorzeichen. Für Null bleibt die Betragsgrenze erhalten. Bei unterbrochenen Anschlüssen folgen direkt |q₂| ≤ 2,2·10⁻⁶ und |u₂| ≤ 2·10⁻⁵. Die Kontrollen verlangen keine Änderung anderer Fehlerwerte.

## Reichweite

Die sechs Programme messung, regeneration, geometrie, vorstufe, kontakt und vergleich reproduzierten unter Python mit -IBS ihre JSON-Dateien bytegleich. Die Verfahren teilen das mechanische Modell und die vorab festgelegten Schnittstellen. Am Kontakt treffen die geschlossene Lösung mit Exponentialrest und der [Dissipationsvergleich](Vergleich.md) dieselbe Entscheidung. Beide setzen ortsunabhängige viskose Übertragung, exakt gleiche Massen, vorbereitete Speicher sowie ideale impulsfreie Schaltmeldungen und Freigaben voraus. Der geprüfte Zustand ist lokal durch die beiden Kontaktenden definiert. Sein Bestehen belegt weder die mechanische Realisierung einer UND-Verriegelung noch Impulsauflösung, zyklische Rückstellung oder Rekursion. N915 bleibt offen. Keine experimentelle Evidenz und keine Änderung an P3 HOLD.
