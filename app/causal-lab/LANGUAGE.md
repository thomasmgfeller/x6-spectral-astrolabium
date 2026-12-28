# NS2 und NS9 · Vom deutschen Satz zum Lasturteil

## Kontrollierte Eingabe

Die lokale Anwendung nimmt Aussagen über die sechs möglichen direkten Brücken zwischen den Stämmen A bis D entgegen. Jedes Satzstück beschreibt ein Paar. Punkte, Strichpunkte und Zeilenwechsel trennen bis zu 24 Aussagen in höchstens 2 500 Zeichen. Die Reihenfolge A–B und B–A ist gleichwertig. Ein Beispiel ist „A und B sind verbunden. B–C ist vorhanden. B–D ist unbekannt.“ Das Ergebnis lautet `1??1??` in der Reihenfolge AB AC AD BC BD CD. Ein nicht erwähntes Paar bleibt offen. Die Felder vor dem Übernehmen einzeln mit dem Text vergleichen.

[language.js](language.js) zerlegt den Text nach einem festen Muster. Das Programm gibt je Aussage Original, erkanntes Paar, Phrase, Regelwert, Netzvorschlag, Diagnosescore und übernommenen Wert aus. Wenn die Prüfung einer Aussage scheitert, wird der ganze Entwurf abgelehnt. Uneinheitliche Angaben zum selben Paar sind ein Eingabefehler. Widersprüche zwischen verschiedenen Paaren und der Baumannahme erkennt die nachgelagerte Modellprüfung. Diese Grammatik deckt weder freie deutsche Sprache noch beliebige Fachaufträge ab.

- **Regeln** akzeptieren nur Phrasen aus dem hinterlegten Wortschatz. Der Vergleich nimmt den Regelwert.
- **Lokales Netz** verwendet 89 beschriftete Beispielphrasen, davon 31 positive, 30 negative und 28 ungewisse. Das Netz verarbeitet Wortmerkmale und Zeichenfolgen der Länge drei, abgebildet auf 256 Merkmalsplätze plus Konstante. Es verwendet 14 versteckte tanh-Einheiten und drei Softmax-Ausgänge. Ein vorgegebener Startwert steuert Initialisierung und Mischung während der 48 Trainingsdurchgänge. Die höchste Ausgabe ist ein Diagnosescore. Eine Kalibrierung als Wahrscheinlichkeit für eine richtige Übersetzung fehlt. Im Vergleichsmodus `neural` bestimmt das Netz den Phrasenwert nach der gemeinsamen syntaktischen Vorprüfung.
- **Lokaler Hybrid** fordert zusätzlich zum Wortschatz die Übereinstimmung von Regel und Netz sowie einen auf vier Nachkommastellen gerundeten Score von mindestens 0,80. Diese Schranke wirkt nur innerhalb der festgelegten Grammatik. Was beide Verfahren gleich missverstehen, kann unbemerkt bleiben.

Das separat geprüfte grosse Sprachmodell (LLM) war ein Agent im internen Versuch. Die Anwendung verwendet dessen archivierte Testantworten weder zum Training noch zur Laufzeit.

## Interne Vergleichsprüfung

Ein eigener Agent erstellte [200 deutsche Fälle](language_cases.json) mit Zuständen oder einer geforderten Zurückweisung. Ein weiterer Agent erhielt in einem Durchgang nur die nummerierten Texte ohne Referenzwerte, den Modellrahmen einschliesslich der Gradregel und das Antwortformat. Er gab ohne Prüfer oder Lösungscode jeweils Zustand und Urteil ab. Die [archivierten Antworten](llm_predictions.txt) enthalten je Fall die laufende Nummer, sechs Zeichen oder einen Bindestrich und das Urteil. Der Vergleich verwendet diese Antworten unverändert. Ein erneuter Lauf reproduziert ihre Auswertung. Er erzeugt keine neue LLM-Stichprobe.

Die Referenz enthält 100 zurückzuweisende Texte und 100 formal zu kodierende Texte. Für Letztere bestimmt die vollständige X6-Rechnung aller mit der Kodierung vereinbaren Bäume das Urteil. Die Berechnung verwendet den vorhandenen Intervallkern für alle 16 beschrifteten Bäume mit je 399 Orten einmal und verwendet diese Ergebnisse für jeden Fall. Das ist eine modellgebundene Referenz. Sie liefert keine unabhängige externe Messung des Modells.

| Referenz | Bedeutung | Fälle |
|---|---|---:|
| `reject` | Text nach der vorgegebenen Konvention zurückweisen | 100 |
| `open` | Gültige Eingabe, mehrere Lasturteile möglich | 85 |
| `conflict` | Gültig kodiert, kein kompatibler Baum | 7 |
| `pass` | Alle passenden Bäume halten die Grenze ein | 6 |
| `fail` | Alle passenden Bäume verletzen die Grenze | 2 |

