# N842 · Rationale Gegenrechnung

[Prüfplan](Pruefplan.md) · [Quelltext](kontrolle.py) · [Rechenergebnis](kontrolle.json)

Der Aufruf `python3 -IBS kontrolle.py` benötigt nur die Python-Standardbibliothek. Die Rechnung verwendet den rationalen Intervalltyp und den Stammaufbau aus der [Gegenrechnung N819–822](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/kontrolle.py). Neu sind der Fünferanschluss an Z, die Auswertung der drei freien Kontakte, das kubische Polynom, die vollständige Dreierauswahl und der Transporttest. Das Programm importiert weder den Hauptrechner noch dessen Daten. Beide Verfahren setzen die Existenz der gemeinsamen Stammlösung in den Referenzintervallen voraus. Die Gegenrechnung schliesst die Unsicherheit der Zeiten κ und ℓ ein.

## Auswahl ohne Vorgabe der Antwort

Die Summe dreier Permutationsmatrizen hat die geforderten Randsummen. Umgekehrt erreichen k Zeilen wegen ihrer 3k Einsätze mindestens k Spalten. Der Heiratssatz liefert eine vollständige Paarung. Nach Abzug dieser Matrix gilt die Zählung erneut für Randsumme zwei und dann eins. Das Entfernen von Mehrfachdarstellungen der 216 Summen ergibt genau 55 Matrizen. Jede geht einmal ein.

Die 84 Dreiermengen je Matrix beziehen sich auf verschiedene Orte. Eine mehrfach belegte Zelle liefert entsprechend viele Exemplare. Bei 4 324 der 4 620 Eingaben wäre mindestens ein verlangtes r durch ein ausgewähltes X bereits erreichbar und somit kein direkter Elternort von Z. Für die übrigen 296 Eingaben wird die tatsächliche Schnittgrösse k der drei unmittelbaren Elternmengen unabhängig vom Rechenergebnis bestimmt.

| k | Eingaben | a | b gerundet | m₀ gerundet | zulässige freie Lösungen je Eingabe |
|---:|---:|---:|---:|---:|---:|
| 0 | 232 | 17 | −4,79171515 | 34,49313638 | 1 |
| 1 | 48 | 10 | −9,36149430 | 24,68692453 | 1 |
| 2 | 16 | 3 | −13,93127345 | −33,63585184 | 0 |

Alle 72 äusseren Umbenennungen transportieren die beiden Zusatzanschlüsse gemeinsam mit der Matrix und den drei gewählten Elternpaaren. Der Vergleich erhält die Vielfachheit jeder solchen Kombination, auch mit identischen Kopien. Die 332 640 transportierten Eingaben enthalten alle Ausgangsfälle je 72 Mal.

Die Schlüssel in `matrix_types` nennen die vorkommenden k vor der Lösungsprüfung. 22 Matrizen erlauben k = 0 und 1, zehn erlauben 0 und 2. Elf, acht und vier Matrizen erlauben jeweils nur k = 0, 1 bzw. 2. Bei vier Matrizen liefert daher keine anwendbare Gruppe einen zulässigen stationären Wert.

**Kontrolle der Eingabepositionen.** Bei lexikographischer Aufzählung der Zellen einschliesslich Kopien, ab null, hat das Tripel (0,1,3) in der Matrix mit Zeilen 021,102,210 den Wert k = 0. In der Matrix mit Zeilen 021,012,300 hat es k = 1. Beide liegen ausserhalb der benannten Vorprobe. Die Positionen allein legen das Bit also nicht fest. Dieser nachträglich aus der vollständigen Aufzählung extrahierte Vergleich belegt keine autonome Erzeugung der Eingänge.

## Graphen und Lastprüfung

