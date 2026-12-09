# Unabhängiger Ergebnis-Nachaudit: Dichtegleichungen und δ45

**Audit PASS. Auf allen 32 übernommenen stationären Lösungsmengen gilt
δ45 = y4−y5 = 0. Der bisherige feste Minor ist dort null; der Rangstatus
der vollständigen Matrix bleibt in allen 32 Fällen OPEN.**

Dieser Nachaudit liest ausschliesslich bereits gespeicherte Symbol-,
Identitäts-, Intervall-, Vergleichs-, Siegel- und Prozessrecords. Er
konstruiert kein Originalpolynom neu und wiederholt keine Boxbewertung.
Der vollständige maschinenlesbare Nachweis mit 21 Eingabehashes und allen
32 Fällen steht in [NACHAUDIT.json](NACHAUDIT.json).

## 1. Exakte gespeicherte Symbolergebnisse

Die vollständigen sechs Polynomlisten stimmen zwischen Haupt- und
Gegenrechnung überein. Beide Ordnungen verwenden die Originalzeilen
`density_w4` und `density_w5`, nullbasierte G-Indizes 0/1, und die volle
aktive Variablenfolge mit 46 beziehungsweise 48 Einträgen.

| Ordnung | D4 | D5 | Sρ | Hρ | K | E |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N25 | 9 | 9 | 13 | 8 | 4 | 0 |
| N26 | 9 | 9 | 13 | 8 | 4 | 0 |

E ist in beiden Registern eine explizite leere Termliste. Die bestandenen
vollständigen Identitäten enthalten sowohl Hρ = K·(y4−y5) + E als auch
E = Hρ|y4=y5. Somit ist **E≡0 als Polynom** dokumentiert; das Ergebnis
beruht nicht auf einem bloss kleinen numerischen Rest.

Der Nachaudit prüft alle vorhandenen Identitätszellen auf gleiche linke
und rechte Koeffizienten sowie Differenz null. Die sechs Identitätsprüfungen
enthalten zusammen 94 Koeffizientenzell-Vorkommen. Die Restsubstitution
zweier Nullpolynome hat eine leere Zellliste und einen bestandenen
Identitätsstatus. Die y4-Freiheit von E und die pbar-Freiheit der Quellen
sind ebenfalls bestätigt. Die 86 verglichenen nichtverschwindenden
Koeffizientenzellen der sechs Ergebnislisten sind ein anderer Zähler.

## 2. Alle 32 K/E-Intervalle und der zulässige Schluss

In jedem Fall ist die gespeicherte obere K-Grenze strikt negativ. Die
gültige Einschliessung beweist deshalb **K < 0 auf der vollständigen
jeweiligen Archivbox**. Alle E-Datensätze lauten exakt `[0,0]` mit leerer
Monomspur. Sie zählen jeweils als die vorgesehene zweite Bewertung.

Auf der ursprünglichen stationären Lösungsmenge gelten D4=D5=0 und
damit Hρ=0. Zusammen mit der geprüften Identität und E≡0 gilt dort
K·δ45=0. Die zertifizierte Nullfreiheit von K erzwingt δ45=0.
Dies ist genau die registrierte Nullregel; eine Intervalldivision oder
eine neue Boxverengung ist dafür nicht erforderlich und wurde nicht
ausgeführt.

Die übernommenen Delta-Intervalle enthalten in allen Fällen null.
Der neue Schluss widerspricht daher keiner übernommenen
Zustandseinschliessung. Die Existenz- und M-Regularitätsstatus sind
getrennt dokumentiert. Die vollständigen `source_final_state_sha256`
stimmen zwischen neuer Intervallrechnung, neuer Integration, alter
Flow-Studie und Faktorzeugenregister überein.

Der geerbte feste Minor enthält den Faktor δ45 und verschwindet deshalb
auf diesen stationären Lösungsmengen. **Daraus folgt kein Gesamtrangabfall.**
Es wird kein anderer Minor ausgewählt, keine vollständige Rangrechnung
nachgeholt und kein exakter Rang für C oder Dq u angegeben. Alle
entsprechenden Rangfelder bleiben offen beziehungsweise ohne Zahlenwert.

