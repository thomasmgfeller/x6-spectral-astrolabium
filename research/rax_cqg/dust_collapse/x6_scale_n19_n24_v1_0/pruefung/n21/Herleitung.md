# N21 · Wann bilden Randorte eine Fläche?

Die N17-Schnitte liefern in diesem Versuch **keine geschlossene Dreiecksfläche**. Das lässt sich bereits an einer einzigen Seite jedes möglichen Dreiecks entscheiden. Ein zweiter Versuch zeigt, welche Information kalibrierte Messstrecken auf einer gegebenen Fläche hinzufügen.

## 1 · Der Schnitt und seine Nachbarschaft

Wir verwenden die strikten Vergangenheiten aus [N15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n15/test.py) und rekonstruieren die Schichten wie in [N17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n17/Herleitung.md). Die beiden ersten Schichten bilden die Saat. Je Höhe wähle als Inneres alle Orte vom Grad ≠ 2 oder alle vom Grad > 2. Behalte nur Kanten von innen nach aussen. Der resultierende einfache Graph B ist bipartit. Sein Grad zählt ausschliesslich Schnittkanten.

Die Orte des vorgeschlagenen Tangentialnetzes T sind diese Schnittkanten. Zwei Orte sind Nachbarn, wenn ihre Kanten einen Endpunkt teilen. Damit ist T der Kantengraph von B. Die Wahl ist eine zusätzliche Leseregel. Sie benötigt keine Einbettung und bleibt unter Umbenennungen erhalten. Sie setzt weder den Erhalt von Materie noch einen Massstab voraus.

**Allgemeine Schranke für diese Regel.** Sei e = {u,v} eine Schnittkante. Die Nachbarn von e in T bilden zwei vollständige Teilgraphen der Grössen Grad_B(u) − 1 und Grad_B(v) − 1. Eine Verbindung zwischen den Gruppen würde in B ein Dreieck verlangen. Ergänzt man jede Clique in T zu einem Simplex, so besteht der simpliziale Link von e aus höchstens zwei getrennten vollen Simplizes. Der Link ist der Querschnitt der unmittelbaren Umgebung eines Ortes. Im Inneren einer triangulierten Fläche muss er ein Kreis sein. Zwei nichtleere Gruppen sind getrennt, eine einzige ist leer, ein Punkt, ein Intervall oder ein ausgefüllter höherdimensionaler Simplex. Auch drei paarweise verbundene Nachbarn ergeben hier ein ausgefülltes Dreieck. Ein Kreis ist ausgeschlossen.

**Stärkerer endlicher Befund.** Gesucht sei jetzt eine geschlossene triangulierte 2-Mannigfaltigkeit auch unter freier Auswahl von Dreiecken und Kanten aus T, ohne neue Nachbarschaften. Drei paarweise inzidente Kanten eines einfachen bipartiten Graphen haben einen gemeinsamen Endpunkt. Jede Seite in T bestimmt diesen Endpunkt eindeutig. Bei maximalem Grad von B bis drei kann jede Seite daher in höchstens einem Dreieck liegen. Eine geschlossene Fläche verlangt zwei. Umgekehrt könnte man bei Grad mindestens vier aus vier inzidenten Kanten eine Tetraederhülle auswählen, sofern das Innere nicht gefüllt werden muss. Das wäre zunächst nur eine Teilfläche. Dieser Schwellenfall wird hier nie erreicht.

| Inneres | leer | maximaler Grad 1 | Grad 2 | Grad 3 | Grad ≥ 4 |
|---|---:|---:|---:|---:|---:|
| Grad ≠ 2 | 25 | 765 | 58 | 160 | 0 |
| Grad > 2 | 24 | 785 | 35 | 164 | 0 |

Die je 1008 Schnitte stammen aus 168 Historien mit sechs Höhen. Die vier Kreisproben tragen je Regel 24 leere Schnitte bei. Eine weitere Leerstelle ergibt sich bei der ersten Regel für m = 12, d = 6, Höhe 5. Die Schnitte derselben Historie sind abhängig. Die Tabelle ist eine vollständige Zählung im gewählten Raster. Weder andere Nachbarschaften noch allgemeinere Zellzerlegungen sind ausgeschlossen. Ein fehlendes Netz erhält keinen Radius, auch keinen Radius null.

Der [Prüfer](test.py) vergleicht die induzierten Nachbarschaften mit der Zerlegung nach Endpunkten, sucht unabhängig Vierercliquen und wiederholt die Rekonstruktion nach Umbenennung und Umkehr der Eintragsreihenfolge. Er akzeptiert den Oktaedergraphen mit seinen acht Dreiecken als triangulierte Sphäre und verwirft das einzelne Dreieck und den vollen Tetraeder. Im [Protokoll](Lauf.txt) trennt der Punkt je Höhe die Randzahl vom höchsten Schnittgrad.

