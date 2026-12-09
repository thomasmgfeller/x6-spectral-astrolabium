# Vorab festgelegter vollständiger Ergebnisvergleich

Der Vergleichscode und dieser Plan werden getrennt mit SHA-256 versiegelt,
bevor beide neuen Intervallergebnisse gemeinsam gelesen werden. Dieser
Vergleich ersetzt weder Haupt- noch Gegenrechnung. Er führt keine
Faktorisierung, Polynomauswertung oder weitere wissenschaftliche Fallauswahl
aus. Die drei unabhängigen Rechen-Codedateien bleiben unverändert.

Vor dem Öffnen der Ergebnisse prüft der Vergleich die vollständigen
Hashbindungen und Rollen der beiden Intervallerstsiegel, des
Faktorisierungserstsiegels, des unabhängigen Produkterstsiegels und des
gemeinsamen Faktor-/Code-/Eingabensiegels. Die tatsächliche interne
Zeitfolge wird anhand der UTC-Felder geprüft. Diese interne Festlegung ist
keine externe oder blinde Präregistrierung.

Verglichen werden auf den 32 festgelegten Fällen sämtliche gemeinsamen
Fallfelder, beide Quellenhashes des Zustands und seiner Variablenintervalle,
die Zeugenhashes, Gamma, das neue Endintervall und das separat übernommene
alte expandierte Intervall. Die vollständigen Faktorlisten müssen exakt
übereinstimmen, einschliesslich IDs, Hashes, Vielfachheiten, sämtlicher
Monomintervalle, Faktorintervalle, Potenzen und Produktzwischenstände.

Jeder Term-Record wird vollständig verglichen: Koeffizient, voller
Exponentenvektor, sämtliche Variablenpotenzen und ihre Eingabeintervalle,
Monomproduktzwischenstände sowie Monomintervall und Summenzwischenstände.
Die Anzahl und Reihenfolge der Faktoren und Terme werden zusätzlich gegen
das bereits festgelegte Faktorenregister gebunden. Statusfelder und die
zusammengefassten Zahlen müssen ebenfalls übereinstimmen.

Die beschreibende Breiten-/Teilmengenanalyse der Hauptrechnung und der
zusätzliche Scope-Text der Gegenrechnung sind keine identischen
Ausgabefelder und werden nicht künstlich gleichgesetzt. Sie beeinflussen
keine Endpunkte. Alle verbindlichen Rechen- und Statusfelder werden geprüft.

Der Vergleich zählt vollständige gespeicherte Intervallfelder und
Endpunktvorkommen, auch wenn dieselbe rationale Zahl in einem Trace mehrfach
auftaucht. Diese Zähler bedeuten weder neue wissenschaftliche Bewertungen
noch statistisch unabhängige Daten. Die Zahl der wissenschaftlichen Fälle
bleibt 32 und die Zahl der festgelegten Zeugen zwei.

`--write` erzeugt einmalig `Vergleichsregister.json` und ein separates
tatsächliches Erstsiegel. Standardmodus und `--check` sind lesend. Ein
Mismatch stoppt ohne Ersatzrechnung. P3 bleibt HOLD; acht Pilotradien und
60 Prüfpunkte bleiben NOT_RUN. Ein Ausführungs-PASS wird nicht als
stationärer Rangnachweis ausgegeben.