Für jede der 16 Belegungen der sechs Zweige mit den Häufigkeiten der ausgewählten X erzeugt die Gegenrechnung einen vollständigen Graphen. Bei jedem Paar vergleichbarer Orte zählt der Schnitt der inklusiven Zukunft des ersten und der inklusiven Vergangenheit des zweiten abzüglich der beiden Endpunkte die Zwischenorte. Die resultierenden direkten Eltern werden mit den Vorgaben verglichen. Die alte Ordnung enthält stets 4 282 strikte Relationen.

Für die Reduktion auf diese Vertreter genügt die Gleichheit der Zweigprofile. Die X besitzen identische ursprüngliche Spaltenkoeffizienten M. An einem Zweig mit n ausgewählten X bleiben 3−n weitere X bei der Referenzzeit T. Deren andere Eltern ändern die Last dieses Zweigs nicht, da alle Stammprofile gleich sind. Die aktive Schicht bei Z hängt für jeden erreichten Zweig nur von n und dem festen Zusatzanschluss ab. Die Uhrverschiebungen der ausgewählten X stimmen zwangsläufig überein, wie unten gezeigt. Die Reaktionen und Gewichte folgen damit aus diesen Belegungen, auch wenn die vollständigen Ordnungen nicht isomorph sind.

Bei vorhandener freier Lösung berechnet das Programm alle 208 Uhrreaktionen und Gewichte neu. Es prüft die strikte Zeitordnung der direkten Kanten, innere Gewichte, die Abschirmung der 118 frühen Orte, der 36 Ziele und beider p sowie die Lastgrenze. Für die 36 Zielreaktionen, neun X-Reaktionen, Z und die Gesamtsumme verlangt es Intervalle, die null einschliessen und ganz in (−10⁻⁷,10⁻⁷) liegen. Die exakten Gleichheiten folgen aus den Stammgleichungen, der Abschirmung und der Wurzelkonstruktion. Bei k = 0 wie bei k = 1 beträgt die Spitze gerundet 22 324,012998. Für k = 2 gibt es keine stationäre Last.

## Eindeutigkeit und ausgeschlossene Wurzeln

Die drei X-Uhren seien T+hᵢ, die Z-Uhr T+z. Wegen der direkten Kanten und mZ > 0 gilt

    16(M+16hᵢ²)hᵢ + mZ hᵢ = mZ z,     z > hᵢ.

Für festes z und mZ ist die linke Seite streng wachsend, da M > 43. Somit sind alle hᵢ gleich h und wegen des positiven Zeitabstands ist h > 0.

Aus der Z-Spalte berechnet das Programm a als Summe aller Schichtkoeffizienten, b als Summe der mit T−tᵢ multiplizierten Koeffizienten der Stammorte und c als 137/2 plus die entsprechende Summe mit (T−tᵢ)². Aus az + b − 3h = 0 folgt für den Abstand g

    g = z−h = g₀+g₁h,   g₀ = −b/a,  g₁ = 3/a−1,
    mZ = m₀+m₁h+m₂h²,   (m₀,m₁,m₂) = (c−b²/a, 6b/a, 3−9/a).

Für k = 2 ist m₂ = 0 und sowohl m₀ als auch m₁ sind strikt negativ. Daher kann kein positives h ein positives Gewicht ergeben. Für k = 0,1 expandiert das Programm

    F(h) = 16(M+16h²)h − mZ g = f₃h³ + f₂h² + f₁h + f₀.

Die rationalen Intervalle bestätigen f₃ > 0 und f₁ − f₂²/(3f₃) > 0. Der zweite Ausdruck ist das globale Minimum von F′. Aus F(0) < 0 < F(6) folgt genau eine reelle Wurzel. Halbierung mit sicheren Vorzeichen liefert eine Breite unter 10⁻¹⁵ und die Intervallkontrolle bestätigt g > 0. Das Programm gibt Dezimalwerte nur bei übereinstimmender Rundung beider Intervallenden aus. Die Trennung zwischen den beiden gültigen Profilen ist dadurch auch unter der eingeschlossenen Stammunsicherheit gesichert.
