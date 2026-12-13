# Prüfplan: bedingte native Randrelation der Mehrgeburtsblöcke

Stand: 8. Dezember 2026, Europe/Zurich. Ausgangscommit ist
`30413d3801a31a9be891152e0d0930e408fb8317` (PR #462). Der vollständige
veröffentlichte Anschlussvertrag ist unter `quellen/Anschlussvertrag_vorher.md`
bytegleich gepinnt; seine ursprünglichen Geometriequellen bleiben auf PR #461
zurückgeführt. Dieser Plan wird vor Aufbau der zusammengeführten
Ergebnisregister gehasht. Er ist keine externe Präregistrierung und kein
Blindtest.

## Bereits sichtbare Struktur und transparente Reihenfolge

Vor Niederschrift dieses Plans wurden der Vertrag und die Datenstruktur
gelesen. Erste getrennte algebraische Analysen haben bereits dieselbe
Zwischengeburtszeile mit Koeffizientensumme 18 und die Separierbarkeit der
beiden unvergleichbaren N26-Zwischenereignisse festgestellt. Ebenfalls bekannt
ist die Erwartung, dass positive Gewichte und eine strikt spätere Terminaluhr
nur den oberen einfachen quadratischen Wurzelzweig zulassen. Diese Aussagen
sind nachgelagerte analytische Erwartungen, keine blinden Vorhersagen. Die
Archivprüfung wurde bereits vorbereitet; ihre vollständigen Resultate werden
nicht zur Anpassung der Geometrie, Terminalfamilie oder Kriterien verwendet.

## Unveränderte Aufgabe

Untersucht werden ausschließlich N25 mit freien neuen Variablen
`(T23,w23)` und N26 mit `(T23,w23,T24,w24)`. Terminaluhr und -gewicht bleiben
symbolische gehaltene Parameter, `a>0`, alle neuen Gewichte strikt positiv.
Die alten Uhren sind bedingte Randargumente, keine neu gehaltenen Variablen
einer schon gelösten vollständigen Geschichte. Sämtliche alten und neuen
strikten Ordnungsrelationen gelten weiter, auch an Nullkoeffizienten.

Die sechs alten Sonderpaare und die getrennten alten Operatorverträge bleiben
erhalten. Ihre Gleichheit der Erweiterungswirkungen wird als geprüfte
Eingabe kontrolliert; alte stationäre Lösungen werden nicht zwischen
`pure_BD` und `archived_pairs` übertragen. Der abgeschlossene Ausschluss der
unverändert alten stationären Geschichte wird nicht als neues Ergebnis
ausgegeben und durch keine Zusatzkraft repariert.

## Endlicher Prüfbestand

1. Alle neuen Wirkungszeilen aus der vollständigen Ordnung rekonstruieren,
   einschließlich der neuen-neuen Terminalpaare. Volle Koeffizienten und
   wirkungsfremde kinematische Ungleichungen getrennt ausweisen.
2. Die stationären Gleichungen für die tatsächlich freien neuen Variablen
   exakt lösen. Notwendige und hinreichende Bedingungen mit Rückeinsetzen,
   Positivität, strikter Ordnung und expliziter Behandlung verschwindender
   Nenner beziehungsweise Diskriminanten beweisen.
3. Vollständige innere Hesse-Matrix und `d_(b,u)F` untersuchen. Zahl zulässiger
   Zweige, Singularitäten im offenen Vertrag und ausgeschlossene Grenzfälle
   ausdrücklich unterscheiden. Eine Lagrange-Aussage direkt aus der
   erzeugenden Familie und dem Rang prüfen.
4. Alle elf Komponenten `p_K=-partial_b DeltaS`, die erhaltenen Nullantworten
   außerhalb K sowie die gehaltenen Terminalreaktionen berechnen. Letztere
   dürfen nicht stillschweigend gemeinsam mit alten Randwerten variiert werden.
5. Alle 32 Originalfälle N25/N26, light/heavy, m=20,...,27 in der ursprünglichen
   Terminalfamilie kontrollieren. Alte Intervallboxen unverändert erhalten;
   weder Mittelpunkte noch sich überschneidende Intervalle sind exakte
   stationäre Lösungen. Aussageumfang jeder Einschließung ausdrücklich nennen.
6. Getrennte Implementierungen für vollständige Variation, unabhängige
   symbolische Kontrolle und exakte rationale Archivintervalle verknüpfen.
   Synthetische Kontrollpunkte dürfen nur Implementierungskontrollen sein,
   keine gewählten physischen Präparationen oder unabhängigen Lösungen.

Es werden keine Exponenten ausgewählt oder nach einem Resultat verworfen,
keine Parameter optimiert, keine neue Kontaktfunktion und kein
`S_comp=-DeltaS` eingeführt. Änderungen dieses Plans erfordern einen
gesonderten benannten Nachtrag; vorhandene Fehlbefunde bleiben erhalten.

## Reproduktion, Evidenz und Stopp

Die Quellbytes und Git-Blob-Identitäten, der Planhash, die vollständigen
Ergebnisregister, getrennte Prüfer, der Bericht und das Dateiinventar werden
gesichert. Der Standard-Prüflauf ist lesend und vergleicht reproduzierte
Resultate gegen die archivierten Register. Belege und Status dürfen nicht
durch stilles Neuaufbauen ersetzt werden.

Der Lauf endet mit der bedingten Randrelation, ihrer Domäne, Verzweigungs- und
Rangklassifikation, den vollständigen Randkovektoren und dem begrenzten
Archivvergleich. Eine globale gemeinsame stationäre Lösung, physischer
Materietransfer, physischer Randimpuls, gemeinsame Anfangspräparation,
Arealradius und Massenkalibrierung werden dadurch nicht hergestellt.
**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**
