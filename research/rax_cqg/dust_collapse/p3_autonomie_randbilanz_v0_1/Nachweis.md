# Randbilanz und lokale Eindeutigkeit

X6 · CST-DUST · Autonomie 2 · 14. Dezember 2026

## 1. Welche Gleichungen gelten?

Grundlage ist die im Paket belegte Variante A von Etappe 2.15 bei nominellen Sollzeiten. Relative Zeiten tᵢ sind auf t₀ = 0 bezogen. Die beiden bekannten Ordnungen haben einen Endpunkt 10 und einen zweiten Endpunkt T = N−1. Die Bezeichnungen sind Ereignisnummern. Alle Werte sind dimensionslos. Die Koeffizienten cᵢⱼ sind in kern.py und unabhängig in graph() durch Ordnung und sechs Abweichungen festgelegt. Die Kopplung ist gerichtet. Der Beitrag einer Kante zu den beiden Zeitvariationen hat entgegengesetztes Vorzeichen.

Für einen vorgegebenen Pfeil i ≺ j sei fᵢⱼ = cᵢⱼ wⱼ (tⱼ−tᵢ). Verwende

    Gⱼ = Σᵢ cᵢⱼ(tⱼ−tᵢ)
    Fⱼ = 19 + Σᵢ cᵢⱼ(tⱼ−tᵢ)²
    Jᵢ = Σⱼ fᵢⱼ − wᵢ Gᵢ
    Rᵢ = Jᵢ − sᵢ .

Die beiden Stellerkräfte sind s₃ = 2²¹(t₃−19/6−(W−2048)/2²¹) und s₇ = 2²¹(t₇−7). Sonst gilt sᵢ = 0. Die Symbolik J meint ausschliesslich die Kantenreaktion dieser Uhrgleichungen. Sie wird hier weder mit einem Staubstrom noch mit einer Massendichte identifiziert.

Die Zeitzeilen im Inneren verlangen Rᵢ = 0, ausser an Z = (15,17,20,22). Dort gilt Rᵢ = pᵢ bei tᵢ = τᵢ + (pᵢ + Σ p)/2ᵐ. Die freien inneren Gewichte erfüllen Fⱼ = 0. Die vier Gewichte auf Z bleiben null. Alle ursprünglich fixierten frühen Daten, der Steller bei 7, die Sollzeiten, m, k, die Reihe und W sowie die jeweilige Ordnung bleiben erhalten.

### Offener Schnitt als untersuchte Hypothese

Der relevante Kopplungsteil der Wirkung ist −Σⱼ wⱼ Fⱼ/2. Differenzieren ergibt die obigen Kantenreaktionen und −Fⱼ/2 als Gewichtskomponente. An einer Menge B ohne Steller oder Quellen liegt damit die Randform

    Θ_B = Σ_{b∈B} (R_b δt_b − F_b δw_b/2)

vor. Die Vorzeichen entsprechen der Ableitung der Wirkung des betrachteten Stücks. Ein angeschlossenes Stück müsste die entgegengesetzte Randform liefern, falls beide Stücke zusammen stationär sein sollen. Jeder Kantenbeitrag wird genau einmal gezählt. Es wird keine zusätzliche Kraft berechnet oder angepasst.

Die Hypothese behandelt die Randwerte und ihre konjugierten Reaktionen als Ausgaben. Das entspricht einer offenen Bilanz. Eine unabhängige Variation mit verschwindender Reaktion wäre eine andere Forderung. Das Modell liefert weder ein äusseres System, das die Randform aufnimmt, noch ein Gesetz zur Wahl des Schnitts. Die ausgegebenen Komponenten können beide Vorzeichen haben. Eine Deutung als positiver Energietransport ist nicht belegt.

## 2. Nur die maximalen Ereignisse als Ausgänge

Hat ein kraftfreies inneres Ereignis i genau einen Nachfolger b mit cᵢb = 1, dann legt Rᵢ = 0 bei gegebenem w_b > 0 die Zeit fest.

    t_b = tᵢ + wᵢ Gᵢ / w_b .

