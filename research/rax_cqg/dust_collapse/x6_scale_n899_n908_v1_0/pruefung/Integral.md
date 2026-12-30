# N899–N902 · Unabhängige Integralrechnung

[Prüfplan](Pruefplan.md) · [Lokale Regel](Algebra.md) · [Programm](integral.py) · [Intervalle](integral.json) · [Vorgänger](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dc34f617db8a864d9abd87ef29c45b16b04c6611/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/pruefung/Probe.md)

## Welche Null war bisher geprüft?

[probe.py](probe.py) schliesst die Störung des Plusarms gegenüber der nominellen Nullbahn universell ein. Das Programm kombiniert diese Hülle mit gestörten **Nichtnull**signalen und berechnet am Fensterbeginn einen speziellen Nullzeugen. Der Eintrag `witness` in [probe.json](probe.json) bezeichnet genau diesen Start. Die Nullwerte aus [kontrolle.py](kontrolle.py) gelten bei nomineller Präparation. Keiner der beiden Datensätze liefert die maximale Nullanzeige des Impulslesers unter unabhängigen Fehlern auf beiden Seiten.

Die neue Gegenrechnung verwendet diese beiden Programme als rationale Bausteine. Sie liest keine Ergebnisdatei ein und importiert weder den Taylorrechner noch seine Hilfsprogramme. Aufruf mit `python -IBS integral.py`. Alle Grenzen in [integral.json](integral.json) sind nach aussen in Einheiten von 10⁻¹³ gerundet. Die Reihenfolge der Impulse ist W, Y.

## Mechanik ab Start und freie Eingaben

`classes` erzeugt die 55 Summen dreier Permutationsmatrizen und zählt jedes wählbare Tripel der neun Kantenplätze, auch bei gleichen Kanten. Es verbleiben 232, 48 und 16 Fälle mit null, einem und zwei gemeinsamen direkten Elternorten. Die 16 früheren Ausfälle sind eingeschlossen. Die Spalten der 216 Orte werden für 16 Häufigkeitslisten geprüft. Eine Vertauschung innerhalb gleicher Anschlussarten ändert weder die Intervallsummen noch die unabhängigen Fehlerboxen. Der ergänzende Lauf von `kontrolle.py` transportiert alle 4620 Tripel samt Kopien unter 72 Umbenennungen einschliesslich Tausch der Seiten. Die 332640 Transporte sind keine zusätzlichen unabhängigen Messungen.

`whole` in probe.py prüft die gestörten Graphhüllen, strikte Zeitordnung und innere Gewichte. Die Stammspalten für den Schutz 118/36/2 bleiben unverändert. Die Reaktion der 198 Halter ist jeweils die negative Ortskraft. Einschliesslich der Stammorte liegt der maximale Graphbetrag unter 22 325. Für Z wird bei Vorgabe zusätzlich die Schranke für die innere Last plus 200 gegen 25 000 geprüft. In C liefert fünfmaliges Einsetzen integrierter Ortshüllen für bewegte X, Z, W und Schieber eine Beschleunigungshülle B für Z. Die Z-Änderung bleibt bei allen Nichtnullfällen im Fenster betragsmässig über 0,0005.

`proof_box` prüft die beiden Vergleichsgruppen einschliesslich des frei bewegten Eingangskörpers. Die Einzelreaktionen haben Betrag unter 28,491, die Differenz unter 2,195. Mit H = 0,010 schliesst 10⁻⁶ + Hη + 2,195 H²/2000 < 1,22·10⁻⁶ die Lagehülle für d. Die Zusatzlasten bleiben unter 566. Es gelten |c| ≤ 0,003, |Ω−10| ≤ 1 und Wärme unter eins. Lage-, Geschwindigkeits- und Speicherhüllen bilden sich durch Integration nach innen ab. An Startgrenzen der Geschwindigkeiten gelten die strengeren Wachstumsgrenzen aus der Beschleunigung. Das polynomiale Feld hat innerhalb dieser Hüllen eine eindeutige Fortsetzung bis H. Die historischen Beweise und Gleichungen sind im verlinkten Vorgänger dokumentiert.

## Nullhülle für **alle** Startstörungen

Für konstantes Signal gilt δz = 0. Für den Plusarm wird unabhängig davon |δz| ≤ 1,22·10⁻⁶ eingesetzt, einschliesslich einer unabhängig gestörten Minusgruppe. Jede Bahn wird mit derselben ungestörten Lösung bei konstantem Eingang verglichen. `local(0)` begrenzt deren |w′| und |y′| durch 2,2 t und 24,01 t. Die gröbere Rechnung `deviations(True)` überdeckt beide Eingangsbereiche und begrenzt die Impulsabweichungen durch 0,0001 und 0,001. Damit gelten auf [0,t] für die jeweiligen Relativgeschwindigkeiten und den Rotor die Schranken

    a = 0,003 + 0,0001 + 2,2 t
    b = 0,003 + 0,001  + 24,01 t
    |Ω| ≤ 10 + η + 160 t a b.

