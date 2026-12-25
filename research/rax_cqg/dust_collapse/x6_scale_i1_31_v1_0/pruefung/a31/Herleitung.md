# I1.31 · Überträgt sich die Uhrregel auf andere Grössen?

**Die unveränderte Uhrregel scheitert bei beiden archivierten N22-Präparationen.** Sie vergibt an 3 und 15 je 1/8. Laut Archiv trägt nur 3 dieses Gewicht. Bei N23 stimmt die Zuordnung für beide Präparationen, auch über die zugehörigen Parameterrechtecke. Damit ist die Übertragung auf alle geprüften Modellfamilien widerlegt. Der bedingte Befund für die beiden Zweige aus I1.28 bleibt bestehen.

## 1. Was wird verglichen?

I1.28 betrachtet ein Ereignis mit genau drei strikten Vorgängern in einer Kette. Vom ältesten bis zum jüngsten seien die Eingangskopplungen (16, −9, 1). Solche Ziele werden über die Ordnung ermittelt. Die Nummern 0, 1, 2 für die Kette und 3, 15 für die Ziele dienen der Kontrolle am Archiv. Die Regel kennt keine Zielnummer. Bei gemeinsamer Zeitskala und bereits vorliegender eigener Uhr gilt

$$
L=t_2-t_1,\qquad T_j=t_j-t_2,\qquad r_j=T_j-L,\qquad
\widehat w_j=w_2\,\mathbf{1}\{r_j>0\}.
$$

Es gibt keine neue Anpassung. Der Prüfer bestimmt das Intervall für $r_j$ durch exakte Bruchrechnung und ruft zusätzlich die ursprüngliche Funktion `reading` aus I1.28 an beiden Extrempunkten jeder Eingabebox auf. Sechs Boxen mit je zwei Zielen ergeben 24 solche Vergleiche. Die Linearität von $r_j$ überträgt die Vorzeichenprüfung auf die gesamte Box. Die beiden Ziele sind in jeder geprüften Ordnung die einzigen mit dieser Signatur. Die Gerätekorrekturen und die zusätzlichen Sondenkopplungen der älteren Modelle treffen keine der beiden Eingangsspalten.

Die Daten stammen aus älteren stationären Rechnungen desselben Projekts. I1.31 prüft deren veröffentlichte Einschliessungen. Die früheren Existenzbeweise werden als Vorresultate übernommen. Die Gewichte sind bei diesem Test bekannte Sollwerte. Der Test nutzt die Uhren fertig gelöster Zustände und zeigt daher auch im Erfolgsfall keine Entstehung dieser Uhren. Es handelt sich um eine rückblickende interne Prüfung.

## 2. Die beiden Gegenbeispiele bei N22

Für beide Präparationen sind $w_2=w_3=1/8$ und $w_{15}=0$ archiviert. Die angegebenen Intervallgrenzen sind nach aussen gerundet. Alle Zeiten stehen in den rohen Archiveinheiten.

| Grösse | N22 schwer | N22 leicht |
|---|---|---|
| L | [1,00000000000000, 1,00000000000001] | 1023/1024 |
| T₃ | [1,16666666666666, 1,16666666666667] | [1,16764322916666, 1,16764322916667] |
| T₁₅ | [1,00895466796616, 1,00895466796617] | [1,00555971100791, 1,00555971100792] |
| r₁₅ | [0,00895466796616, 0,00895466796617] | [0,00653627350791, 0,00653627350792] |

In beiden Fällen sind beide neuen Zeitspannen länger als L. Auch als ungeordnetes Paar verfehlen die Ausgaben das Ziel. Die Summe beträgt 1/4 statt 1/8. Ein Vertauschen der beiden Empfänger ändert daran nichts.

Verschiebungen und gemeinsame positive Streckungen der Uhren erhalten die Vorzeichen. Bei Ablesefehlern von höchstens $\epsilon$ pro Uhr kann sich $r_j$ um höchstens $4\epsilon$ ändern. Selbst für zusätzliche Fehler bis $1/262144$ je Uhr in den hier verwendeten Einheiten bleibt $r_{15}>0{,}00652$. Rundung oder der Grenzfall der strikten Ungleichung erklären den Fehler damit nicht.

