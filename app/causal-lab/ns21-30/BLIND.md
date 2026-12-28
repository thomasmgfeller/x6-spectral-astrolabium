# NS24–NS25 · Verdeckter Vergleich mit gepaarten Signalen

## NS24 · Protokoll vor der Auswertung

**Frage.** Erhält die adaptive Methode bei stabilem Rauschen die nutzbare Erkennung überlagerter Signale und liefert sie nach Änderungen des Rauschprozesses mehr nutzbare Treffer bei weniger Fehlalarmen als [NS11–NS20](../ns11-20/ar.js)?

**Rollen und Grenzen.** Die Entwicklung und die Erzeugung der Testdaten wurden intern getrennt. Während der Entwicklung sollten dem Methodenautor weder Testwerte noch Startwert oder konkrete Zeitpläne zur Verfügung stehen. Der Prüfer entwickelte Generator und Wertung nur anhand der vereinbarten Schnittstelle und der früheren Referenz. Es gibt keine unabhängige externe Verblindung, keine technische Zugriffstrennung und keine klinische oder industrielle Validierung. Die Rauschfamilien und früheren Versuche sind grundsätzlich bekannt. Ein Hash bindet eine Version, bescheinigt aber weder einen Zeitpunkt noch das Verhalten der Beteiligten.

**Festlegung.** Der SHA-256-Wert eines zufällig erzeugten Startwerts aus 32 Rohbytes lautet `3050b48e8748cfc851732356b836c2370ec7fefd0c323500551395e0eee6153f`. Der Lesestatus des Kandidaten bleibt beim Aufbau des Testkorpus unberührt. Der Befehl `node blind.js --commit` liest nur den Startwert in Hexdarstellung von der Standardeingabe und erzeugt die Bindungen für Startwert, Versuchsplan, Korpus, Skript, dieses Protokoll und die historische Methode. Das Korpus umfasst in der Schleifenreihenfolge je Gruppe die UTF-8-Zeile mit Zeilenname, Wiederholungsindex und Injektionsplan als kompaktes JSON, gefolgt von allen vier Folgen in Float64 Little Endian. Die Hashfunktion ist jeweils SHA-256. Das Feld `lock` bindet das kompakte JSON dieser sechs Hashwerte mit der im Skript festgelegten Schlüsselreihenfolge. Der Methodenhash des adaptiven Kandidaten wird vor dem Wertungslauf gesondert festgelegt.

### Datenerzeugung

Je Rauschtyp 256 Gruppen mit je 512 Referenzwerten und 1 024 Prüfwerten. Die vier Varianten einer Gruppe beruhen auf derselben Rauschspur. Es gibt **2 816 Gruppen und 11 264 Reihen** je Verfahren. Dieselben Reihen laufen durch beide Verfahren. Varianten sind abhängig. Eine Gruppe ist die Vergleichseinheit.

1. **Null** enthält nur den jeweils beschriebenen Rauschprozess.
2. **Pulse** fügt am festgelegten Index einen einzelnen Impuls von ±8 ein.
3. **Step** verschiebt einen 192 Werte langen Abschnitt um ±0,8.
4. **Mix** enthält beide Änderungen mit denselben Vorzeichen und Zeiten wie die Einzelvarianten.

Die Beträge beziehen sich auf die theoretische Standardabweichung vor dem Wechsel. Es findet keine nachträgliche Anpassung an die lokale Streuung statt. Einheitenfaktoren 10⁻⁸, 1 und 10⁴ skalieren jeweils die gesamte Gruppe. Alle vier Vorzeichenpaare treten je Zeile 64-mal auf. Der Pegelbeginn wird über die 833 zulässigen Positionen in 256 Strata eingeteilt, je Stratum eine zufällige Position. Die Impulse liegen im Pegelintervall. Die ersten 64 relativen Positionen kommen je zweimal, die übrigen 128 je einmal vor. Beginn, Impulsabstand, Vorzeichen und Einheit werden getrennt permutiert. Beginn und Impulsindex sind damit innerhalb einer Gruppe abhängig. Die Pseudozufallsfolgen nutzen separate SHAKE256-Ausgaben mit Startwert und Rollenkennungen. Normalwerte entstehen über die Box-Muller-Transformation.

Die ersten fünf Zeilen sind stationäre, gaußsche AR(1)-Prozesse mit φ gleich 0, +0,3, −0,3, +0,7 oder −0,7. Die erste Beobachtung hat wie die übrigen Varianz 1. Bei zeitabhängigem φ beträgt der Skalierungsfaktor des weissen Innovationsrauschens √(1−φ²).

| Weitere Zeile | Rauschprozess ohne Zielsignal |
|---|---|
| Sprung | φ springt nach 192 Prüfwerten von 0 auf +0,75 |
| Drift | Ab demselben Zeitpunkt steigt φ über 512 Schritte linear von 0 auf +0,75 |
| Streuung | Stationäres φ = +0,25, Werte nach 192 Prüfwerten mit 1,8 multipliziert |
| Laplace | Unabhängige Laplace-Werte mit Varianz 1 |
| Student | Unabhängige t-Werte mit fünf Freiheitsgraden, skaliert auf Varianz 1 |
| Schwingung | Sinus mit Periode 31, zufälliger Phase, Amplitude √1,5 und zusätzlichem weissem Normalrauschen mit Standardabweichung 0,5 |

Die Wechsel werden für **diese Fragestellung** als Änderungen des Hintergrunds behandelt. Eine Anwendung, die gerade Varianzänderungen oder neue Abhängigkeit erkennen soll, müsste andere Zielereignisse definieren. Laplace, Student und Schwingung dienen als Belastungsproben ausserhalb der engeren Modellannahmen.

### Messgrössen

