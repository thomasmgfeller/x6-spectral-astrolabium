# X6 Causal Lab · NS21–NS30

[Mehrkanalprüfung öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns21-30/index.html) · [Rauschmodelle vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns21-30/index.html#signal) · [Prüfergebnisse](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns21-30/index.html#studie) · [Vorab veröffentlichte Methoden](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/90edffbd01924997f77d759a2379babd50dadd0b)

**28. Dezember 2026 · Forschungswerkzeug · P3 HOLD**

Ein unabhängiger Abgriff vor der Leitung kann im simulierten Aufbau Sensorfehler von Leitungsfehlern unterscheiden. Ist der Abgriff unbemerkt zu schwach, kann er eine falsche Eindeutigkeit erzeugen. Das neue adaptive Rauschmodell erfüllt nur **zwei der sechs** vorher festgelegten Kriterien. Der Vergleich bleibt als Experiment zugänglich. NS20 wird nicht ersetzt.

## Am Tablet ausprobieren

1. **Mehrkanal** öffnen. Im Beispiel *Sensor* erklärt ohne Abgriff sowohl der Sensor als auch die Leitung die Primärspur. Mit Abgriff bleibt der Sensor als einziger Modellkandidat.
2. **Demo · zu schwacher Abgriff** wählen. Der eingebaute Fehler sitzt weiter im Sensor. Nur die eingespeiste Änderung am Abgriff ist auf ein Achtel abgeschwächt. Das Modell erhält absichtlich eine falsche Kalibrierbestätigung und ordnet den Fehler der Leitung zu. Die Oberfläche und der JSON-Bericht kennzeichnen dieses Gegenbeispiel.
3. **Rauschen** öffnen. Beim Beispiel *Rauschwechsel* stoppt NS20 bei Index 639. Der adaptive Versuch pausiert von 543 bis einschliesslich 702 und verwendet ab 703 eine neue Schätzung. Während der Pause wird keine Aussage über mögliche Ereignisse getroffen.
4. **Prüfergebnisse** öffnen und die Streuung ×1,8 wählen. Die Fehlalarmzahl sinkt, zugleich gehen viele Treffer verloren. Alle Rauschtypen und beide Signalformen lassen sich einzeln vergleichen.

Die Demonstrationen dienen nur zur Veranschaulichung. Die beiden Versuche sind getrennt. Für die Einzelspur sucht ein statistisches Modell nach Meldungen. Die Mehrkanalprüfung erwartet einen vorab gewählten Ort in der Zeitreihe und beurteilt ihn mit eigenen Referenzprüfungen. Sie setzt keine adaptive Schätzung ein. Ein Zeitpunkt, der erst aus derselben Spur ausgewählt wird, ist keine unabhängige Bestätigung. Das Labor übernimmt ihn deshalb nicht automatisch.

## Was wurde durchgeführt?

| Schritt | Vorgehen | Befund |
|---|---|---|
| NS21 | [Ausgangsmodell und Referenz](ADAPTIVE.md) | Feste Mittellage beibehalten. Abhängigkeit und Streuung dürfen sich ändern. |
| NS22 | [Vorwärts laufender Detektor](adaptive.js) | Impulse und leise Pegel auf Vorhersagefehlern prüfen. Bei instabilem Modell aussetzen, erst nach neuer Schätzung fortsetzen. |
| NS23 | [Entwicklungsprüfungen](test_adaptive.js) | Präfixe, Vorzeichen, Rückwirkung eines Impulses und Grenzen der Anpassung geprüft. |
| NS24 | [Testplan](BLIND.md) und [Prüfsummen](freeze.json) | Programm, verdeckter Startwert, synthetischer Korpus, Vergleich und Entscheidung vor der Wertung festgelegt. |
| NS25 | [11 264 verdeckte synthetische Reihen je Verfahren](blind.json) | Keine allgemeine Empfehlung für die adaptive Variante. |
| NS26 | [Synchronisierte Messkanäle](CHANNELS.md) | Eine gemeinsame Zeitspalte, Primärspur, zweiter Sensor und bis zu drei weitere Kanäle. |
| NS27 | [Vorhersagen je Fehlerstelle](channels.js) | Zusätzliche unabhängige Beobachtung vor der Leitung. Unklare Vergleiche werden als unbekannt behandelt. |
| NS28 | [Erschöpfende Logikprüfung](test_channels.js) | Alle 243 Kombinationen aus fünf dreistufigen Beobachtungen gegen eine eigene Wahrheitstabelle geprüft. |
| NS29 | [2 240 simulierte Aufzeichnungen](interventions.json) und [22 reale Blöcke](applicability.json) | Mehrkanaleffekt nur im Modell getestet. Reale Erkennungsleistung bleibt offen. |
| NS30 | [Browserlabor](index.html), [Berichte](report.js), [Nachprüfung](verify.py) | Lokale Bedienung, CSV-Beispiele, wiederholbare JSON-Berichte und Anzeige der gescheiterten Kriterien. |

Das Werkzeug führt eine statistische Auswertung und eine symbolische Prüfung expliziter Messannahmen aus. Die [Sprachkomponente und die Brückeneingriffe](../README.md) der ersten Serie sind weiterhin separat verfügbar. Für NS21–NS30 wurde kein neuronales Netz neu trainiert. Aus den Kanalwerten wird keine unbekannte Kausalstruktur gelernt.

## NS25 · Die adaptive Variante verfehlt das Gesamtziel

Der [vorab festgehaltene Prüfplan](PROTOCOL.md) trennt Methodenentwicklung und Testdatenerzeugung zwischen Agenten desselben Projekts. Die Trennung war organisatorisch, ohne technische Zugriffssperre. Es gab keine externe Blindstudie. Der erste Commit des Arbeitszweigs enthält die Algorithmen, die Prüfschlüssel und das Versuchsdesign. Die zweite Revision veröffentlicht auch den Startwert und die negativen Resultate. Die ursprünglichen Grenzwerte blieben erhalten.

| Kriterium | Vorgabe | Beobachtet | Erfüllt |
|---|---:|---:|---|
| Höchste Zahl der Nullreihen mit Fehlalarm je Rauschtyp | ≤ 12 / 256 | 30 / 256 | Nein |
| Geringste Abdeckung unter stabilen Bedingungen | ≥ 90 % | 96,33 % | Ja |
| Grösster Verlust nutzbarer Doppeltreffer bei stabilem Rauschen | ≤ 8 | 9 | Nein |
| Geringste späte Abdeckung bei Wechsel | ≥ 70 % | 52,08 % | Nein |
| Nullreihen mit Fehlalarm über drei Wechseltypen | ≤ 235 | 22 | Ja |
| Zusätzliche nutzbare Doppeltreffer bei Wechsel | ≥ 64 | 42 | Nein |

Zugrunde liegen 11 Rauschtypen mit je 256 Gruppen und vier gepaarten Varianten. Die beiden Programme sehen dieselben 11 264 Reihen. Die Paarung bedeutet, dass die vier Varianten innerhalb einer Gruppe keine unabhängigen Beobachtungen sind. Ein Doppeltreffer erfordert beide Eingriffe mit richtiger Art, Richtung und Zeitlage sowie ausbleibende Entsprechung in den jeweiligen Kontrollvarianten. Die Zusatzbedingung *nutzbar* schliesst eine später vollständig gestoppte Mischreihe aus. Eine vorübergehende Pause entwertet nur ihre betroffenen Werte. Eine vollständige Enthaltung zählt als fehlende Abdeckung. Fehlalarme vor einem Stopp bleiben in der Hauptwertung.

| Wechsel · je 256 Gruppen | Fehlalarm NS20 → adaptiv | Beide erkannt NS20 → adaptiv | Beide ohne Stopp NS20 → adaptiv |
|---|---:|---:|---:|
| Sprung der Korrelation | 134 → 11 | 56 → 80 | 0 → 80 |
| Drift der Korrelation | 100 → 4 | 166 → 126 | 0 → 126 |
| Anstieg der Streuung ×1,8 | 236 → 7 | 203 → 39 | 203 → 39 |
| Zusammen | **470 → 22** | **425 → 245** | **203 → 245** |

**Die Schlussfolgerung hängt von der Wertung eines Stopps ab.** Zählt man alle korrekt erkannten Doppelereignisse vor einem Stopp, verliert der Kandidat 180 Treffer. Zählt man nur Treffer in nicht vollständig gestoppten Mischreihen, gewinnt er 42. Bei grösserer Streuung verliert er in beiden Zählungen 164 Treffer. Die geringere Fehlalarmzahl allein rechtfertigt daher keinen Wechsel. Im Student-t-Versuch mit fünf Freiheitsgraden traten 30 Fehlalarmreihen bei 193 zugelassenen von 256 Referenzen auf. Beim periodischen Beispiel lehnten beide Verfahren sämtliche Referenzen ab. Weitere Kennzahlen, die paarweisen Differenzen und alle Nenner stehen in [blind.json](blind.json).

## NS29 · Was der zusätzliche Messkanal beiträgt

Der [zweite Generator](interventions.js) berechnet die Signale aus gerichteten Übertragungswegen. Die Eingriffe verändern jeweils Quelle, Messort, Sensor, Leitung oder Wandler. Dabei wird keine Ausgabe des zu prüfenden Algorithmus verwendet. Die Messanordnung ist im Voraus bekannt. Ein Treffer belegt die Konsistenz im angenommenen Modell. Der Test kann keine reale Fehlerursache bestätigen.

| Bedingung · je 320 Versuche | Richtiger Einzelkandidat | Falscher Einzelkandidat | Offen | Widerspruch | Enthaltung |
|---|---:|---:|---:|---:|---:|
| Vollständiger Aufbau | 313 | 0 | 4 | 0 | 3 |
| Ohne Abgriff | 189 | 0 | 128 | 0 | 3 |
| Kalibrierung unbestätigt | 0 | 0 | 0 | 0 | 320 |
| Zweiter Sensor zwölf Schritte zu spät | 281 | 0 | 36 | 0 | 3 |
| Abgriff unbemerkt auf ein Achtel abgeschwächt | 138 | 56 | 8 | 115 | 3 |
| Zusätzliche gemeinsame Störung | 0 | 1 | 0 | 316 | 3 |
| Reines Rauschen | 0 | 0 | 0 | 0 | 320 |

Bei 128 simulierten Sensor- oder Leitungsfehlern gab es ohne Abgriff **keine** eindeutige richtige Trennung. Mit korrekt erfasstem Abgriff waren 123 von 128 Zuordnungen richtig und eindeutig. Bei abgeschwächtem Abgriff betrafen 55 der 56 falschen Einzelkandidaten einen simulierten Sensorfehler. Der Rest entfiel auf eine Änderung am Messort. Für die gemeinsame Störung wird nur die Übereinstimmung mit dem ursprünglichen Eingriff gezählt. Eine einzelne vollständige Erklärung fehlt dort konstruktionsbedingt. Die sieben Varianten sind gepaart. Sie dürfen nicht als unabhängige Belege zusammengezählt werden.

**Reale Daten.** Beide Modelle lehnen die ersten 4 096 Werte aller 20 Lagerblöcke und beider Hanford-Blöcke als Referenz ab. Das adaptive Verfahren benutzt hier dieselbe Eingangskontrolle wie NS20. Eine nachträgliche Anpassung findet daher gar nicht statt. Die Daten liefern keine synchronen Zusatzkanäle im beschriebenen Aufbau. Wir haben die reale Wirksamkeitsprüfung an dieser Stelle abgebrochen. Die Messungen bleiben an ihren bisherigen Speicherorten. [Quellen und Nutzungsbedingungen](../ns11-20/ARCHIVE.md)

## Eigene Daten und Reproduktion

Für die Mehrkanalprüfung bietet die Seite eine CSV-Vorlage zum Herunterladen. Die ersten drei Spalten `time,raw,twin` sind zwingend. Dazu kommen optional `source,blank,tap`. Vor der Auswertung müssen Laufzeit, Polung, Zeitbasis und Nachweisgrenzen unabhängig überprüft sein. Eine nicht bestätigte Kalibrierung führt zur Enthaltung. Die Messwerte und die ausgewählten Optionen bleiben im Browser. JSON-Berichte enthalten den vollständigen Eingabetext. Bei Weitergabe kann dieser sensible Messdaten offenlegen.

Im vollständigen Repository mit Python 3.12 und Node.js 24 ausführen. Die deterministische Nachrechnung benötigt keine externen Dienste oder Zusatzpakete. Für den zweiten Befehl Python Playwright mit Chromium verwenden. Ein vorhandener Browser lässt sich über `CHROMIUM` auswählen.

```sh
cd app/causal-lab/ns21-30
python3 -IBS verify.py
python3 -B test_browser.py
```

Ein gespeicherter Bericht lässt sich im selben Ordner mit `node report.js DATEI.json` wiederholen. Die Prüfung bestätigt rechnerische Konsistenz mit dieser Programmversion. Sie kann weder die Herkunft der Eingabe noch die Kalibrierung bestätigen. Abweichende Gleitkommarechnungen anderer Laufzeiten können die strikte Reproduktion scheitern lassen. [SHA256SUMS](SHA256SUMS) deckt die Dateien dieses Ordners ausser der Prüfliste selbst ab. Der reproduzierte negative Testentscheid ist ein gültiges Ergebnis.

**Nächster sinnvoller Versuch.** Vor einer realen Zuordnung zuerst die Empfindlichkeit des Abgriffs mit unabhängigen Referenzsignalen unter verschiedenen Betriebszuständen bestimmen. Anschliessend eine synchron erfasste, verdeckt beschriftete Messserie mit unveränderten Regeln auswerten. Für die adaptive Methode ist besonders zu prüfen, wie viel der scheinbaren Verbesserung auf unbewertete Zeitfenster und eine erhöhte Impulsschwelle zurückgeht.