## 3. Die Rolle der Gewichtsvariation

Für jedes Ziel mit dieser Eingangsspalte ist die Dichtezeile des unveränderten Staubterms

$$
D(t)=19+16(t-t_0)^2-9(t-t_1)^2+(t-t_2)^2.
$$

Aus $t_0<t_1<t_2<t$ folgt $16(t-t_0)^2-9(t-t_1)^2>7(t-t_1)^2$. Also gilt **D(t) > 19** bei jeder strikt geordneten Wahl der vier Uhren. Beide N22-Boxen liefern an 15 sogar $D(t_{15})>128$. Sollte die falsche positive Zuweisung an 15 als frei variierte positive Besetzung gelten, könnte sie bei unveränderter Eingangsspalte und ohne weitere gewichtsabhängige Terme die Gleichung $D=0$ auch mit veränderten Uhren nicht erfüllen. Die archivierten Zustände verlangen diese Gleichung an beiden Orten nicht. Bei 3 ist das positive Randgewicht vorgegeben, bei 15 das Nullgewicht.

Als getrennte Kontrolle lässt sich die in I1.28 untersuchte gemeinsame Aufteilung mit fest vorgegebener Summe anwenden. In der dortigen Vorzeichenkonvention sei

$$
I(\eta)=-\tfrac12[(1/8-\eta)D(t_3)+\eta D(t_{15})],\qquad 0\le\eta\le1/8.
$$

In allen sechs N22- und N23-Boxen gilt $t_3-t_{15}>0{,}1577$. Durch Differenzbildung folgt mit den ungünstigsten Intervallenden

$$
I'(\eta)=\tfrac12(t_3-t_{15})
[8(t_3+t_{15})-32t_0+18t_1-2t_2]>4{,}99.
$$

Eine zusätzlich verlangte Minimierung wählt somit $\eta=0$. Sie benutzt beide Zieluhren, die vorgegebene Summe und eine spezielle Extremwahl am Rand. Da 3 und 15 unvergleichbar sind, ist ein Zugriff auf beide Uhren bei der jeweiligen Geburt durch ihre strikte Vergangenheit nicht gedeckt. Die gemeinsame Kontrolle rechtfertigt keine Änderung der lokalen Vorhersage.

## 4. N23 und die Erweiterung auf N28

N23 fügt der N22-Ordnung die leere Sonde 22 hinzu. Die ältere N23-Untersuchung verwendet zusätzliche Kopplungen an 22→21 und 22→7. Ihr Nennpunkt ist $(100,-89/8)$, die beiden Koeffizienten variieren im Rechteck um jeweils höchstens $10^{-7}$. Schon die vorbereiteten Zustände und Modellbedingungen unterscheiden sich von der offenen Variante in I1.28. Aus dem Vorzeichenwechsel folgt keine isolierte Wirkung der Systemgrösse oder der Sonde.

| N23-Präparation | r₁₅ am Nennpunkt | r₁₅ im Parameterrechteck |
|---|---|---|
| Schwer | [−0,020189189551, −0,020189189549] | [−0,020189202161, −0,020189176940] |
| Leicht | [−0,015610804182, −0,015610804181] | [−0,015610827545, −0,015610780818] |

Hier ist stets $r_3>0$ und $r_{15}<0$. Der Nennpunkt gehört zum jeweiligen Rechteck. Die vier Boxen sind keine vier unabhängigen Stichproben.

