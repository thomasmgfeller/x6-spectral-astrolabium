# N864–865 · Eine Uhr und ein gemeinsamer Vergleichswert

## N864 · Lokale Rekonstruktion

[read](lesen.py) erhält ausschliesslich die gemessene Änderung der W-Uhr und die Zeit der gemeinsamen Referenz. Sie zieht den in [referenz.py](referenz.py) definierten Wert ab. Ist die Differenz kleiner als −2·10⁻⁷, lautet die Antwort Ja. Über +2·10⁻⁷ lautet sie Nein. Beide Grenzen selbst gehören zum unentschiedenen Bereich. Die [Fehlerrechnung](Fachpruefung.md) ist eine Bedingung an die Messung.

Der Test verschiebt beide Enden aller Signalintervalle um beide Extremwerte des gesamten Fehlerbudgets. Weil nur die Differenz eingeht und die Regel monoton ist, deckt das auch alle Zwischenwerte ab. Beim synthetischen Aufruf von read wird derselbe Referenzwert addiert und subtrahiert. Das testet die Entscheidungslogik. Den Bezug zur wirklichen Bewegung liefern getrennt die Einschliessungen von W und die Fehlerschranke des Polynoms. Die Startanzeige muss gespeichert oder durch ein äquivalentes Differenzmessgerät bereitgestellt werden. Der Leser unterscheidet weder Kopien noch beliebig markierte Paare.

## N865 · Gleichzeitige Abweichungen in Versuch C

Dieser zusätzliche Belastungstest verändert N863 nicht. Die 198 Stammorte einschliesslich ihrer Präparation bleiben fest. Für jeden der 14 übrigen Orte sind die folgenden Fehler unabhängig in beiden Richtungen erlaubt.

| Uhr | Fehler bei Start | Geschwindigkeitsfehler bei Start |
|---|---:|---:|
| Neun X, Z | 10⁻⁶ | 10⁻⁵ |
| Festgehaltene U | 10⁻⁷ | 0 |
| W | 10⁻⁷ | 10⁻⁶ |

Zusätzlich betrachten wir als Störmodell stetige, zeitabhängig vorgegebene Fehler von höchstens 10⁻⁶ im Gewicht w je dieser 14 Orte. Sie addieren sich zur jeweiligen momentanen algebraischen Lösung. Sie sind keine neuen freien Anfangsgewichte im Variationsmodell. Die Störungen sind unabhängig von den angenommenen Ablese- und Zeitfehlern. Der Test erlaubt auch ungleiche X- und U-Uhren. Ein unbekannter Zeitversatz der Ablesung ist nur gedeckt, wenn die tatsächliche Ablesezeit im Fenster bleibt und die relative Abweichung der Referenzzeit höchstens 3·10⁻⁷ beträgt.

[lesen.py](lesen.py) rekonstruiert den vollen Graphen für die 16 Belegungen wie in [Kontrolle.md](Kontrolle.md). Die Hüllen für X, Z, W haben Radien 0,025, 0,015, 0,002 um die nominellen Startwerte. Wir erweitern die Austrittsschranke um Anfangs- und Geschwindigkeitsfehler. Der Faktor L im Übergang zu m = Lw wird mitgeführt. Die 296 Masken erfüllen weiter alle Ordnungs-, Gewichts-, Schutz- und Lastbedingungen. Durch stetige Zeitabhängigkeit und lokale Lipschitzstetigkeit in den Ortsvariablen bleibt das Anfangswertproblem eindeutig.

Schreibe H = 0,01, a = 0,005. Die Ableitungen der ungestörten W-Kraft entlang der Verbindungsstrecke zum Nullversuch erfüllen P = ∂W R_W > 0 und N = −∂Z R_W > 0. Pro U ist |∂U R_W| = |m_W + 2(W−U)F_W| < 70. Der reine Anteil der Z-Beschleunigung in der W-Differenz hat nach zweimaliger Doppelintegration mindestens den Betrag

    min |R_Z| · min N · a⁴/24.

Hier gilt die Schranke für die bereits gestörte Z-Kraft. Die positive Rückkopplung über P erhält das Vorzeichen dieses Teils. Für die übrigen Terme sei P* bzw. N* das Maximum der jeweiligen Hülle. Der anfängliche W-Fehler verschwindet aus der gemessenen Änderung, wirkt aber in der Kraft. Im Supremum ergibt die geometrische Reihe für den Integraloperator mit Norm höchstens P*H²/2

    B = P*·10⁻⁷ + N*·(10⁻⁶ + H·10⁻⁵) + 3·70·10⁻⁷ + L·10⁻⁶ max|F_W|
    Fehler ≤ (H·10⁻⁶ + B H²/2)/(1 − P*H²/2).

Der Beitrag ist höchstens 5,63·10⁻⁸. Nach seinem Abzug beträgt die gesicherte minimale Signalamplitude noch 9,869·10⁻⁷, vor Ablesefehlern. Die Z-Trennung bleibt erhalten. [lesen.json](lesen.json) gibt alle Schranken in Einheiten 10⁻¹⁰ an. Dies ist ein hinreichender Bereich. Exakte Gleichheit in A setzt identische Vorgaben am Empfänger voraus. Bei unabhängigen Präparationsfehlern ist solche Gleichheit nicht zugesichert.