## 3. Was für den bisherigen Rest R folgt

Die alte exakt geprüfte Flow-Identität H = A·δ45 + R bleibt erhalten.
Sie gilt an denselben ursprünglichen stationären Lösungen mit H=0.
Der jetzt bewiesene Schluss δ45=0 liefert deshalb dort logisch R=0.
Alle 32 Integrationsrecords weisen dies korrekt als
`ZERO_DERIVED_FROM_INHERITED_IDENTITY` aus.

Dieser Schluss macht das alte R-Polynom nicht zu einem Nullpolynom.
Seine acht nichtverschwindenden Terme bleiben in beiden Ordnungen
erhalten. Auch die alten A/R-Intervalle sind unverändert übernommen;
sämtliche alten R-Intervalle enthalten null weiterhin strikt im Innern.
Es wurde weder ein neues R-Intervall berechnet noch die Gleichheit in
eine Zustandsbox eingesetzt. **Eine Gleichheit w4=w5 oder eine
physikalische Austausch-Symmetrie wird nicht abgeleitet.**

## 4. Vollständiger gespeicherter Vergleich

Die Case-Payloads beider Implementierungen stimmen vollständig überein,
einschliesslich aller exakten Quell-, Potenz-, Produkt- und Summenintervalle.
Die unveränderte Folge lautet N25/N26, heavy/light, m=20,…,27.

| Geprüfte Grösse | Anzahl |
| --- | ---: |
| Verglichene nichtverschwindende Polynomkoeffizientenzellen | 86 |
| Geprüfte unabhängige Identitätszell-Vorkommen | 94 |
| K/E-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze je Implementierung | 128 |
| Gespeicherte Variablenpotenzschritte je Implementierung | 128 |
| Vergleichene Intervallfeld-Vorkommen | 960 |
| Entsprechende Endpunktvorkommen | 1920 |
| Fälle mit strikt negativem K und E-Intervall [0,0] | 32 |
| Stationäre Delta-Nullschlüsse / stationäre Minor-Nullschlüsse | 32 / 32 |
| Logische stationäre Nullschlüsse für das alte R | 32 |
| Offene Gesamtrangstatus | 32 |
| Behauptete Gleichheiten w4=w5 | 0 |
| Abweichungen zwischen Haupt- und Gegenrecords | 0 |

Feld- und Endpunktvorkommen enthalten Wiederholungen in den Rechenspuren;
sie sind keine zusätzlichen wissenschaftlichen Fälle. Die K/E-Intervalle
bleiben gültige Einschliessungen; ein zusätzlicher Nachweis exakter
Ganzboxbilder wurde nicht ausgeführt.

## 5. Siegel, Erstläufe und Reichweite

Alle Dateihashes der vier Siegel sind gültig. Das Plansiegel bindet
395 Dateien vor beiden Symbol-Erstläufen. Beide Symbolergebnisse sind
vor ihrem Vergleich versiegelt; die geprüften Identitäten sind vor
beiden neuen Intervallläufen gebunden; beide Intervallergebnisse sind
vor dem Vollvergleich versiegelt. Die protokollierte Reihenfolge stimmt.

Alle sechs tatsächlichen Prozessrecords haben Exitcode 0, keinen Timeout
und leere Fehlerausgaben. Die gespeicherten stdout-/stderr-Hashes stimmen.
Interne Zeitstempel sind keine externe Präregistrierung. Eine externe
Replikation oder formale Beweisassistenz wird nicht behauptet.

Alle 21 gelesenen Eingabedateien blieben byteidentisch. Der Nachaudit
führt keine weiteren wissenschaftlichen Konstruktionen oder Bewertungen,
Quotientenintervalle, Restfaktorisierungen, Kontraktionen oder Minorenwahlen
aus. Die abschliessenden beobachteten Gesamtreplays gehören zu einem
separaten Ausführungsnachweis und werden hier nicht vorweggenommen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
