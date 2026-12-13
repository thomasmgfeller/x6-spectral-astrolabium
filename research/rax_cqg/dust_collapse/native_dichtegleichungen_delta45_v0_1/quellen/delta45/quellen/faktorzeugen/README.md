# CST-DUST: kanonische Faktorzeugen auf 32 unveränderten Boxen

**Der Anschlussauftrag der Sechsargument-Studie ist ausgeführt. Beide exakten
Faktorisierungen und die unabhängigen Gegenrechnungen bestehen. Alle 32
stationären Rangprüfungen bleiben `OPEN`.**

Der vollständige [deutsche HTML-Bericht](CST_DUST_Faktorzeugen.html) enthält
Ergebnis, Herleitung, alle 32 Fälle, exakte rationale Endpunkte und Beleglinks.
Dieses Verzeichnis ist ein eigenständig reproduzierbares Studienpaket.

## Ergebnis

Für die unverändert ausgewählten 6×6-Minoren gilt exakt

\[
F=(y_{12}-y_9)(y_{11}-y_8)(y_6-y_7)(y_4-y_5)(y_{10}-y_{14})W,
\qquad D_{25}=-331776F,\quad D_{26}=-1048576F.
\]

Alle sechs primitiven Faktoren sind linear und haben Vielfachheit eins.
Ihre Irreduzibilität über Q folgt unmittelbar aus der Additivität des
Gesamtgrads. Die getrennte Fraction-Implementierung hat beide Produkte
vollständig expandiert und sämtliche 64 Koeffizientenzellen mit den
ursprünglichen 32-Term-Zeugen verglichen.

Der Versuch umfasst genau N25/N26 × heavy/light × m=20,…,27. Je
Intervallimplementierung sind das 32 Endintervalle, 192 Faktorbewertungen
und 352 Monombewertungen. Der vollständige Vergleich findet keine
Abweichung in 3680 gespeicherten Intervallfeld-Vorkommen beziehungsweise
7360 Endpunktvorkommen. Diese Zähler enthalten Wiederholungen innerhalb
der Rechenspuren; sie sind keine zusätzlichen wissenschaftlichen Fälle.

In allen 32 Fällen ist ausschliesslich `f4 = y4-y5` nullhaltig. Die anderen
160 Faktorintervalle sind nullfrei. Alle neuen Endintervalle liegen strikt
innerhalb der alten expandierten Intervalle. Das Verhältnis neue Breite /
alte Breite reicht von ungefähr 0,083953969194 bis 0,328825044983.
Es wurden keine Intervallschnitte gebildet.

## Neuer mathematischer Schluss

Die sechs Faktoren verwenden paarweise disjunkte Koordinaten; die elf
Argumentnamen sind in jeder Originalbox elf unterschiedlichen Slots
zugeordnet. Jede affine Faktorabbildung nimmt ihr berechnetes Intervall
exakt an, und jede Kombination der sechs Faktorwerte ist auf der
kartesischen Gesamtbox gleichzeitig realisierbar. Die rationale
Produktintervallrechnung liefert daher den **exakten Wertebereich des
festen Zeugen auf der ganzen kartesischen Box**.

Damit enthält jede Box tatsächlich Zeugen-Nullpunkte. Auf dieser Box gilt
sogar `D_N(x)=0` genau dann, wenn `y4=y5`, weil die fünf übrigen Faktoren
nullfrei sind. Das beweist noch keinen solchen Nullpunkt auf der
stationären Lösungsmenge `G_N=0`. Ein weiterer Darstellungswechsel desselben
Minors auf derselben ganzen Box kann keinen gültigen nullfreien Bereich
liefern. Andere Minoren könnten weiterhin Rang sechs zeigen.

Dieser Satz wurde nach Sichtung der Ergebnisse hergeleitet und separat
an den gespeicherten Daten geprüft. Er wird nicht als zusätzliche
vorab registrierte numerische Untersuchung ausgegeben. Vollständige
Begründung: [HERLEITUNG.md](audit_theorie/HERLEITUNG.md).

## Herkunft und unveränderte Auswahl

