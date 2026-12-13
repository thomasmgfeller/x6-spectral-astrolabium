# Unabhängiger Audit der sechs Argumente

## Ergebnis und Geltungsbereich

**Ausführung und vollständiger Vergleich: PASS. Generischer Rang: sechs für
N25 und N26. Stationäre Zeugenversuche: 32 OPEN, null Rang-sechs-Zertifikate.**

Die vorab festgelegte Rechnung ist vollständig reproduziert. Null liegt in
allen 32 Einschlussintervallen des jeweils festgelegten Zeugen. Das beweist
weder einen Rangabfall noch das Verschwinden dieses Zeugen an der stationären
Lösung. Die sechs stationären unabhängigen Einflussrichtungen sind mit diesem
Test nicht zertifiziert. Der generische Rang bleibt davon getrennt.

Der Audit wurde in einem eigenen Arbeitsordner erstellt. Sämtliche Dateien
können bytegleich als `audit_unabhaengig` in die neue Studie übernommen werden;
die Programme enthalten keine absolute Scratch-Pfadabhängigkeit. Es wurden
keine alten wissenschaftlichen Dateien verändert und keine Git-Aktionen
ausgeführt.

## Quellen und getrennte Erstversiegelungen

Die wissenschaftliche Ausgangsquelle der unabhängigen Ableitung ist die
ursprüngliche `Stationaritaetsdaten.json.gz`, SHA-256
`d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
Die vollständigen 197 Dateien der gemischten Vorstudie werden gegen deren
gepinnte Dateimenge und sämtliche SHA-256-Werte geprüft. Die bereits
unabhängig geschriebene allgemeine Fraction-Polynomarithmetik wird mit dem
Codehash `3632f4a8f4431fcdb1e30d19a6179db9d69bd349a8309ea8beecfe5f62c49f77`
übernommen. Ihre alte wissenschaftliche Ergebnisroutine wird nicht verwendet.

Die eigenen C-Blöcke wurden in `ERSTVERSIEGELUNG.json` vor Einsicht in neue
Hauptergebnisse fixiert. Der vorgeschriebene Bareiss-Lauf und seine Zeugen
wurden anschliessend in `RANGVERSIEGELUNG.json` ebenfalls vor Hauptdatenzugriff
versiegelt. Erst danach erfolgte der vollständige symbolische Vergleich.

Die Intervallauswertung begann erst nach Bekanntgabe des gemeinsamen
`Zeugenversiegelung.json`, SHA-256
`7f3bbb666268460d26f96f420d43003d970d4c4c4e85486712439b534e6f497d`.
Eigener Code, sämtliche Termintervalle und die Ergebnisdatei wurden in
`INTERVALLVERSIEGELUNG.json` fixiert, bevor das Hauptintervallregister oder die
darin enthaltene Bilanz gelesen wurde. Der Intervallvergleich ist separat
gespeichert und separat versiegelt. Diese lokale zeitliche Trennung ist
interne Implementationsunabhängigkeit, keine externe oder blinde
Präregistrierung.

## Eigene symbolische Rechnung

Die vollständige Wirkung Q wird aus allen ursprünglichen gewichteten Kanten
und dem Dichteterm aufgebaut. F wird zusätzlich unmittelbar aus der
Kanteninzidenz zusammengesetzt. Die Gleichheit mit den korrekten Ableitungen
`F=(Q_w,-Q_y/2)` wird exakt geprüft. Der frühe Uhrkovektor hat die unveränderte
Normierung `Q_e/38`. Die vier Kovektorbedingungen lauten `p_yi-pbari`.

`C=G_q` wird nach `q=(w7,w8,w9,w10,tau,W)` bei festem `u=(z,l)` und festem
frühen Paket gebildet. Eine zweite Zusammensetzung differenziert einzelne
Kantenbeiträge über ihre Slot-Inzidenz. Diese beiden unabhängigen Definitionen
innerhalb des eigenen Prüfers stimmen zellenweise überein. Insbesondere
bleiben tau und y7 verschiedene Argumentplätze; die Uhren an den vier festen
Nullgewichten bleiben frei.

| Symbolische Grösse | N25 | N26 |
| --- | ---: | ---: |
| Form von C | 32 × 6 | 34 × 6 |
| Alle Polynomzellen | 192 | 204 |
| Nicht verschwindende Zellen | 52 | 48 |
| Rationale Koeffiziententerme | 94 | 88 |
| Generischer Rang | 6 | 6 |
| Exakte Bareiss-Divisionen | 445 | 475 |
| Grösstes eigenes Zwischenpolynom, Monome | 926 | 926 |
| Grad des festen Zeugen | 6 | 6 |
| Expandierte Zeugenterme | 32 | 32 |

Die Polynomdivision ist selbst implementiert und verwendet eine zulässige
Graded-Lex-Ordnung der vollständigen Exponentenvektoren. Das kanonische
Dateiformat verwendet separat die vereinbarte lexikographische Ordnung der
dünn besetzten Variablen-Potenz-Tupel. Jeder Quotient wird durch exakte
Rückmultiplikation geprüft.

Die Pivotregel ist die im Hauptplan vorab fixierte Regel. Es gibt keine
numerischen Proben und keine alternative Zeugenwahl. Die ursprünglichen
Zeilenindizes in Pivotreihenfolge sind für N25 `[14,15,16,18,12,13]` und für
N26 `[15,16,17,19,13,14]`. Die Beschriftungen lauten in beiden Fällen
`flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y5`; die Spalten sind
`[0,1,2,3,4,5]` in der festgelegten q-Reihenfolge.

Die direkte Leibnizsumme der jeweiligen ursprünglichen Unterdeterminante
stimmt exakt mit dem letzten Bareiss-Pivot überein. Alle Pivots, vorherigen
symbolischen Divisoren, Zeilentausche, Restmatrizen und ihre Hashwerte sind
gespeichert. Die endgültigen Zeugen haben keine ungekürzten variablen Nenner.
Die sechs Spalten liefern die globale obere Ranggrenze sechs.

Der nachgelagerte Vergleich umfasst sämtliche 396 C-Zellen einschliesslich
aller rationalen Koeffizienten, Monome, Labels und Argumentrollen, die zwölf
Pivot- und zwölf Divisorpolynome, alle zwölf historischen Arbeitsmatrizen
sowie beide expandierten Zeugen. Die Hauptrechnung hasht bei den
Arbeitsmatrizen nur die Einträge, der unabhängige Rangprüfer zusätzlich deren
Labels. Der Vergleicher rekonstruiert beide Serialisierungen ausdrücklich;
die unterschiedlichen Hashkonventionen werden nicht als Gleichheit behauptet.

## Eigene Intervallrechnung und Endpunktvergleich

Die Quelle sind ausschliesslich die letzten archivierten `final_state`-Boxen
der 32 vorgeschriebenen Fälle, in der Reihenfolge N25/N26, heavy/light,
m=20,…,27. Jeder vollständige Zustand wird gegen seine Originalquelle, das
alte Antwortregister und das versiegelte Eingabenregister geprüft. Die
Argumentzuordnung wird selbst rekonstruiert und erst danach mit dem
Eingabenregister abgeglichen. Keine pbar-Box wird erfunden.

Es werden 1.632 ursprüngliche Koordinatenintervallpaare, 1.504 aktive
Argumentintervallpaare, 128 feste Nullgewichtsintervalle und alle 32
Zustandshashketten geprüft. Jede Bewertung verwendet das eigene versiegelte
Zeugenpolynom, seine unveränderte expandierte Termreihenfolge und eigene
exakte Fraction-Intervalloperationen. Gerade Potenzen nullhaltiger Intervalle
haben die Untergrenze null. Alle 1.024 Termintervalle und die 1.024 kumulierten
Teilsummen werden gespeichert.

Der nachgelagerte Vergleich bestätigt exakt sämtliche 1.024 Termintervalle,
32 Endintervalle, 32 Zustandshashketten und 1.504 Argumentintervalle. Alle
Entscheidungen stimmen überein. `CONTAINS_ZERO` im unabhängigen Register und
`UNRESOLVED` im Hauptregister sind ausdrücklich als dieselbe Vorzeichenrolle
abgebildet. Die 32 nachträglichen Dezimalanzeigen der Hauptrechnung werden
zusätzlich durch rationale Abrundung beziehungsweise Aufrundung kontrolliert.
Sie gehen nicht in die Zertifikate ein.

Es wurden keine zusätzlichen Zeugen, Minoren, Punktmitten, Verfeinerungen,
Teilboxen, Nullstellen, Parameterpunkte oder numerischen Skalen verwendet.
Die Gegenrechnung und ihre Wiederholung prüfen dieselben 32 wissenschaftlichen
Versuche; sie schaffen keine zusätzlichen ausgewählten Fälle.

## Reproduktion

Vom Wurzelordner der neuen Studie aus:

```bash
python -B audit_unabhaengig/symbolisch_pruefen.py --source-study quellen/vorstudie --check
python -B audit_unabhaengig/rang_pruefen.py --source-study quellen/vorstudie --main-plan Pruefplan.md --check
python -B audit_unabhaengig/vergleichen.py --main-root . --check
python -B audit_unabhaengig/intervalle_pruefen.py --main-root . --check
python -B audit_unabhaengig/intervalle_vergleichen.py --main-root . --check
```

Alle fünf Programme sind standardmässig lesend und benötigen aktive
Assertions. Die Schreibmodi lehnen die Änderung erstversiegelter Ergebnisse
ab. Die ausgeführten lesenden Gegenprüfungen erhielten Dateimenge, Bytes und
Änderungszeiten. Die Prüfung dieser Auditkomponenten ersetzt nicht die vom
Gesamtpaket separat auszuführenden vollständigen Replays aller Vorstudien.

## Grenzen

Die Haupt- und Gegenrechnung teilen Rohdaten, mathematische Konventionen,
Pivotregel und kanonisches Datenformat. Ihre wissenschaftlichen
Implementierungen bleiben getrennt; Hauptmethoden werden nicht importiert.
Die generische Rangprüfung ist eine Rechnung über dem rationalen
Funktionenkörper. Ihre Übertragung auf die stationären Punkte benötigt den
separaten lokalen Nachweis, der hier für alle 32 festen Zeugenversuche offen
bleibt. Die vorhandene Regularität von M ist eine Voraussetzung der
Interpretation über `D_q u=-M^-1 C`.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik werden nicht hergeleitet.
Eine gemeinsame vollständige physikalische Anfangspräparation und eine
gemeinsame N25-/N26-Bildüberlappung werden nicht bewiesen. Der nächste Vertrag
wird in diesem Audit nicht ausgeführt.