An 23 und in N26 auch an 24 ist dies die archivierte Innenbilanz. Die Prüfung an 3’210 Ankern liefert jeweils mit dem archivierten T verträgliche Intervalle. Bei 9 entsteht dagegen ein Problem, sobald sowohl 8 als auch 9 ohne Steller innere Ereignisse sein sollen. Im veröffentlichten Modell waren beide Zeiten festgehalten. Dieses frühere Modell verlangte keine verschwindenden Reaktionen bei 8 und 9.

Mit y = t₉−t₈ und z = t₁₀−t₉ gilt

    R₈ = w₉ y − 9 w₁₀(y+z) − w₈ G₈
    R₉ = w₁₀ z − w₉ G₉ .

Die beiden isolierten Vorhersagen lauten

    t₁₀[8] = t₈ + (w₉ y − w₈ G₈)/(9 w₁₀)
    t₁₀[9] = t₉ + w₉ G₉/w₁₀ .

Bei Übernahme der historischen Vorgängerdaten und Gewichte ergibt sich über sämtliche 1’070 stetigen Familien mit −1 ≤ e ≤ 1

    18,944 < t₁₀[8] < 19,012
    150,548 < t₁₀[9] < 150,805
    t₁₀[9] − t₁₀[8] > 131,6 .

Das sind bedingte Forderungen zweier Zeilen. Keine der Zahlen ist eine beobachtete Endzeit.

### Variieren aller vier letzten Zeiten

Setze u = t₇−t₁₄, x = t₈−t₇. Zusammen mit y,z sind alle vier Abstände strikt positiv. 14 liegt in den geprüften Familien zeitlich später als alle anderen Vorgänger von 7. Halte nur die früheren Zeiten bis einschliesslich 14 auf diesem Teil der Ordnung fest. Definiere die Grössen

    Aⱼ = Σ_{i∉{7,8}} cᵢⱼ (t₁₄ − tᵢ),   j = 8,9 .

Aus den beiden Kopplungslisten folgt exakt

    G₈ = A₈ − 36u − 35x
    G₉ = A₉ + 48u + 39x + 40y .

Damit verschwindet z aus der Kombination

    −(R₈ + 9R₉) = w₈ A₈ + 9w₉ A₉
                + (432w₉−36w₈) u
                + (351w₉−35w₈) x
                + (359w₉+9w₁₀) y .

Bei den Archivgewichten ist schon die erste Zeile grösser als 1,12. Alle drei weiteren Koeffizienten sind strikt positiv, auch bei beliebigem w₁₀ > 0. Daher können die beiden inneren Zeilen zusammen niemals verschwinden. Selbst die zusätzliche Freiheit in t₇ hilft hier nicht. Das Argument verlangt keine Gleichung bei 10.

### Scharfe Schwelle für diese beiden Zeilen

Es gelten A₈ < 0 < A₉ und 7,997 < r* = −9 A₉/A₈ < 8,083 in allen geprüften Boxen. Für r = w₈/w₉ ≤ r* ist die erste Zeile der Kombination nichtnegativ und die Steigungen sind positiv. Für r > r* ist der konstante Term negativ. Wähle u und x hinreichend klein und positiv. Dann bestimmt die Kombination ein y > 0, und z = w₉ G₉/w₁₀ ist positiv. So sind beide Zeilen erfüllbar. Das beweist die Schwelle ausschliesslich für R₈ = R₉ = 0 bei frei gewählten letzten Abständen. Die Gleichungen bei 7, an früheren Ereignissen und weitere Gewichtsbedingungen sind dabei nicht garantiert. Der tatsächliche Quotient ist etwa 1,01146. Die Schwelle ist keine Empfehlung zur Anpassung von Gewichten.

## 3. Die vier bisherigen späten Randplätze als Ausgänge

Wähle nun B = (8,9,10,T). Dieser Schnitt übernimmt die ursprünglichen späten Plätze ohne eigene Zeit- oder Gewichtszeilen. Die Vergangenheit des Schnitts sei vollständig bekannt. Für b in B sind U_b = w_b t_b und V_b = w_b zunächst unbekannt. Jede innere Zeitzeile ohne Quelle ergibt

    Σ_{b∈B} cᵢb (U_b − tᵢ V_b) = wᵢ Gᵢ + sᵢ − Σ_{j∉B} fᵢⱼ .

