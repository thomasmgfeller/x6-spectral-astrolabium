# N856 und N857 · Was bewirkt ein weiterer Ort?

Nach [N853](N853.md) · [Gleichungen](Algebra.md) · [Rechnung](bilanz.py) · [Einschlüsse](bilanz.json)

## N856 · Minimaler Anbau als Kontrollversuch

Wir betrachten den Moment, in dem zu einer der 296 ungestörten Bahnen im Auslesefenster ein maximaler Ort W hinzukäme. Einziger direkter Elternort ist Z. Für alle Eingaben gelten dieselben neuen externen Vorgaben tW = T + 11/20 und tW′ = 0. Alle bisherigen Uhren und Geschwindigkeiten werden für den Vergleich übernommen. Die Gewichtsgleichung bleibt gleich. Der Vergleich zweier Ordnungen zu diesen Daten beschreibt keine physikalische Geburt eines Ortes.

Schreibe y = tW, g = y−tZ, x = y−T, tX = T+h für die drei gewählten X. Die Schichten H sind wie in N851 definiert. Die bisherigen drei X und zwei C-Enden r liegen mit je einem Zwischenort vor W. Auf den übrigen erreichten Zweigen erhöht sich die Zahl der Zwischenorte ebenfalls um eins. Bei drei gewählten X am selben r ist H₄ = 0. Für s gemeinsame Eltern folgen

    P_W(y) = 2H₁(y) + (2−s)[H₂(y)+H₃(y)]
    mW = A + P_W(y) + g² − 27(x−h)²
    FW = P_W′(y)/2 + g − 27(x−h)
    RW = −mW FW.

Der Strich an P_W ist die Ableitung nach y. Die Reaktion eines früheren Ortes i ändert sich um mW cᵢW(y−tᵢ), an Z also um mW g > 0, an jedem der drei X um −9mW(x−h). Die Summe aller Änderungen einschliesslich RW ist null. Die Spalten der bisherigen Orte behalten im Anbaumoment ihre Gewichte. Der 209er-Graphentest prüft für das ganze Fenster am Anbaumoment die Schichten, Zeitordnung, inneren Gewichte, Schutzbedingungen und die Last ≤ 22 325.

| s | RW beim Anbau im Fenster | Änderung von RZ | RW bei Anbau schon bei λ = 0 |
|---:|---|---|---:|
| 0 | [643,110 / 644,737] | [0,764 / 0,842] | 643,564 |
| 1 | [731,686 / 732,971] | [0,757 / 0,836] | 732,005 |
| 2 | [816,444 / 817,471] | [0,758 / 0,924] | 816,680 |

Die letzte Spalte ist eine Kontrolle mit allen neun X bei T und Z bei T+1/2, also noch ganz ohne Bewegung. Die Reaktion an W trennt die Profile auch dann. Tatsächlich enthält schon P_W einen Beitrag aus der früheren Struktur. Zugleich ist bei festgehaltenen übrigen Uhren

    ∂RW/∂tZ = mW + 2g FW > 9,9.

Die Ableitung umfasst die Veränderung des W-Gewichts. Sie gilt im Einschluss von der Startanzeige bis zur jeweiligen Z-Anzeige im Fenster. Das Vorzeichen sichert eine direkte Empfindlichkeit. Der beobachtete Profilunterschied an W lässt sich aber nicht der Bewegung von Z allein zuschreiben. Ein einziger direkter Elternort genügt bei diesen Schichtkoeffizienten nicht zur Abschirmung tieferer Eingänge.

**Teilbefund.** W koppelt an die Z-Uhr und verändert zugleich deren Bahn. Die Reaktion ist keine bereits ausgelesene W-Uhr. Der Nachweis von N853 gilt bis zum Anbau. Für die gemeinsame Bahn danach, eine autonome Kontaktwahl oder eine rekursive Übertragung fehlt ein Nachweis. Das Auswahlhindernis aus N846 bleibt bestehen.

## N857 · Bilanz auf der festen 208er-Ordnung

