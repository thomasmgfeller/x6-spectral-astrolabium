# N162 und N163 · Was kann man aus einer unvollständigen Schicht lesen?

[Prüfer](test.py) · [Ausgabe](Lauf.txt) · [Lasten aus N154](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/auswahl/Herleitung.md)

Explorative interne Kontrolle. Die drei Endklassen, ihre volle klassische Distanz und der Phasenfehler der direkten Registerdarstellung waren bekannt. Die Präfixgrenzen, Ausleseauswahl und zusätzliche Kodierung werden hier untersucht. Die Anzahl manipulierter **Ausgabestellen** ist ein anderes Fehlermass als die Zahl verschobener Spitzen oder gestörter Uhren.

## N162 · Welche Information braucht ein Leser?

**Annahme.** Der Leser kennt die 23 alten Orte, die beiden geordneten Arme, die zulässigen Elternränge 5 bis 9 und das geforderte Profil der *fertigen* Lasten. Die Gewichte sind stationär. Das Programm erzeugt ohne eingelesene Endmatrix alle nichtnegativen ganzzahligen Belegungen M mit denselben gewichteten Zeilen- und Spaltensummen (82,172,270,188,98) bei Faktoren 4(i+j)−11. Jede Zeile wird vollständig bis zum maximal möglichen Eintrag je Spalte durchsucht. Der abschliessende Spaltentest lässt I, II und III in der bekannten Zuordnung nach M₈₈ = 0, 2 und 1 übrig. Die Matrizen sind symmetrisch. Für die Messfelder werden beide Arme fest unterschieden.

**Lokale Grenze.** Eine Spitze sieht in ihrer Vergangenheit ihre Eltern und deren Vorgänger. Bei gleichen Eltern und gleicher Zeit kennt sie die anderen unvergleichbaren Spitzen aus dieser Information nicht. Zum Beispiel ist (5,7) in I und III identisch vertreten. Zwischen I und III gibt es acht gemeinsame belegte Typen, zwischen II und III drei. Ein einziger lokaler Leser kann die Klasse daher nicht durchweg erkennen. Eine alte Uhr erhält in diesem Ordnungsmodell keine Nachricht aus ihrer Zukunft.

**Kontrolle ohne Endprofil.** Auch bei bekannter Gesamtzahl 18 garantiert das rohe Alphabet keine Korrektur eines einzelnen Auslesefehlers. Vergleiche I mit der Belegung, die eine Spitze von (5,7) nach (5,8) versetzt. Beide sind in der erweiterten Klasse ordnungstheoretisch zulässig und haben positive stationäre Spitzengewichte. Ein Bericht mit beiden Feldern null kann jeweils durch einen Fehler entstehen. Die zweite Belegung verletzt das Profil der alten Lasten. Genau diese Zusatzinformation schliesst sie aus.

### Bestmögliche Zuordnung mit einem vollständigen Zwischenstand

Ein externer Leser kenne den fehlerfreien Schrittindex k und die bisherige Zähltabelle bis auf t beliebig falsche Zellen. Alle Reihenfolgen sind erlaubt. Für Endklasse M sind exakt die Tabellen X mit 0 ≤ X ≤ M und Summe k möglich, weil die Spitzen paarweise unvergleichbar sind. Dies ist eine Hilfsreihenfolge, keine physisch realisierte Nachrichtenübertragung. Gesucht ist die **Endklasse**, nicht die Rekonstruktion aller Zwischeneinträge.

Die längste gemeinsame Folge zweier Klassen hat Länge Σ min(Mᵢⱼ,Nᵢⱼ). Man kann die punktweisen Minima in beliebiger Reihenfolge anfügen. Für I/II, I/III und II/III erhält man 0, 10 und 6. Selbst ein Leser mit allen Zählungen kann nach zehn Geburten noch scheitern.

