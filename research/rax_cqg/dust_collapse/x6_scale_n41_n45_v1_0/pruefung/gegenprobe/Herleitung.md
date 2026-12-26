# Gegenrechnung · Wie weit reicht die Instabilität?

Interne Prüfung der Gleichungen aus N37, N39 und N40 am Stand von [PR 637](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/637). Die Rechnungen benutzen den unmarkierten reduzierten Staubterm. Alle Prüfwerte sind rational.

## Ein expliziter Bereich für den nichtlinearen Rückwärtsschritt

Seien a, b, c, d vier aufeinanderfolgende Uhrenabstände. Wir geben die letzten drei vor und suchen den ersten. Setze R=b+c+d, S=c+d, L=a+R. Aus der Gewichtsvariation folgt

    8L² = 19 + 16R² − 9S² + d².

Die Ordnung erzwingt die positive Wurzel. Für b, c, d in der abgeschlossenen Box [0,99 bis 1,01]³ liegen R zwischen 2,97 und 3,03 und S zwischen 1,98 und 2,02. Einsetzen der jeweils ungünstigsten Enden und Vergleich der Quadrate liefert 3,94 < L < 4,06. Daher ist a=L−R positiv. Seine drei partiellen Ableitungen sind

    (16R, 16R−9S, 16R−9S+d)/(8L) − (1,1,1).

Die Zähler sind positive Linearkombinationen von b, c, d mit Koeffizientensummen 48, 30 und 31. Gemäss Test beträgt die Summe der drei Betragsobergrenzen

    106/197 + 139/1624 + 179/3248 = 434317/639856 < 3/4.

Das ist eine obere Schranke, kein optimaler Faktor. Auf der konvexen Box ist a damit bezüglich der Maximumsnorm höchstens 3/4-Lipschitz. Die Mitte (1,1,1) liefert a=1. Der Schritt (b,c,d) → (a,b,c) hält also die Box invariant. Das zugehörige B=8a−8b+c ist mindestens 83/100. Die Vorwärtsformel liefert tatsächlich das ursprüngliche d. Die beiden kopierten Koordinaten verhindern einen strengen Kontraktionsschluss für einen Einzelschritt. Nach drei Rückwärtsschritten sind alle Koordinaten erneuert. Jede wurde aus einem Tripel erzeugt, dessen Abstand zum Vergleichstripel höchstens dem ursprünglichen entsprach. Deshalb ist die dritte Iteration auf der Box höchstens 3/4-Lipschitz.

Wenn die Uhrabstände von Schritt 0 bis 3k in der Box bleiben, ist der anfängliche Abstand vom Mittelpunkt höchstens (3/4)ᵏ / 100. Für anfängliche Abstände von mindestens 10⁻², 10⁻⁴ bzw. 10⁻⁶ folgt ein Austritt oder ein früherer Stopp spätestens bei Schritt 3, 51 bzw. 99. Diese groben Schranken garantieren keinen Verlust der Ordnung. Weder das Gewicht noch die vier Randableitungen werden durch die Box beschränkt. Die Rekonstruktion setzt die späteren Abstände als Eingaben voraus.

## Spektrum aus den inneren Gleichungen

Einheitsabstände und konstantes zulässiges Gewicht bilden die Referenz. Für eine nach Entfernung d gezählte Kante ist der Faktor k(d) gleich d mal dem zugehörigen Kopplungskoeffizienten. Für d=1 bis 4 ergibt das 1, −18, 48, −32 mit Summe −1. Die Variation der Spaltenbedingung lautet

    Σ k(d) (δtₙ − δtₙ₋d) = 0.

Bei festgehaltenem Raster ergibt die Reaktion der inneren Uhr dagegen

    Σ k(d) (δwₙ₊d − δwₙ) = 0.

