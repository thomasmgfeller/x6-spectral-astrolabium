# N110, N113–N118 · Was kann zusätzliche Information leisten?

Die folgenden Rechnungen trennen das spätere Verbuchen einer Randlast, die Phase eines Modelltakts und die Bestimmung einer Geometrie aus Mittelwerten. Es gibt keine Abbildung der Armzahl auf eine Dichte. [Rechenprüfung](test.py) · [Ausgabe](Lauf.txt)

## N110 · Wie lange muss man warten?

Im ungeschalteten Versuch von [N109](../rand/Herleitung.md) sei das Ende m ≥ i unbekannt. Ein externer Beobachter erfährt nach jeder vollständigen Schicht sofort, ob sie die letzte war. Die Zweige mit Stopp bis i+d sind nach d weiteren Schichten einzeln bekannt. Für alle anderen ist m−i ≥ d+1. Ihre Werte hängen nur von min(m−i,4) ab, weil ab fünf Schritten jede direkte Kopplung verschwindet und ältere Spalten unverändert bleiben. Für i ab 4 sind alle beteiligten Spalten gleichförmig.

| Verzögerung d | Mögliche Restabstände bei Weiterlauf, bei 4 abgeschnitten | Kleinster maximaler Fehler in H/(zk) |
|---|---|---|
| 0 | 1, 2, 3, 4 | 737953/4096 |
| 1 | 2, 3, 4 | 737953/4096 |
| 2 | 3, 4 | 8891/128 |
| 3 | 4 | 0 |

Die Hälfte der Spannweite pro Klasse ist optimal, da die Randwerte erreichbar sind. Drei Schichten mit sofortigem Endsignal sind notwendig und hinreichend. Ohne ein solches Signal beweist die Geburt der vierten Folgeschicht das Verschwinden der betreffenden Last. Einen früheren Stopp kann bei ausbleibenden Nachrichten ohne Zeitgrenze niemand sicher erkennen. Der Beobachter ist eine Zusatzannahme. Nachträgliches Verbuchen liefert keine Stützkraft zum ursprünglichen Zeitpunkt.

## N113 · Abtastung des Zusatzgeräts

Bei konstantem Kontakt aus N103 rotiert ein Zustand auf einer Strecke von d Schritten um h d Vierteldrehungen. Ersetzt man die ursprüngliche Wahl h = 1 oder 3 versuchsweise durch h+4m für ganzzahliges m > 0, bleiben für d = 1 und 3 alle abgelesenen Phasenraumkoordinaten identisch. Das folgt induktiv über die orthogonalen Mischungen. Zwischen zwei Ablesungen kommen m d volle Umdrehungen hinzu. Die Geräteenergie bei festem Zustand skaliert mit h. Eine unabhängige Energiemessung oder ein Umlaufzähler könnte die Modelle trennen. Dies erweitert ausdrücklich die Frequenzfamilie. Der Test begründet weder eine frei laufende X6-Uhr noch eine eindeutige Eigenzeit.

## N114, N115 und N117 · Selbst der Anfangswert der Dichte und ihre erste Ableitung reichen nicht

Wir benutzen die externe flache Geometrie aus [N99–N107](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/pruefung/dichte/Herleitung.md), mit dT = a dη, Strich nach η und Punkt nach T. Setze ℓ = log a, n als Ereignisdichte pro physischem Vierervolumen und V = a³ für das räumliche Volumen einer Koordinatenzelle. Als lokale, ausdrücklich zusätzliche Entwicklungsgesetze testen wir

    ℓ′ = 1/(1−bℓ),    n′ = −(3+bℓ)nℓ′,    ℓ(0) = 0, n(0) = 1.

Die freie Konstante b ist aus X6 nicht bestimmt. Für b = 0, ±1/2 und |η| ≤ 1/2 gilt auf dem Zweig durch null

    η = ℓ−bℓ²/2,    1−bℓ = √(1−2bη) > 0,
    log n = −3ℓ−bℓ²/2,    log f = log(n a⁴) = η.