Die veröffentlichte Erweiterung $E_r$ ergänzt die N23-Ordnung um $r$ unvergleichbare maximale Nullgewichte. Jedes erhält die zehn Vorgänger aus der Vergangenheit von 21 einschliesslich 21 und die Uhr $(7t_3+9t_7)/16$. Alle alten Intervalle und Felder bleiben erhalten. Die neuen Strombeiträge verschwinden wegen der Nullgewichte. Die Rechnung bestätigt die strikte Uhrordnung zu allen neuen Empfängern und die unteren Grenzen ihrer Dichtezeilen von 12,4125 auf dem schweren und 11,1208 auf dem leichten Zweig. Für $r=5$ ergeben sich 28 Ereignisse und 211 strikte Relationen. Keiner der fünf Empfänger hat die geprüfte Eingangssignatur. Die richtige Entscheidung auf N28 wird vollständig von N23 geerbt. Das liefert keinen unabhängigen Erfolg einer Wachstumsregel bei grösserem N.

## 5. Abgrenzung der Ordnungen und Nachrechnung

Ein Ordnungsideal enthält mit jedem Ereignis seine gesamte Vergangenheit. Der Prüfer erzeugt alle Ideale durch Anfügen zulässiger Ereignisse, fasst gleiche Mengen zusammen und zählt, wie viele beide Ziele enthalten. Jedes solche Ideal erbt die vollständige Vorgeschichte beider Orte. Eine ausschliesslich auf diese Vorgeschichte und ihre Eingangskopplungen beschränkte Regel muss ihnen weiterhin dasselbe Gewicht geben. Die gesamte bisher erzeugte Ordnung darf zusätzliche Aspekte zeigen, die hier nicht zur Eingabe gehören.

| Ordnung | Strikte Relationen | Ideale | Davon mit 3 und 15 |
|---|---:|---:|---:|
| N22 | 152 | 337 | 248 |
| N23 | 161 | 434 | 323 |
| N25 aus Modell.json | 190 | 470 | 359 |
| N26 aus Modell.json | 205 | 506 | 395 |
| N25 mit zwei Hilfsenden aus I1.19 | 198 | 1 402 | 1 121 |
| N26 mit zwei Hilfsenden aus I1.19 | 213 | 1 546 | 1 265 |
| N28 aus N23 mit fünf leeren Empfängern | 211 | 1 550 | 1 377 |

Die beiden Zweignamen N25 und N26 in I1.27 beziehen sich auf die jeweilige Grundordnung. Der dort verwendete Gleichungsgenerator führt zusätzlich zwei Hilfsenden, also insgesamt 27 und 28 Orte. Diese Ordnungen sind von den Erweiterungen $E_r$ zu unterscheiden. Die auf 0 bis 22 eingeschränkten Grundordnungen stimmen als Relationen exakt mit N23 überein. Zum Beispiel unterscheidet sich aber die Zusatzkopplung an 22→21 mit 19969/256 vom älteren Wert 100. Die Idealzahlen gelten für die jeweils benannten Relationen und zählen weder Geburtsfolgen noch neue stationäre Lösungen.

Die 506 bzw. 518 Ideale aus [I1.18, Abschnitt 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/Rolle.md) beziehen sich auf zwei unvergleichbare Enden mit identischer Vorgängermenge. Im Zweig N26 gehören dort zusätzlich 11 und 13 zu den Vorgängern beider Enden. Gegenüber Modell.json ergeben sich so 470 → 506 bzw. 506 → 498 → 518 Ideale.

Im entpackten Prüfpaket aus dem Verzeichnis `a31` mit `python3 -IBS test.py` nachrechnen. Die Prüfung verwendet `a28/test.py`, die mitgeführte Referenz `ref` und zwei unveränderte Quelldateien. Sie überprüft deren SHA-256-Werte vor der Auswertung. Ein erfolgreicher Prüflauf bestätigt insbesondere die beiden Fehlentscheidungen.

- [Archivierte N22- und N23-Daten mit Herkunftsnachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/quellen)
- [Kopplungen und Schichtregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/modell.py)
- [Stationäre Erweiterung mit leeren Empfängern, Abschnitt 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.md)

**Geltungsgrenze.** Die Daten widerlegen den universellen Anspruch dieser konkreten Schwelle. Andere zeitabhängige Regeln und Mechanismen mit zusätzlichen Randinformationen bleiben denkbar. Weder ein allgemeines Wachstumsgesetz noch ein physischer Skalenübergang sind nachgewiesen. **P3 HOLD.**
