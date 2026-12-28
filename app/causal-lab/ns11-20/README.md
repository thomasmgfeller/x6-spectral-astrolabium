# X6 Causal Lab · NS11–NS20

[Messreihe öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns11-20/index.html) · [Messarchiv nachrechnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns11-20/index.html#archiv) · [Ergebnisse](https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/causal-lab/ns11-20/index.html#bilanz) · [NS1–NS10](../README.md)

**Stand 28. Dezember 2026 · Explorative Sichtung · P3 HOLD**

Was hilft nach einer auffälligen Messung weiter? Das Labor verbindet eine statistische Suche nach Impulsen und schwachen Pegeländerungen mit einer symbolischen Auswahl von Gegenproben. Es kann ausdrücklich auf eine Auswertung verzichten. Das wichtigste Ergebnis ist eine Einsatzgrenze. Bei allen 22 realen Messblöcken scheitern beide allgemeinen Verfahren bereits an den Referenzen. Für diese Aufnahmen gibt es deshalb keine belastbare Aussage über Treffer oder Fehlalarme.

Die neue Strecke verwendet ein statistisch geschätztes AR(1)-Modell und festgelegte logische Regeln. Die Sprachkomponente und der Interventionsversuch aus NS1–NS10 bleiben separat zugänglich. Die neuen Daten trainieren kein neuronales Netz. Die symbolischen Annahmen wurden weder aus einer Einzelspur gelernt noch an diesen Aufnahmen kausal bestätigt.

## Einstieg am Tablet

1. **Messreihe** öffnen. Im Startbeispiel treffen zwei laute Impulse bei Index 640 und 1350 auf dasselbe Rauschen wie im Beispiel ohne Signal. Der künstliche leise Pegelsprung beginnt bei 850 und endet bei 1041. Seine erste Meldung kommt erst bei 925. Die vier Beispiele dienen der Veranschaulichung und bleiben ausserhalb der Wertung.
2. **Pegel ↑** wählen. Im Prüfplan die Frage nach dem zweiten Sensor mit Nein, die nach der ursprünglichen Rohspur mit Ja beantworten. Sensor und Leitung bleiben übrig. Die Zusatzkanäle sind im Beispiel fiktiv. Bei echten Untersuchungen unbekannte Beobachtungen als *Nicht auswertbar* markieren.
3. **Eigene Messreihe** wählen, einen stabilen Anfangsabschnitt vorgeben und Text oder Datei einlesen. Zulässig sind bis zu 8 MiB, höchstens 100 000 äquidistante Werte, mindestens 512 Referenzwerte und 128 weitere Werte. Zeitspalten müssen numerisch sein. Eine Einzelspalte setzt regelmässige Abtastung voraus. Bei zweispaltigen Dateien stehen zuerst Zeit, dann Wert. [Formatregeln](../io.js)
4. **Bericht speichern** erzeugt eine JSON-Datei mit der vollständigen Texteingabe, der gewählten Meldung samt Antworten und dem Ergebnis. Bei einer neuen Eingabe oder einem Wechsel der Meldung werden bisherige Antworten verworfen. Die Datei kann vertrauliche Daten enthalten. Das Labor sendet die Eingaben an keinen Server. Es speichert sie auch nicht in einem Browser-Datenspeicher.
5. **Archiv** lädt veröffentlichte Kennzahlen. *Originalspur nachrechnen* lädt die gewählte öffentliche Hanford-Datei, prüft SHA-256 und berechnet die sieben Maxima im Browser neu. Für diese Kontrolle ist HTTPS oder localhost erforderlich.

## Zehn Schritte und Entscheidungen

| Schritt | Durchführung | Befund oder Entscheidung |
|---|---|---|
| NS11 | [Bestandsaufnahme und feste Auswahl](ARCHIVE.md) | 20 Lager, zwei Hanford-Fenster, je 16 384 Werte. Frühere Befunde bekannt. Keine externe Verblindung. |
| NS12 | [Referenzmodell](AR.md) | Zeitliche Abhängigkeit bis zur festgelegten Grenze modellieren, Restabhängigkeit und Instabilität prüfen. |
| NS13 | [Detektor](ar.js) | Impulse und schwache Lageänderungen auf den Vorhersagefehlern suchen. Laufzeitstopp getrennt von Referenzablehnung. |
| NS14 | [Anwendbarkeit auf das Archiv](archive.json) | 0 von 22 zugelassen. Auswertung der allgemeinen Erkennungsleistung hier abgebrochen. |
| NS15 | [Gezielter Spektralvergleich](ARCHIVE.md) | An zwei bekannten Zeitpunkten liegt das 235-Hz-Maximum 14,75 % bzw. 4,96 % über dem jeweils stärksten zeitversetzten Vergleich. Unabhängige JavaScript-Nachrechnung der Python-Auswertung. |
| NS16 | [Modell für Gegenproben](PLAN.md) | Sieben mögliche Erklärungen, fünf kontrollierte Vergleiche, sechs unterscheidbare Antwortmuster. |
| NS17 | [Planung](planner.js) | Ohne Vorwissen beginnt der billigste Plan für den ungünstigsten Fall beim zweiten Sensor. Höchstens drei Fragen und sieben angenommene Aufwandspunkte bis zur trennbaren Gruppe. |
| NS18 | [Erschöpfende Gegenprüfung](test_planner.js) | Je Meldungsart 1 024 Antwortzustände. Keine einzelne feste Reihenfolge ist für alle Ausgangslagen optimal. Ein fehlerhafter Vergleich kann zu falscher Eindeutigkeit führen. |
| NS19 | [Erster Versuch](synthetic.json) und [zweiter Versuch](STRESS.md) | Je 11 264 synthetische Reihen. Starke positive Korrelation erschwert die Erkennung leiser Signale. Geändertes Rauschen kann vor einem Stopp Fehlalarme auslösen. |
| NS20 | [Lokales Werkzeug](index.html), [Wiederholung](replay.js) und [Browsertest](test_browser.py) | Analyse, Gegenprobe und exportierbarer Bericht. Der Prüfplan ist bei Ablehnung oder Stopp gesperrt. |

Die Lagerdaten stammen aus dem Paderborner Bearing DataCenter, die beiden H1-Testsignale aus GWOSC. Die gesonderte Spektralprüfung benutzt die bekannten Zeitpunkte und die Frequenz. Alle vier Sekunden beider H1-Aufnahmen tragen die Hardware-Markierung. Die Vergleichsfenster sind damit keine gesichert ungestörten Kontrollen. [Herkunft, Lizenzen und Grenzen](ARCHIVE.md)

## NS19 · Erster gepaarter Versuch

Eine Gruppe besteht aus denselben 512 Referenzwerten und 1 024 nachfolgenden Rauschwerten in vier Varianten. Die Varianten sind unverändertes Rauschen, ein Impuls von ±8 marginalen Standardabweichungen, ein Pegelsprung um ±0,8 über 192 Werte sowie die Überlagerung beider Änderungen. Die Vorzeichen wechseln unabhängig voneinander nach einem festen Muster. Die Einheit rotiert zwischen 10⁻⁸, 1 und 10⁴. Bei der Überlagerung liegt der Impuls innerhalb des Pegelsprungs. Die 256 Gruppen pro Rauschmodell sind konstruiert. Die 11 264 Varianten sind keine unabhängigen Stichproben.

Eine Impulsmeldung muss bei exakt dem eingesetzten Index beginnen und das richtige Vorzeichen haben. Beim Pegelsprung muss die erste Meldung der betreffenden Gruppe von Ausschlägen im eingesetzten Intervall liegen und dieselbe Richtung anzeigen. Der entsprechende Treffer darf in der gepaarten Kontrolle nicht vorkommen. Die Kontrolle ist für Einzeltests die unveränderte Folge und für jede Komponente der Mischung die jeweils andere Einzeländerung. **Beide** erfordert zwei solche Treffer in derselben Mischung. Die Verzögerung des Pegels ist der Median über die erkannten Einzelfälle in Abtastschritten. Die Fehlalarmspalte zählt Nullreihen mit mindestens einer Meldung, einschliesslich Meldungen vor einem Stopp. Ergebnisse beziehen sich auf zugelassene Referenzen, die Spalte Stopp auf die unveränderte Variante. Ein Strich bedeutet fehlender Nenner.

| Rauschen | Zugelassen / 256 | Fehlalarm | Impuls | Pegel | Beide | Verzögerung | Stopp |
|---|---:|---:|---:|---:|---:|---:|---:|
| φ = 0 | 251 | 1 | 250 | 251 | 245 | 34 | 0 |
| φ = 0,3 | 253 | 1 | 251 | 250 | 245 | 62 | 0 |
| φ = -0,3 | 255 | 2 | 254 | 254 | 247 | 20 | 0 |
| φ = 0,7 | 253 | 1 | 253 | 98 | 95 | 119,5 | 0 |
| φ = -0,7 | 251 | 1 | 251 | 251 | 251 | 12 | 0 |
| φ = 0,9 | 160 | 12 | 160 | 22 | 22 | 107 | 0 |
| φ = -0,9 | 138 | 0 | 138 | 138 | 137 | 7 | 0 |
| φ = 0,97 | 0 | – | – | – | – | – | – |
| φ von 0 auf 0,7 | 252 | 114 | 3 | 5 | 1 | 24 | 252 |
| Schwingung | 0 | – | – | – | – | – | – |
| Laplace | 243 | 67 | 239 | 243 | 234 | 37 | 0 |

### Was der Vergleich mit NS1–NS10 trägt

[Die vollständigen Zahlen](synthetic.json) trennen den alten Detektor ohne Referenzprüfung als Stresstest (`raw`), die bisherige Version mit Prüfung (`v1`), das neue Modell (`candidate`) und die Schnittmenge der zugelassenen Referenzen (`strictPair`). Bei unabhängigen Normalreihen akzeptieren beide Verfahren dieselben 249 Referenzen in der Schnittmenge. Die alte Version meldet dort in 29 Nullreihen eine Auffälligkeit, die neue in einer. Die alte Version prüft auch Streuungsänderungen, die neue nur Impulse und Pegel. Bei φ = 0,3 gibt es in diesem Versuch keine gemeinsam zugelassenen Reihen. Die Zahlen belegen keinen generellen Vorrang. Der längere Referenzabschnitt und die Prüfstrecke unterscheiden sich von den früheren Beispielen.

Die grösste praktische Schwäche zeigt der Wechsel des Rauschprozesses. 114 der 252 zugelassenen Nullreihen lieferten einen Fehlalarm vor dem Stopp. Eine nachträgliche Sperre der Planung macht einen bereits gesehenen Alarm nicht ungeschehen. Auch bei Laplace-Rauschen traten viele Fehlalarme auf. Zusätzliche Hinweise auf stark positive Abhängigkeit und grosse Ausreisser wurden **nach** dem ersten Versuch formuliert und separat mit 4 608 neuen Nullreihen geprüft. Sie ändern die ursprünglichen Ergebnisse nicht. [Warnlogik und Zusatzprüfung](AR.md)

Das [Auswertungsprogramm](evaluation.js) und der AR-Detektor wurden für diesen Vergleich vorab lokal fixiert. Die Hashes stehen im Ergebnis. Es gab keine externe Präregistrierung. Eine Kontrolle der Startpositionen ergab nur 10 bis 12 verschiedene Anfänge je Zeile, weil die ersten Zahlen der benachbarten Xorshift-Startwerte nahe beieinander lagen. Die [nachträgliche Gegenprobe](STRESS.md) mit einem anderen Generator, stratifizierten Zeiten und unverändertem Detektor bleibt separat. Mehrere Versuchsbedingungen ändern sich, daher lässt sich eine Differenz keinem einzelnen Faktor sicher zuschreiben.

## Reproduktion

Im vollständigen Repository mit Python 3.12 und Node.js 24. Die erste Prüfung verwendet nur die Standardbibliotheken und die im Repository gespeicherten Messdaten. Für die Browserprüfung zusätzlich Python Playwright und Chromium installieren oder einen vorhandenen Chromium-Pfad über `CHROMIUM` angeben.

```sh
cd app/causal-lab/ns11-20
python3 -IBS verify.py
python3 -B test_browser.py
```

[SHA256SUMS](SHA256SUMS) deckt alle veröffentlichten Dateien dieses Ordners ausser der Prüfliste selbst ab. Die Laborseite nutzt zusätzlich den übergeordneten Parser und das gemeinsame Stylesheet. Der Browsertest prüft drei Bildschirmgrössen, beide H1-Nachrechnungen, die Ablehnung eines veränderten Dateiinhalts, die Ergebnistabellen und die lokale Wiederholung der Berichte. Für einen eigenen Export in diesem Verzeichnis `node replay.js X6-NS20.json` verwenden. Die Nachrechnung prüft rechnerische Konsistenz. Sie kann die Herkunft der eingegebenen Messwerte und Antworten nicht bestätigen.

## Entscheidung

Der Prototyp bleibt für explorative Sichtung und die Planung von Gegenproben offen. Eine automatische Ursachenfeststellung oder Betriebsfreigabe wird zurückgestellt. Vorrang hat ein Versuch mit unabhängig aufgezeichneten, synchronen Vergleichskanälen, dokumentiertem stabilem Vorlauf und verdeckten Testereignissen. Vorher sind geeignete Referenzbedingungen und ein zulässiges Fehlalarmbudget festzulegen und auf unabhängigen Nullreihen zu prüfen.