Die Zeilen 11,12,13,14,18,7 sehen für die drei Ausgänge 8,9,10 folgende Vektoren.

| Ereignis | c nach 8 | c nach 9 | c nach 10 |
|---|---:|---:|---:|
| 11 | −8 | 0 | 0 |
| 12 und 13 | 16 | −8 | 0 |
| 14 und 18 | −9 | 16 | −8 |
| 7 | 1 | −9 | 16 |

Nenne die ersten drei verschiedenen Vektoren a,b,c. Der vierte ist −29a/8 − 23b/8 − 2c. Je zwei verschiedene Zeiten bei 12,13 und 14,18 bestimmen die affinen Funktionen der Richtungen b,c. Mit der Zeile 7 erhält man das zweite Argument für a neben 11. Da a,b,c eine Dreiecksmatrix mit Diagonale −8 bilden, sind die sechs Unbekannten eindeutig bestimmt. Der Betrag der Determinante ist

    950272 |(t₇−t₁₁)(t₁₂−t₁₃)(t₁₄−t₁₈)| .

Die eingeschlossenen Faktoren sind grösser als 2,264, 0,113 und 1,305. Für T dienen die Zeilen 21 und 23 mit c₂₁,T = −9 in N25 bzw. 16 in N26 und c₂₃,T = 1. Hier ist t₂₃−t₂₁ > 1,188. Der Beitrag von 24 in N26 wird in Zeile 21 mitgezählt. Die Zeile 24 wird dort zusätzlich mit vorgegebenem w_T separat geprüft. Alle Nenner sind von null getrennt. Für die archivierten Lösungen folgt die exakte Übereinstimmung aus der Existenz der Lösung und der Eindeutigkeit dieses linearen Systems.

rand.py erhält nur die benötigten inneren Zeiten, Gewichte und Kopplungen. Kein t_b oder w_b wird an ausgang oder zweiter übergeben. Die zusätzliche Routine letzte_zeile erhält dagegen w_b ausdrücklich. Die neuen Intervalle der acht rekonstruierten Werte überdecken an allen 3’210 Ankern jeweils den wahren Wert, bei Zeitbreiten unter 1,1·10⁻¹⁵ und Gewichtsbreiten unter 3·10⁻¹⁹. Die inneren Daten entstammen den stationären Rechnungen. Die Rekonstruktion ist keine Vorhersage aus unabhängig gesetzten Anfangsdaten.

Die älteren stationären Lösungen liefern in diesem Schnitt durchgehend R₈ > 0, R₉ < 0, R₁₀ > 0, in N25 R_T > 0 und in N26 R_T < 0. Eine Fortsetzung desselben Innenzustands, die auch nur eine dieser Zeitreaktionen auf null setzen will, ist bei sonst unveränderten Gleichungen unmöglich. Die acht Ausgangsvariablen sind bereits festgelegt.

## 4. Was die Anfangsdaten lokal bestimmen

Die folgenden Aussagen gelten an den 1’070 mittleren Lösungen e = 0. Das sind 446 in N25 und 624 in N26. Jedem Anker werden seine eigenen vier Kanalimpulse zugeordnet. Beim Vergleich werden sie exakt festgehalten. Das Auswahlwort W und die Ordnung bleiben jeweils gleich. Alle vier späten Zeiten sind jetzt Unbekannte. Die Gleichungen für R_b oder F_b am offenen Schnitt werden nicht auf null gesetzt.

### 4.1 Feste Randgewichte

Bei gegebenem p sind die vier tᵢ auf Z fest. Ersetze in der Unbekanntenliste X aus Etappe 2.15 die vier Zeitspalten von Z durch die vier Zeitspalten von B. Für die vier Kanalzeilen ist jetzt Jᵢ−pᵢ = 0 zu lösen. Weitere Zeitzeilen und freie Gewichtszeilen bleiben erhalten. Das quadratische Gleichungssystem hat in N25 die Grösse 30 und in N26 die Grösse 32.

