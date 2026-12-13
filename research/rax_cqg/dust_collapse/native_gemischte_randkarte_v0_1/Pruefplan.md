# Ausführungsplan: gemischte mathematische Randkarte

Stand: 9. Dezember 2026, Europe/Zurich. Dieser Plan wird vor der neuen
Ergebnisrechnung lokal mit SHA-256 fixiert. Er setzt den bereits veröffentlichten
Anschlussvertrag unverändert um. Dies ist keine blinde oder externe Präregistrierung.

## 1. Gepinnte Quellen

Ausgangspunkt ist Merge-Commit `f330e163ec69ea144f2d42253ccb54fbdcf57520`,
PR #467, im Repository `thomasmgfeller/x6-spectral-astrolabium`.
Die vollständigen 164 Dateien aus `native_randantwort_blocknorm_v0_1`
werden unter `quellen/vorstudie` unverändert aufgenommen. `Quellen.json`
enthält die vollständige Dateimenge und alle SHA-256-Werte. Der darin
enthaltene veröffentlichte `Anschlussvertrag.md` hat SHA-256
`cd7bc66c753e1034eed669180cbf9f03414bc8eb4182826d9d39b0ebd0af8881`.
Die bisherigen 32 stationären Zertifikate und 24+8 Rangzertifikate bleiben
als Voraussetzungen erhalten; sie sind keine neuen numerischen Ergebnisse.

