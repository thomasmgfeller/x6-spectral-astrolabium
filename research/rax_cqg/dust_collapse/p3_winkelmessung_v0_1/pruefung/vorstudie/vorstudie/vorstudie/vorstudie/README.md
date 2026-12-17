# X6 · Entlädt ein neuer Kontakt den Materialkanal 10?

**17. Dezember 2026 · CST-DUST · Anschluss an [#554](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/554) · P3 offen**

## Befund

Der neue Kontakt verstärkt den negativen Materialimpuls bei 10. Im selben Schritt geben die Zeitrotoren bei gleichen Trägheiten mehr Energie zurück, als das Material und die Wärme aufnehmen. Ein steigender Energievorrat ist deshalb kein Nachweis für die Entladung des Materialkanals.

10 ist in beiden bisherigen Ordnungen maximal. Untersucht wird ein zusätzliches maximales Ereignis X mit 10 als einzigem direktem Vorgänger. Es erhält keine äussere Kraft und keine Zeitlast. Alle drei neuen Felder werden gleichzeitig aus dem Eingang berechnet. Die Annahme dieser Fortsetzung ist von der Berechnung ihres Zustands zu unterscheiden.

| Prüfung | Ergebnis in Modellgrössen |
|---|---|
| 1 512 Rasterfälle und 56 stetige Lastbereiche | Jeweils eine zulässige neue Lösung, Materialimpulsänderung zwischen −0,002050 und −0,001779 |
| Energie des Materialsektors | Zunahme um 0,01471 bis 0,01633 |
| Energie des Zeitsektors | Abnahme um 0,01512 bis 0,17666 |
| Rückgewinnung mit 1/16 Verlust der Spannenergie | Über 0,000054 und unter 0,16041 bei gleichen Trägheiten |
| Erzwungene Löschung über eine Endkraft | Der Empfänger trüge einen noch grösseren negativen Impuls |
| Einzelne zusätzliche Kupplung nach dem freien Kontakt | Kanal 10 wird leer. Bei 64 Einheiten scheitert die zweite Folge für alle 3 136 Kombinationen |
| Ideale paarweise Rückgewinnung in beiden Sektoren | Höchstens 18 Kopplungen bis zum Stillstand aller Impulsträger. Bei identischer Wiederholung je Rasterfall 4 608 bis 14 754 vollständige Zyklen mit 1/16 Entspannverlust |

Die Zahlen zur Wiederholung gelten für einen erweiterten Prüfstand. Ein Zyklus umfasst vier Feldkontakte und die nachgeschaltete ideale Rückgewinnung. Die Schaltung folgt einer lokalen Regel ohne gespeicherte Gegenpakete. Ein Mechanismus für verlustfreies Schalten und seine Herleitung aus X6 fehlen. Die Reichweiten sind keine Voraussage zur Zahl wachsender CST-Ereignisse. Die Buchführung betrifft die Speicherbank einschliesslich Gegenrotoren, Federn und Wärme. Die gemeinsame Bestimmung von Masse, Eigenzeit und Arealradius bleibt offen.

## Reproduktion

Nach dem vollständigen Entpacken im Ordner X6_Entladung unter CPython 3.12 mit der Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Ohne `--with-base` werden die gesamte neue Studie und die Integrität der Vorstudie geprüft. Mit der Option werden auch #554 bis #549 nachgerechnet. `--hash-only` prüft das äussere Verzeichnis. Die Berechnung benötigt keine Netzwerkverbindung. Protokolle ausserhalb des Paketordners ablegen. Der Schalter `--generate` von berechne.py dient nur zum gezielten Neuerstellen der Daten.

## Inhalt

| Datei | Funktion |
|---|---|
| Plan.json, Versuchsvorgabe.sha256 | Vor der ersten Folgerechnung festgelegte Hauptfrage und Kriterien, lokaler Hash ohne externes Zeitsiegel |
| Zusatz.json, Zusatz.sha256 | Nach den ersten Rechnungen ergänzte Kontrollen |
| Nachweis.md | Geometrie, Herleitung, Vorzeichenbeweis, Rückgewinnung und Grenzen |
| historie.py, vorstudie/ | Rekonstruktion der 2 184 Präfixe mit den Siegeln aus #553 und dem Speicher aus #554 |
| nachfolger.py | Neue Feldgleichungen und Eindeutigkeit im zulässigen Bereich |
| spalten.py, bereich.py | Stetige Bereiche mit gemeinsamen Lastvariablen |
| kupplung.py | Zusätzliche mechanische Modelle am Schnitt |
| berechne.py, kontrolle.py | Unabhängige kubische Kontrolle, Bankbilanz, Vorzeichenbeweis und Zahlenkontrolle |
| daten/Ordnung.json | Alle möglichen Mengen direkter Vorgänger eines neuen maximalen Ortes über 10 |
| daten/Grenzen.json, daten/Lastbereiche.json | Einschliessungen insgesamt und je Präparation und Verfahren |
| daten/Folgeschritte.json | Eingriffe, Energie, Kontrollmodelle und Reichweite je Rasterwort |
| daten/Paarvergleich.json | Erforderliche Endenergie zweier Folgen nach einzelner mechanischer Entladung |
| Prueflauf.txt, SHA256SUMS | Protokoll und Dateiprüfsummen |

Die Intervallgrenzen sind ganze Zahlen in Einheiten von 10⁻⁷². Kennungen, Anzahlen und Zyklen sind direkt angegeben. M und Zeit bezeichnen die Änderungen der jeweiligen kinetischen Sektorenergie. Netto ist die Zunahme des Vorrats beim freien Folgekontakt mit Wärmeverlust. Bziel und Vziel gehören nur zur erzwungenen Variante. GewinnPaar und BankRest betreffen ausschliesslich die einzelne mechanische Entladung nach X. Die Zyklenzahl setzt stattdessen die vollständige paarweise Rückgewinnung voraus. Schaltungen zählt numerisch eindeutig geschaltete Paare. Der analytische Restfall ist in der Herleitung beschrieben.