An jedem Mittelpunkt ist die Jacobi-Matrix dieses Systems invertierbar. Der unten angegebene rationale Nachweis liefert q < 0,771. Der Satz über implizite Funktionen gibt eine eindeutige lokale Lösung für feste p und feste Randgewichte und eine glatte lokale Familie bei kleinen Änderungen dieser Daten. Die strikte Ordnung und Positivität bleiben für hinreichend kleine Änderungen erhalten. Die Grösse dieser Umgebung wird damit nicht bestimmt. Lokale Invertierbarkeit garantiert weder gute Kondition noch globale Eindeutigkeit.

### 4.2 Drei variable Gewichte und drei zusätzliche Grössen

Wenn nur w_T = 2⁻²⁰ fest bleibt, sind die drei Gewichte w₈,w₉,w₁₀ aufgrund von 4.1 unabhängige lokale Parameter. Ihre Änderung bei festem p lässt eine dreidimensionale Lösungsmenge zu. Abschnitt 5 liefert darin eine explizite Kurve.

Als Zusatzdaten dienen jetzt die drei reinen Kantenreaktionen J₀,J₁,J₂. Ihre Zeilen enthalten keine Ableitung der Steller oder der Quelleneinrichtung am Zeitursprung. Die Unbekanntenliste wächst um die drei Gewichte, die Gleichungsliste um die drei Kantenbilanzen mit vorgegebenen rechten Seiten. Die neue quadratische Jacobi-Matrix der Grösse 33 oder 35 ist an allen Mittelpunkten invertierbar, mit q < 0,024. Damit sind die drei Kantenreaktionen bei denselben vier Kanalimpulsen ein lokales Koordinatensystem anstelle der drei Gewichte. Äquivalent ist das Schur-Komplement bezüglich der Matrix aus 4.1 invertierbar.

Wird zusätzlich w_T variabel, so bleibt nach dem gleichen Satz mindestens dessen freie lokale Wahl, auch bei festem Siebenervektor. Die drei Reaktionen sind an frühen Plätzen definiert, greifen in ihrer Berechnung aber auf Nachfolger zu. Sie stehen nicht schon deswegen am Start zur Verfügung. Eine echte Präparation als unabhängige Eingänge, die Wahl von N, die globale Zweigwahl und ein kausaler Algorithmus bleiben offen.

### 4.3 Nachweis an der exakten Lösung

Die unveränderten Routinen precondition, box und check_old aus Etappe 2.15 sichern mit ganzzahligen Rechnungen die Kontraktion der ursprünglichen Familienboxen und einen Fehler der gerundeten Ankerkoordinaten unter 10⁻²⁴. Verwendet wird jeweils der tatsächlich neu berechnete enge Fehlerwert. Fixierte Koordinaten tragen keinen Rundungsfehler im Ausgangssystem.

Die neue Ableitung J* am gerundeten Punkt wird analytisch und zusätzlich durch symmetrische Differenzen der ganzzahligen Polynome berechnet. Bei Grad höchstens zwei sind diese Differenzen exakt. Mit C = 256·10¹¹, S = 10³⁶ und dem fallspezifischen Nenner H ist die gespeicherte Matrix m = CH J*. Für jede Zeile wird durch Addition der absoluten linearen Abhängigkeiten eine obere Schranke Eᵢ für die Zeilensumme des Ableitungsfehlers gebildet. Fehlerzähler haben den Nenner CS. Die Berechnung schliesst die Unsicherheit der Zeiten auf Z ein, selbst wenn diese in der Ableitung als fest behandelt werden.

Die Dezimalinversion erzeugt einen Vorschlag B mit Nenner 10⁸⁰. Anschliessend prüft inverse_check mit ganzen Zahlen und aufwärts gerundeten Schranken

    q = maxᵢ (Σⱼ |(I−B J*)ᵢⱼ| + Σⱼ |Bᵢⱼ| Eⱼ) < 1 .

Dann ist B J an der exakten Lösung regulär und damit J selbst. Das Argument benötigt keine Annahme über die Genauigkeit des Inversionsvorschlags. q ist eine obere Schranke des vorkonditionierten Defekts und keine Messfehlertoleranz.

## 5. Eine endliche Änderung bei exakt gleichen vier Impulsen

