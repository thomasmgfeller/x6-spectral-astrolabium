# I1.39 · Welche Ordnungen wachsen mit einer lokalen Regel?

**Ergebnis.** Ein Vorwärtsgenerator erzeugt zwei neue Ordnungen mit durchgehend positiven Gewichten. Der reine Staubterm ist auf beiden unter den unten angegebenen Randbedingungen stationär. Derselbe Generator verfehlt bei allen vier archivierten Stämmen bereits die Breite der zweiten Schicht. Die zusätzliche Prüfung der alten Uhrregel reproduziert beide N22-Gegenbeispiele.

## 1. Was wurde vor der Auswertung festgelegt?

[Plan.md](Plan.md) legt Fälle, Kriterien und Eingaben vor dem neuen Lauf fest. Die ältere Literatur des Projekts und die N22-Befunde waren bekannt. Der Prüfer bindet den Plan per SHA-256 und erzeugt die neuen Ordnungen vor dem Laden der Referenz. Das dokumentiert die Testdefinition intern. Eine öffentliche Präregistrierung oder unabhängige Replikation liegt nicht vor.

Der Versuch trennt zwei Fragen. Lässt sich überhaupt eine nichtleere Familie aus positiven Gewichten und lokalen Uhren vorwärts bauen? Trifft diese Vorschrift auch die vorgegebenen Stämme? Die geschlossene Gesamtmechanik der Referenz steht für einen solchen Lauf nicht zur Verfügung. Wir prüfen deshalb zuerst das Wachstum und bei einem Fehlschlag die früheste nachweisbare Abweichung. Die beiden neuen Modelle isolieren den unveränderten Staubterm. Quellen, Hilfsuhren und Markierungen der offenen Referenz sind dort weggelassen. Dieser abgegrenzte Kontrollversuch lässt die alte Referenz unverändert.

## 2. Eine feste Regel für zwei verschiedene Ordnungen

Die erste Schicht enthält b untereinander unvergleichbare Orte mit Uhr 0 und Gewicht u = 1/8. Im Versuch ist b gleich 3 oder 1. Jede Schicht erzeugt gemeinsam wieder b Kinder. Jedes hat alle Orte der letzten Schicht als unmittelbare Vorgänger und übernimmt deren mittleres Gewicht. Neue Geschwister sind unvergleichbar. Die Vorschrift setzt eine gemeinsame Erzeugung der Schicht und den Zugriff jedes Kindes auf alle seine Eltern voraus. Sie beschreibt keine mechanische Synchronisierung. Eine spätere Schicht wird dabei nicht abgefragt.

Für jedes strikte Paar i ≺ j bestimmt die Zahl m der Orte im offenen Intervall zwischen i und j die Kopplung c[m]. Es gilt

$$
(c[0],c[1],c[2],c[3],c[4],\ldots)=(1,-9,16,-8,0,\ldots).
$$

Die Vorzeichenkonvention ist die aus I1.28. Für die reine Staubwirkung gilt

$$
D_j=19+\sum_{i\prec j} c_{ij}(t_j-t_i)^2,\qquad I=-\tfrac12\sum_j w_jD_j .
$$

Bei Schichtabstand k enthält das offene Intervall genau (k−1)b Orte. Die Reichweite ist r = 1 + ⌊3/b⌋. Für die ersten r Schichten, gezählt ab 0, liefert die Startregel den Abstand h. Für jede weitere Schicht wird derselbe Abstand benutzt. Aus der Bedingung für eine volle Vorgängergeschichte folgt

$$
h^2=\frac{-19}{b\sum_{k=1}^{r} c[(k-1)b] k^2},\qquad h>0.
$$

Bei b = 3 ist der Nenner 3(1−32) = −93, bei b = 1 ist er 1−36+144−128 = −19. Die Formel gilt hier nur für die angegebenen Breiten. Schon b = 2 hätte einen positiven Nenner.

