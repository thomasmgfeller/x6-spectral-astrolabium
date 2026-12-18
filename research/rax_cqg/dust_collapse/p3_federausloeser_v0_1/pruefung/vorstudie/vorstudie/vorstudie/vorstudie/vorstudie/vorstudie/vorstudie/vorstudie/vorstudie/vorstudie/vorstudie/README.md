# X6 · Eine Materialmarke an Ereignis 16

**17. Dezember 2026 · CST-DUST · Anschluss an [#548](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/548) · P3 HOLD**

## Befund

Die bisherige positive Weltlinienwirkung auf dem Intervall von 0 nach 10 führt keinen Strom durch 16. Auch die geprüfte Kopplung an die neu gelösten X6-Felder lässt die beiden elfgliedrigen Wege länger als die Wege durch 16 bleiben. Aus dem signierten Zeitstrom von 2 nach 16 lässt sich ebenfalls keine positive markierte Teilmenge auf die beiden untersuchten Äste weiterleiten.

Im erweiterten Modell wird der Durchgang möglich. Die Marke ist eine teilbare Menge von 1/16, die vor der Gabel auf dem gemeinsamen Zulauf präpariert ist. Sie bleibt in beiden Ordnungen auf allen 396 Schnitten zwischen Quelle und Senke des betrachteten Korridors erhalten. Die Herkunft als äussere Staubschale wird nicht vorausgesetzt und ist nicht nachgewiesen.

Der Preis dieser Konstruktion sind neue Annahmen. Ein quadratischer Stromterm begünstigt die Verteilung auf mehrere Wege. Die Marke mischt sich an der Gabel nach einer eigens definierten Regel. Der Leser bei 7 ist an die ankommenden markierten Mengen gekoppelt. Die Variation umfasst sämtliche freien X6-Zeiten, Gewichte, Randvariablen, Wege, Markenanteile und den Leser. Eine Änderung des Lesers verschiebt die stationäre Aufteilung an 16. Die Konstruktion ist lokal konservativ. Eine nur aus der Vergangenheit von 16 festgelegte Verteilung ist damit nicht gewonnen.

## Zahlen des Leitfalls V25−

Bei W = 2042 und g = 2⁻³⁸ ergeben sich folgende Werte. Die dritte Spalte gibt die Änderung von w₁₆ gegenüber dem Federzustand aus #547 ohne zusätzlichen Transport an.

| Leser bei 7 | Markierter Anteil über 18 | Änderung von w₁₆ |
|---|---:|---:|
| Aus | 50,000000 % | +1,52328164 · 10⁻⁸ |
| Auf 18 eingestellt | 50,520613 % | +1,52330863 · 10⁻⁸ |
| Auf 19 eingestellt | 49,479387 % | +1,52324401 · 10⁻⁸ |

Der Wechsel zwischen den beiden Einstellungen verschiebt den Anteil um rund 1,04123 Prozentpunkte. Die Wirkung des Lesers 18 allein auf w₁₆ gegenüber dem Aufbau ohne Leser beträgt etwa +2,70 · 10⁻¹³. Die Wahl von g ist explorativ. Bei Verdopplung der Kopplung wird die bisherige Stellgrenze in allen vier Präparationen überschritten. Diese vier stationären Lösungen sind als Überlastkontrollen ausgewiesen.

## Reproduktion

Paket entpacken. Im Ordner X6_Materialmarke mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -I -B -S verify.py --jobs 4

Der Standardlauf prüft alle SHA-256-Werte, die Vorstudie auf Integrität, die unabhängige Lastkontrolle und sämtliche neuen Rechnungen. Er benötigt keinen Netzwerkzugriff. Die Option `--hash-only` prüft nur die Dateiintegrität. Die Option `--with-base` wiederholt zusätzlich die Fachprüfungen der Vorstudie #548. Deren eigenes `--with-base` schliesst bei Bedarf auch die vollständigen Rechnungen von #547 und #546 ein. Keine zusätzlichen Dateien im Prüfverzeichnis ablegen.

## Dateien und Einheiten

- X6_Materialmarke.html ist der eigenständige interaktive Bericht. Nachweis.md enthält die Herleitung und die Grenzen. Prueflauf.txt protokolliert eine Nachrechnung.
- netz.py prüft Herkunft, Pfade, Schwellen und Rohströme. Wirkung.json ist die ursprüngliche lineare Transportregel aus dem Datenarchiv. kopplung.py löst das gekoppelte System und prüft sämtliche Schnitte. raum.py schliesst den ganzen Bereich der Lesereinstellungen ein. lauf.py erzeugt die Vergleiche, prüft das Funktional und kontrolliert die gespeicherten Resultate.
- daten/Netz.json enthält die geordneten Wege ab Nummer 0 und neun Abschnitte der ungekoppelten Lösung. daten/Versuchsplan.json definiert Fallnamen und Konstanten. Die vier Dateien V25- und V26- mit Last 2042 und 2054 enthalten alle Lösungen, einschliesslich verworfener Fälle. Darin sind Brüche als Zeichenketten gespeichert. Die Dateien benutzen dimensionslose Modellgrössen.
- x enthält in Reihenfolge N Zeiten, N Gewichte und vier Randvariablen. idx bezeichnet die freien Koordinaten. wege enthält die 13 Wegmengen, nu den Multiplikator der Gesamtmenge. Unter werte stehen die Zentren. F ist der Gesamtstrom durch 16, A und B die beiden Ausgangsströme, z der Anteil der Marke über 18, zeiger der Betrag der Anzeige. dt, dw und dr bezeichnen maximale absolute Änderungen gegenüber der jeweiligen Federreferenz. P ist die grösste der vier ursprünglichen Stellerreaktionen. Unter grenze stehen sichere obere bzw. untere Grenzen. Die Radien und abgeleiteten Unsicherheiten sind im Nachweis erläutert.
- lasttest enthält die gesonderte spätere Lastprobe auf dem ursprünglichen V25−-Feld ohne neuen Transport. vorstudie ist das entpackte [Prüfpaket aus #548](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dae4be9631a0934f3148a02f3a5783fd014476c1/research/rax_cqg/dust_collapse/p3_gemeinsame_historie_v0_1/X6_Gemeinsame_Historie_Pruefpaket.zip). Die SHA-256 des Ursprungsarchivs ist `6a20f89cbae4c04c20ce0dfd521412cc2956b7037d7479af77b139a2d4f67a81`.