Damit stimmen die gesamte Poisson-Intensität und die konforme Ordnung in allen Fällen überein. Selbst n′(0) = −3 und V′(0) = 3 stimmen überein. Die Modelle sind gezielt so konstruiert. Dies ist kein aus den Ereignissen gewonnenes Bewegungsgesetz. Wird die logarithmische Steigung β = −d log n/dℓ unabhängig vorgegeben, gilt (log f)′ = (4−β)ℓ′. Bei β = 4 verschwindet die Sensitivität sogar für ein veränderliches Volumen.

Für die Druckfrage setzen wir zusätzlich die flachen Friedmann-Gleichungen mit 8πG = 1, Lichtgeschwindigkeit eins und allen Beiträgen im Gesamtfluid voraus, siehe [Tong, The Expanding Universe](https://www.damtp.cam.ac.uk/user/tong/cosmo/cosmohtml/S1.html). Es folgt H = ℓ′/a, q = −ℓ″/(ℓ′)², ρ = 3H² und p = (2q−1)H². Die Kontinuitätsgleichung folgt durch Ableiten. Die folgende Tabelle gilt ausschliesslich bei η = 0 mit H = 1.

| b | n″ | V″ | q | p |
|---|---:|---:|---:|---:|
| −1/2 | 11 | 15/2 | +1/2 | 0 |
| 0 | 9 | 9 | 0 | −1 |
| +1/2 | 7 | 21/2 | −1/2 | −2 |

Der Druck ist bei identischer Intensität verschieden. Er gehört zur eingesetzten Vergleichstheorie. n ist keine Energiedichte. Eine mikroskopische X6-Druckgleichung bleibt offen.

## N116 und N118 · Eine scharfe Schranke für drei Messfenster

Ab hier gilt eine **andere** Klasse mit n = 1, f = a⁴, vorgegebenen f(0) = f′(0) = 1 und |f″(x)−f″(y)| ≤ M |x−y| auf [−2s,2s]. Dann ist q(0) = 4(1−f″(0)). Für das N107-Paar mit f″(0) = 1 ± 2e und f″(h) = 1 erzwingt dies h ≥ 2e/M für M > 0. Die Grenze hängt von der Amplitude ab. Es folgt keine allgemeine kleinste Länge. Bei festem M kann eine entsprechend schwächere Störung immer noch das Vorzeichen nahe null ändern.

Nach N104 ist der normierte Diamantenmittelwert D(c) der Mittelwert von f(c+sU) mit Dichte 2(1−|u|)³ auf [−1,1]. Bilde B = [D(−s)−2D(0)+D(s)]/s². Zweimalige Integration des Hauptsatzes ergibt B = E f″(s(U+T)), wobei T unabhängig mit Dichte 1−|t| auf [−1,1] gewählt ist. U und T sind Integrationsvariablen, keine zusätzlichen physikalischen Ereignisse.

    E |u+T| = 1/3 + u² − |u|³/3    für |u| ≤ 1,
    E U² = 1/15,    E |U|³ = 1/35,    E |U+T| = 41/105.

Die erste Formel folgt durch Aufteilen bei −u und 0. Die beiden Momente erhält man durch direkte Integration. Ein Fehler von höchstens δ pro Mittel erhöht den Fehler von B um höchstens 4δ/s². Deshalb gilt für den aus gestörten Mitteln berechneten Wert B* exakt die Garantie

    |q(0) − 4(1−B*)| ≤ 4[(41/105) M s + 4δ/s²].

Für diesen Schätzer ist die Schranke scharf. Der Zusatz ±M|η|³/6 zur quadratischen Referenz liefert die zweite Ableitung ±M|η|. Fehler mit alternierenden Vorzeichen in gleicher Richtung erreichen gleichzeitig den zweiten Term. Für positive M, δ liegt das freie Minimum bei s³ = 840δ/(41M), sofern das Messgebiet diese Breite erlaubt und δ konstant bleibt. Reale Poisson-Daten haben keine solche garantierte feste Fehlerschranke.

Der [Plan](../probe/Plan.md) setzt M = 1. Die dortige Quartik hat |f‴| ≤ 1 auf dem Messgebiet. Auch die beiden absichtlichen Vertragsverletzungen bleiben positiv und expandierend, denn für |η| ≤ 1/4 ist f ≥ 1−1/4−4(1/4)³/6 und f′ ≥ 1−5/16−2(1/4)² > 0. [Auswertung und Gegenbeispiele](../probe/Auswertung.md)