Ab Schicht r ist der Schritt auch durch die Dichtegleichung bei bekannter Vergangenheit eindeutig. In der Variablen x = (neue Uhr − letzte Uhr)/h lautet sie

$$
19+b h^2\sum_{k=1}^{r} c[(k-1)b](x+k-1)^2=0.
$$

Für b = 3 sind quadratischer und linearer Koeffizient negativ, der konstante positiv. Für b = 1 verschwindet der quadratische Koeffizient und der lineare ist negativ. Da x = 1 die Gleichung löst, ist dies in beiden Fällen die einzige positive Wurzel. Die Existenz des gleichmässigen Abstandes folgt so für beliebig viele Schichten.

## 3. Was ist frei und was bleibt am Rand?

In einem Ausschnitt mit L ≥ 2r Schichten halten wir die ersten r Gewichtsreihen fest. Alle übrigen Gewichte sind unabhängig variierbar. Die Zeiten der ersten und letzten r Schichten werden für die Variationsprüfung festgehalten. Der Generator liefert die Endwerte selbst. Die Länge L wird ausschliesslich vom Beobachter gewählt. Eine freie Endvariation wäre eine andere Aufgabe.

Bei Variation der Uhr am Ort i ist die Antwort

$$
J_i=\sum_{i\prec j}c_{ij}w_j(t_j-t_i)-w_i\sum_{a\prec i} c_{ai}(t_i-t_a).
$$

Jedes eingehende Paar im Innern hat ein gleich grosses ausgehendes Gegenstück. Genauer gilt je Ort in Schicht ℓ

$$
J_i/h=ub\sum_{k=1}^{r} k c[(k-1)b]
\left(\mathbf{1}_{\ell+k<L}-\mathbf{1}_{\ell\ge k}\right).
$$

Somit verschwinden alle inneren Antworten. Die Ränder haben entgegengesetzte Profile. Ihre Summe verschwindet, ihre Einzelwerte bleiben bestehen. Diese Ableitungen sind keine mechanisch nachgewiesenen Energieflüsse.

| Grösse | N27 | N28 |
|---|---:|---:|
| Schichten × Breite | 9 × 3 | 28 × 1 |
| Strikte Paare | 324 | 378 |
| r | 2 | 4 |
| h² | 19/93 | 1 |
| Freie Gewichtszeilen mit D = 0 | 21 von 21 | 24 von 24 |
| Freie Uhrzeilen mit J = 0 | 15 von 15 | 20 von 20 |
| D je Ort am Anfang | 19, 608/31 | 19, 20, −16, 128 |
| J/h je Ort am Anfang | −45/8, −6 | −1/8, −1/4, 2, −4 |
| J/h je Ort am Ende | 6, 45/8 | 4, −2, 1/4, 1/8 |
| I | −3591/496 | −151/16 |

Die exakte Variation umfasst alle strikten Paare, auch jene mit Koeffizient null. Sie wurde separat aus der Intervallgrösse rekonstruiert und gegen die Formeln geprüft. Die Rechnungen benutzen nur rationale Zahlen, da die Zeit in Einheiten von h eingeht. Die Regel ist invariant gegenüber Umbenennung, weil sie auf Schichten, Elternmengen, Mittelwerten und Intervallgrössen beruht. Drei Permutationen je Modell und Vergleiche mit um drei Schichten längeren Läufen prüfen die Implementierung. Die neuen Ordnungen sind weder Erweiterungen um leere Empfänger noch die beiden um Hilfsenden ergänzten Stämme aus I1.20. Sie sind bewusst konstruierte Beispiele innerhalb einer gemeinsamen Modellklasse.

