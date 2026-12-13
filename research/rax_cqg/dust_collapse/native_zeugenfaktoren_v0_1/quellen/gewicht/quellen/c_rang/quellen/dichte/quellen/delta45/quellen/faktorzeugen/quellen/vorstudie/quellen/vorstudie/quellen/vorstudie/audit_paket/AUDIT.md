# Unabhängiger Paket- und Umfangsaudit

Stand: 9. Dezember 2026, Europe/Zurich. Interner getrennter Review; keine externe Replikation.

## 1. Eingangsgates

**PASS.** Die 136 Dateien unter `quellen/vorstudie/` wurden einzeln gegen die Git-Objekte von `83945d6def56eb76fbf84206d40ecce034017a59`, Pfad `research/rax_cqg/dust_collapse/native_randantwort_v0_1/`, geprüft. Sämtliche Bytes stimmen überein. Das dortige Manifest enthält genau 135 Einträge; Datei-Inventar und sämtliche SHA-256-Prüfsummen stimmen.

Das Ausgangsregister `quellen/vorstudie/audit_intervalle/Antwortregister.json` besitzt den vertraglich festgelegten SHA-256-Wert `ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`. Seine ursprüngliche offene Fallmenge besteht genau aus N25/N26, heavy/light und m=20,21. Zeilen `y0,y1,y2,y3` und Spalten `y7,y8,y9,y10,w7,w8,w9,w10,tau,W` stimmen mit dem festgelegten Zielblock überein. Der Folgetest verwendet daraus ausschließlich die ersten vier Spalten.

## 2. Vertragsumfang

Der vorangehende Anschlussvertrag wurde vollständig gelesen. Er erlaubt genau acht diagnostische Fallregister, höchstens acht exakte Mittelpunktinversen mittels Adjunkte und höchstens acht feste Zeilensummennormen. Die inversen Mittelpunktmatrizen sind rein algebraische Hilfsmittel. Ihre tatsächliche physikalische Realisierbarkeit wird weder benötigt noch behauptet.

Die acht ursprünglichen Leibniz-Entscheidungen bleiben `OPEN`. Neue Normzertifikate dürfen diese historischen Register nicht überschreiben. Ein offener Normtest erlaubt weder eine neue Minorwahl noch eine Vorkonditionierersuche oder Intervallverengung. Der mathematische Beweis betrifft uniforme Regularität und gegebenenfalls das Determinantenvorzeichen, keine neue quantitative Determinantenschranke.

P3 bleibt `HOLD`; acht Pilotradien und 60 Prüfpunkte bleiben `NOT_RUN`. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben `NOT_DERIVED`; die gemeinsame vollständige physikalische Anfangspräparation bleibt `NOT_PROVED`. Einelementige gehaltene Parameterbereiche werden nicht erweitert.

## 3. Abschlussprüfung vor Versiegelung

**PASS für Code, Quellen, Ergebnisintegration und Bericht.** Die Hauptrechnung, die unabhängige Rechnung, der nachgelagerte exakte Vergleich, die Quellenprüfung, die Ergebnisintegration und die vollständige HTML-Erzeugung wurden lesend ausgeführt. Alle sechs Schritte bestanden; Dateiinventar, Bytes und Änderungszeiten blieben dabei unverändert. Die acht Ergebniszeilen des README wurden zusätzlich direkt gegen die gerichteten Dezimalanzeigen und Vorzeichen im Hauptregister geprüft.

Der Code verwendet genau die festgelegten acht Blöcke. Die Hauptimplementierung bildet exakte Leibniz-Hilfsdeterminanten, die korrekt transponierte Adjunkte und vollständige rationale Intervall-Dot-Summen. Die unabhängig entwickelte Implementierung verwendet Laplace-Cofaktoren und Mittelpunkt-Radius-Fortpflanzung; sie importiert weder die Hauptimplementierung noch deren Ergebnisregister zur Berechnung. Beide Inversenidentitäten, Intervallvorzeichen und die strikte Entscheidungsgrenze eins sind richtig umgesetzt. Synthetische Fehlerkontrollen sind als Implementationskontrollen ausgewiesen und verändern keine wissenschaftlichen Eingaben.

Die Register stimmen bei allen 816 primären rationalen Skalaren, acht Blockinhaltshashes, acht Rangentscheidungen und acht Vorzeichen überein. Alle acht neuen Normwerte liegen strikt unter eins. Die gemeinsame Bilanz 32 zertifiziert / 0 offen addiert die neuen Zertifikate, ohne die historische Bilanz 24 / 8 zu verändern. Das unterschiedliche Vorzeichen der N26-light-Minoren zwischen m=20,21 und m=22,...,27 wird ausdrücklich ohne unbelegten Zwischenwert- oder Singularitätsschluss behandelt.

Die Theorie enthält den hinreichenden Neumann-Normbeweis, den Homotopiebeweis des Vorzeichens sowie die richtige Skalenrelation. README und HTML halten die stationäre mathematische Aussage, die unveränderten Parameterbereiche, die Modellannahmen und sämtliche P3-Grenzen ausdrücklich fest. Der vorbereitete Anschluss zur gemischten Randkarte bleibt `NEXT_CONTRACT_NOT_RUN`; er wird durch diese Prüfung nicht als ausgeführt behandelt.

Die HTML-Prüfung ist strukturell und quelltextbezogen: vollständige Textübernahme, Tabellen, lokale Begleitdateien, Anker und fehlende externe Renderabhängigkeiten sind geprüft. Eine zusätzliche visuelle Browserprüfung wird nicht behauptet; der dokumentierte Status bleibt `NOT_RUN`.

## 4. Deterministische Referenz und tatsächlicher Vollreplay

Die Gestaltung von `alles_pruefen.py` wurde separat geprüft. `--write-reference` darf nur vor der Versiegelung schreiben und erzeugt eine **deterministische Prüfreferenz**, kein Laufprotokoll. Ihr `record_role` und die `required_status`-Felder sind von beobachteten Erfolgen getrennt. Der Befehl meldet ausdrücklich `full_replay=NOT_RUN_BY_THIS_COMMAND`. Der menschliche Bericht bezeichnet die Datei entsprechend als Validierungsreferenz und erklärt die gesonderte Dokumentation tatsächlicher Läufe.

Der normale Aufruf verlangt ein vollständiges SHA-256-Manifest. Erst nach erfolgreichem Abschluss aller sieben Prüfstufen einschließlich der gesamten Vorstudie, exakter Referenzübereinstimmung und unveränderten Bytes, Dateimengen und Änderungszeiten emittiert er ein beobachtetes `PASS`. Diese Architektur nimmt keinen Lauf vorweg.

Der vorliegende Audit wird **vor** der endgültigen Versiegelung abgeschlossen. Die zwei anschließenden tatsächlichen Vollreplays und der ZIP-Byteaudit sind deshalb getrennt und anhand ihrer tatsächlich entstandenen Belege zu dokumentieren. Diese Notiz behauptet weder deren bereits erfolgten Abschluss noch eine externe Replikation. Bei Änderungen nach diesem Audit muss die betreffende Prüfung erneut stattfinden.