## 2 · Eine separate Messung mit intrinsischen Strecken

Nehmen wir zusätzlich eine bekannte, lückenlose Verklebung ebener, unverzerrter Dreiecke mit kalibrierten Kantenlängen auf der Oberfläche an. Die Verklebung und die Längeneinheit L sind externe Eingaben. Die Messung braucht weder Richtungen im Umgebungsraum noch einen Zielradius. Sie beschreibt die stückweise ebene Fläche selbst. Für eine unbekannte glatte Fläche wäre zusätzlich eine Schranke für den Diskretisierungsfehler erforderlich.

Für drei gemessene Kantenquadrate x, y, z in L² ergibt sich aus dem Skalarprodukt zweier Kanten (x+y−z)/2 die Dreiecksfläche F in L² mit

    16 F² = 4xy − (x+y−z)².

Die Ableitung der rechten Seite nach x ist 2(y+z−x), zyklisch ebenso. Der Prüfer verlangt positive Intervalle und prüft für jede Seite, dass die Summe der beiden anderen Untergrenzen ihre Obergrenze übersteigt. In diesem spitzwinkligen Bereich wachsen die Flächen mit jeder Eingabe. Die untere Ecke muss eine positive Determinante besitzen. Bei Verletzung der Bedingungen verweigert der Prüfer die Auswertung, etwa bei den Quadraten 1, 1, 4. Auch gültige stumpfwinklige Flächen bräuchten eine andere Intervallauswertung.

Wir summieren simultane Unter- und Obergrenzen aller F zu A₋ und A₊. Gemeinsam verwendete Kanten erfordern keine statistische Unabhängigkeit. Der äquivalente Flächenradius liegt zwischen √(A₋/(4π)) und √(A₊/(4π)). Er kennzeichnet die Kugel gleicher Fläche und behauptet keine Kugelform. Quadratwurzeln werden mit ganzzahliger Wurzel auf einem Raster von 10⁻¹⁸ eingeschlossen. Für π verwendet der Prüfer die Identität π = 16 arctan(1/5) − 4 arctan(1/239) mit je 16 und 17 alternierenden Summanden. Sie folgt aus tan(4 arctan(1/5)) = 120/119 und dem Subtraktionstheorem im ersten Quadranten. Alle übrigen Operationen verwenden rationale Zahlen. Die Ausgaben sind auf acht Dezimalstellen nach aussen gerundet.

## 3 · Wie viel verraten gleiche Zählwerte?

Die sechs Achsenpunkte ±a, ±b, ±c auf drei orthogonalen Achsen erzeugen acht gleich grosse Dreiecke. Jede Fläche verbindet je einen Punkt der drei Achsen. Die Rekonstruktion erhält ausschliesslich Verklebung und Längenquadrate mit Fehlergrenzen. Zur unabhängigen Kontrolle liefert das Kreuzprodukt der Koordinatendifferenzen die Gesamtfläche 4√(a²b²+a²c²+b²c²). Für die Halbachsen (1,2,2) sind acht Kantenquadrate 5 und vier 8. Für (2,2,2) sind alle zwölf 8. Die Sollflächen sind 8√6 und 16√3.

| Halbachsen in L | Fehlergrenze in L² | Fläche in L² | Flächenradius in L |
|---|---:|---:|---:|
| 1, 2, 2 | 0,01 | 19,55917176 bis 19,63265647 | 1,24758544 bis 1,24992687 |
| 2, 2, 2 | 0,01 | 27,67817190 bis 27,74745394 | 1,48410206 bis 1,48595836 |
| 1, 2, 2 | 0,10 | 19,22810443 bis 19,96296572 | 1,23698178 bis 1,26039769 |
| 2, 2, 2 | 0,10 | 27,36640275 bis 28,05922309 | 1,47571987 bis 1,49428312 |

Alle vier Intervalle enthalten die zugehörigen Sollwerte. Die Intervalle beider Körper bleiben je Fehlerstufe getrennt, obwohl sogar die Verklebung übereinstimmt. Bei Verdopplung aller Längen und Vervierfachung der absoluten Fehlergrenzen in den Quadraten vervierfacht sich die Fläche und verdoppelt sich der Flächenradius. Der Prüfer toleriert dafür vor der Anzeige weniger als 10⁻¹⁵ Rundungsabweichung in der jeweiligen Einheit.

Die Zusatzmessung ist synthetisch. Für N23 fehlen auf den N17-Spuren sowohl die geprüfte Oberflächenstruktur als auch kalibrierte Tangentialstrecken. Die Beispiele liefern keine zeitliche Folge und keine Daten für die physische Freigabe.
