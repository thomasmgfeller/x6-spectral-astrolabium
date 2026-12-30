# N887 · Energierichtung, Impuls und Grenzen des Zyklus

Nach dem [N883-Beschluss](N883.md) · [Gleichungen](Algebra.md) · [Rechnung](bilanz.py) · [Intervalle](bilanz.json)

**PARTIAL.** Der mechanische Versuch hat eine Arbeits- und Impulsbilanz. Mit einer dritten Stufe wechselt die Richtung des Nettoenergieflusses am ersten Rotor. Die Wärme wächst in beiden Aufbauten. Ein vollständiger Zyklus scheitert schon an der Rückkehr zum leeren Wärmespeicher mit den vorliegenden Bewegungsgleichungen. Für den Energieaufwand einer realen Messung fehlt ein Modell.

## 216 Orte und ein Wandler

K bezeichnet die gesamte translatorische Bewegungsenergie einschliesslich der Schieber und der freien Gegenmasse. P ist der zugehörige Impuls. Mit E = Ω²/2 und der Wärme Q lauten die Gleichungen ab Start aus translatorischer Ruhe

    P = I_S + I_Z
    K + ΔV + ΔE + Q = A_Z
    ΔV = (3Δm_X² + Δm_Z² + 3Δm_v² + Δm_W² + 3Δm_s² + Δm_Y²)/4.

Dabei ist Δm² die Differenz der Quadrate. I bezeichnet integrierte Kräfte und A integrierte Leistungen. Die Gesamtkräfte der 198 Stammhalter und des Z-Antriebs sind G_S und G_Z. Für die äussere Leistung gilt G_Z z′. Die Stammhalter nehmen den Gegenimpuls auf. Ihre Geschwindigkeit ist null, der Aufwand zur Herstellung einer solchen Randbedingung ist unbekannt.

Die Rechnung verwendet für X die drei ausgewählten gleichen Verschiebungen h. Mit relativ zu T angegebenen z und v, den Koeffizienten a,b,d aus dem Z-Polynom und f,g,j aus dem Schieberpolynom gilt

    m_Z = d + 2bz + az² − 6zh + 3h²
    m_v = j + 2gv + (f−3)v² + (v−z)² − 27(v−h)²
    G_S = −48m_X h − m_Z[b + (a−3)z] − 3m_v[g + (f−3)v].

Die letzte Zeile summiert die Anteile aus den Stammanschlüssen. Die internen Stammkräfte heben sich paarweise auf. In C ist G_Z identisch null. Bei Vorgabe kompensiert G_Z die Differenz der inneren Z-Kraft zur geforderten Beschleunigung. Das konstante Z erfordert somit einen äusseren Impuls trotz verschwindender Arbeit.

Die Wandlerleistung an W, Y und der Gegenmasse ist −Q′−E′. Als Gegenprüfung dienen die einzeln integrierten Leistungen an diesen drei Stellen sowie die integrierten Speicherflüsse. Für den Impuls des Wandlers muss stets gelten

    I_W + I_Y + M c = 0.

Hier zählen ausschliesslich die Zusatzkräfte. Der Rotor führt als internes Modellglied die eigene Drehimpulsänderung ∫160(w′−c)(y′−c) dt. Die Bilanz des linearen Impulses folgt aus dem Kraftgesetz. Eine räumliche Maschine mit Lagerung und äusserem Drehimpulsausgleich ist durch die eindimensionalen Gleichungen nicht spezifiziert.

## Ausgeführte Intervallrechnung

Alle drei in [N882](Einschluss.md) nachgewiesenen Profile mit je fünf Versuchen werden erneut integriert. Jeder der 16 Taylorabschnitte wird zur Arbeitsrechnung in acht gleich grosse Teile zerlegt. Eine Intervallauswertung der vollständigen Röhre über den jeweiligen Teil liefert Ober- und Untergrenzen der Kräfte, Leistungen und Geschwindigkeiten. Das Produkt mit der Teillänge schliesst das Integral ein. Die Rechnung prüft nach jedem Taylorabschnitt, ob die Differenzen zwischen Endwerten und aufaddierten Integralen null enthalten. Die Gleichheiten selbst folgen analytisch aus [N881](Algebra.md). Die Intervallüberlappungen sind Rechenkontrollen mit demselben Integrator.