Für gestörte Berichte berechnet das Programm den kleinsten Hamming-Abstand zwischen zwei zulässigen Zwischenständen verschiedener Klassen. Start D(0,0) = 0, alle übrigen Werte unendlich. Für jede Zelle mit Obergrenzen u, v werden aus jedem bisherigen Zustand p,q die Kosten fortgeschrieben.

    D_neu(p+x,q+y) = Minimum aller D(p,q) + [x ungleich y]
                     für 0 ≤ x ≤ u und 0 ≤ y ≤ v.

Die Zerlegung nach letzter Zelle beweist die Rekursion. Für jede Klassenpaarung liefert D(k,k) die gesuchte Distanz. Das Minimum über die Paare ist bis k = 10 null und für k = 11 bis 18 der Reihe nach 2, 2, 3, 3, 5, 6, 8, 9. Bei Abstand grösser als 2t sind die Fehlerkugeln getrennt. Andernfalls liefert Aufteilen der unterschiedlichen Zellen einen gemeinsamen fehlerhaften Bericht. Damit sind die Schwellen scharf.

| Höchstens t Fehler | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Frühester dauerhaft eindeutiger Stand k | 11 | 13 | 15 | 17 | 18 |
| Wenigste feste Zählstellen der fertigen Schicht | 1 | 3 | 5 | 9 | 13 |
| Wenigste feste gemischte Antworten der fertigen Schicht | 1 | 3 | 5 | 7 | 9 |

### Weniger Abfragen nach vollständiger Präparation

Der volle Abstand der Zählwörter ist (19,9,15) in obiger Paarreihenfolge. Jede Koordinate liefert einen Vektor aus drei Ungleichheitsanzeigen. Die Typen 111, 101, 110, 000 haben Häufigkeiten 5, 10, 4, 6. Der Prüfer probiert alle Anzahlen ausgewählter Koordinaten pro Typ und fordert in allen drei Summen mindestens 2t+1. So ergibt sich das Minimum ohne Annahmen über die unbekannte Variante. Für t = 4 wählt man alle neun Zellen mit I ungleich III und zusätzlich (5,7), (7,5), (5,8), (8,5). Das liefert (13,9,9).

Für die zweite Messart setze Hₐᵦ = (2048/z²) ∂²S_red/(∂t_Aₐ ∂t_Bᵦ). Mit c ausserhalb der Schichten 0 bis 3 gleich null folgt aus dem gemischten Term von 16−1024w² pro Spitze

    Hₐᵦ = −(10−a)(10−b) Σᵢⱼ c(i−a)c(j−b) Mᵢⱼ .

Hier bedeutet Reduktion ausschliesslich das Nachführen der freien Gewichte. **Alle anderen Zeiten werden festgehalten**, auch F, A₁ und B₁. Alte Summanden mischen dann die Arme nicht. Bei Rang 5 ist diese Festlegung wesentlich, denn die alte Gewichtsspalte von A₅ bzw. B₅ erfasst noch die erste Armuhr. Eine erneute gemeinsame Stationarität aller inneren Zeiten unter diesen Eingriffen wird nicht behauptet. Die Differenzenprobe wertet die Spitzenpotentiale in allen 75 Fällen bei unabhängigen Auslenkungen ±1/256 aus. Wegen der separaten Quadrate ist der einzige in beiden Variablen ungerade Anteil bilinear. Der Vierpunktquotient ist daher exakt.

14 der 25 geordneten Antworten unterscheiden jeweils alle drei Klassen, darunter H₅₆ mit −8020, 19240, 26280 und H₈₈ mit 0, −8, −4. Die Abstände sind (22,16,20). Für sieben falsche Ausgaben reichen 16 fest ausgewählte Antworten, acht Fehler lassen sich auch mit allen 25 nicht garantiert korrigieren. Transponierte Abfragen zählen als zwei getrennte Ausgaben, obwohl ihre Sollwerte übereinstimmen. Gemeinsame systematische Fehler oder ein veränderter Matrixeintrag können viele Antworten zugleich treffen. Diese Rechnungen setzen exakte korrekte Ausgaben ausserhalb des Fehlersatzes und kontrollierte stationäre Vergleiche voraus. Ein kausales Messgerät bleibt offen.

