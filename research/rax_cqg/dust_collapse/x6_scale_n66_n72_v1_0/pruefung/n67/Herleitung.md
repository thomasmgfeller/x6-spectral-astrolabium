# N67 · Der synchrone Fünferstart erreicht keine unendliche Kette mit beschränkten Lücken

## Aussage und Reichweite

Betrachte genau den N62-Anbau. Fünf gleichzeitige Kinder bei 64, Armprofil 112222, ein fester Strang, unveränderte frühere Felder und offene Armreaktionen. Die erste Geburt ist frei und hat Abstand d = 144/35. Die nächsten beiden Abstände sind rd, sd mit beliebigen reellen r,s > 0. Jedes Kind muss einzeln freikommen, danach scheidet pro Schritt die älteste von vier offenen Uhren frei aus. Die Gleichungen und die Schranken 0 < w < 1 bleiben unverändert.

* Wenn P ≤ Pmax, ist Schicht neun unerreichbar. Dies beweist die Intervallüberdeckung unten.
* Wenn P > Pmax, schliesst N66 für jede unendliche Folge beschränkte Abstände aus. Der Test lässt bei unbeschränkten Abständen die Erreichbarkeit aus diesem Start offen.

Die Kombination umfasst alle positiven Faktoren. Ausserhalb des Dreiecks ist Schicht acht keine allgemeine Grenze. Für (r,s) = (1/4,3/10) ergibt der unveränderte N62-Kern [2,3,1,2,1,1,1,0] ab Schicht vier. Das ist ein bei der Exploration gefundenes Beispiel bis zehn, keine Vorhersage oder Maximalitätsbehauptung. [Programm](beispiel.py) · [Protokoll](Beispiel.txt). Die separate [Existenzkonstruktion](../flucht/Herleitung.md) verwendet einen anderen Rand.

## Einschluss über kontinuierliche Parameter

Die [Gegenrechnung](../kontrolle67/Herleitung.md) leitet die Dreiecksgrenze, die Freigaben und die Abkürzung für grosse Wurzeln aus den Spalten her. Sie rekonstruiert P aus den einzelnen Armänderungen. Insbesondere genügt für P ≤ Pmax das Dreieck 147r + 87s ≤ 24,8. Die Einheiten im Code sind (u−64)/d für Zeiten, 4096w für Gewichte und 4096p/d für die Reaktionen. K = Hd².

Der Prüfer zerlegt [0,9/50] × [0,15/50] zunächst in 9 × 15 Quadrate. Er überspringt nur Rechtecke, die mit ihrer unteren linken Ecke schon strikt oberhalb der Geraden liegen. Im Übrigen ist jedes Intervall abgeschlossen. Jede nicht entschiedene Box wird in vier gleiche Quadrate zerlegt. Bei Erreichen der Tiefengrenze ohne Beweis würde der Test mit Fehler enden. Alle Grenzen sind ganzzahlige Vielfache von 10⁻¹⁵. Multiplikation, positive Division und Quadratwurzel runden nach aussen. Die Breiten sind bis zur Tiefengrenze ohne Rest halbierbar.

Die ersten drei Spalten werden direkt ausgewertet. Für die vierte Spalte ist X die gesuchte Zeit. Mit x=1+r und y=x+s ergeben sich das Gewicht U−VX−32KX² und die Kindgleichung

    U = 531 + K(16−9x²+y²),  V = 2K(16−9x+y),
    child = 4096(w₁−9xw₂+16yw₃),
    child − 8X(U−VX−32KX²) = 0.

Die drei strikten Vorzeichen bei 0,5,20 sichern beide positiven Wurzeln und eine negative. Je 17 Bisektionen pro Intervallseite umschliessen die positiven Lösungen. Der Prüfer verwendet dann die Freigabegleichung, um das Gewicht und die vier Reaktionen einzuschliessen.

In follow sind i,j,k die drei jüngsten Lücken von alt nach neu. W ist das Gewicht bei nächster Lücke null. Die Steigung beträgt −2K(8i−8j+k). Ist W bereits nichtpositiv und das Gewicht nicht zunehmend, ist kein Schritt möglich. Wenn das Gewicht nicht abnimmt und die Last bei Lücke null die geforderte positive Reaktion bereits erreicht oder übersteigt, kann ebenfalls keine strikt spätere Freigabe gelingen. Andernfalls schliesst das Programm bis Schicht acht alle positiven quadratischen Lösungen ein. Bei ungewissem Vorzeichen der Lücke wird die Hülle mit dem nichtnegativen Bereich geschnitten. Alle Unsicherheiten ohne Ausschluss führen zur Unterteilung. Eine grosse Wurzel wird nur bei bewiesenem Ende im unmittelbar nächsten Schritt abgeschnitten. Das kann bei Schicht acht noch eine letzte Geburt zulassen. In Schicht neun sind vor dem Abbruchtest nur die beiden direkten Ausschlüsse erlaubt.

## Ergebnis und Grenzen

[Protokoll](Lauf.txt) enthält je r-Streifen ab null die Anzahlen akzeptierter Teilquadrate nach Tiefe. Insgesamt 262 475, grösste Tiefe sieben. Es wurde kein Parameter gezogen und keine Box innerhalb des Dreiecks offen gelassen. Diese Zahl ist ein Rechenaufwand und keine Anzahl unabhängiger Experimente. Der Prüfer zählt keine zulässigen Wege im Dreieck. Während der Entwicklung wurde der Koeffizient der unmittelbaren Nachfolgerin der zweiten Uhr von 16 auf 1 korrigiert. Der veröffentlichte Lauf und die Gegenrechnung verwenden die korrigierte Fassung.
