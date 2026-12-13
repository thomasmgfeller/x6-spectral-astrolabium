# Ausführungsplan: Abhängigkeit von sechs späten/terminalen Argumenten

Stand: 9. Dezember 2026, Europe/Zurich. Dieser Plan wird lokal mit SHA-256
fixiert, bevor die neue Rangrechnung beginnt. Die Rangzeugen werden zusätzlich
vor jeder neuen Bewertung auf stationären Zustandsboxen versiegelt. Dies ist
eine interne zeitliche Festlegung, keine externe oder blinde Präregistrierung.

## 1. Unveränderter Auftrag und Quellen

Ausgangspunkt ist PR #468, Merge `c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970`.
Alle 197 Dateien aus `native_gemischte_randkarte_v0_1` werden bytegleich unter
`quellen/vorstudie` aufgenommen. Der dortige `Anschlussvertrag.md` hat SHA-256
`31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f`;
das Quellenmanifest hat SHA-256
`cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38`.
`Quellen.json` bindet die vollständige Dateimenge, sämtliche Bytes und den
Quellcommit. Kein bisheriger wissenschaftlicher Befund wird überschrieben.

Die vollständige ursprüngliche skalierte Wirkung, `archived_pairs`, ihre sechs
bereits deklarierten Änderungen gegenüber dem reinen BD-Kern, Masken und
Residuenordnung bleiben unverändert. Genau zwei Systeme werden untersucht:
N25 und N26 mit 32 beziehungsweise 34 Gleichungen und Unbekannten.

```text
u=(z,l), l=(y7,y8,y9,y10), e=(y0,y1,y2,y3),
a=(e,w0,w1,w2,w3,pbar0,pbar1,pbar2,pbar3),
q=(w7,w8,w9,w10,tau,W),
G=(F,Q_e/38-pbar), F=L Q_z,
M=G_u, C=G_q, D_q u=-M^-1 C.
```

C wird partiell bei festem u und a gebildet, vor jeder stationären Einsetzung.
Die vorhandenen Regularitätsbelege für M an den 32 Archivzuständen bleiben
Voraussetzungen. Es wird keine neue Vollinverse berechnet.

## 2. Exakte symbolische Rechnung und feste Pivotregel

Die Hauptrechnung liest die vollständigen G-Polynome und G_c-Blöcke des
gepinnnten Registers. Sie differenziert G direkt mit SymPy 1.14.0 nach q und
vergleicht alle 396 Einträge mit den letzten sechs G_c-Spalten. Die getrennte
Gegenrechnung baut G_q mit eigener rationaler dünn besetzter Polynomarithmetik
aus den ursprünglichen Wirkungskanten auf. Beide Ausgaben werden vor dem
vollständigen Zell-/Koeffizientenvergleich getrennt gehasht.

Pro Ordnung genau ein wissenschaftlicher Ranglauf: rechteckige bruchfreie
Bareiss-Elimination über dem rationalen Polynomring aller vorkommenden
Argumente. Spalten werden in q-Reihenfolge von links nach rechts bearbeitet;
Pivot ist der erste in der aktuellen Restzeilenfolge nicht identisch null
werdende Eintrag. Die gefundene Zeile wird mit der nächsten Pivotzeile
getauscht; andere Zeilen werden nicht sortiert. Eine vollständig nullhaltige
Restspalte wird übersprungen. Der vorherige Pivot beginnt bei 1.

Für jeden unteren Restmatrixeintrag gilt exakt
`A_neu[i,j]=(pivot*A[i,j]-A[i,k]*A[r,j])/vorheriger_pivot`.
Jede Division muss im rationalen Polynomring restlos aufgehen. Bei fehlender
exakter Division oder festem Ressourcenlimit bleibt die Rangrechnung offen;
keine alternative Pivotwahl oder numerische Ersatzprobe ist erlaubt.

Gespeichert werden ursprüngliche Zeilen-/Spaltenindizes und Beschriftungen,
sämtliche Pivotpolynome und vorherigen symbolischen Nenner, Tauschfolge und
Hashes der Restmatrizen. Der ausgewählte r×r-Minor der ursprünglichen Matrix
wird mit der festen Leibnizsumme über lexikographisch geordnete Permutationen
direkt nachgerechnet und als vollständig expandiertes kanonisches Polynom
gespeichert. Er muss mit dem letzten Bareiss-Pivot übereinstimmen und als
Polynom ungleich null sein. Bei Rang null gilt der leere Minor 1 und C=0.

Die generische obere Ranggrenze folgt aus dem exakten Eliminationsergebnis
über dem Funktionenkörper: alle höheren Minoren verschwinden als Polynome;
bei Rang sechs folgt sie bereits aus der Zahl der Spalten. Symbolische
Hilfspivots sind nicht identisch null. Da der endgültige Zeuge ein direkt
geprüftes Polynom ist, sind keine ungekürzten variablen Nenner in seiner
Intervallauswertung vorhanden. Es werden keine zusätzlichen lokalen
Nullfreiheitstests für bereits beseitigte symbolische Hilfsnenner verlangt.

