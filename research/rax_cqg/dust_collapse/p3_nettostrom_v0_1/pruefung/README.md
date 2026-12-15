# X6 · Nettostrom an Ereignis 7

X6_Nettostrom.html ist der eigenständige Bericht für Tablet und Desktop. Nachweis.md enthält die Textfassung. Der Messwert ist eine Reaktion auf die gemeinsame Verschiebung von vier Modelluhren. Die Bilanz liefert einen Bedarf. Die unabhängige physikalische Quelle bleibt offen.

## Reproduktion

Im entpackten Ordner X6_Nettostrom mit Python 3.12 und der Standardbibliothek starten. Keine Python-Optimierung einschalten. Die numerische Prüfung funktioniert offline.

~~~sh
python3 -I -B -S verify.py --data-only
~~~

Für Lean 4.24.0 und Mathlib in einer neuen Umgebung mit Git und Elan zunächst die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

~~~sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
~~~

Mit lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. Der Referenzlauf verwendet das Quellarchiv des Mathlib-Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 ohne Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Abhängigkeitsmanifest von Mathlib, bei einem Git-Checkout auch den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 verwenden.

Der reguläre Lauf prüft die vier Ergebnisdateien, übersetzt alle fünf Lean-Module in einem leeren Verzeichnis und vergleicht den Axiomenbericht. Warnungen führen zum Abbruch. Zulässig sind propext, Classical.choice und Quot.sound. --full wiederholt zusätzlich die numerischen Prüfungen von #537 und dessen Vorstudien. Prueflauf.txt enthält das Protokoll des vollständigen Referenzlaufs mit 22 Dateien vor Ergänzung von Bericht, Text, Anleitung und Protokoll. SHA256SUMS erfasst alle 26 Nutzdateien ausser sich selbst.

## Eingaben und Ergebnisse

- eingang.py kontrolliert das unveränderte [Archiv aus #537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/537) mit dem SHA-256-Wert 59630b9a72e8c7e14ff959b552b21c5ec1ec81b529ead1f3f23c964ab37e5168 und entpackt die notwendige Vorgängerkette.
- Eingaben.json enthält 52 frühe Pakete mit W, 16 Uhren und 10 Gewichten, verknüpft durch den SHA-256-Wert der Einzelpakete in der Kodierung vergleich.enc. Keine Felder für die Ausgangszeiten, Zielgewichte, tatsächliche Ordnung oder die vorgegebenen Lasten.
- messer.py enthält die Auslese. Strom.json enthält die Eingrenzung current und die sieben Summanden terms in der Reihenfolge J₀, J₁, J₂, p₃, p₇, Summe auf Z und J_T. moments bezeichnet A,B,C,D,E, times die Zeiten bei 21, 23 und T. age und wrong_age sind jeweils t_T−t₄ der angenommenen und der verworfenen Ordnung.
- vergleich.py bereitet Fälle vor, trennt die Auslese vom Vollvergleich und kontrolliert die alte und die erweiterte Dynamik. Quellen.json enthält die zehn neu berechneten Lösungen mit dem Zusatz −linear · ℓ − slope · (ℓ−7)²/2. state enthält N Zeiten, N Gewichte und die Feldwerte an 8, 9, 10, T. prep enthält die Randdaten der Hauptfälle von #536.
- Kontrolle.json enthält die 52 Vergleiche und die zwei Referenzanalysen. read und cut sind Intervalle der frühen bzw. direkten Messung. given kennzeichnet die vorgegebene oder von der Hilfsuhr erzeugte Last. Bei den beiden Referenzen fehlt eine vorgegebene Last. OUT markiert Überschreitungen der Stellgrenze. original.rows gibt f, g und d* pro Glied an. B bezeichnet hier den frühen Zähler R, D die Abstandskombination D₀, gap den Unterschied w₉−w₈ und preload die notwendige Summe der Ruhedauern. minimum_error ist eine untere Schranke. Bei unzureichender Auflösung steht unter precision der Wert null.
- zahlen.py erzeugt die gerundeten Tabellenzeilen in X6Strom/Zahlen.lean erneut. Audit.lean und Axiome.txt kontrollieren alle 59 neuen Sätze einschliesslich der beiden ganzzahligen Prüfungen.

Lizenz und Übernahmen sind in LICENSE und NOTICE ausgewiesen.