Quelle ist [PR #469](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/469),
veröffentlichter Commit `199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`,
Tree `78ba539598cfb00d87c0edd9098c2ce67dc3f4d7`.
Alle 252 Dateien der vorangehenden Studie befinden sich byteidentisch unter
`quellen/vorstudie/`. Der ursprüngliche Anschlussvertrag hat SHA-256
`1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81`.

Die Minorzeilen bleiben für N25 `[14,15,16,18,12,13]`, für N26
`[15,16,17,19,13,14]`. Die Spaltenfolge ist `(w7,w8,w9,w10,tau,W)`.
Terminalslots, vollständige `final_state`-Boxen, gehaltene Paare,
historische freie Paare und die Nullgewichte `w15,w17,w20,w22` bleiben
unverändert. Neue Wurzeln, Parameterpunkte, Zeugen, Teilboxen,
Bildschnitte oder physikalische Randgleichungen wurden nicht eingeführt.

## Reproduktion

Die wissenschaftlichen Läufe erfolgten mit Python 3.12.16, SymPy 1.14.0
und mpmath 1.3.0. Die vollständig dokumentierte Umgebung steht in
[Laufumgebung.json](Laufumgebung.json). Nach Entpacken des Pakets:

```bash
cd native_faktorzeugen_v0_1
python -B alles_pruefen.py
```

Der lesende Prüfer führt zwölf äussere Stufen aus:

1. Quelleninventar, Eingaben und vorab versiegelter Plan.
2. Die vollständige unveränderte Vorstudie samt ihren Vorstudien.
3. Positive und negative synthetische Monitorkontrollen.
4. Zwei kanonische Faktorisierungen und Haupt-Produktbelege.
5. Getrennte Fraction-Produktbelege.
6. Haupt-Faktorintervalle für alle 32 Fälle.
7. Getrennte Fraction-Faktorintervalle.
8. Vollständiger Vergleich nach den getrennten Erstversiegelungen.
9. Beschreibender Nachaudit der gespeicherten Endpunkte und Erstlaufbelege.
10. Theorieaudit einschliesslich exakter kartesischer Wertebereiche.
11. Integration aller Quellen, Faktoren und logischen Status.
12. Vollständige Reproduktion des HTML-Berichts und Prüfung seiner lokalen Links.

Nach allen Stufen müssen Mitgliedschaft, Inhalt und Änderungszeiten aller
Paketdateien einschliesslich Manifest unverändert sein. `--check`-Modi
schreiben keine Ergebnisse. Assertions müssen aktiv sein; `python -O`
ist nicht unterstützt. Der neue Faktoraufruf verwendet den reinen
Python-Koeffizientenbackend, festen Hash-/Zufallsseed und deaktivierten
SymPy-Cache. Die unveränderte Vorstudie behält ihren historischen Cachemodus.

`Validierung.json` ist eine deterministische Sollreferenz und **kein Beleg
eines tatsächlich ausgeführten Volllaufs**. Die beiden abschliessenden
beobachteten Replays – Original und frisch aus dem finalen ZIP extrahierte
Kopie – werden separat mit echten Prozesszeiten, Exitcodes, vollständigen
Dateisnapshots und Originalprotokollen geliefert. So werden nachträgliche
Ausführungsbelege nicht zirkulär in ihre eigene Eingabe eingebaut.

Ein bereits versiegeltes Paket lässt sich deterministisch neu archivieren:

```bash
python -B paket_bauen.py --output ../Faktorzeugen_Reproduktion.zip
```

Das Ziel muss neu sein und ausserhalb des Studienverzeichnisses liegen.
Der ZIP-Bau prüft das Manifest, feste Dateimitgliedschaft, CRC und exakte
enthaltene Bytes. Er führt selbst keine wissenschaftliche Reproduktion aus.

## Siegel und tatsächliche Erstläufe

[Pruefplan.md](Pruefplan.md) und [Planversiegelung.json](Planversiegelung.json)
fixieren wissenschaftliche Codes, Quellen und Umgebung vor den zwei
Faktoraufrufen. Die [Faktorversiegelung](Faktorversiegelung.json) bindet
Faktoren, Produktbelege und Eingaben vor der ersten Faktorintervallrechnung.
Haupt- und Gegenrechnung erhalten getrennte Erstsiegel; danach erfolgt der
Vollvergleich. Die internen UTC-Zeitstempel sind keine externe Präregistrierung.

Tatsächliche Haupt-Erstläufe mit unveränderten externen Prozessrecords und
vollständigen Originalausgaben stehen in
[Haupt_Erstlaufnachweise.json](audit_paket/Haupt_Erstlaufnachweise.json).
Die entsprechenden drei unabhängigen Erstläufe stehen in
[Erstlaufnachweise.json](audit_unabhaengig/Erstlaufnachweise.json).
Ausführungs-`PASS` und wissenschaftlicher Rangstatus `OPEN` sind getrennt.

Die unabhängige Implementierung ist intern getrennt und nutzt gemeinsame
unveränderte Rohquellen. Eine externe Replikation oder formale
Beweisassistenz wird nicht behauptet.

## Ressourcenmonitor und seine Grenze

Der Monitor wurde vor der ersten wissenschaftlichen Rechnung an
synthetischen Beispielen überarbeitet und anschliessend versiegelt.
Er zählt konservative skalare Blätter in beobachteten Python-Polynomcontainern
an festgelegten Funktionsgrenzen und expliziten Beobachtungspunkten.
Der maximale beobachtete Wert beträgt je Ordnung 224 bei Budget 200000;
die zeitliche Grenze ist 240 Sekunden je Ordnung. Der separate
Fraction-Produktprüfer erreicht maximal 32 explizite Monome.

`PASS_OBSERVED_CONTAINERS` ist **kein formaler globaler Peak-Beweis**:
Temporäre Spitzen innerhalb von Funktionen, auf dem Operandstack oder in
C sind nicht vollständig beobachtet. `formal_global_peak_proof=false`
ist Bestandteil des Ergebnisses. Dieser Vorbehalt betrifft den Monitor,
nicht die exakt unabhängig bewiesenen Produktidentitäten und Wertebereiche.

Historische Quellen-/Codeaudits liegen unter `audit_paket/`. Einige enthalten
ursprüngliche absolute Arbeitsverzeichnisse als historische Belegfelder;
kein Replay benötigt diese Pfade. Der finale statische Monitoraudit wurde
erst nach Erscheinen des Faktorregisters abgeschlossen, ohne dessen Inhalte
für den Codeaudit zu lesen; die Zeitfolge wird ausdrücklich erhalten.

## Nächster Vertrag und physikalischer Status

[Anschlussvertrag.md](Anschlussvertrag.md) richtet den nächsten begrenzten
Test auf `delta45 = y4-y5` in den unveränderten stationären Gleichungen.
Er ist vorbereitet und **`NEXT_CONTRACT_NOT_RUN`**. Keine seiner neuen
symbolischen oder numerischen Untersuchungen wird diesem Abschluss
nachträglich zugerechnet.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben `NOT_DERIVED`.
Eine gemeinsame vollständige physikalische Anfangspräparation sowie eine
gemeinsame N25-/N26-Bildüberlappung bleiben `NOT_PROVED`.

Der Abschluss dieses Studienpakets belegt für sich keine spätere
Veröffentlichung oder Zusammenführung auf `main`.
