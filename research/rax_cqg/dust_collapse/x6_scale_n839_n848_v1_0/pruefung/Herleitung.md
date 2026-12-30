# Dreikontakt-Empfänger in einer Ordnung mit 208 Orten

## Ausgangslage und N839

[PR #687](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/687) liefert den unveränderten Kern und die Ausgangssperre [N833](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/pruefung/N833.md). [N813](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/pruefung/N813.md) findet bei gemeinsamer Verschiebung der sechs r dieselbe Antwort an jedem einzelnen X. [N823](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/N823.md) lässt unter 41 436 Zusatzfällen 2 232 Lösungen zu, alle beim selben Überlappungstyp. Die beiden Messwerte dort benötigen verschiedene Anschlüsse. Das belegt keine Trennung. Die [Algebra](Algebra.md) erweitert den Ausschluss für reine Zweikontakteingänge auf beliebige Breite bis Höhe zwei. Eine feste positive Gesamtreaktion schliesst nur unter den dort genannten Voraussetzungen periodische Wiederkehr aus. Ein einzelnes F liefert keinen Takt.

## N840 · Messgrösse und Ziel

Die Grundordnung besitzt zwei Stämme zu 99 Orten und neun X. Ein X hat genau einen direkten r-Elternort pro Stamm. Seine beiden Eltern definieren eine Matrixzelle. Die Randsummen sind drei. Die Zeilen und Spalten bezeichnen die drei Zweige je Stamm. Das Z wird maximal angefügt. Die drei ausgewählten X und beide C-Enden müssen seine fünf direkten Eltern sein. Die C-Enden werden zusammen mit dem Aufbau umbenannt.

Für jedes zugelassene stationäre System ist die Projektion π = (tZ,wZ) lokal. Der Prüfwert B ist eins genau dann, wenn der Schnitt der drei X-Elternmengen mindestens ein Element hat. B dient ausschliesslich der externen Validierung. Die Projektion ist bei fehlendem Gleichgewicht undefiniert. Die [Vorprobe](Pruefplan.md) ist Teil des Gesamtbestands und keine unabhängige Bestätigung.

## N841 und N842 · Vollständige Rechnung

[Algebra](Algebra.md) leitet die Spalten, die Reaktionen und die Eindeutigkeit her. [dreier.py](dreier.py) baut alle 280 zulässigen Ordnungen neu aus der identischen Stammvorlage auf. [Rationale Kontrolle](Kontrolle.md) und [Auswahlprüfung](Fachpruefung.md) nutzen eigene Zählverfahren. Die Kontaktwahl greift auf keine Lösungswerte zu. Die Eingänge werden extern bereitgestellt. Die Prüfung zeigt keine physikalische Verfügbarkeit beliebiger Masken.

In [dreier.json](dreier.json) steht unter matrices je Matrix ein Wort mit 84 Zeichen. Der Schlüssel enthält neun Zeilenwerte in Lesereihenfolge. Jede Zelle erzeugt so viele verschiedene X, wie ihr Eintrag angibt. Die Dreiermengen der neun Positionen stehen lexikographisch. Ein Strich bedeutet unanwendbar, 0 und 1 jeweils genau eine Lösung mit dieser Elternzahl, 2 zwei gemeinsame Eltern und keine Lösung. Für festes Stammprofil gibt es null mehrdeutige Eingaben. Verschiedene Eingaben können dieselbe Ausgabe haben. Die ganzzahligen Intervallgrenzen sind durch 10⁵² zu teilen.

## N843 · Beschluss

Der [eigene Beschluss](N843.md) nach dem Ergebnisabgleich geht den folgenden Untersuchungen voraus. Die Primärfrage ist auf dem gesamten zulässigen Bereich entschieden. Für alle anwendbaren Eingaben zusammen existiert kein vollständiger Leser.

## N844 · Lokale Rekonstruktion

[lesen.py](lesen.py) prüft eine feste Entscheidung allein aus den beiden lokalen Zahlen. Bei tZ < 3,3 und wZ > 0,055 ergibt sich Nein. Bei tZ > 3,3 und wZ < 0,055 ergibt sich Ja. Bei Gleichheit oder Widerspruch bleibt die Entscheidung offen. Die Schwellen sind nach N843 aus der Lücke gewählt. Sie sind keine Auswahlkriterien für Eingaben. Für Werte ausserhalb der geprüften Modellfamilie ist dies kein Gültigkeitstest.

## N845 · Fehlertoleranz und Informationsverlust

Ergänzende Intervallprüfung nach dem Beschluss, ohne Änderung des Primärversuchs. Alle sechs q erhalten dieselbe Abweichung bis ±10⁻⁵, alle sechs r eine zweite beliebige gemeinsame Abweichung bis ±10⁻⁵. Die Zweige bleiben gleich. Die Herleitung gilt mit ersetzten q,r und neu gelösten freien X. Der Vorzeichenwechsel von f ist jetzt auf den folgenden Intervallen für alle erlaubten Verschiebungen zugleich eingeschlossen. Die Eindeutigkeit folgt wie zuvor. Die dritte Klasse bleibt ausgeschlossen. Der erneute Graphentest prüft Lasten, Schutz, Zeit und Gewichte im ganzen Intervall.

| B | h | tZ nach aussen gerundet | wZ nach aussen gerundet |
|---|---|---|---|
| 0 | [0,012 / 0,015] | [2,9544 / 2,9555] | [0,06521 / 0,06527] |
| 1 | [0,031 / 0,034] | [3,6158 / 3,6174] | [0,04633 / 0,04642] |

Die Eckpunkte in [lesen.json](lesen.json) erlauben zugleich additive Ablesefehler bis ±0,30 bei der Uhr und ±0,008 beim Gewicht. Beide Schwellen werden selbst im ungünstigsten Fall strikt eingehalten. Das ist eine hinreichende Schranke. Beliebige zweigabhängige Präparationsfehler oder statistische Rauschmodelle sind damit nicht geprüft.

Im Nein-Fall erscheinen die sortierten paarweisen Schnittgrössen (0,0,2) und (0,1,1). Beispielsweise liefern AA, AA, BB und AA, AB, BB in der Vorprobenmatrix denselben Wert. Im Ja-Fall ist das Muster (1,1,2). Auch dort bleibt unbestimmt, welches Paar zwei Eltern teilt. Die Ausgabe trägt im festen Modell höchstens ein Bit über die Eingabe. Die 16 fehlenden Gleichgewichte tragen keine lokale Zahl. Die Abdeckung beträgt 232/232 für Nein und 48/64 für Ja. Diese Zählung ist keine Erfolgswahrscheinlichkeit.

## N846 bis N848 · Reichweite

[Auswahl, Weitergabe und Bilanz](Dynamik.md) prüft die zusätzlichen Voraussetzungen. Ein Skalentest müsste auf mindestens zwei vorab festgelegten Grössen dieselbe lokal herstellbare Auswahl, dieselbe Kalibrierung, die Rückwirkung auf sämtliche Träger und eine definierte Weitergabe unter Wachstum sichern. Abdeckung und Fehlertoleranz wären je Klasse und Grösse getrennt zu testen. Die 72 Umbenennungen ändern keine Grösse. Es gibt hier keinen Nachweis von Rekursion, Fraktalität, Schwingung oder Experiment.

[CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) belässt den physikalischen Modellschluss auf HOLD. Der Kontrast in Variante II bei vorgegebenem Λ = 0 liefert weder eine Staubdynamik noch eine Kontinuumsgrenze. N773, N803, N813, N823 und N833 bleiben STOP. Alle früheren Sperren und P3 HOLD bleiben bestehen.