- Das Verfahren erhält nur die Messwerte und die Länge der Referenz. Eine zugelassene Referenz (`eligible`) muss für alle vier Varianten gleich entschieden werden. Die übrigen Gruppen zählen als Enthaltung (`hold`).
- `nullAny` zählt Nullreihen mit mindestens einer Meldung, auch vor einem späteren Stopp. `nullBeforeStop` ist die Teilmenge mit Stopp. `nullEvents` zählt die einzelnen Meldungen. `stopNull`, `stopPulse`, `stopStep` und `stopMix` zählen gestoppte Reihen. Analog zählt `mask…` Reihen mit mindestens einer vorübergehenden Sperre, `masked…` gesperrte Abtastwerte und `active…` verfügbare Werte.
- Abdeckung ist der verfügbare Anteil aller 256 × 1 024 Prüfwerte der Nullreihen (`coverage`) bzw. Mischreihen (`mixCoverage`). Eine Enthaltung zählt mit null verfügbaren Werten. Ab `stopAt` ist die Folge gesperrt. Die Vereinigung vorübergehend gesperrter Intervalle einschliesslich beider Grenzen wird abgezogen. `lateCoverage` verwendet entsprechend die letzten 512 Prüfwerte der Nullreihen.
- Eine Impulsmeldung zählt bei exakt richtigem Startindex und Vorzeichen, eine Pegelmeldung bei richtigem Vorzeichen und Meldungsbeginn innerhalb des Pegelintervalls. Ein maskierter Beginn kann keinen Treffer liefern. Bei Einzelvarianten muss der entsprechende Treffer in der Nullreihe fehlen. In der Mischung darf der Impulstreffer in der reinen Pegelreihe und der Pegeltreffer in der reinen Impulsreihe nicht vorkommen. Meldungen der Kontrolle bleiben auch nach einem Stopp als Ausschlussgrund erhalten.
- `pulse`, `step` und `both` zählen Impulstreffer der Einzelvariante, Pegeltreffer der Einzelvariante und gemeinsame Treffer in derselben Mischreihe. `usablePulse`, `usableStep` und `usableBoth` verlangen zusätzlich, dass die jeweilige Zielreihe bis zum Ende ohne Stopp verarbeitet wird. Bei `mixedClean` darf die nutzbare Mischreihe keine zusätzlichen Meldungen enthalten. Die vier Paarhäufigkeiten in `paired` stehen für keines, nur adaptiv, nur Referenz, beide. Sie werden getrennt für Fehlalarm, gemeinsamen Treffer und nutzbaren gemeinsamen Treffer angegeben.
- Primärer Nenner jeder Zeile sind alle 256 Gruppen einschliesslich Enthaltungen. `overallBoth` und `overallUsableBoth` verwenden diesen Nenner. Die ergänzende bedingte Quote `conditionalBoth` bezieht sich auf zugelassene Gruppen und ist beim Nenner null undefiniert. Null Fehlalarme bei unbrauchbarer Referenz belegen keine richtige Klassifikation.

### Entscheidung vor Kenntnis der Ergebnisse

Eine allgemeine Empfehlung für den Kandidaten **innerhalb dieses Versuchs** erfordert sämtliche sechs Bedingungen. Die Grenzen sind bewusst strenge Arbeitsziele. Sie sind weder Signifikanzgrenzen noch vertragliche Leistungswerte.

| Bedingung | Grenze einschliesslich |
|---|---|
| Nullreihen mit Meldung | Höchstens 12 von 256 in jeder der elf Zeilen, also weniger als 5 % |
| Verfügbare Prüfwerte unter den fünf stabilen AR-Modellen | Je Zeile sowohl bei Null als auch bei Mischung mindestens 90 % |
| Verlust nutzbarer gemeinsamer Treffer gegenüber NS20 | Je stabiler AR-Zeile höchstens 8 von 256 |
| Verfügbare Prüfwerte in der zweiten Hälfte bei Sprung, Drift und Streuungswechsel | Jeweils mindestens 70 % der Nullwerte |
| Fehlalarmreihen über die drei Wechseltypen zusammen | Höchstens halb so viele wie bei NS20 |
| Zusätzliche nutzbare gemeinsame Treffer über die drei Wechseltypen zusammen | Mindestens 64 von insgesamt 768 Gruppen mehr als bei NS20 |

Die erste Bedingung begrenzt Fehlalarme auch unter Modellabweichungen. Die nächsten drei begrenzen Scheinerfolge durch Schweigen oder dauerhaftes Abschalten. Die letzten zwei verlangen zugleich einen praktischen Vorteil beim Wechsel. Eine einzelne verfehlte Bedingung beendet die Empfehlung. Auch ein Bestehen erlaubt keine Übertragung auf reale Anlagen. Es gibt keine Anpassung oder Nachauswahl anhand der verdeckten Ergebnisse.

## NS25 · Nachrechnung

Die einmalige Auswertung veröffentlicht den Startwert, die Prüfsummen, alle Zeilen und die Entscheidung in [blind.json](blind.json). Der Erstlauf akzeptiert nur die festgelegten Prüfsummen und überschreibt kein bestehendes Ergebnis. Die reguläre Nachrechnung verwendet die veröffentlichten Werte, erzeugt alle Reihen neu und prüft die vollständige Datei byteweise. Es werden keine Messdaten oder Zusatzpakete geladen. Rechenumgebungen mit anderen Gleitkommafunktionen können den binären Korpusvergleich verfehlen. Referenzumgebung ist Node.js 24.24.0 unter Linux.

```sh
node blind.js --self-test
node blind.js
```

Die Selbstprüfung deckt u. a. Falschrichtung, Intervallgrenze, Frühwarnung vor Stopp, überlagerte Signale, gleichartige Meldungen im Gegenvergleich, Maskierung und Referenzablehnung ab.
