# Unabhängige exakte Gegenrechnung des festen Blocknormtests

## Eingaben und Trennung der Implementierungen

Die Gegenrechnung liest ausschliesslich das ursprüngliche
`quellen/vorstudie/audit_intervalle/Antwortregister.json` mit SHA-256
`ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`.
Sie importiert weder Code noch neue Ergebnisregister der Hauptimplementierung.
Fallmenge, Zeilen, Spalten, ursprünglicher Status `OPEN`, Matrixgrössen und
kanonische rationale Endpunkte werden vor der Rechnung geprüft.

Genau die acht benannten Fälle bei m=20,21 werden verwendet. Die ersten vier
Spalten ihrer vollständigen Antwortintervalle bleiben unverändert. Jeder
extrahierte 4×4-Block erhält einen SHA-256-Inhaltshash der kompakten, nach
Schlüsseln geordneten UTF-8-JSON-Darstellung seiner ursprünglichen rationalen
Endpunktstrings.

## Getrennter Rechenweg

Alle Zahlen werden mit `fractions.Fraction` exakt berechnet. Die Inverse der
eintragsweisen Mittelpunktmatrix B0 entsteht aus Adjunkte und Determinante;
die Determinanten werden durch rekursive Laplace-Entwicklung berechnet. Es
gibt keine Pivot-, Skalierungs- oder Hilfsmatrixsuche. Beide Matrixidentitäten
P4 B0 = B0 P4 = I4 werden exakt geprüft.

Für D_ij = (B_ij,oben − B_ij,unten)/2 gilt eintragsweise
B = B0 + [−D,+D]. Wegen P4 B0 = I4 ist die exakte natürliche
Intervalleinschliessung von Z = I4 − P4 B gleich

```text
S_ij = sum_k abs(P4_ik) D_kj,
Z_ij = [−S_ij,+S_ij],
r4 = max_i sum_j S_ij.
```

Dieser Mittelpunkt-Radius-Rechenweg unterscheidet sich von der direkten
Endpunkt-Dot-Summe der Hauptrechnung. Das hier verwendete D ist die
4×4-Radienmatrix des Antwortblocks; es ist nicht die ursprüngliche
Skalierung der freien Variablen. B0 ist ebenso ausschliesslich der
4×4-Intervallmittelpunkt, nicht der früher gleichnamig bezeichnete
direkte Hesse-Block.

Der strikte Vergleich r4 < 1 entscheidet mit rationaler Arithmetik. Die
Dezimaldarstellungen werden danach durch ganzzahlige Division nach aussen
gerundet. Sie werden nicht für Entscheidungen verwendet.

## Ergebnis

Alle acht Mittelpunktmatrizen sind invertierbar. Alle acht Normhüllen sind
strikt kleiner als eins; somit sind die betreffenden Antwortblöcke uniform
regulär. Die folgenden Zahlen sind jeweils **nach oben gerichtete
18-stellige Dezimalschranken** für die exakten rationalen r4-Werte:

| Fall | Obere Dezimalschranke für r4 | Uniformes Determinantenvorzeichen |
| --- | ---: | --- |
| N25_heavy_20 | 0.002992698127175110 | Negativ |
| N25_heavy_21 | 0.002702333791706860 | Negativ |
| N25_light_20 | 0.480659441850348601 | Positiv |
| N25_light_21 | 0.098608136896293669 | Positiv |
| N26_heavy_20 | 0.002127963445309416 | Negativ |
| N26_heavy_21 | 0.002284771515869912 | Negativ |
| N26_light_20 | 0.026445150373245270 | Negativ |
| N26_light_21 | 0.212137862256396747 | Negativ |

Die stärkste Normhülle tritt bei N25_light_20 auf und bleibt unter
0.480659441850348601 < 1. Der frühere Leibniz-Befund von 24 zertifizierten
und acht offenen Fällen wird nicht überschrieben. Zusammen mit den acht
gesonderten neuen Zertifikaten sind alle 32 benannten Archivfälle erfasst.

**Die beiden neuen N26-light-Zertifikate sind negativ.** Der frühere positive
Befund für N26-light bei m=22,...,27 ist dadurch nicht verändert. Die
verschiedenen Vorzeichen an getrennt zertifizierten Gewichten beweisen ohne
einen durchgehend regulären und verbundenen stationären Zweig weder einen
singulären Zwischenparameter noch eine physikalische Schwelle.

## Prüfungen und Reproduktion

Der Prüfer führt zusätzlich zehn Gruppen synthetischer
Implementationskontrollen aus: exakte Adjunkte mit beidseitiger
Inversenidentität, singulärer Mittelpunkt, strikte Normschwelle unter/bei/über
eins, positive Radienfortpflanzung, gerichtete Dezimaldarstellung mit beiden
Vorzeichen, Zurückweisung einer negativen Norm, abweichender Quellenhash,
fehlendes Pflichtfeld, vertauschte Zeilenreihenfolge und umgekehrte
Intervallendpunkte. Diese Kontrollen verändern ausschliesslich frische
Objekte im Arbeitsspeicher; sie sind keine zusätzlichen wissenschaftlichen
Fallregister.

Erst nach Abschluss beider Rechnungen wurden die Ergebnisse durch
`vergleichen.py` miteinander verglichen. **Alle 816 primären rationalen
Skalareinträge stimmen exakt überein**: 256 B-Endpunkte, 128 Mittelpunktwerte,
acht Mittelpunktdeterminanten, 128 Inverseneinträge, 256 Z-Endpunkte,
32 Zeilennormen und acht r4-Werte. Zusätzlich stimmen alle acht Blockhashes,
Rangentscheidungen und uniformen Vorzeichen überein. Die unveränderten
ursprünglichen Determinantenintervalle und die rationalen Werte 1−r4 stimmen
ebenfalls überein; beide gerichteten Dezimaldarstellungen schliessen die
exakten Werte ein. Vier zusätzliche Kontrollen des Vergleichers weisen
einen falschen Quellenhash, eine fehlende Inverse, einen geänderten
Z-Endpunkt und ein geändertes Vorzeichen zurück.

```sh
python3 -B audit_unabhaengig/unabhaengig_pruefen.py --check
python3 -B audit_unabhaengig/vergleichen.py --check
```

Der normale Lauf und `--check` lesen nur. `--write` dient ausschliesslich
der anfänglichen Paketmontage und wird nach Vorliegen des übergeordneten
SHA256SUMS-Manifests zurückgewiesen. Das Originalregister bleibt auch
bezüglich seines Änderungszeitpunkts unverändert.

## Aussagegrenzen

Die unabhängige Rechnung ist eine getrennte interne Implementierung auf
denselben gepinnten Daten. Sie ist keine externe Replikation und kein
Beweisassistentenlauf. Der Mittelpunkt wird nicht als physischer Zustand
interpretiert; die Homotopie zum Beweis des Determinantenvorzeichens ist
keine behauptete physikalische Präparationsfamilie. Neue quantitative
Determinantenuntergrenzen werden nicht angegeben. Die zulässigen
Parameterbereiche, Skalen und Modellannahmen bleiben unverändert.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**
