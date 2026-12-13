# Statischer Codeaudit vor dem Dichtegleichungsversuch

Stand: 9. Dezember 2026. Der Audit hat Programme, Quellenbindungen,
Prüfplan und synthetische Kontrollen gelesen. Er hat keine ursprünglichen
Polynome konstruiert und keine wissenschaftlichen Boxen bewertet.

## Geprüfte finale Codefassungen

| Datei | SHA-256 |
| --- | --- |
| `Pruefplan.md` | `620be8f1be004737121485e6057bb29e56ba284234bafac0419823e643e21c94` |
| `hauptrechnung.py` | `9cbfdd5f5f5fa59d8c0e94e6183769538d875fe3384c99b86d00f19e2bb315b9` |
| `audit_unabhaengig/unabhaengig_pruefen.py` | `4c904e80c8699bdae6029ee6617a9d09c852c9b8ee5ba448691c8fa578f9c05b` |
| `audit_unabhaengig/kontrollen.py` | `10756db9c8f37c84d28f08e8c9c9314536d9ec9df9f238128778bc9fce55f0aa` |
| `integration_pruefen.py` | `79befe9c44b6f9998d81a5b7fbd8c206f3848d19ffe5fd0ef626d6391cc58ffe` |
| `lauf_protokoll.py` | `d1a285e13251e69242863c5b1128130933d1e00c2a2991beb820e4bf2fd0f0da` |
| `alles_pruefen.py` | `205d3bfb24292186f3457ab9e6d6effd2c79ebfab515809c0154629f7ad6f9f4` |
| `abschluss_beobachten.py` | `9d1d4325e7f1d60f4e78424d6dcc2760fdc355904e3880df7e29f9380ce3f7ff` |
| `paket_bauen.py` | `434d7db580ef0f1c8729eb11a9033fb562a7f95a8661514c4abe55a9b41701a1` |

**Finaler statischer Status: PASS.** Nach dem gemeinsamen Plan- und
Quellengate ist der festgelegte wissenschaftliche Erstlauf freigegeben.
Ein erfolgreicher tatsächlicher Lauf oder ein Delta-Befund wird durch
diesen Vorabaudit nicht behauptet.

## Vor der Ausführung gefundener und korrigierter Pinfehler

Die zuerst vorgelegte Hauptfassung hatte SHA-256
`5660572472b62eacaaa3182a336288015f1e0c3e5281f6ca202547acfaa355a5`.
Ihr PINS-Eintrag `quellen/faktorzeugen/Anschlussvertrag.md` war fälschlich
an den neuen Vertragshash b49dff77… gebunden. Dieser verschachtelte Pfad
bezeichnet weiterhin den älteren flow-Vertrag mit SHA-256
`8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d`.
Der neue Vertrag unter `quellen/delta45/Anschlussvertrag.md` bleibt
separat korrekt an b49dff77… gebunden.

Der Fehler wurde vor jeder wissenschaftlichen Konstruktion gemeldet und
ausschliesslich im betroffenen Pin korrigiert. Der finale Hauptcode hat
den oben angegebenen Hash 9cbfdd5f…. Seine vollständige literale
PINS-Tabelle wurde anschliessend durch reines Hashlesen gegen die
Originaldateien geprüft; alle zehn Einträge stimmen. Die Arithmetik wurde
dabei nicht ausgeführt. Der Koordinator bewahrt den früheren tatsächlichen
synthetischen Kontrollbeleg separat und hat die synthetischen Kontrollen
mit der neuen Codefassung erneut beobachtet. Ein früherer Beleg wird
dadurch nicht als Lauf der neuen Fassung ausgegeben.

## Mathematische Implementierungen

Die Hauptrechnung liest genau die Original-G-Zeilen 0/1 mit den Labels
density_w4/density_w5. Zusätzlich wird ihre unveränderte Identität mit
den entsprechenden F-Zeilen geprüft. Beide Labelregister und je neun
Quellterme werden gebunden. Die tatsächlich gespeicherten F/G-Einträge
und Labels wurden vom Theorieaudit nur lesend verglichen und stimmen.

Beide Implementierungen verwenden die vollständigen lexikographischen
46/48 Variablenslots. Die Hauptkonstruktion führt die feste Monomregel
für Hρ=Kδ45+E aus; die getrennte Gegenimplementierung eine sparse
Langdivision. Addition, Produkt und Nullbereinigung erfolgen rational.
Es gibt keine variable Division, alternative Zeilenwahl, Faktorisierung
oder zusätzliche Elimination.

Summe, Differenz, beide Rückidentitäten, Produktidentität und Rest-
substitution werden exakt geprüft. Die Gegenrechnung speichert alle
Koeffizientenzellen. Vollständige D4/D5/Sρ/Hρ/K/E-Termlisten bleiben
erhalten. E=0 wird nicht angenommen. Ein Nullrest benötigt die gleiche
Identitätsprüfung wie ein nichtnull Rest. y4-Freiheit von E und
pbar-Freiheit werden aus den tatsächlichen Termen geprüft.

Die Haupt- und Gegenarithmetik haben getrennte Programmkerne ohne
gegenseitige Importe. Die geerbte Herkunft des unabhängigen Kerns ist
im Gegenrechnungsplan offengelegt; dies behauptet keine externe Replikation.

## Quellen, Budget und Intervalle