Halte sämtliche Innenzeiten und w_T fest. Die übrigen früher festgesetzten Gewichte bleiben gleich. Für den Parameter λ im abgeschlossenen Intervall von −10⁻⁶ bis +10⁻⁶ setze

    w'ⱼ = wⱼ + λ aⱼ,     a₁₀ = 1,   a_T = 0
    t'_j = t_j + λ b_j / w'_j    für j ∈ B .

Für alle übrigen Zeiten gilt t'ᵢ = tᵢ. Auf freien inneren Gewichten sowie bei 8,9 werden die aⱼ bestimmt. Bei allen anderen festen Gewichten ist aⱼ = 0. Da kein Randplatz Vorgänger einer inneren Zeile ist, bleiben sämtliche F-Zeilen im Inneren unverändert. Für eine Kante mit innerer Quelle ändert sich der Fluss exakt um

    λ cᵢⱼ (aⱼ(tⱼ−tᵢ) + 1_{j∈B} bⱼ) .

Das Produkt w'ⱼ(t'ⱼ−tᵢ) enthält in diesen Variablen keinen quadratischen Rest. Fordere für alle inneren Zeitzeilen, einschliesslich Z, dass die Änderung ihrer Kantenreaktion verschwindet. Es gibt 18 bzw. 19 Gleichungen für ebenso viele Variablen. Das lineare System Mv = d hat mit dem Verfahren aus 4.3 einen Defekt q < 3,2·10⁻⁹. Mit v₀ = B d* und einer Schranke D für ||B(d−d*)||∞ verwendet der Prüfer

    ||v−v₀||∞ ≤ (D + q ||v₀||∞)/(1−q) .

Das ist ein Existenznachweis für die exakte Änderungsrichtung. Ausserdem werden alle Kantenflüsse am geänderten Zustand für λ = +10⁻⁶ direkt neu berechnet und mit der Änderungsformel verglichen. Für das ganze λ-Intervall werden alle Ordnungsabstände, Gewichte und die Lage von T eingeschlossen. Der kleinste Abstand vergleichbarer Ereignisse bleibt über 0,092 und das kleinste positive Gewicht über 2,62·10⁻⁸. Kein Gewicht erreicht 1. Es gilt |t'_T−7| < 3,04·10⁻⁶ < 1/16384. Die Innenzeiten und damit auch die Fensterprüfung und der Zweig bei 21 ändern sich nicht.

Für λ = +10⁻⁶ gilt überall

    −0,000776 < t'₁₀−t₁₀ < −0,000773
    −0,000181 < ΔJ₀ < −0,000178
     0,000264 < ΔJ₁ <  0,000267
    −0,000104 < ΔJ₂ < −0,000102 .

Die vier Kanalimpulse, die Quellenparameter und die Ordnung sind gleich. Die drei Kantenreaktionen und mehrere Gewichte sind verschieden. Somit ist die Fortsetzung bei genau den vier Kanalimpulsen im erweiterten Problem mehrdeutig. Bei zusätzlich festgehaltenen J₀,J₁,J₂ wäre diese Kurve unzulässig. Schritt 1 betraf eine engere Menge mit vorgegebenen späten Werten. Die neue Familie liegt für λ ≠ 0 bereits wegen w'₁₀ ausserhalb dieser Menge.

## 6. Forschungsentscheid

Eine reine Endreaktion bei 10 kann die fehlende Bilanz der beiden vorgelagerten Plätze nicht ersetzen. Als mathematische Alternative trägt der vierteilige Schnitt die aus der Wirkung abgeleiteten Reaktionen. Bei bekanntem Innenzustand sind die vier Ausgänge eindeutig. Für die unabhängige Präparation ist der nächste Prüfpunkt, ob die Kantenreaktionen an 0,1,2 als Eingangsimpulse realisiert werden können, ohne auf Nachfolger, eine Falltabelle oder spätere Randwerte zuzugreifen. Solange sie aus einer vollständigen Geschichte gelesen werden, bleibt das Ergebnis eine lokale Aussage zu einem impliziten System.

Alle Rechnungen sind interne Modellprüfungen. Sie liefern weder eine unabhängige physikalische Validierung noch eine autonome Staubballdynamik. P3 bleibt auf HOLD.