`refine` integriert mit diesen Schranken eine eigene nichtnegative Majorante. Die fünf Lagekomponenten erfassen Änderungen seit Start. Für jede Kraft kommt der unabhängige Anfangslagefehler 10⁻⁶ pro Koordinate hinzu. Die sieben Geschwindigkeitskomponenten beginnen jeweils bei η, einschliesslich Gegenkörper und Rotor. Die Dreiergruppen werden durch gemeinsame Maximalbeträge ihrer Mitglieder abgedeckt, ohne deren Gleichheit vorauszusetzen.

Für die Potentialkräfte gilt der Mittelwertsatz auf dem Segment zwischen den Zuständen. Beispielsweise ist die Änderung von m_W höchstens 6 max|w−u| · (δw+δu) + 16 max|w−z| · (δw+δz), mit δ als Betragsgrenzen. Produktdifferenzen werden in zwei Summanden zerlegt. Für die Abweichungen p,q,c,o der Geschwindigkeiten w′, y′, c und Ω ergeben sich für die Y-Wandlerkraft und das Rotordrehmoment

    |δF_Y| ≤ 160 [(10+η+160 t a b)(p+c) + a o]
    |δΩ′|  ≤ 160 [(p+c)b + a(q+c)].

In jedem der 64 Intervalle ist t dessen oberer Rand. Mit Schrittweite Δ und Beschleunigungshülle M wächst die Lagegrenze um höchstens Δ mal die anfängliche Geschwindigkeitsgrenze plus Δ² M/2, die Geschwindigkeitsgrenze um Δ M. Ein erster strikter Einschluss auf dem ganzen Schritt und vier weitere monotone Einsetzungen mit Aufrundung auf 10⁻²⁵ liefern die Fortsetzung. Summiert werden die beiden unabhängigen Hüllen pro Intervall. Alle 32 geschlossenen Schritte der zweiten Hälfte gehen ein.

## Nichtnull, Abtastversatz und Entscheidung

Für jede freie Beschleunigungshülle B sowie B = 2β bei den drei Nichtnullvorgaben wird die nominal gestartete Hilfslösung mit der tatsächlichen Eingangsbeschleunigung verwendet. `nominal_check` sichert die Hilfshüllen. Ihr Eingang weicht vom wirklichen höchstens um 10⁻⁶ + Hη ab. `propagate` liefert die Impulsdifferenz der Hilfslösung zur nominellen Nullbahn geteilt durch t³ an W und t⁴ an Y. Auf jedem Intervall wird mit der vollen Zeitpotenz multipliziert, die Signalstörung aus `deviations(False)` addiert und die neue Plusarmhülle abgezogen. Die Hilfslösung ist ausschliesslich ein Beweismittel.

Der Versatz verlangt eine Grenze für die **absolute Beschleunigung** am Plusarm. Zu den natürlichen Kräften aus `terminal` kommen a bzw. 160 (10 + η + 160 H a b) a, mit a und b bei H. Daraus folgen Obergrenzen 13,129 und 73,676. Bei beiden Vorzeichen des Versatzes kommen höchstens 3·10⁻⁷ mal der jeweilige Beschleunigungsbetrag, 2η für beide Messungen und 3·10⁻⁸ für Zwischenablagen und Rechnung hinzu. Die Schwellen werden gesondert mit [0,995 / 1,005] multipliziert. Die Quadratwurzeln der Normierung sind durch ganzzahliges Quadrieren bis auf 10⁻¹⁵ eingeschlossen.

Alle Angaben der Tabelle in **Millionsteln des rohen Impulses**, nach aussen gerundet.

| Schranke | W | Y |
|---|---:|---:|
| Maximaler Nullbetrag vor Lesefehlern | 89,788 | 1228,971 |
| Zusatzfehler einschliesslich Versatz | 23,969 | 42,133 |
| Maximaler Nullbetrag nach Fehlern | 113,756 | 1271,104 |
| Kleinster garantierter Nichtnullbetrag nach Fehlern | 901,817 | 1391,217 |
| Mindestreserve der gemeinsamen Regel bei Null | 24,848 | 23,852 |
| Mindestreserve der gemeinsamen Regel bei Nichtnull | 761,820 | 83,247 |
| Mindestreserve der früheren Einzelgrenzen über beide Aufgaben | 383,744 | 42,296 |

Die Fehlerschranken sind hinreichend für beide Regeln. Die vorab geschätzten engeren Y-Grenzen 1236 und 1403 in diesen Einheiten werden durch diesen unabhängigen Einschluss allein nicht bestätigt. Die Richtung ist bei negativem β und C0 an W positiv und an Y negativ. Bei positivem β sowie C1 und C2 sind die Vorzeichen umgekehrt. Der alte einseitige N893-Start ergibt bei 0,005 einen Y-Impulsunterschied zwischen −161,286 und −159,154 Millionsteln. Dieser bleibt auch nach den Fehlerzuschlägen neutral. Die frühere Widerlegung für die Uhränderung gilt weiter.

Für +100 gegenüber +50 wird zusätzlich die Differenz der gerichteten normierten Koeffizienten mit derselben Zeitpotenz multipliziert. Nach zweimaligem Abzug aller Stör- und Leseschranken pro Schritt bleiben mindestens 940,309 bzw. 1031,305 Millionstel Abstand bei gleicher Signalzeit. Beide Anzeigen lösen dieselbe Richtungsentscheidung aus. Eine Amplitudencodierung bei unbekannt verschiedenen Zeiten und eine physische Regeneration werden damit nicht nachgewiesen.