Das Quellmanifest, der unveränderte Vertrag und seine Pins werden vor
der Rechnung geprüft. Die unabhängige Implementierung verlangt die
vollständige 369-Datei-Mitgliedschaft. Plan- und Symbolsiegeleingänge
werden intern geprüft; die zweite Phase kann nicht stillschweigend auf
eine andere Symbolregisterdatei umgelenkt werden. Erstlaufziele werden
vor jeder Rechnung auf Nichtexistenz geprüft.

Pro Ordnung bestehen ein 240-Sekunden-Alarm und zusätzliche monotone
Zeitkontrollen. Alle expliziten resultierenden Polynom-Dictionarys werden
nach Monombeiträgen gegen 200000 Einträge geprüft. Die Hauptrechnung
bereinigt einen Nullbeitrag vor dem Einfügen, die Gegenrechnung zählt
vor/nach Nullbereinigung. Der Monitor ist kein Gesamtprozess-Speicherbeweis.

Die Intervallphase liest nur ihre versiegelte Symbolik und dieselben
32 Originalzustände. Historische Zustandshashes, aktive Slots und
Koordinatenintervalle werden verglichen. Die Gegenrechnung prüft
zusätzlich alle Zustandsintervalle, Dimensionen, gehaltene Werte,
Variablenintervallhash und vier Nullgewichte.

Die vier Endpunktprodukte, ungeraden Potenzen, geraden Potenzen mit
Nulluntergrenze bei enthaltenem Nullpunkt und Intervallsummen sind
korrekt implementiert. Variablen-, Monom- und Fallfolge sind fest,
K wird jeweils vor E bewertet. Ein Nullpolynom erzeugt einen regulären
[0,0]-Datensatz mit leerer Spur. Sämtliche Potenz-, Produkt-, Monom-
und Summenintervalle werden gespeichert. Andere Polynome und neu
geschnittene Boxen werden nicht bewertet.

## Vollvergleich und wissenschaftliche Status

Der Symbolvergleich vergleicht sechs vollständige Polynome samt
Slot-/Zeilenangaben. Der Intervallvergleich vergleicht alle Spuren,
Originalzustandshashes und Variablenfolgen. Die Quellenketten verknüpfen
neuen Zustand, altes Faktorregister, altes A/R-Register und alten
Integrationsbefund. Die Quellenauditfelder Existenz=PASS und
M-Regularität=REGULAR_BY_EXACT_SCHUR_FACTORIZATION werden ausdrücklich
verlangt; deren Herleitung ist ein eigener Quellen-/Herkunftsaudit.

Die K/E-Klassifikation setzt die vorab festgelegten hinreichenden Regeln
korrekt um. K nullfrei und E=[0,0] liefert Delta null mit Rang OPEN.
E nullfrei liefert Delta nichtnull nur nach den Existenz-, geerbten
Faktor- und M-Regularitätsgates. K≡0 oder K=[0,0] mit nullfreiem E ist
NOT_CERTIFIED. Weitere Widersprüche mit archivierten Delta- oder A/R-
Intervallen werden zurückgewiesen. Es wird kein neues Kδ45+E-, A/R-
oder Minorintervall gebildet.

Ein Delta-Nullschluss setzt das separate Ergebnisfeld für den alten
stationären Rest auf ZERO_DERIVED_FROM_INHERITED_IDENTITY. Es wird weder
R als Nullpolynom ausgegeben noch w4=w5 behauptet. Gesamtrang und
physikalischer Status bleiben getrennt. Der neue Befund ersetzt keine
frühere Quelle und interpretiert frühere UNDECIDED-Befunde nicht als Fehler.

## Prozessbelege, Replay und Archiv

Der Erstlaufbeobachter führt den Kindprozess tatsächlich aus und
speichert vollständige Ausgaben, Hashes, UTC-Zeiten, Dauer, Exitcode und
Timeout. Vorhandene Belege werden nicht überschrieben; ein Timeout
wird nicht als PASS behandelt.

Der finale Prüfer prüft Manifest und Siegel, führt zwölf feste lesende
Stufen einschliesslich der unveränderten Vorstudie aus und vergleicht
vorher/nachher Dateimitgliedschaft, Inhalt, Änderungszeiten und Modi.
Die eigenen Symbol-/Intervallphasen werden mit --check wiederholt;
Ergebnisdateien werden nicht neu geschrieben. Bytecodeerzeugung ist
deaktiviert. Ein fehlgeschlagener Unterprozess oder unerwartete
Fehlerausgabe lässt den Gesamtreplay scheitern.

Der externe Abschlussbeobachter erzwingt einen neuen Record ausserhalb
des getesteten Pakets, prüft Exitcode, vollständige Ausgabe und zwölf
bestandene Stufen und vergleicht zusätzlich eigene Dateisnapshots.
Damit wird ein tatsächlicher Replay von einer deterministischen
Sollreferenz unterschieden. Die später zu erstellende Berichtsfassung
wird im finalen Paket zusätzlich über Manifest und --check gebunden;
deren visuelle Gestaltung ist nicht Gegenstand dieses Vorabaudits.

Der Archivbauer prüft Manifestmitgliedschaft, Hashes, CRC und sämtliche
ZIP-Inhalte gegen die Originalbytes. Sein Erfolg wird nicht als
wissenschaftlicher Replay ausgegeben. Erst die zwei geplanten echten
Abschlussreplays können diesen Nachweis liefern.

Nach Korrektur des genannten Quellenpins wurde kein weiterer
notwendiger Codeblocker gefunden. P3 HOLD und acht/60 NOT_RUN bleiben
unverändert.