In [bilanz.json](bilanz.json) enthalten start_window und end die Integrale ab Start bis 0,005 und 0,010 sowie die jeweiligen Zustandsgrössen. In rate_ranges stehen stattdessen die Raten über den gesamten Versuch. So ist dort work_GY die Leistung am Ausgang, imp_stems die Summe der Haltekräfte und spin das Drehmoment. displacement und angle ergeben den Weg der Gegenmasse und die Rotorphase. Die folgenden Intervalle sind nach aussen vergröbert. Die Profilnummer bezeichnet die Anzahl gemeinsamer Eltern.

| C bei 0,010 | K | P = I_S | ΔE | Q in Millionsteln | Arbeit von G_Y |
|---:|---:|---:|---:|---:|---:|
| 0 | [9,662 / 9,663] | [13,243 / 13,244] | [0,01221 / 0,01222] | [2,320 / 2,321] | [−0,01244 / −0,01203] |
| 1 | [11,495 / 11,496] | [17,081 / 17,082] | [0,00954 / 0,00955] | [0,574 / 0,575] | [−0,00965 / −0,00945] |
| 2 | [16,124 / 16,125] | [19,412 / 19,413] | [0,00586 / 0,00587] | [0,272 / 0,273] | [−0,00602 / −0,00573] |

Die Kopplung nimmt in C am Ausgang netto Energie auf. Im ersten Profil liegt ihre Leistung dort zwischen −2,302 und 0,000001. Das schliesst die Kontrastverstärkung nicht aus. Die Rotordrehzahl, der Impuls der Gegenmasse und die Wärme speichern weiterhin Profilinformation. Der Impuls allein der sechs Schieber liegt am Ende zwischen 23,81 und 28,73. Die übrigen Teile tragen zusammen negativen Impuls.

## Referenz und andere Vorgaben

Bei einer physischen Wiederholung mit konstantem Z läuft der Wandler ebenfalls. Für alle Profile ist bei 0,010 ΔE zwischen 0,01146 und 0,01147 und Q zwischen 1,043 und 1,044 Millionsteln. Das gemeinsame Ausgangssystem trägt dieselbe Referenz, während der Unterbau unterschiedliche Halteimpulse erfordert.

| Profil | K der Nullbahn | I_Z der Nullbahn | Z-Arbeit bei β = −50 |
|---:|---:|---:|---:|
| 0 | [8,427 / 8,428] | [1,572 / 1,573] | [−0,289 / −0,283] |
| 1 | [11,087 / 11,088] | [−0,900 / −0,899] | [0,939 / 0,955] |
| 2 | [14,176 / 14,177] | [−1,967 / −1,966] | [1,469 / 1,494] |

Eine gesonderte, gleichzeitig betriebene Nullbahn benötigt ihren eigenen Aufbau und Speicher. Bei Verwendung des [Referenzpolynoms](Referenz.md) entfällt dieser Parallelversuch. Stattdessen müssen Koeffizienten, Referenzzeit und Startwerte bereitgestellt werden. Die Rechnungen für die beiden Varianten dürfen nicht als gleichzeitig notwendiger Verbrauch summiert werden.

## N886 gesondert · 220 Orte und zwei Wandler

Für die [dritte Stufe](dritte.py) enthält third_end die Endrechnung für C und für die zugehörige Nullbahn, jeweils auf allen drei Profilen. Gegenüber der Formel oben kommen drei Schieber g, drei Ausgänge f, eine Uhr L und eine zweite Gegenmasse in P und K hinzu. ΔV erhält den Zusatz (3Δm_g² + Δm_L²)/4. Die beiden Rotoren starten mit zusammen 100 Energieeinheiten. Es gilt in diesen Versuchen

    K + ΔV + ΔE₁ + ΔE₂ + Q₁ + Q₂ = 0.

