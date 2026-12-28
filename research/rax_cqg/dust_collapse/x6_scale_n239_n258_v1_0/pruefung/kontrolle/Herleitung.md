# N255–257 · Was bleibt bei wachsender Breite?

[Ausführung](test.py) · [Protokoll](Lauf.txt) · [Methode N238](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/pruefung/kontrolle/Herleitung.md)

## N255 · Unabhängiger Rechenweg und zwei Richtungen

Dies ist eine zweite interne Rechnung bei bekannten Annahmen und Vergleichszahlen. Wir übernehmen das Grundgitter aus N238, erzeugen die Elternlisten neu und bilden die transitive Hülle. Jede Spalte zählt für jeden ihrer Vorfahren die Anzahl aller anderen Vorfahren, die nach ihm liegen. Das erfasst auch parallele Wege. Der Code berechnet die volle Wirkung einschliesslich der vier festen Gewichte und aller Konstanten direkt.

Seien z = 1062/137, D = Σ c(n) Δt² und σ = z²/4096. Für Uhrenverschiebung h in fester Richtung sei S(h) die Summe der Spalten 1024(w−1/8)²−w(19+zD)/2 mit nachgeführten Gewichten w = z(68,5+D)/4096 an allen freien Orten. Auf fester Ordnung ist S ein Polynom bis Grad vier. Exakte Koeffizientenextraktion auf dem Gitter liefert

    R = [S(−2) − 8S(−1) + 8S(1) − S(2)] / (12σ),
    H = [−S(−2) + 16S(−1) − 30S(0) + 16S(1) − S(2)] / (12σ).

Die Hilfswerte dienen ausschliesslich der Polynomauswertung. Die zulässige Variation um die Sollzeiten ist klein und beidseitig. Der Test vergleicht alle 59 Altreaktionen mit denselben Orten vor dem Anbau, prüft die Summenregel exakt auf dem Gitter und berechnet jede Ortsreaktion. Der verworfene 18er-Vorschlag dient nur dem Gewichtstest. Die übrigen neun Fälle umfassen den 100er, 178er bei d=5,48, 997er, drei Zwölfer im Ring, den Dreiebenenbaum, das Sechsernetz, beide Paketnetze und die 42 Zwischenorte.

Im ersten regulären Zielzweig (beim Einschub im zweiten Paar) verschieben wir e um 6h und g um −h, separat nur f um h. Die erste Krümmung ist jeweils grösser als 7000, die zweite kleiner als −2200. Alle neun Beispiele sind damit Sättel im Raum der variablen Zielzeiten. Diese zwei Richtungen liefern keine vollständige Trägheit.

### Fehler und Geltung

Die Zahlen v,λ,u₆ aus N218 haben Fehler unter 10⁻²⁴, die alten g werden neu halbiert. Die Seitengleichung verstärkt beim Transfer die u₆-Ungenauigkeit um weniger als 7 (Ableitungen <470 und >68). Bei der Ringwurzel ist F′ > 100 in der Umgebung 3,92 bis 3,94, die Summe der Absolutwerte der Ableitungen nach u₁₂, v und λ unter 2000. Die drei Einschubzeiten sind durch den Würfel in N254 auf 10⁻¹⁹ festgelegt. Konservativ genügen 2·10⁻¹⁹ pro Uhr in allen Fällen. Bei maximal 1100 Orten, |c|≤16 und Abständen unter 26 ergibt sich je M ein Fehler unter 4·10⁻¹³, bei |M|<600 je R unter 3·10⁻⁷. Für die Krümmungen gilt mit Δ als Zeitabstand und a als seiner Richtungsableitung je freier Spalte H = −M Σ c a² − 2(Σ c Δ a)². Nur Zielzeiten werden variiert, |a|≤7. Mit denselben groben Schranken ist der Gesamtfehler unter 0,01. Die exakten Nullbedingungen stammen aus den analytischen Argumenten der drei Teilprüfungen, nicht aus der Kleinheit der Gitterreste. Angezeigte letzte Stellen sind gerundet.

## N256 · Ein stabiler Teilraum unter einer Zusatzregel

