# N63 · Vier offene Uhren und eine erhaltene Summe

## Reichweite bei unveränderter Wirkung

Betrachtet wird die Anzahl noch nicht endgültig freigegebener Orte unmittelbar nach jedem Einzelschritt. Auf einer reinen Kette koppelt ein Ort an genau die nächsten vier Nachfolger. Beim vierten Nachfolger ist seine Reaktionsänderung −8w(x−v), strikt negativ. Eine bereits nach drei Nachfolgern endgültig auf null gesetzte Reaktion wäre dann verletzt. Daher müssen im laufenden Ketteninneren vier Orte für Änderungen offen bleiben. Dies zählt offene Gleichungen, keine minimale Zahl von Speicherregistern.

Nach vier Nachfolgern kann kein späterer Kettenort diese Reaktion mehr ändern. Zusätzliche alte Orte als offen zu führen behebt bei eingefrorenen Zeiten und Gewichten keinen Fehler. Eine spätere gemeinsame Neuberechnung wäre eine andere Randregel. N61 belegt Suffizienz für eine Familie. N62 liefert Gegenbeispiele zur universellen Fortsetzbarkeit. Die folgende Schranke betrifft die Erreichbarkeit dieser Familie auch jenseits des Rasters.

## Eine notwendige Bedingung ohne Zweigwahl

Verwende u in Skalenzeit und den einzelnen Strang aus N62. r,s bezeichnen die beiden Lückenfaktoren. Wenn die fünf Kinder freigegeben wurden, ist die Summe P der vier rechten Reaktionen das Negative der Änderungen an den Armen. Denn jede hinzugefügte Spalte bilanziert zu null. Die vierte Spalte erreicht keinen Arm mehr. Damit ergibt sich P schon aus den ersten drei Spalten unabhängig von der vierten Wurzel. In den folgenden Schritten ändert sich P nicht, weil die älteste Reaktion immer mit null ausscheidet. Diese Argumentation gilt für die Freigabe je Strang. Eine rein kollektive Freigabe nach N60 kann Beiträge zwischen Strängen verschieben.

Setze H=19/3528. Mit den Koeffizienten aus N62, inklusive Vielfachheiten, gilt

    P = −Σ_{j=1..3} wⱼ Σ_{i in Armen} cᵢⱼ (uⱼ−uᵢ).
    537824000 P =
      35400450439 + 32·249990051 r + 16·293506131 s
      + 256(−960507 r² + 1401858 rs + 709992 s²)
      + 1280(−3078 r³ + 101574 r²s) + 256·510948 rs² + 1792·24624 s³.

Die Identität folgt durch Einsetzen. Der Test vergleicht die Polynome vom Grad höchstens drei in jeder Variable an 4×4 Stützstellen exakt. 4096w₂ ist eine fallende Quadratik für r>0 mit negativem Wert bei r=8. Somit gilt r<8. Die reinen r-Terme zusammen sind dann grösser als 10r, wie Einsetzen von 8 in die beiden negativen Koeffizienten nach Ausklammern von r zeigt. Die gemischten Terme sind positiv. Daher

    P > 65,82 + 8,73(r+s).

Für einen gleichmässigen Abstand a ist die Summe 19a(531−19Ha²)/4096. Ihr Maximum für a≥0 liegt bei a²=531/(57H) und beträgt √(2445447753/524288) ≈ 68,29584. Schon für r+s ≥ 57/200 = 0,285 folgt P > 68,30. Dies schliesst beide Zweige und jeden Wechsel für den Eintritt in ein gleichmässiges Gitter aus. Der Schwellenwert ist hinreichend, keine scharfe Grenze. Bei r=s=1/10 unterschreitet P das Maximum. Daraus folgt noch keine Lösung.

## Auch Annäherung hat Grenzen

Nach sieben vollständigen Kettenlücken hängen die vier aktuellen Reaktionen nur von diesen Lücken ab. Jede ergibt sich aus der Geburt und den bis zu drei späteren Beiträgen. Beim ältesten der vier Orte reichen die vier Vorgänger genau sieben Lücken zurück. Alle Gewichte folgen dort aus Kettenspalten. Daher ist die Summe ein stetiges Polynom in den sieben Lücken. Bei zuvor anders vorbereiteten Orten zählt man erst ab dem ersten vollständigen Siebenerfenster der reinen Kette.

Für eine feste fortlaufende Lösung mit P über dem Maximum kann die Spannweite der sieben Lücken nicht entlang einer Teilfolge gegen null gehen. Bei beschränkten Minima auf einer Teilfolge gäbe es einen gemeinsamen Grenzwert a≥0 und durch Stetigkeit P=19aW(a), unmöglich. Streben die Minima hingegen gegen unendlich, so geht der quadratische Ausdruck D der letzten Spalte geteilt durch das Quadrat der kleinsten Lücke gegen −19, im Widerspruch zu w>0. Dasselbe Argument gilt bei Verhältnis von grösster zu kleinster Lücke gegen eins. Andere dauerhaft ungleichmässige Lösungen bleiben offen. P ist eine Randreaktion in Modellvariablen, keine physikalische Energie.

Die separate Intervallkontrolle in ../kontrolle63 verwendet vollständige Ordnungen auf einem kleineren Parameterbereich.
