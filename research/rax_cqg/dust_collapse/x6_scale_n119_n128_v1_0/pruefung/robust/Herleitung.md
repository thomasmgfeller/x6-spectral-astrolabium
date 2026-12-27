# N124 · Wann versagt die aktive Regel?

Die [aktive Rechnung](../stabil/Herleitung.md) verwendet die unveränderte Zeile D aus N112. Als Belastungstest legen wir auf **beide** Arme dieselbe zusätzliche Differenz κ(2x[j]−x[j−1]−x[j+1]) auf der linken Seite der mit 128 multiplizierten Gleichung. Sie lässt eine gleichmässige Zeitverschiebung unberührt. Sie entspricht im Innern einer quadratischen Zusatzwirkung proportional zur Summe benachbarter Differenzquadrate. Nur die Strecke ändert sich. Im Regler bleiben die ursprünglichen Koeffizienten stehen. Wir nehmen eine konstante Stärke κ ≥ 0, gemeinsame fehlerfreie Stellhistorie und Start aus Ruhe an.

## Exakte Grenze für beschränkte Eingaben und Ausgaben

Schreibe X[j] = x[j+4], s für einen Verzögerungsschritt und L(s) = −s³(1−s)². Die Abweichung lässt sich exakt als zusätzlicher Eingang −κLX/128 lesen, den die Regel nicht kennt. Dieser Eingang ist strikt verzögert. Mit B aus N124 gilt deshalb kausal

    (128 + κ B L) X = 128 B p.

Sei M die Summe der Beträge der sieben Koeffizienten von B. Da die entsprechende Summe für L vier ist, gilt auf jedem endlichen Präfix

    max |X| ≤ M max |p| / (1 − κ M/32)   für κ M < 32.

Der effektive Eingang bleibt dann beschränkt, also auch die Befehle und der gemeinsame Speicher. Der kleinere der beiden Werte 32/M ist im gleichsinnigen Kanal κ* = 38,312622… . Der gegensinnige Kanal hat die hinreichende Grenze 9354,828469… . Dort wird keine Schärfe behauptet.

Im gleichsinnigen Kanal wechseln die Vorzeichen von B ab, beginnend mit Minus. Somit ist B(−1) = −M und L(−1) = 4. Bei κ* hat der Nenner eine einfache Nullstelle bei −1. Der Zähler ist dort ungleich null. Ein beschränkter alternierender Eingang hat selbst einen Pol bei −1 und erzeugt einen Doppelpol der Antwort. Beschränkte Koeffizienten würden bei s → −1 von innen höchstens wie 1/(1−|s|) divergieren. Oberhalb der Schwelle liefert der Vorzeichenwechsel zwischen −1 und 0 eine nicht wegkürzbare Nullstelle im offenen Einheitskreis. Dann genügt ein einzelner Impuls für unbeschränktes Wachstum. Damit ist κ* die exakte gemeinsame Grenze dieser einen Störfamilie.

## Massstab und Geltung

Schon κ = 39 verändert den gleichsinnigen zentralen Koeffizienten nur um 78 von 310600. Die Schwelle hat keine universelle Bedeutung für andere Störungen. Für κ = 0 betragen die scharfen Spitzenverstärkungen von p nach u etwa 4857,035 und 8,772. Das folgt aus der Summe der Beträge der Befehlskoeffizienten, erreichbar durch passend gewählte Vorzeichen um einen Zielzeitpunkt. Diese Grösse ist von der Antwort auf einen Einzelimpuls zu unterscheiden. Das [Programm](test.py) vergleicht auch die direkte Vorwärtsrechnung mit der geschlossenen Gleichung für beide Sektoren, vier Stärken und je 64 Schritte. Der Beweis ist unabhängig von dieser Testlänge.
