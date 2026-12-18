# X6 · Endlicher Impulsspeicher

**17. Dezember 2026 · CST-DUST · Anschluss an [#553](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/553) · P3 offen**

## Ergebnis

Ein Paar gegenläufiger Schwungräder kann die Impulsaufnahme von #553 lokal mit Energie versorgen. Jede angenommene Anforderung erhält die Energie von Vorrat, Arbeitsrotoren, Gegenrotoren, Kontaktfedern und Wärme zusammen. Der Annahmetest verhindert eine Überziehung bereits vor dem Spannen der Federn. Die Herleitung gilt für einen neuen, ideal gesteuerten Modellapparat.

**Ein Durchlauf gelingt, zwei ohne Entladung scheitern.** Bei 64 Einheiten Anfangsenergie und einer Einheit Mindestreserve passen alle 1 512 Dreierfolgen der Ereignisse 8, 9 und 10. Am höchsten belastet ist jeweils Kontakt 10. Für die stetigen Lastbereiche liegt die Spitze einschliesslich vorher entstandener Wärme unter 44,029. Auf derselben Bank würden schon zwei beliebig kombinierte vollständige Durchläufe über 132,51 Einheiten allein in den Impulsen binden. Das übersteigt selbst das Kontrollbudget von 128.

| Anfangsvorrat | Kontakte bis zur ersten Sperre bei identischer Wiederholung | Vollständige Zyklen mit Rückhub und Verlust |
|---|---|---|
| 32 | 0 in 1 296 Fällen, 2 in 216 Fällen | 0 |
| 64 | 3 in 1 296 Fällen, 5 in 216 Fällen | 2 305 bis 7 388 |
| 128 | 5 in allen 1 512 Fällen | 9 968 bis 31 609 |

Ein Zyklus besteht aus drei ursprünglichen Kontakten und drei neuen, gezielt entgegengesetzten Kontakten in umgekehrter Reihenfolge. Beim Entspannen wird jeweils 1/16 der Federenergie zu Wärme. Die Zyklenzahlen gelten für die identische Wiederholung je Rasterfall. Die Rechnung prüft den letzten vollständigen Zyklus und die erste Sperre des Folgezyklus. Bei idealer Rückgewinnung gelingt der Zyklus mit 64 oder 128 Einheiten beliebig oft. Die lokale Erzeugung der umgekehrten Pakete durch X6 selbst ist offen.

## Was kostet Energie?

Am Ende entfallen bei gleichen Trägheiten im Raster über 98,97 % der kinetischen Speicherenergie auf Material und Materialgegenrotor zusammen. Der Materialimpuls an 10 hat selbst bei wechselnder Zeitlast stets dasselbe Vorzeichen. Ein Teil der Energie ist schon beim ungestörten Ablauf erforderlich. Die Differenz zum ungestörten Ablauf und die Energie eines Differenzimpulses müssen deshalb getrennt ausgewiesen werden.

Der Versuch behandelt den unabänderlichen vergangenen Zustand als Information. Ein separater beweglicher Träger speichert den Impuls am laufenden Schnitt. Ein zurückgewiesener Kontakt verändert weder Vorrat noch Impulsträger. Wie das Gesamtsystem auf die Sperre reagiert, bleibt offen. Der Apparat liefert noch keine autonome Energiegleichung der X6-Felder und keine gemeinsame Messung von Masse, Eigenzeit und Arealradius.

## Nachrechnung

Das ZIP vollständig entpacken und im Ordner X6_Impulsspeicher unter CPython 3.12 ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Die Standardbibliothek und ein beschreibbarer temporärer Ordner genügen. Alle Rechnungen laufen lokal. Ohne `--with-base` wird der neue Teil vollständig gerechnet und die Integrität von #553 kontrolliert. Mit der Option werden die eingebetteten Vorstudien zusätzlich nachgerechnet. `--hash-only` prüft die äussere SHA-256-Liste. Protokolle ausserhalb des Paketordners speichern. Die Ausgabemöglichkeit `--generate` der einzelnen Skripte ist nur zum gezielten Neuerstellen der Datendateien vorgesehen.

| Datei | Zweck |
|---|---|
| Plan.json und Versuchsvorgabe.sha256 | Vor der Energieauswertung gewählte Versuchsparameter. Lokaler Hash ohne externes Zeitsiegel |
| Nachweis.md | Herleitung, Annahmen, analytische Schranken, Grenzen |
| eingang.py und vorstudie/ | Rekonstruktion der Eingänge aus #553 samt Kontrolle der ursprünglichen 2 184 Präfixsiegel |
| kern/speicher.py | Lokale Entscheidung, Bilanz und unveränderte Rückgabe bei Sperre |
| versuch.py | Raster, gesonderter Prozess, Wiederholung und Rückhub |
| band.py und kontinuum.py | Stetige Lastbereiche und Kombination zweier beliebiger Dreierfolgen |
| drehung.py und gradprobe.py | Mechanische Zeitentwicklung und rationale Gegenprobe zur Energiequelle |
| daten/Raster.json | Energie pro Präfix, Arbeitsvorzeichen, Federbedarf, Spitze und drei Varianten |
| daten/Wiederholung.json | Kontrast zum Nulllauf, Wärme, Bedarf und Reichweiten nach Wörtern |
| daten/Bilanzen.json | Zusammenfassung je Verfahren und über alle Verfahren |
| daten/Lastbereich.json und daten/Wortpaare.json | Einschliessungen, Defekte, Endimpulse und 56 × 56 Endenergien |
| Prueflauf.txt und SHA256SUMS | Protokoll der internen Nachrechnung und Dateiprüfsummen |

In den Daten stehen Intervallgrenzen als ganze Zahlen in Einheiten von 10⁻⁷². Zähler, Kennungen, Skalierungsfaktoren und Budgets sind direkt angegeben. In Wiederholung.json bedeutet der Schlüssel 0 verlustfrei und 1 den Verlust 1/16. Unter dem jeweiligen Budget steht das Paar [angenommene Einzelkontakte ohne Rückhub, vollständige Zyklen mit Rückhub]. R ist die Spitze des ersten Zyklus, D seine Verlustwärme. In Raster.json geben I05, I2 und K4 jeweils die höchste Beanspruchung bis zum aktuellen Kontakt unter der betreffenden Parameteränderung an. Sämtliche Energieangaben sind Modellgrössen.
