# SW81 · Zwei Register am Komparator

1. Januar 2027. Vorabplan G auf [#708](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/708), fe12454b3f37e111b69c414f54d53cc098cfc11c. Elektrisches Modell. Alle neuen Bauteilwerte sind Annahmen.

## Geltung und Aufbau

[SW71](../sw71_sw80_v1_0/Pruefplan.md) einschliesslich [SW61](../sw61_sw70_v1_0/Pruefplan.md) und Vorgängern gilt mit folgenden expliziten Änderungen. START und vier Ports, 1 bis 36 000 vollständige IDs, kein Mindestabstand. Unveränderte A/B-Beobachtung und C-Schwellen 225–275 mV. Elektrische Zuordnung, Originalbindung, striktes SW16 und Nutzbarkeit intakter Kontrollen bleiben Pflicht. Der Sollplan liefert keine gemessenen Bits.

Je Leitung treiben zwei entkoppelte Ausgänge desselben C-Komparators parallel das ursprüngliche Register P und ein eigenes Kontrollregister Q. Kein gemeinsames Register davor. Eigene Schieberegister, Indizes, Transport nach SW73 je Zweig und getrennte Verwahrung ab der ersten Probe. Die Abzüge werden nach dem Freeze vollständig bitweise und nach Position verglichen. Nur bei Gleichheit, zeitgerechtem Abschluss beider Wege und allen früheren Prüfungen darf P an SW62 gehen. Jede Differenz, Lücke, Fristverletzung, jeder Alarm oder Protokollfehler sperrt die ganze Serie vor Wertung. Keine Mehrheitsregel.

Die zusätzliche Last liegt hinter der im Modell rückwirkungsfreien Ausgangsstufe. Der Messeingang bleibt bei 0,04023 S und 11 pF. Für den zusätzlichen Ausgangslastanteil je Zweig setzen wir einen Einpol mit 20–30 Ω und 0–100 fF sowie halber Logikschwelle für einen isolierten Sprung an. Nach fester Kompensation von 1 ps gilt als gesonderte Designforderung für **alle** Proben eine zusätzliche effektive Zeitabweichung von höchstens 2 ps im Betrag je Zweig, auch bei wechselnden Daten. Prüfe Sprungmodell und Grenzen dieser Idealisierung gesondert. Keine Ableitung realer Dauerbetriebswerte aus einem Sprung.

## Zeit, Fehler und Kontrollen

SW82. SW71 mit Abstand 32 µs statt 40 µs, Schlussmarke genau am Ende. Identische Epoche, gemeinsamer C-Takt und Aufseher, |p'| ≤ 1 ps/µs im Sinne der Lipschitz-Schranke, Anfang ±16 ps, Referenz ±4 ps, Messung ±2 ps, Fenster ±16 ps. Nach dem Abgriff je Weg Kalibrierung ±2 ps, Verteilung ±3 ps, Apertur ±4 ps und obiger Zusatz ±2 ps. Alle Vorzeichen, Gleichlauf und wechselnde Fehler zulässig. Keine Änderung des ±50-ps-Ziels. Untersuche kontinuierliche Hülle, unabhängiges Raster, Erholung, fehlende Meldungen, Anfang und Ende. Vergleiche F sowie G mit und ohne Zusatz.

SW83/84. Bezug für die Bitpflicht ist der tatsächliche Komparatorwert im Abtastmoment von P vor einem etwaigen Haltefehler. Q beobachtet denselben Ausgang zu seinem eigenen Zeitpunkt. Bei einer Querung gilt die SW61-Unbestimmtheit. Die SW71-Haltestörung darf P oder Q einzeln treffen. Prüfe zusätzlich gleichzeitiges Halten durch gemeinsame Störung gesondert. Zum Entscheid genügt bereits der Einzelfehler. Die früheren Zweigfehler und gemeinsamer A/B-Ersatz bleiben im Umfang von SW61 erhalten. Keine Garantie für die Wahrheit eines beliebig defekten Komparators. Unbeschränkter Epochenversatz und gemeinsamer A/B/C-Ersatz bleiben externe Grenzkontrollen. Aufseher, Plan, externe Epoche, Leser und Verwahrung wie bisher vertraut.

Reproduziere F, besonders START bei 4,56 ns und Adresse 25 aus Lauf 6901. Suche unabhängig nach ununterscheidbaren Fällen, prüfe Grenzlagen, Last, gemeinsame Fehler, A/B-Ersatz, intakte Impulse und drei öffentliche SW69-Serien mit Positiv- und Negativkontrollen bis zur Wertung. Keine simulierte Wahrheit im Leser, keine ID-Auswahl. Code, Gegenproben und Befunde vor SW85 gesondert einchecken.

## Bindende Regel

SW85 eigener Commit. PASS nur mit allgemeinem Beweis aller Pflichten einschliesslich Zeit, unveränderter Bitübernahme jeder freigegebenen Serie und nutzbarer intakter Kontrollen. Endliche Suche genügt nicht. Ein zulässiges Gegenbeispiel entscheidet STOP, sonst offene Beweispflicht HOLD. Keine nachträgliche Lockerung. Nur nach PASS folgen SW86 Robustheit, SW87 Last und Rückstau, SW88 freie FPGA-Teilsynthese und SW89 neuer vorab festgelegter Blindtest. Bei Scheitern alle verbleibenden Schritte bis SW89 einzeln NOT_RUN. SW90 immer mit Einzelstatus, Grenzen, Entscheid zur experimentellen Vorbereitung und nächster Frage. Keine Hardware-, Labor- oder QKD-Freigabe aus Modellergebnissen.
