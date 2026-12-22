# I1.9 · Gemeinsame Bindung von Uhr 3 und Gewicht 19 bei endlichem Rest

**Ein erlaubter Zeilenrest von $7\cdot10^{-21}$ lässt trotz exakt festgehaltener $t_3$ und $w_{19}$ beide direkten Links von 13 entfallen.** Im dritten Beispiel liegt 13 sogar ausserhalb beider Endvergangenheiten. Die beiden Enden haben unabhängig bestimmbare Uhren und tragen je das Gewicht $2^{-21}$.

Alle Beispiele verwenden N26, Modus L, $D=1941$, $a=0$, $s=+1$ und $W=2049$. Ursprünglich sind 11, 13, 23 und 24 direkte Eltern des Endes. Zwei identische Kopien mit gleicher Uhr und halber Last übernehmen sämtliche Beiträge der Referenz. Für die geänderten Ordnungen prüft [paarrest.py](paarrest.py) jeweils zwei verschiedene Vorgaben für das festgehaltene Paar.

- Beide Werte stimmen exakt mit der **stationären Referenz** überein. Dann bleiben auch sämtliche Stammuhren ausser 7, 8, 9 und 10 exakt gleich.
- Beide Werte stimmen exakt mit der **Polynomvorhersage aus I1.6** überein. Die weiteren freien Felder dürfen sich anpassen.

In beiden Rechnungen werden auch die herkömmlichen Genauigkeiten von $2{,}2\cdot10^{-9}$ für $w_{16}$ und $5{,}3\cdot10^{-11}$ für $w_{19}$ gegenüber I1.6 eingehalten.

## Drei geänderte Abschlüsse

Alle vorgeschriebenen Gleichungen sind ausser an den beiden Quellorten 17 und 20 exakt erfüllt. Mit $R_i=J_i-J_i^{\rm soll}$ gilt dort $R_{17}=-R_{20}>0$. Die Tabelle enthält für jede Endzeit eine strikte untere Schranke. Die obere Schranke liegt jeweils um $10^{-6}$ höher. Die Intervalle der letzten Spalte sind offen. Alle Angaben gelten für beide Vorgaben des Paars.

| Direkte Eltern A | Direkte Eltern B | Lage von 13 | $t_A$ ab | $t_B$ ab | $10^{28} R_{17}$ |
|---|---|---|---:|---:|---:|
| 12, 23, 24 | 14, 23, 24 | nur indirekt in B | 9,221241 | 7,598978 | (9146, 9149) |
| 12, 13, 23, 24 | 14, 23, 24 | direkt in A, indirekt in B | 9,238817 | 7,581402 | (17803, 17806) |
| 23, 24 | 11, 23, 24 | in keinem Ende | 7,283193 | 9,537025 | (54588, 54592) |

Das erste Beispiel erfordert weniger als $9{,}149\cdot10^{-25}$ pro Zeile. Beide direkten Links fehlen. Das zweite Beispiel trennt die direkte Elternschaft von blosser Erreichbarkeit über 14. Das dritte schliesst selbst eine zwingende indirekte Verbindung aus. Damit ist für die angenommene Toleranz ein Gegenbeispiel gegeben. Die kleinste mögliche Restgrenze für solche Beispiele bleibt offen.

## Existenznachweis

Die vollständige transitive Ordnung enthält 25 Stammereignisse und zwei unvergleichbare maximale Enden. Die direkten Eltern werden aus dem jeweiligen Vorgängerideal zurückgewonnen. Aus der Ordnung berechnet der Prüfer alle Kopplungen, einschliesslich der sechs festen Korrekturen. Eine zweite Rechnung ersetzt im ursprünglichen System nur den Endbeitrag. Die 13 Feld- und 22 Reaktionszeilen stimmen als Polynome überein.

Die beiden freien Endzeiten ergeben zusammen mit den übrigen variablen Feldern 36 Unbekannte. Wir behalten alle 13 Feldgleichungen, 20 unveränderte Reaktionsforderungen und die Forderung $R_{17}+R_{20}=0$. Die beiden Gleichungen für Uhr 3 und Gewicht 19 ergänzen das System auf 36 Zeilen.

Für die stationäre Referenz umschliessen zwei unabhängige Parameter die vorgegebenen exakten Werte durch $b_3+10^{-76}\xi$ und $b_{26+19}+10^{-76}\eta$ mit $|\xi|,|\eta|\le1$. Die Mittelpunkte und die Fehlerschranken stammen aus der [Referenzrechnung](einzel.md). Für die I1.6-Vorgabe werden die beiden rationalen Polynomwerte unmittelbar eingesetzt.

Die Funktion `fixpunkt` aus [einzel.py](einzel.py) prüft alle sechs Systeme in einer Box mit Radius $10^{-30}$ je Koordinate. Die normierte Bildschranke ist kleiner als $1{,}1\cdot10^{-13}$ und die Kontraktionsschranke kleiner als $2{,}1\cdot10^{-13}$. Die Koeffizientensummen schliessen beide Hilfsparameter ein. Die Rechnung gilt somit auch für die unbekannten exakten Referenzwerte. Im stationären Referenzfall folgt die Gleichheit der weiteren inneren Uhren wie im [Einzelfeldnachweis](einzel.md) aus den 13 exakten Feldgleichungen und dem Ausschluss der jeweils zweiten Wurzel.

Die vorgeschriebenen Nullgewichte bleiben null. Für jedes andere Gewicht gilt $\min(w_i,1-w_i)>9{,}4\cdot10^{-8}$. Der Prüfer kontrolliert die Zeitordnung auf allen Relationen durch positive Kreuzprodukte der Zeitkoordinaten. Die Endzeiten unterscheiden sich um mehr als $1{,}5$.

Abschliessend schliesst der Prüfer $R_{17}$ und $-R_{20}$ an den beiden ursprünglichen Zeilen unabhängig voneinander ein. Die Intervalle liegen strikt über null. Die Beispiele betreffen einen Test mit endlichem Gleichungsrest. Für exakte Stationarität müsste zusätzlich die Differenz der beiden Reste verschwinden.

## Prüflauf

`python3 -IBS paarrest.py` führt alle sechs Nachweise mit der Python-Standardbibliothek und den lokalen Referenzdateien aus.
