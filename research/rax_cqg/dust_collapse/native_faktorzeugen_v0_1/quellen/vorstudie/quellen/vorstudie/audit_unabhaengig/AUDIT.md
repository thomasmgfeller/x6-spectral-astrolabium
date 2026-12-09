# Unabhängige symbolische Gegenrechnung

## Herkunft und Trennung

Die Gegenrechnung liest die ursprüngliche komprimierte Rohquelle
`Stationaritaetsdaten.json.gz` mit SHA-256
`d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
Die feste Quelleninventardatei und der vor der Ergebnisrechnung versiegelte
Prüfplan werden gegen ihre Hashwerte geprüft. Alle **164 Dateien** des
vollständigen Vorgängersnapshots werden ebenfalls kontrolliert.

Der neue Hauptprüfer und das neue Hauptregister wurden vor der Erzeugung und
Hashfixierung dieses unabhängigen Ergebnisses weder gelesen noch importiert.
Die erste Fertigstellung ist in `ERSTVERSIEGELUNG.json` mit Code-, Register-
und Zusammenfassungshashes festgehalten. Dies ist ein interner zeitlicher
Nachweis, keine externe oder blinde Präregistrierung.

## Eigene Polynomarithmetik

Der Prüfer verwendet keine SymPy-Funktionen. Polynome bestehen aus einem
eigenen dünn besetzten Wörterbuch: Schlüssel sind lexikographisch sortierte
Variablen-/Exponentenpaare; Werte sind exakt gekürzte rationale Zahlen aus
`fractions.Fraction`. Addition, Multiplikation und Ableitung sind eigens
implementiert. Die kanonische Ausgabe führt nur von null verschiedene
Terme, reduzierte rationale Koeffizienten und eine feste Termreihenfolge.

Die vollständige Wirkung wird aus sämtlichen ursprünglichen Paarbeiträgen
aufgebaut, einschliesslich der rein gehaltenen Beiträge. Separat entstehen
die Dichte- und Flussresiduen aus der Kanteninzidenz. Ihre Gleichheit mit
`L Q_z` wird exakt geprüft. Die frühe Uhrreaktion entsteht als `−G_früh/19`
aus der Flussbilanz und stimmt mit `Q_e/38` überein.

Die vollständige Hesse-Matrix wird zusätzlich aus den lokalen zweiten
Variationen jedes einzelnen gewichteten Paarbeitrags zusammengesetzt.
Diese Route verwendet nicht die Ableitung der bereits zusammengesetzten
Wirkung oder der Residuen. Alle **4.420 Einträge** stimmen mit der eigenen
zweifachen Ableitung von Q überein.

## Tatsächliche Systeme und Prüfungen

Die festen Nullgewichte bleiben `w15,w17,w20,w22=0`; ihre Uhren bleiben
freie Argumente. `tau` und `y7` sind getrennte Variablen. Die ursprünglichen
sechs Änderungen des Paarkerns gegenüber dem geometrischen Kernel werden
exakt rekonstruiert und unverändert geprüft.

| Gegenstand | N25 | N26 | Gesamt |
| --- | ---: | ---: | ---: |
| Freie ursprüngliche z-Variablen | 28 | 30 | 58 |
| Gemischte Unbekannte `(z,l)` | 32 | 34 | 66 |
| Tatsächliche gemischte Gleichungen | 32 | 34 | 66 |
| Vollständiger unbekannten-Jacobian | 1.024 | 1.156 | 2.180 |
| Alle Eingabeableitungen nach `(e,c,pbar)` | 576 | 612 | 1.188 |

Alle tatsächlichen Gleichungen sowie die vollständigen Blöcke nach
Unbekannten und Eingaben sind gespeichert. Direkte eigene Ableitung und
Zusammensetzung aus der unabhängig aufgebauten Hesse-Matrix stimmen
eintragsweise exakt überein. Die Residuenordnung bleibt zuerst Dichte,
dann Fluss; insbesondere wird **J nicht mit H_zz gleichgesetzt**.
Beide Inversenidentitäten der konstanten Zeilenabbildung L werden exakt
geprüft. Die 32 Einträge der beiden direkten Blöcke `H_el` sind null.

Die vier frühen Gewichtskovektoren stimmen in N25 und N26 als Polynome
überein. Sie hängen ausschliesslich von den vier frühen Uhren ab.
Alle **376 Ableitungen nach den übrigen gemischten Argumenten** sind exakt
null. Diese Kovektoren liefern keine weiteren unabhängig frei
vorgebbaren Eingaben.

Der Zusatz `−38 pbar·e` besitzt bei gehaltenem e genau **66 verschwindende
Ableitungen nach den gemischten Unbekannten** beider Systeme. Er erzeugt
damit unter diesen Variationen keine frühe Kovektorgleichung. Der Prüfer
ändert kein Variationsprinzip.

## Reproduktion

Nach der getrennten Erstversiegelung beider Berechnungen wurde der
vollständige kanonische Datensatz `families` verglichen. **Alle 7.406
Polynomzellen in 30 Matrixregistern stimmen exakt überein**, einschliesslich
aller Nullzellen, Zeilen-/Spaltenlabels, Datenrollen, Masken und
Variablenreihenfolgen. Die 1.666 nichtverschwindenden Zellen enthalten
zusammen 5.535 exakt übereinstimmende rationale Koeffiziententerme.

Beide Erstversiegelungen werden dabei gegen die tatsächlich gespeicherten
Dateien geprüft. Fünf ausschliesslich im Speicher erzeugte Fehlerkontrollen
weisen einen fehlenden H_el-Block, vertauschte Residuenzeilen, einen
geänderten rationalen Koeffizienten, die Identifizierung von tau mit y7
und eine geänderte Nullgewichtsmaske zurück. Die beiden zuvor versiegelten
wissenschaftlichen Register wurden für diesen Vergleich nicht verändert.

```sh
python3 -B audit_unabhaengig/unabhaengig_pruefen.py --check
python3 -B audit_unabhaengig/vergleichen.py --check
```

Der Standardlauf und `--check` vergleichen Registerbytes, ohne zu schreiben.
`--write` dient nur der anfänglichen Montage und wird nach Vorliegen des
übergeordneten SHA256SUMS-Manifests zurückgewiesen. Fünf synthetische
Implementationskontrollen prüfen rationale Polynommultiplikation,
gemischte Ableitung, exakte Auslöschung und kanonische Darstellung; sie
sind keine zusätzlichen wissenschaftlichen Fälle.

## Geltungsbereich

Die Gegenrechnung belegt die endlichen symbolischen Systeme. Die
Regularität des ursprünglichen Innen-Jacobians und des vierdimensionalen
stationären Mischblocks stammt aus den unveränderten früheren
Zertifikaten. Die allgemeine Blockelimination und die lokale Existenzfolge
werden im gesonderten Theorieaudit behandelt.

Keine neue Nullstelle, kein neuer Parameterpunkt, kein Intervall, kein
Minor und keine numerische Skala wurden berechnet. Eine lokale Karte je
Ordnung belegt keine gemeinsame Kovektorbildmenge. Die sechs gehaltenen
späten und terminalen Argumente bleiben erforderlich. Die 18 Eingaben sind
mathematische Argumente, keine bereits identifizierten physikalischen
Freiheitsgrade.

Die Unabhängigkeit besteht in getrennten internen Implementierungen auf
denselben gepinnten Originaldaten und mit vereinbartem Ausgabeformat.
Dies ist keine externe Replikation und keine Beweisassistentenprüfung.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**