Die wissenschaftliche Rohquelle ist der bereits enthaltene Snapshot
`Stationaritaetsdaten.json.gz`, SHA-256
`d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
Die vollständigen bisherigen Hesse-Blöcke und ursprünglichen Residuen
werden zusätzlich aus dem gepinnten Theorieregister gegengeprüft.

## 2. Feste Gleichungen, Daten und Umfang

Genau zwei symbolische Systeme werden abgeleitet, N25 und N26.
Die vollständige skalierte Wirkung lautet
`Q=19*sum_j(w_j)+sum_(i,j)(c_ij*w_j*(y_j-y_i)^2)` mit unverändertem
`archived_pairs`-Kern. Am Terminal gelten die getrennten Argumentnamen
`tau` und `W`; `tau` wird nicht mit `y7` identifiziert.

- `z`: ursprüngliche freie Uhren, danach freie Gewichte; Dimension 28/30.
- `e=(y0,y1,y2,y3)`; `l=(y7,y8,y9,y10)`.
- `c=(w0,w1,w2,w3,w7,w8,w9,w10,tau,W)`.
- `pbar=(pbar0,pbar1,pbar2,pbar3)`.
- Unbekannte `u=(z,l)`: Dimension 32/34.
- Kartenargumente `x=(e,c,pbar)`: Dimension 18 je Ordnung.
- `w15,w17,w20,w22=0`; ihre Uhren bleiben freie z-Argumente.

Die ursprünglichen Residuen stehen in der Reihenfolge freie Dichtegleichungen,
danach freie Flussgleichungen. Mit der ursprünglichen konstanten invertierbaren
Zeilenabbildung L gilt `F=L*Q_z`, `J=F_z=L*H_zz`.
Die gemischte Relation ist `G=(F,Q_e/38-pbar)=0`.
Es entstehen tatsächlich 32 beziehungsweise 34 polynomielle Gleichungen.

## 3. Exakte Prüfungen

1. Vollständige Quellendateimenge, Masken, sechs Kernmodifikationen,
   Argumentpartitionen und Residuenordnung rekonstruieren.
2. Hauptrechnung: vollständige Q-, F-, p_I- und G-Polynome aus dem Rohsnapshot
   mit SymPy 1.14.0 ableiten. Alle 4420 Einträge der vollständigen Hesse-Matrizen
   mit dem bisherigen Theorieregister vergleichen. F und J eintragsweise
   mit den ursprünglichen Residuen und ihrer Zeilenabbildung abgleichen.
3. Die vollständigen G-Jacobians nach u, e, c und pbar direkt differenzieren
   und mit den tatsächlichen Hesse-Blöcken zusammensetzen. Der u-Vergleich
   umfasst 32²+34²=2180 Einträge; die Eingaben umfassen (32+34)*18=1188 Einträge.
   Insbesondere `H_el=0` exakt prüfen.
4. Getrennte Gegenrechnung: eigene dünn besetzte Polynomarithmetik mit
   `fractions.Fraction`, eigene Ableitung und ursprüngliche Kanteninzidenz.
   Keine Hauptimplementierung und keine neuen Hauptregister als Grundlage.
   Kanonische Termlisten vergleichen erst nach getrennter Erzeugung und
   Hashfixierung beider Ergebnisse. Gemeinsame Rohdaten und das vereinbarte
   Ausgabeformat begrenzen die Unabhängigkeit auf interne Implementationen.
5. Theorieprüfung: exakte Blockelimination und Determinantenfaktorisierung;
   `B=(H_el-H_ez*J^(-1)*L*H_zl)/38`;
   `dl/dpbar=B^(-1)`;
   `dz/dpbar=-J^(-1)*F_l*B^(-1)`;
   `dl/de=-B^(-1)*R_II` bei festen (pbar,c).
   Keine grossen symbolischen oder numerischen Vollinversen erforderlich.
6. Die vier frühen Gewichtskovektoren `Q_wi/38` müssen ausschliesslich
   von e abhängen und in N25/N26 exakt übereinstimmen. Ihre Ableitungen
   nach allen anderen aktiven Argumenten sind null.
7. Geltungs- und Variationsprüfung: e bleibt Eingabe; der Zusatz
   `-38*pbar·e` ist für Variationen nach z,l konstant. Freie l-Variation
   der Wirkung erzeugte zusätzliche späte Kovektorbedingungen und ist
   nicht die hier definierte algebraische Randrelation.

## 4. Reproduktion und Ergebnisdateien

Das Hauptregister enthält die vollständigen kanonischen Polynome und
Matrixblöcke mit jeder Zeilen- und Spaltenbezeichnung. Unabhängiges Register,
Vergleichsregister, Theoriebeleg und Integration stehen getrennt.
Default/`--check` aller Prüfer ist lesend; Schreibmodi dienen nur dem
Zusammenbau vor der abschliessenden Versiegelung.

Das vollständige ZIP enthält den unveränderten Quellensnapshot. Ein
vollständiger Replay im versiegelten Ordner und ein zweiter nach frischem
Entpacken prüfen auch die Vorstudie. Dateimenge, Bytes und Änderungszeiten
müssen jeweils gleich bleiben. Eine interne deterministische Prüfreferenz
wird ausdrücklich von den externen tatsächlichen Laufnachweisen getrennt.

Ein eigenständiger deutscher HTML-Bericht erläutert Ergebnis, Belege,
18-Argumente-Bilanz und Grenzen. Strukturelle/linkbezogene Kontrolle wird
von einer tatsächlich ausgeführten visuellen Browserprüfung unterschieden.

## 5. Feste Grenzen und Anschluss

Keine neuen Nullstellen, Parameterpunkte, Antwortintervalle, Bildschnitte,
Minoren, numerischen Skalen oder verbreiterten Parameterdomänen. Die bisherigen
singleton-Domänen bleiben unverändert. Die formale lokale Karte liefert
keine zertifizierte Grösse eines neuen physikalischen Präparationsfensters.

Zwei getrennte lokale Karten belegen weder eine gemeinsame Kovektorbildmenge
noch eine globale Umkehrung oder gemeinsame vollständige Anfangspräparation.
Die unterschiedlichen archivierten N26/light-Vorzeichen werden nicht zu
einer Zwischengewichtssingularität interpoliert. Späte Gewichte und Terminaldaten
bleiben sechs gehaltene Argumente. Die 18 Argumente sind keine identifizierten
physikalischen Freiheitsgrade.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige
physikalische Anfangspräparation NOT_PROVED.** Ein folgender Auftrag wird
gesondert als `NEXT_CONTRACT_NOT_RUN` dokumentiert und nicht vorweg ausgeführt.