Wir fixieren im 323er-Netz alle Uhren ausser den sechs s³. Dort ist R=0. Zwischen s² und s³ sowie s³ und s⁴ zählen nur direkte Kontakte. Jede Spalte in diesen beiden Schichten hat M=68,55. Sei B die 6×6-Matrix aus Einsen ausser der Nulldiagonalen. Die Hesse-Matrix in diesem Teilraum ist

    H = −10·68,55 I − 2·0,5² I − 2·0,1² Bᵀ B.

Die ersten beiden Terme kommen aus den zehn berührten Kanten und der eigenen Spalte. Der letzte Term kommt von den fünf Nachfolgern. B hat Eigenwerte 5 und −1. Die gleichförmige Richtung ergibt −686,50, alle fünf Summennullrichtungen −686,02. Die numerische Gegenrechnung kontrolliert beide durch Auswertung der Gesamtwirkung. Bei festem Rand ist dies ein striktes lokales Maximum.

Als explizite Hilfsdynamik in einer separaten Iterationszeit betrachten wir δ' = Hδ und δ' = −Hδ. Die erste Gleichung dämpft jede Störung des Teilraums mindestens wie exp(−686,02 t), die zweite verstärkt sie. Auf dem vollen Zielraum haben beide Vorzeichen eine wachsende Mode. Das ist ein analytischer Test der linearen Antworten. Die Auswahl einer physikalischen Kinetik, das Verändern bereits geborener Zeiten und eine Simulation physikalischen Wachstums bleiben NOT_RUN. Der blosse Zugriffsschutz bestimmt keine dieser Gleichungen.

## N257 · Ein Hindernis am gemeinsamen Stamm

I ist das ganze Ausgangsideal vor dem Anbau. J umfasst A₄ samt sämtlichen Vorfahren. Die neun Rechnungen liefern Σ_I R > 0 und Σ_J R < 0. Ein nichtnegativer Vorwärtsfluss hätte über jedes Ideal die nichtnegative Summe der ausgehenden Flüsse als Divergenzsumme. Auch die umgekehrte Konvention ist ausgeschlossen. Das gilt für dieselbe Divergenz, auch wenn alle vergleichbaren Paare als Wege erlaubt sind. Signierte Darstellungen bleiben möglich.

Für den gemeinsamen Stamm der untersuchten Familien tritt bei jedem weiteren Zielzweig an A₄ genau −8·6·22,5 = −1080 durch e hinzu. Die Vorgänger von A₄ erhalten keinen Beitrag. Alle anderen Altwerte ausserhalb der Zielzweige bleiben beim Anbau je fester Breite erhalten. Daher gilt bereits vor und auch nach dem Anbau

    Σ_J R ≈ −17208,05265 − 1080m,    R_A₄ ≈ −11661,75975 − 1080m.

Die Konstanten sind gerundet, die Steigungen sind exakt. I hat beim Ausgang selbst Summe null. Nach dem Anbau ist seine Summe die negative Summe der vorherigen Zielreaktionen, also rund +3241,071657 je Zweig. Das Vorzeichen folgt auch durch Einsetzen einer einzigen f,g-Kette der Referenz. Damit hilft weder das Verteilen der Schlussorte noch die zunehmende Zahl ruhender innerer Uhren gegen diese wachsende Altlast. Eine räumliche Interpretation oder ein physikalischer Energiefluss ist damit nicht hergeleitet.

## Zusatzkontrolle zu N244

Das Gitterprogramm setzt die drei kritischen Fehlerpaare direkt in das quadratische Polynom ein, löst beide Grenzgleichungen mit ganzzahliger Quadratwurzel und subtrahiert 0,002. Die Abrundung kostet je Ende weniger als zwei Gittereinheiten. Beide Wurzeln liegen auf dem steigenden Ast oberhalb 3,85 mit Steigung von F über 100. Die Eingabefehler von unter 10⁻²² in den Grundzeiten verschieben die Wurzeln um weniger als 10⁻¹⁸ (Summe absoluter partieller Ableitungen unter 2000). Alle sechs Reserven sind betragsmässig grösser als 10⁻⁸. Der Beweis der ungünstigsten Realisierung und der Monotonie steht in [N244](../breite/Herleitung.md).
