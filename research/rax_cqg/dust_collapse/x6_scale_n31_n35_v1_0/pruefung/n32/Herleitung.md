# N32 · Was entscheidet der alte Rand?

**Zwei unterschiedliche Anforderungen führen zu zwei unterschiedlichen Hindernissen.** Bleiben sämtliche alten Reaktionen unverändert, kann unter den folgenden freien Gleichungen keine positive Schicht hinzukommen. Erlauben wir einen im Voraus festgelegten Zuwachs der Randreaktionen, können schon drei neue Kinder auf zwei verschiedene Arten entstehen. Die Zweiarmrechnung prüft eine reduzierte Fassung der Wirkung.

[Prüfplan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · Python 3.12 mit `python3 -IBS test.py`

## 1 · Eine notwendige Bedingung für jede Fortsetzung

Sei P ein Ideal, also eine Vergangenheit, die alle Vorgänger ihrer Orte enthält. Q bezeichne die hinzugefügten Orte. Alle alten Felder und die Koeffizienten an alten Paaren bleiben fest. Für den [S1]-Staubterm setzen wir

    Fⱼ = 19 + Σᵢ≺ⱼ cᵢⱼ(tⱼ−tᵢ)²,      fᵢⱼ = cᵢⱼ wⱼ(tⱼ−tᵢ),
    Jᵢ = Σᵢ≺ⱼ fᵢⱼ − Σₖ≺ᵢ fₖᵢ,        Rᵢ = Jᵢ(P∪Q) − Jᵢ(P)  für i in P.

Jede Kante trägt zur Summe der Reaktionen null bei. Zur mit Zeiten gewichteten Summe trägt sie −cᵢⱼ wⱼ(tⱼ−tᵢ)² bei. Subtraktion der beiden Bilanzen entfernt sämtliche alten Paare. Für jeden Zeitursprung τ gilt daher

    Σᵢ∈P Rᵢ + Σⱼ∈Q Jⱼ = 0,
    Σᵢ∈P (tᵢ−τ)Rᵢ + Σⱼ∈Q (tⱼ−τ)Jⱼ = Σⱼ∈Q wⱼ(19−Fⱼ).

Verlangt man bei allen neuen Orten freie Zeiten ohne Quellen oder Steller und freie Gewichte, gilt dort Jⱼ = Fⱼ = 0. Sobald die Summe ihrer Gewichte positiv ist, können die alten Reaktionen also nicht alle gleich bleiben. Dies gilt auch für mehrere neue Schichten. Bei alter Zeitspanne L > 0 folgt durch Wahl der Intervallmitte als τ sogar

    Σᵢ∈P |Rᵢ| ≥ 38 Σⱼ∈Q wⱼ / L.

Für L = 0 ist das positive Moment unmöglich. Bei unveränderten alten Uhren und fixierten alten Steller- und Quellendaten müssen alle alten, zuvor erfüllten inneren Zeitgleichungen ihren Wert behalten. Also können dann nur offene alte Randorte die nötige Änderung tragen. Die Schranke gilt auch mit der Zeitspanne dieser Orte, sofern sie positiv ist.

**Geltungsbereich.** In der markierten Variante A sind die Anfangsreaktionen Ausgaben, und es gibt Anschlussdaten, feste Gewichte und externe Kräfte. Bei vorgegebenem neuem Jⱼ muss dessen Zeitmoment mitgezählt werden. Bei festen neuen Gewichten fällt die Forderung Fⱼ = 0 fort. Das Hindernis gilt auch nicht unverändert, wenn frühere Felder neu gelöst werden. Es schliesst insbesondere die archivierten Lösungen mit 25 und 26 Ereignissen nicht aus.

## 2 · Eine feste Last lässt die nächste Ordnung mehrdeutig

Wir wählen wie [N5] den unmarkierten Teil I = gD − Σⱼ wⱼFⱼ/2 mit c = (1,−9,16,−8,0,…) nach Zahl der Zwischenorte und D = N − Σᵢ≺ⱼ cᵢⱼ. Das gesamte alte Gebiet ist Rand. Seine Zeiten und Gewichte sind fixiert. Für die vollständige Lösung verlangen wir zusätzlich eine vorgegebene Reaktion J(P)+R am alten Rand. Dies ist eine Prüfung auf Verträglichkeit, keine weitere freie Variation der alten Zeiten. Ein externer Anschluss müsste bei Freigabe dieser Zeiten die entgegengesetzte Reaktion liefern.

Die Wurzel hat Zeit null. Auf sie folgen getrennt zwei Ketten. Wir schreiben t = hu mit h² = 19/3528 und h > 0. Alle alten Gewichte sind 1/8.

| Arm | Alte Uhren u nach der Wurzel | Vorgabe R/h |
|---|---|---|
| A | 17, 32, 48, 56 | −94, 128, −36, 2 |
| B | 8, 17, 32, 48, 56 | 0, −94, 128, −36, 2 |

Die Wurzel hat R = 0. Die Werte sind ein konstruiertes Beispiel, keine aus der Präparation von S1 hergeleiteten Kräfte. Für m ≥ 2 nehmen wir a ≥ 1 Kinder am Ende von A und b ≥ 1 am Ende von B mit a+b = m an. Alle Kinder sind untereinander unvergleichbar. Die neuen Zeiten und Gewichte werden unabhängig variiert.

**Konstruktion des stationären Punkts.** An einem Kind zählen nur die vier letzten alten Orte seines Arms. Vom ältesten zum jüngsten haben sie die Koeffizienten c = (−8,16,−9,1). Für die Kandidatenzeit 64h sind die Abstände in Einheiten h gleich d = (47,32,16,8). Direkt folgt

    Σc = 0,     Σcd = 0,     Σcd² = −3528.

Damit verschwinden F = 19 − 3528h² und J = −wh Σcd bei jedem neuen Kind. Tatsächlich bleiben beide Ausdrücke bei jeder gemeinsamen Verschiebung der vier Abstände desselben Kindes gleich. Die neuen Gleichungen allein legen die Uhr hier nicht fest. Diese Entartung ist Teil des Gegenbeispiels. Es gibt keine Behauptung über Störungsstabilität.

Ein Kind mit Gewicht w trägt zum alten R/h auf den letzten vier Orten seines Arms genau w·(−376,512,−144,8) bei. Der Ansatz w = 1/(4a) auf A und w = 1/(4b) auf B erfüllt folglich bei gleicher Zeit 64h **die ganze vorab festgelegte Last** für jede Aufteilung. Diese Gewichte erfüllen 0 < w < 1. Das Lastmoment ist 19/2. Ältere Gewichtsableitungen bleiben gemäss dem Präfixargument aus [N26] unverändert.

Jedes Kind erhöht D um 1 − Σc = 1 und den Staubwert um null. Bei festem m sind also selbst die vollständigen stationären Werte für jedes g identisch. Die Kinder von A haben fünf strikte Vorgänger, jene von B sechs. Die Anzahl der maximalen Ereignisse mit fünf Vorgängern ist a. Verschiedene a sind sogar ohne Fixierung der Vergangenheit unterscheidbar. Wir erhalten mindestens m−1 geometrisch verschiedene Fortsetzungen. Im Gegensatz zum Vergleich in [N11] ist hierfür kein Wechsel der Endgewichte als Steuerung des alten Randes nötig. Die Gewichte der Kinder sind hier freie Lösungsvariablen.

## 3 · Strom und Quellen

Als zusätzliche Bedingung gibt die Wurzel eine Einheit Modellladung ab. Ein Ort teilt seinen Bestand gleichmässig auf alle direkten Kinder. Die neuen Endorte speichern das Empfangene. Jeder Arm trägt 1/2. Jedes seiner a bzw. b Kinder erhält 1/(2a) bzw. 1/(2b). Die Gleichteilung ist für jede realisierte Ordnung dieselbe Vorschrift. Sie bestimmt nicht die Kinderzahl. Auf jedem Ideal stimmt die ausgehende Ladung plus der Bestand an bereits enthaltenen Endorten genau mit der eingebrachten Quelle überein. Ohne Wurzel sind alle drei Beiträge null. Die Zahl der Ideale ist 1 + (4+2ᵃ)(5+2ᵇ), da jeder Arm bis zur letzten alten Stelle ein Kettenpräfix und danach jede Teilmenge seiner Kinder zulässt.

Diese Ladung ist ein Zusatzfeld. Eine Identifikation mit dem vorzeichenbehafteten f wäre falsch. An den neuen Stellen gilt hier rechnerisch w = q/2, an der Wurzel w = q/8. Es wurde keine physikalische Masseneinheit gewonnen. Die Versorgung der alten Randkräfte ist eine andere Aufgabe als die Ladungsbilanz.

## 4 · Kontrolle und Entscheid

Die Rechnung zählt die Zwischenorte erneut und wertet alle Paarterme mit rationalem h² und J/h aus. Der Präfix hat D = 8 und Staubwert −365465/18816. Für m = 2 bis 8 fanden sich in der angegebenen Familie 28 Aufteilungen mit zusammen 8 110 Idealen. Bei m = 3 haben beide Fortsetzungen D = 11. In 56 Kontrollen blieben die freien Gleichungen trotz veränderter Zeit oder verändertem Gewicht eines Kindes erfüllt. Der alte Rand erkannte alle 56 Abweichungen. Das Verschieben einer alten Uhr verletzte in 28 Fällen die neuen Gleichungen. Die unterlassene Übertragung auf der letzten Kante verletzte jeweils die Strombilanz.

In der ursprünglichen S1-Fassung ist die markierte Ordnung Eingabe. Eine Auswahl zwischen verschiedenen Ordnungen und ein positiver Transportkern sind keine Variablen der angegebenen inneren Stationaritätsgleichungen. Die neue Rechnung zeigt zusätzlich, dass auch bei einer Öffnung der Ordnungswahl im reduzierten Modell die geprüften Anschlussbedingungen zusammen mit dem stationären Wert und einem erhaltenen Transport keine allgemeine eindeutige Wahl liefern. Eine Einschränkung auf andere Ordnungen, ein Mass auf Historien oder ein zusätzliches Geburtspostulat könnte die Alternativen unterscheiden. Der Befund ist intern und gilt für die genannten Voraussetzungen. P3 bleibt gesperrt.

[S1]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md
[N5]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n5/Herleitung.md
[N11]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/pruefung/n11/Herleitung.md
[N26]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/pruefung/n26/Herleitung.md
