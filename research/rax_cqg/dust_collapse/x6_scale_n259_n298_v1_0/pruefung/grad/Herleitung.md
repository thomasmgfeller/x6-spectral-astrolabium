# N259–268 · Wann genügt eine lokale Grenze?

[Intervallkern](kern.py) · [Basislauf](Basis.txt) · [Erweiterungen](test.py) · [Messprotokoll der Rechnungen](Lauf.txt) · [Zweitverfahren](../kontrolle/Herleitung.md) · [N239](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/pruefung/breite/Herleitung.md)

## N259 · Ausgangsordnung und Entscheidungsregel

Verwendet werden neu präparierte disjunkte Kopien, keine Aufteilung eines schon geborenen gemeinsamen Stammes. Je Stamm gelten vier feste Gewichte 1/8, also insgesamt 4K. Für alle übrigen Gewichte gilt 0 < w < 1. Zeiten relativ zu 13. Aus der transitiven Hülle zählt der Prüfer n für jedes vergleichbare Paar als Anzahl aller strikt dazwischenliegenden Orte. c(n) = 1, −9, 16, −8, dann null. Mit z = 1062/137, L = 4096/z und A = 68,5 gilt

    Dⱼ = Σᵢ c(nᵢⱼ) (tⱼ − tᵢ)²,   Mⱼ = A + Dⱼ,   wⱼ = Mⱼ/L für freie Orte
    Sⱼ = 1024(wⱼ − 1/8)² − wⱼ(19 + zDⱼ)/2
    Rᵢ erhält c(nᵢⱼ)(tⱼ − tᵢ)Lwⱼ, Rⱼ den Gegenwert.

R ist die durch z²/4096 dividierte Wirkungsableitung. Die Prüfung umfasst die Ordnung, alle Gewichte, den vollen Wert von S, die Gegenbeiträge, alle Zielgleichungen und 59 unveränderte Reaktionen je Stamm. Hinzu kommt max |R| < 25 000 als aus der Vorprüfung übernommene Testvorgabe. Die Norm hat keine festgestellte physikalische Einheit. ΣR = 0 ist eine Identität der Paarbeiträge. Sie begrenzt keinen einzelnen Ort.

## N260 · Existenz der Zielnullen

Der Intervallkern aus der Vorprüfung wurde erneut ausgeführt. Er verwendet ganze Zahlen mit nach aussen gerundeten Grenzen auf dem Raster 10⁻⁵². Für die sechs Zielzweige sind die Abstände beider Armeltern zu e gleich 3. x = 1/64 ist der Abstand von e zu f. Die erste Gleichung 9yW(y) = 2U + xV hat die in branch eingeschlossene Lösung zwischen x und 1/4, weil W dort positiv und wachsend ist. U,V,W sind die Werte M von e,f,g. Diese Gleichung setzt die alte e-Reaktion auf null.

Je Paar folgen h und zwei parallele k,ℓ-Wege, danach q und r. Die beiden Polynome in faces sind 2R_f + R_g und R_g aus N239. Die Intervalltests der gegenüberliegenden Rechteckseiten um v ≈ 1,130253582 und ℓ ≈ 1,654677938 mit Radien 10⁻²³ und 4·10⁻²³ haben jeweils strikt verschiedene Vorzeichen. Poincaré–Miranda gibt eine gemeinsame Nullstelle. Für dieselbe Wahl von v,ℓ löst der Seitenort p die streng monotone Gleichung u(A + mu²) = 16(vK(v) − H/4), H und K die Werte M von h und k. Damit kompensiert p den restlichen Beitrag zu e. Diese Argumentation sichert Existenz. Kleine Intervallreste allein würden das nicht leisten.

Die neuen Abschlüsse über p und sämtlichen r sehen die e,f,g jeweils über mindestens vier Zwischenorte, auch bei mehreren Wegen. Alle späteren Ergänzungen haben denselben Schutz. Keine neue Spalte berührt die 59 Vergleichsorte aktiv. Der Code kontrolliert beide Aussagen für die erzeugten Ordnungen, sowie die geraden Breiten 4,6,8,10,12 mit Einzelabschluss bei 5,50.

## N261 · Gegenprobe am Arm

Bei m=12 gilt R(A₄) ≈ −24 621,76, aber 45 793,736513811 < R(A₇) < 45 793,736513813. Im einzelnen Zweig tragen an A₇ die ersten drei Orte 3U − 9(3+x)V + 16(3+y)W bei. Die weiteren Orte sind abgeschirmt. Die erhaltene Reaktion allein verletzt die Vorgabe. Bei m=4 verletzt A₆ die Vorgabe, bei 8 und 10 bereits A₇. Nur m=6 aus dieser Liste besteht. Das sagt nichts über geänderte Basiszeiten aus. 59 + 3m + 7m/2 + 1 ergibt dann 99 Orte ohne s.

## N262 · Paarweise Brücke