Der Ansatz mit Potenzen von x ergibt bis auf Vorzeichen die Polynome x⁴+x³−18x²+48x−32 und −32x⁴+48x³−18x²+x+1. Die reziproke Beziehung folgt direkt aus diesen beiden Gleichungen. Beim ersten Testentwurf war die Reihenfolge der ausgehenden Gewichte falsch erfasst. Der Vergleich schlug an. Der korrigierte Test zählt ausgehend nach wachsender Entfernung und vergleicht die in absteigenden Potenzen gespeicherten Koeffizienten.

Die gemeinsame Verschiebung sowie die Änderung des konstanten Gewichts liefern je x=1. Der verbleibende Uhrenfaktor x³+2x²−16x+32 hat Diskriminante −29 696. Die einzige reelle Nullstelle r liegt wegen der Werte −16 und 37 zwischen −6 und −5. Das komplex konjugierte Paar hat Betragsquadrat 32/|r| > 4. Also liegen alle drei linearen Abstandsmoden im Betrag über zwei, ihre Gegenstücke bei festem Raster unter einem Halb. Daraus folgt keine Verdoppelung der Norm bei jedem Schritt und keine Kontraktion beliebiger gemeinsamer Zeit- und Gewichtsstörungen.

## Zwei verschiedene Geometrien mit identischer Hesse-Matrix der alten Uhren

Im mittleren Zweiarmbeispiel von N39 gilt t=hu mit h²=19/3528. Die Wurzel liegt bei 0, Arm A bei (17,32,48,56) und Arm B bei (8,17,32,48,56). Die alten Orte haben Gewicht 1/8. Jeder der drei neuen Orte hängt an genau einer Spitze. Für jeden Arm zählen nur die vier letzten alten Uhren uᵢ. Die neuen Uhren vⱼ des Arms kommen in der Summe ihrer Spalten nur über U=Σwⱼ und V=Σwⱼvⱼ vor. Denn mit C=(−8,16,−9,1) und ΣCᵢ=0 gilt

    Σⱼ wⱼ Fⱼ = 19U + h² ( U Σᵢ Cᵢ uᵢ² − 2V Σᵢ Cᵢ uᵢ ).

Das ist eine Polynomidentität in den alten Uhren bei festgehaltenen neuen Daten. Gleiche U,V je Arm liefern auch gleiche alte erste und zweite Ableitungen. Der geometrische Zuwachs beträgt auf beiden Ordnungen drei. Bei den angegebenen alten Uhren verschwinden ΣCᵢuᵢ und 19+h²ΣCᵢuᵢ². Dadurch erfüllen auch die einzelnen neuen Orte beide freien Gleichungen für jede zulässige Endzeit.

Auf jedem Arm setzen wir U=1/4 und V=16. Das gelingt sowohl mit einer Uhr bei 64 als auch mit zwei gleich gewichteten Uhren bei 64±δ für 0≤δ<8. Die Zuordnung des Paares zu A oder B ändert die Zahl maximaler Orte mit fünf strikten Vorgängern von zwei auf eins. Keine Umbenennung kann diesen Unterschied aufheben. Das Ziel der alten Reaktionen J/h ist der alte Wert plus (−94,128,−36,2) auf den letzten vier Orten jedes Arms. Die Änderung der alten Hesse-Matrix nach den t-Uhren ist dort diagonal mit Einträgen −Cᵢ/4.

Der Test konstruiert jeweils die transitive Hülle und zählt Zwischenorte. Bei dreierlei δ, zwei Zuordnungen und zwei Benennungen stimmen alle 12 Fälle mit dem Ziel überein. In 12 Kontrollen ändert eine Verschiebung allein der Einzeluhr um 1/2 zwar keine freie Kindgleichung, aber die maximale alte Reaktionsabweichung in J/h beträgt genau zwei. Die Wirkung am Referenzpunkt und die alte Hesse-Matrix bleiben gleich.

Die Gleichheit betrifft die alten Uhrableitungen bei festgehaltenen neuen Daten. Sie umfasst weder die gesamte gemischte Hesse-Matrix noch die Zulässigkeit eines weiteren Schritts. Die Ordnung beider Erweiterungen ist vorgegeben. Ein Auswahlmass, physische Energie oder eine Kollapsprognose ergeben sich daraus nicht.