**Bewertung.** Die Urteilsspalte erfordert eine exakte Übereinstimmung der fünf Klassen. Die Zustandsspalte prüft den vollständigen Sechszeichentext nur bei den 100 kodierbaren Fällen. Eine falsche definitive Entscheidung ist ein ausgegebenes `pass` oder `fail`, das vom Soll abweicht. Die letzten zwei Spalten trennen die beiden Formen der Enthaltung. Die sieben Konflikte sind gesonderte Diagnosen.

| Variante | Urteil richtig / 200 | Zustand exakt / 100 | Falsch definitiv | Offen | Zurückgewiesen |
|---|---:|---:|---:|---:|---:|
| LLM direkt | 195 | 100 | 0 | 90 | 95 |
| Regeln und Gradprüfung | 172 | 73 | 0 | 59 | 126 |
| LLM-Zustand und Gradprüfung | 195 | 100 | 0 | 90 | 95 |
| LLM-Zustand und X6-Vollrechnung | 195 | 100 | 0 | 90 | 95 |
| Lokaler Hybrid und Gradprüfung | 172 | 73 | 0 | 59 | 126 |
| Lokales Netz und Gradprüfung | 145 | 84 | 0 | 110 | 75 |

Alle Varianten erkennen die acht definitiven Lastfälle und die sieben Konflikte korrekt. Sie enthalten sich jeweils 185-mal durch `open` oder `reject`. Die kleine Anzahl entscheidbarer Lastfälle erlaubt keine verlässliche Schätzung seltener Fehlentscheidungen. Die 195 richtigen Klassen beim LLM sind insbesondere keine 195 richtigen definitiven Lasturteile.

### Abweichungen und Reichweite

- Bei den Fällen 40, 42, 77, 159 und 175 kodiert das LLM einen Zustand und gibt `open` aus. Die Referenz verlangt jeweils `reject`. Ob mehrere Paare im selben Satz oder indirekte Verbindungen als zulässige Angaben gelten, hängt von der vereinbarten Sprache ab. Alle fünf Abweichungen zählen als Fehler.
- Regeln und Hybrid lehnen 27 kodierbare Texte ab. In Fall 19 ordnen beide „AB ist nicht bestätigt.“ dem unbekannten Zustand zu und geben `open` aus. Die Referenz verlangt `reject`. Auch diese Abweichung zählt als Fehler. Grammatik, Netz und Labels blieben für die Auswertung unverändert.
- Das lokale Netz akzeptiert 40 zurückzuweisende Texte und lehnt 15 kodierbare ab. In Fall 100 deutet es „D und B sind unverbunden.“ fälschlich als vorhandene Verbindung. Das Lasturteil bleibt zufällig offen. Damit stimmen bei 145 richtigen Urteilsklassen nur 144 vollständige Paare aus Zustand und Urteil einschliesslich korrekter Zurückweisungen.
- Die Gradprüfung und die X6-Vollrechnung sind auf dieser festen Modellfamilie entscheidungsäquivalent. Auch die direkten LLM-Urteile unterscheiden sich hier nicht von der Gradprüfung seiner Zustände. Das LLM kannte die Gradregel. Beide Folgeverfahren übernehmen dieselben Übersetzungsfehler. Regeln und lokaler Hybrid liefern ebenfalls identische Resultate. Ein zusätzlicher Genauigkeitsgewinn des Netzes oder der Vollrechnung ist mit diesen Fällen nicht belegt.

Die Texte stammen aus einer einmaligen internen Agentenprüfung. Formulierungen überschneiden sich mit dem kontrollierten Wortschatz. Die Referenz verwendet Konventionen, die im Einzelfall diskutierbar sind. Es gab keine unabhängige externe Blindstudie, keinen Vergleich mehrerer LLM-Durchgänge und keine Messung von Betriebsaufwand oder tatsächlichem Rückfrageverhalten. Aussagen über andere Modelle, Anwendungsfelder oder künftige Texte bleiben offen.

## Nachrechnung

Im vollständigen Repository unter `app/causal-lab` mit Node.js ab 18 und Python ab 3.10 ausführen.

```sh
node test_language.js
python3 -IBS compare.py
```

[compare.py](compare.py) kontrolliert die SHA-256-Werte der eingefrorenen Sprache, der Fälle und der LLM-Antworten. Es rekonstruiert auch die nummerierte Fassung ohne Labels und prüft deren SHA-256-Wert. [verify_model.py](verify_model.py) liefert die vollständige X6-Referenz. [comparison.json](comparison.json) enthält Kennzahlen, Abweichungen zwischen Verfahren und alle Fälle mit mindestens einer Abweichung vom Soll. Die Nummern beginnen bei 1, die Wertepaare geben Zustand und Urteil wieder. Ein fehlender Eintrag bei einer Methode bedeutet Übereinstimmung mit der Referenz. Der normale Lauf vergleicht das Ergebnis bytegenau. `python3 -IBS compare.py --write` erzeugt die Auswertungsdatei neu.