Je Kante eines einfachen ungerichteten Kontaktgraphen wird genau ein maximaler Ort b bei d=4,80 über beiden p und allen sechs r erzeugt. q=1,7 und r=1,8 sind fest. Mehrfache Verwendung einer Meldung wird zugelassen. Keine weiteren Kontakte. Für einen beteiligten Stamm sind nur p, die drei r, drei q, sechs ℓ und sechs k aktiv. Ihre Koeffizienten sind 1,1,−9,16,−8. Die Rechnung ergibt

    B(d) = (d−r)² − 9(d−q)² + 32(d−ℓ)² − 16(d−v)²
    M_b = A + 2[(d−u₆)² + 3 B(d)]
    w_b ≈ 0,397833308190,   R_b = −M_b M'_b/2 ≈ −21 528,819488.

## N263 · Scharfe Gradgrenze

Alle Brücken sind unvergleichbar. Die Vergangenheit jeder Brücke ist bis auf Umbenennung identisch. Jede Stammreaktion ist ihr Grundwert plus Grad g mal der Beitrag einer Brücke. Insbesondere gilt

    R_ℓ(g) = R_ℓ(0) + 16g(d−ℓ)M_b ≈ −1 287,423327 + 10 578,942177 g.

Der vollständige Rollentest der Sterne mit g=0,1,2 schliesst sämtliche Beträge unter 22 325 ein. Ab g=3 verletzt bereits ℓ die Grenze streng, da der Zuwachs positiv ist. Dies beweist für jeden endlichen einfachen Graphen dieser Familie die Äquivalenz zwischen Maximalgrad höchstens zwei und bestandener Lastprüfung. Für zusammenhängende Graphen bleiben Einzelpunkt, Pfade und Ringe.

## N264 · Gleiche Wirkung bei verschiedener Last

Bei vier Stämmen mit drei Kanten ist die Wirkung jeweils viermal die Stammwirkung plus dreimal dieselbe Brückenspalte. Das ergibt exakt gleiche Werte für Pfad und Stern, gerundet −2 357,66123372. Der Pfad erreicht 22 324,012998342, der Stern 30 449,403203952. Die Zahl der Verbindungen im Mittel schützt nicht vor lokalen Spitzen. Die zweite Implementierung aus N292 prüft die Rolle mit dem grössten Betrag erneut.

## N265 · Kann die Schlusszeit den Stern retten?

Bei unveränderten q,r muss jede direkte Brücke später als u₆ ≈ 4,695647901 liegen. M_b ist dort schon positiv und seine Ableitung positiv. Die zweite Ableitung ist konstant positiv. Der Beitrag zu ℓ wächst daher strikt. Der Grenzwert für drei Brücken bei d ↓ u₆ liegt bereits über 26 355. Selbst unterschiedliche zulässige d der drei Brücken scheitern. Andere Eltern oder geänderte Meldezeiten fallen ausserhalb des Beweises.

## N266 · Vier örtliche Träger als alternative Kopplung

Wir ersetzen die direkten Brücken. Bei K = 2^h, h ≥ 1, entstehen je Stamm vier verschiedene, untereinander unvergleichbare Orte zur Zeit 4,71 mit allen vier lokalen Eltern p,r,r,r. Je zwei Vierergruppen werden von einer neuen Vierergruppe abgenommen. Jeder neue Ort erhält alle acht Eltern, Abstand 0,1. Nur die letzte Zusammenführung hat einen einzelnen Schlussort. Jede frühere Verbindung durchläuft mindestens vier parallele Zwischenorte, sodass oberhalb der örtlichen Träger nur direkte Beiträge bleiben. Alle Zusammenführungen haben exakt M = 68,58. Bei a Nachfolgern tragen sie R = (a−8)·6,858 mit a = 0,1,4.

## N267 · Gemeinsamer Schluss für die Ziele

Der Aufbaubedarf ist 103K + 4(K−2) + 1 = 107K−7. Die lokalen Träger sind gegenüber der nächsten Ebene nur durch einen oder vier direkte Nachfolger belastet. Die beiden lokalen Fälle K=2 und K=4 sowie die Formel für die oberen Ebenen decken jede Tiefe ab. Die stärkste Reaktion liegt an ℓ bei rund 24 199,549693. Vollordnungen bis K=128 bestätigen den Satz mit zwei Rechenwegen. R am Schluss ist −54,864. Sämtliche 18K Ziele liegen in der Vergangenheit des Schlusses. Von den 59K Vergleichsorten erreichen ihn nur 19K. Die Frist 5,50 reicht für h≤7, weil das Ende bei 4,71 + h/10 liegt.

## N268 · Müssen die vier Zeiten exakt gleich sein?

Zusatzversuch mit vier verschiedenen Offsets −0,003, −0,001, 0,001, 0,003 auf jeder Viererstufe, Endoffset null. Bei K=2,4,16 bleibt die Spitze bei rund 24 199,605468. Die neuen Zusammenführungen haben M<69 und Reaktionsbetrag unter 88, da höchstens zwölf direkte Beiträge mit Abstand höchstens 0,106 anfallen. Die weiteren Tests N269 und N296 prüfen eigene Zeitwörter. Eine gemeinsame Herkunftsregel für die vier Anträge bleibt offen. Die gemeinsame Vergangenheit des Abschlusses legt weder Leser noch Ressourcenteilung fest.