Budget: zwei Rangläufe, höchstens sechs Pivots je Ordnung, zwei festgelegte
Zeugen, keine alternativen Minoren. Zeitlimit 240 Sekunden je Ordnung;
höchstens 200000 Monome in einem Zwischenpolynom. Ein Abbruch bleibt offen.
Reproduktionen und interne unabhängige Prüfungen desselben festgelegten
Laufs zählen als Wiederholung desselben Versuchs, nicht als neue Auswahl.

## 3. Zustandszuordnung vor der Intervallauswertung

Verbindliche Quellen relativ zur aufgenommenen Vorstudie:

- `quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_intervalle/Intervallregister.json`,
  SHA-256 `98ef196904243e75241da02bb99cae7059c6f8e7be7858b8b96fe8b2e7b02b5e`.
- `quellen/vorstudie/quellen/vorstudie/audit_intervalle/Antwortregister.json`,
  SHA-256 `ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`.

Genau 32 Fälle, geordnet N25, N26; jeweils heavy, light; jeweils m=20,...,27.
Jeder Fall verwendet ausschliesslich `cases[name].final_state`. Sein Hash
(JSON sort_keys=True, ensure_ascii=False, separators=(',', ':'), kein
Schlussnewline) muss dem vorhandenen `source_final_state_sha256` entsprechen.

Für N25 ist der Terminalplatz 24, für N26 25. Für alle anderen Plätze gilt
`yi -> final_state.y[i]` und `wi -> final_state.w[i]`; am Terminal gelten
`tau -> final_state.y[N-1]`, `W -> final_state.w[N-1]`. Insbesondere wird tau
nicht mit y7 identifiziert. Die vier Nullgewichte 15,17,20,22 bleiben [0,0];
ihre Uhren bleiben frei. e, frühe Gewichte und q werden aus denselben
ursprünglichen gehaltenen Parameterintervallen übernommen. pbar wird nicht
aus Punktmitten rekonstruiert: C und sein Zeuge müssen davon unabhängig sein.
Die vollständige Platzzuordnung, Originalstrings und Zustandshashes werden
vor dem ersten Zeugenintervall in einem eigenen Eingabenregister protokolliert.

## 4. Genau 32 lokale Zertifizierungsversuche

Erst nach Hashfixierung des symbolischen Registers, seines Codes und des
Eingabenregisters wird der eine Zeuge je Ordnung auf den 16 zugehörigen
final_state-Boxen einmal bewertet. Die expandierte kanonische Termliste
wird in aufsteigender lexikographischer Reihenfolge ihrer Variablen-/Potenz-
Tupel summiert. Bruchkoeffizienten und alle Intervalloperationen verwenden
exakte `Fraction`-Arithmetik. Gerade Potenzen eines nullhaltigen Intervalls
haben Untergrenze null; sonst werden die exakten Endpunktpotenzen verwendet.
Keine Punktmitten, Dezimalrundung, Teilboxen, Verfeinerungen oder Faktorisierung
zur Verbesserung der Intervallgrenzen. Dezimalanzeigen werden nur nachträglich
nach aussen gerundet; sie sind nicht Teil des Zertifikats.

- Nullfreies Zeugenintervall: untere Rangschranke r auf der gesamten Box.
  Mit der globalen oberen Schranke: exakt Rang r.
- Null enthaltendes Intervall: `OPEN`, kein bewiesener Rangabfall.
- Fehlende Quelle, Argumentzuordnung oder nicht beseitigter ungesicherter
  Nenner: `NOT_CERTIFIED`, keine Ersatzdaten.

Die unabhängige Rechnung prüft dieselben vorher festgelegten Polynome,
Zustandszuordnungen und Intervalle, ohne Hauptimplementierung zu importieren.
Sie wählt keine neuen Minoren. Ihre Reproduktion wird getrennt ausgewiesen.

## 5. Belege, lesende Reproduktion und Grenzen

Hauptregister, Rangzeugensiegel, Intervallregister, unabhängige Ergebnisse,
Vergleich, Theorieaudit und Integration werden getrennt gespeichert.
Default/--check aller Prüfer ist lesend; ein versiegeltes Paket darf nicht
durch Schreibmodi verändert werden. Ein vollständiger Replay einschliesslich
der unveränderten Vorstudie und ein zweiter aus frischer ZIP prüfen jeweils
Dateimenge, Bytes und Änderungszeiten. Interne deterministische Prüfreferenz
und tatsächliche externe Laufnachweise bleiben getrennt. HTML wird auf Inhalt,
Struktur und lokale Links geprüft; eine visuelle Prüfung nur bei Ausführung
als solche bezeichnet.

Ein stationär bestätigter Rang sechs bedeutete sechs lokal unabhängige
mathematische Restabhängigkeiten bei festem frühen Paket a. Ein generischer
Rang allein genügt nicht. Es wird keine physikalische Freiheitsgradzahl oder
Anfangsregel abgeleitet. Keine neuen Wurzeln, Parameterpunkte, Bildschnitte,
Antwortblöcke, numerischen Skalen oder verbreiterten Domänen. Es wird keine
gemeinsame N25-/N26-Bildüberlappung gesucht und keine kontinuierliche Familie
zwischen den diskreten Archivgewichten unterstellt.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige
physikalische Anfangspräparation und gemeinsame Bildüberlappung NOT_PROVED.**
Ein weiterer Anschluss wird nur vorbereitet, Status `NEXT_CONTRACT_NOT_RUN`.