Die Rechnung überprüft diese Summe bei 0,010 und vergleicht P mit dem über die 16 ganzen Taylorabschnitte eingeschlossenen äusseren Impuls. Sie verwendet die neu berechneten Bahnen mit voller Rückwirkung.

| C bei 0,010 | ΔE₁ | ΔE₂ | K |
|---:|---:|---:|---:|
| 0 | [−0,01970 / −0,01969] | [−0,54588 / −0,54587] | [11,620 / 11,621] |
| 1 | [−0,00592 / −0,00591] | [−0,27839 / −0,27838] | [13,153 / 13,154] |
| 2 | [−0,00250 / −0,00249] | [−0,18851 / −0,18850] | [17,679 / 17,680] |

Auch bei konstantem Z geben beide Rotoren Energie ab. Die Änderungen liegen in [−0,01000 / −0,00999] und [−0,36658 / −0,36657]. Schon die Anhängung einer weiteren Stufe ändert die Nettorichtung beim ersten Rotor. Die Kosten einer längeren Kette lassen sich daher aus der einzelnen Stufe nicht hochrechnen.

## Aufbau, Information und reale Rückkehr

* **Aufbau.** Der formale Übergang von 212 auf 216 Orte erhöht das reduzierte Startpotential um (3m_s² + m_Y²)/4 − 4L²/256, zwischen 322,30069 und 322,30070. L bezeichnet hier die Gewichtsskala. Der gleiche Spaltensatz an der nächsten Stufe hat dieselben Startabstände. Dieser Vergleich zwischen Ordnungen hängt von der additiven Konstante pro Spalte ab. Das Aktivieren je eines Wandlers setzt zusätzlich eine Rotorenergie von 50 voraus. Montage, Eingabe, Beschleunigung des Rotors, Gegenimpulse des Aufbaus und Herstellung der sechs bzw. neun Schieber haben keine spezifizierten Prozesse.
* **Information.** Der ideale Ja-Nein-Ausgang in C umfasst höchstens ein Bit. Bei gleichwahrscheinlicher Ziehung aus den 296 Fällen wäre p = 64/296 und die Entropie −p log₂ p − (1−p) log₂(1−p). Die Fallzählung gibt keine Verteilung vor. Die beiden Ja-Profile haben disjunkte Endintervalle der Wärme und Rotorenergie. Das interne System enthält damit noch Information über die Eingabe, die die binäre Anzeige nicht übermittelt.
* **Auslesen.** Der Versuch begrenzt Anzeigefehler an ideal beobachteten Bahnen. Ein mechanischer Leser mit Kopplungskraft F am Abgriff würde zusätzlich ∫F dt und ∫F w′ dt oder ∫F y′ dt beitragen. Seine Gegenreaktion, sein Energiebedarf und sogar sein Einfluss auf die Referenz wären neu zu prüfen. Ein Messfehler gibt keine Schranke für F. Eine tatsächliche Detektordynamik, die Herstellung und Löschung des Eintrags sowie die zugehörigen Wärmeströme fehlen.
* **Rücksetzen.** Zur Wiederherstellung der Translationsruhe ist insgesamt der Gegenimpuls −P notwendig. Der mechanische Energieunterschied zum Start bei idealer Rückgewinnung ist −K−ΔV−ΔE = Q−A_Z, im Datensatz reset_work_ideal. Dies ist eine Zustandsdifferenz ohne Kostenmodell für den Rückweg. Für zwei Wandler sind ΔE und Q jeweils zu summieren. In C und der Nullbahn wäre die Differenz gerade die gespeicherte Wärme. Da Q′ = (w′−c)² ≥ 0 und Q bei Fensterende strikt positiv ist, kann das unveränderte Gesetz den Startzustand Q = 0 nicht wiederherstellen. Für den zweiten Speicher gilt dasselbe. Für einen Betriebszyklus wären ein zusätzlicher Wärmeaustausch, eine Rückführung auch der freien Massen und Rotoren, eine Rückstellung der Informationsspeicher und ein Nachweis der Lastgrenzen während all dieser Vorgänge erforderlich.

Die Rechnungen weisen weder die Schliessung eines Zyklus noch eine Energie- oder Informationsbilanz einer gebauten Maschine nach.