## N163 · Zusätzliche Register und Phasenschutz

Nach [Knill und Laflamme, Satz 3.2](https://arxiv.org/pdf/quant-ph/9604034) muss für den Codeprojektor P und die erlaubten Fehler E,F gelten, dass P E† F P ein skalares Vielfaches von P ist. Alle hier verwendeten Quantensysteme werden zusätzlich postuliert.

**Ein Block.** Kodiere die drei Wörter als orthogonale Basisvektoren |mᵣ⟩, r = 0,1,2, mit einem Siebenerregister je Zelle. Das geht mit 25 oder mit den oben ausgewählten 13 Zellen. Zwei Verschiebungen modulo sieben auf je höchstens vier Registern unterscheiden sich auf höchstens acht Stellen. Ihre Differenz verbindet verschiedene Wörter wegen des Abstands neun nie und fixiert ein Wort genau bei identischen Verschiebungen. Also ist der Skalar für identische Fehler eins und sonst null. Dies erfasst Σₖ₌₀⁴ binom(n,k) 6ᵏ Verschiebungen, für n = 25 bzw. 13 genau 16 902 151 bzw. 991 303 inklusive Identität. Dagegen wirkt ein Vorzeichenwechsel nur beim Wert null an (7,7) als diag(−1,1,1). Die allgemeine Quantendistanz ist eins.

**Mehrere Blöcke.** Eine Erweiterung verwendet die drei Fourierzustände und eine Wiederholung mit B = 3 oder 9.

    ω = exp(2πi/3)
    |fⱼ⟩ = (1/√3) Σᵣ ω^(jr) |mᵣ⟩
    |j logisch⟩ = |fⱼ⟩ hoch Tensorpotenz B,    j = 0,1,2.

Das ist eine Isometrie auf Basiszuständen, die linear auf Superpositionen wirkt. Eine Kopie eines unbekannten Quantenzustands wird nicht vorausgesetzt. Für jeden Operator auf höchstens acht Registern eines Blocks sind alle Matrixelemente zwischen verschiedenen Wörtern null, weil mindestens eine verschieden belegte Stelle unberührt bleibt. Die drei Fourierzustände haben daher denselben Erwartungswert für diesen Operator. Ein unberührter Block setzt zusätzlich sämtliche ausserdiagonalen logischen Matrixelemente auf null.

Für einen Operator auf weniger als B Registern gibt es immer einen unberührten Block und in jedem anderen Block höchstens acht betroffene Register. Die Zerlegung in Tensorprodukte und Linearität beweisen die skalare Kompression für alle solchen Operatoren. Andererseits kann eine einzige Registerphase an (7,7) den drei Werten 0,6,4 die Faktoren 1,ω,ω² zuweisen. Auf jedem Block zugleich angewandt verschiebt sie j zyklisch. Die Distanz ist genau B. Die 39 bzw. 117 Register schützen damit gegen einen bzw. vier beliebige unbekannte Registerfehler. Minimalität der Registerzahl wird nicht behauptet.

**Gemischter Spezialfall.** Schon mit B = 3 lassen sich bis zu vier Verschiebungen *pro Block* zusammen mit einer beliebigen diagonalen Phase auf einem unbekannten Block korrigieren. Für ein Fehlerpaar hat jeder Block eine Differenzverschiebung mit Träger höchstens acht und eventuell eine Diagonalmatrix. Nichttriviale Differenzverschiebungen haben auch mit Phasen alle Wortmatrixelemente null. Sonst bleiben höchstens zwei Blöcke mit diagonaler Wirkung und mindestens ein unberührter Block. Dasselbe Kriterium greift.

Der Prüfer kontrolliert die Distanzen, die Fourieridentitäten über 1+ω+ω² = 0 und zählt mögliche diagonale Tensorterme der beschriebenen Zerlegung. Die Aussage für alle Operatoren folgt analytisch. Weder die benötigte kohärente Präparation noch ein energieabhängiger Decoder oder eine Kopplung dieser Register an die X6-Uhren ist demonstriert.