**Störung.** Fügen wir in Schicht 4 bzw. 14 einen weiteren Ort mit Gewicht 1/8 und gleicher Schichtuhr hinzu, bleiben alle alten Werte fest. Der neue Ort erfüllt seine eigene Dichtegleichung. Die unmittelbar vorangehende Schicht erhält dennoch J/h = 49/8 bzw. 11/8. Neben der neuen direkten Verbindung ändern sich die Kopplungen über diese Schicht hinweg. Auch spätere Dichten weichen ab. Das sind gestörte Konfigurationen, keine zwei stationären Fortsetzungen. Die Gegenprobe belegt die Bedeutung der Breitenregel und liefert keinen Hinweis auf ein rückwärts laufendes Signal.

## 4. Übertragung auf die bisherigen Stämme

In allen vier Ordnungen enthält die erste Schicht nur den Ort 0. Die Regel erzeugt deshalb genau einen Nachfolger in der zweiten Schicht. In der Referenz sind es 1, 17 und 20. Diese Feststellung verwendet die Schichtzerlegung nach sukzessiver Entfernung der minimalen Elemente. Sie trifft keine Aussage über die zeitliche Reihenfolge einzelner Geburten innerhalb einer Schicht. Schon diese Abweichung verbietet einen vollständigen Treffer und beendet die autonome Prüfung der vier Stämme. Ein nachträglicher Wechsel der Breite wäre eine andere Regel.

Bei separat vorgegebener Kette 0 ≺ 1 ≺ 2 mit w₂ = 1/8 sagt die lokale Gewichtskopie für jedes Ziel mit genau dieser Vergangenheit 1/8 voraus. In allen vier Stämmen trifft sie Ort 3 und verfehlt den Nullort 15. Die beiden Plätze bleiben innerhalb dieses Eingabemodells vertauschbar. Für eine deterministische, umbenennungskovariante Vorhersage desselben Wertes q gilt daher max(|q|, |q−1/8|) ≥ 1/16. Diese Grenze stammt aus I1.28 und betrifft nur die dort genannten Eingaben.

Als gesonderte Kontrolle nutzen wir die frühere Uhrregel aus I1.28. Sie erhält zusätzlich die jeweilige Zieluhr und liefert bei positiver Differenz tⱼ−2t₂+t₁ das Gewicht 1/8, sonst null. Der Prüfer setzt beide Extremwerte der linearen Differenz ein.

| Daten | Kopierregel bei 3 und 15 | Uhrregel bei 3 und 15 | Soll |
|---|---|---|---|
| N22 schwer und leicht | 1/8, 1/8 | 1/8, 1/8 | 1/8, 0 |
| N23 schwer und leicht, je Nennpunkt und Rechteck | 1/8, 1/8 | 1/8, 0 | 1/8, 0 |
| N25 und N26 mit Hilfsenden | 1/8, 1/8 | 1/8, 0 | 1/8, 0 |

N23-Nennpunkte gehören zu ihren jeweiligen Rechtecken. N25 und N26 nutzen die beiden Zeitformeln samt ganzem Z-Suchintervall aus I1.28. Der Zugriff auf bereits bestimmte Uhren ist kein Nachweis ihrer Erzeugung. Die Quellen liegen in [I1.31](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/pruefung/a31/Herleitung.md) und [I1.28](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0/pruefung/a28/Herleitung.md). Die älteren Boxen und der Generator werden über den mitgelieferten Code geladen.

## 5. Reichweite und Nachrechnung

Im entpackten Paket führt `python3 -IBS a39/test.py` die Einzelprüfung aus. Der vollständige Lauf erfolgt mit `python3 -IBS verify.py`. Die beiden positiven Beispiele zeigen die Verträglichkeit einer speziellen lokalen Regel mit innerer Stationarität des homogenen Staubterms bei festgelegtem Variationsbereich. Die Wahl der Startschicht und der Startuhrregel, die Finanzierung der Randlasten und eine dynamische Übertragung auf die offenen Referenzen bleiben ungelöst. Eine Verallgemeinerung auf beliebige Wachstumsgesetze ist durch die gescheiterte Regel nicht ausgeschlossen. Interne Prüfung. **P3 HOLD.**