Setze V = −L²S/4096. Nach der Gewichtsvariation gilt R = −∇V. Im Hilfsmodell mit Einheitsträgheiten ist K = (3h′² + D′²)/2. Alle 198 Stützkräfte sind einzeln in N851 festgelegt. Sie leisten wegen der festgehaltenen Stammuhren keine mechanische Arbeit. Ihre Summe beträgt 3h″+D″, ihr Impuls ab Ruhe 3h′+D′. Die neuen Reaktionen an den ehemals maximalen X sind damit in der Bilanz enthalten. Für den Verlauf ab Start gilt exakt

    K′ = 3h′ RX + D′ RZ = −V′
    K + [3(mX²−M²) + mZ²−mZ(0)²]/4 = 0.

Die zweite Gleichung folgt aus Sⱼ = 16−1024wⱼ² für frei variierte Gewichte. Nur drei X-Spalten und die Z-Spalte ändern sich. Die Rechnung integriert die Beschleunigungseinschlüsse aus N852 schrittweise zu Geschwindigkeitsintervallen, prüft die Verträglichkeit der Identität in jedem Schritt und schliesst die folgenden Grössen nach aussen ein. Der Beweis der Gleichheit folgt aus der Ableitung.

| s | K im Fenster | K am Ende | Stützimpuls im Fenster |
|---:|---|---|---|
| 0 | [0,224 / 0,888] | [0,879 / 0,888] | [−0,830 / −0,335] |
| 1 | [0,174 / 0,694] | [0,690 / 0,694] | [0,777 / 1,552] |
| 2 | [0,617 / 2,457] | [2,445 / 2,457] | [1,242 / 2,479] |

Damit kostet ein abruptes Anhalten bei festen Endkoordinaten eine Abfuhr oder Speicherung von K. Ein Zurückführen der Uhren auf die Anfangswerte würde auch das Potential wieder erhöhen. Aus K allein folgt kein zwingender Verlust pro Zyklus. Die ideale Bilanz kennt weder Antriebe zum Rücksetzen noch Speicherverluste.

### Aufbau, Auslese und Information

Beim blossen Hinzufügen einer frei gewichteten Spalte j bei unveränderten alten Daten ist die formale Potentialdifferenz mⱼ²/4 − L²/256. Beim Übergang von 207 Orten zum ruhenden N849-Start ergibt das für s = 0, 1, 2 gerundet −779,058, −913,870 und −1 010,726 in Hilfseinheiten. Die entsprechenden Einschliessungen für W stehen unter add_W. Eine additive Konstante je Ort würde diese Differenzen ändern, ohne die Bewegung auf fester Ordnung zu ändern. Der Energiebedarf der Herstellung folgt daraus nicht.

Die Anschlussstruktur legt schon mZ(0) fest. Beim reinen Uhrtest liefert das Vorzeichen ein binäres Ergebnis. Es ordnet 232 Eingaben Nein und 64 Eingaben Ja zu. Nach der Reduktion von N851 sind die Uhrverläufe innerhalb eines Profils bei gleichen Stammwerten identisch. Ein bestimmtes Paar oder eine einzelne Matrix wird nicht rekonstruiert. Der binäre Ausgang enthält höchstens ein Bit, seine Entropie hängt vom unbekannten Eingabemass ab. Die Fallzahlen definieren kein physikalisches Wahrscheinlichkeitsgesetz. Die mathematische Differenzbildung setzt eine verfügbare Anfangsreferenz und ein Zeitfenster voraus. Die Bereitstellung dieser Referenz, die Wirkung eines Messgeräts und das Löschen eines Speichers sind im 208er-Modell nicht spezifiziert.

**Teilbefund.** Die feste Hilfsbewegung ist bilanziert. Für einen physikalisch geschlossenen Prozess fehlen Angaben zum Aufbau, zur Versorgung der Stützen, zum Auslesen und zur Rückstellung. Keine experimentelle Energiebilanz und keine Freigabe von P3.
