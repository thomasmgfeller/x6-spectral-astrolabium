# N209–211 · Was kann derselbe Ort wissen und korrigieren?

[Prüfer](test.py) · [Lauf](Lauf.txt) · [N199–201](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/174cbc4f778a271a8b4e6ac5151300bef58f7555/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/pruefung/anschluss/Herleitung.md)

## N209 · Ausschluss nach bestätigtem Abschluss

Wir entfernen für den Vergleich den Seitenort aus der Konstruktion mit 87 Orten, bevor wir neue Fortsetzungen ansetzen. Die 86 Orte der Variante II bleiben dann fest. In jedem der drei Paare folgt h auf die beiden g, k auf h und ℓ auf k. Zeitabstände werden ab 13 gemessen. Der Grundzustand besitzt je Zielzweig die normierten Reaktionen (−T, 0, 0) an e, f, g mit T ≈ 929,651310779. Hier und bei den exakten Nullstellen verwenden wir das Existenzzertifikat von N200 für die alten Zeiten v und w. Der Prüfer baut alle 86 Orte zusätzlich aus den unmittelbaren Eltern neu auf.

Für ein einziges neues maximales Ereignis p mit Vorgängerideal I seien nᵢ die Zahlen strikter Zwischenorte, dᵢ die positiven Zeitdifferenzen zu p und c die Folge (1,−9,16,−8,0,…). Aus dem zusätzlichen Summanden −Mₚ²/4 der reduzierten Wirkung folgt

    Mₚ = 137/2 + Σᵢ∈I c(nᵢ)dᵢ²,    0 < (1062/137) Mₚ / 4096 < 1,
    ΔRᵢ = c(nᵢ)dᵢ Mₚ   (i ∈ I),     Rₚ = −Σᵢ∈I ΔRᵢ.

Ausserhalb von I bleibt die Reaktion gleich. Alte Intervalle ändern sich bei der maximalen Geburt nicht. Jede weitere Geburt folgt derselben Vorschrift.

**Satz.** Wenn p den tatsächlichen Abschluss ℓ des betrachteten Zweigs durch seine strikte Vergangenheit belegt, gilt ΔRₑ = ΔR(f) = 0. Ebenso verschwindet jeder spätere Beitrag eines Nachfolgers von p zu e und f.

**Beweis.** Zwischen e und p liegen mindestens f, g, h, k, ℓ. Zwischen f und p liegen mindestens g, h, k, ℓ. Damit sind beide Koeffizienten null. Weitere Ereignisse auf einem Übertragungsweg können die Untergrenzen nur erhöhen. Der neue Summand hängt bei fester Ordnung und festgehaltenen übrigen Zeiten überhaupt nicht von diesen beiden Zeiten ab. Das gilt für beliebig viele solche Summanden. ∎

Bei nach unten abgeschlossener Vergangenheit reicht schon ein Signal, das von ℓ abstammt, um ℓ in der Vergangenheit zu haben. Ist dagegen ℓ abwesend und darf eine Fortsetzung seinen Ausfall zulassen, kann das Beobachtete identisch bleiben, wenn man ℓ und seine Nachfolger entfernt. Vorauspläne oder ein externes Versprechen ausschliesslich vollständiger Ausführung beseitigen diese Alternative durch Annahme. Eine versteckte globale Bedingung für das Angebot der Elternlisten wäre ebenfalls eine weitere Eingabe. Die Aussage schliesst weder andere Kettengeometrien noch eine Antwort durch veränderliche alte Zeiten unter neuen Bewegungsgleichungen aus. Die stationäre Gewichtsnachführung allein liefert keine solche Bewegung.

## N210 · Drei Grenzen

Die Tabelle betrachtet ein p über allen sechs Ketten bis zur angegebenen Stufe. Bei h, k und ℓ sind die drei gemeinsamen Orte der jeweiligen Stufe die Eltern. u ist die Zeit von p ab 13. Alle gezeigten Beispiele haben zulässiges Gewicht. Zahlen sind gerundet.

| Letzte Stufe in I | nₑ | c(nₑ) | u | Mₚ | ΔRₑ pro Zweig |
|---|---:|---:|---:|---:|---:|
| e | 0 | 1 | 1/2 | 70 | +35 |
| f | 1 | −9 | 1/2 | 56,408 | −253,835 |
| g | 2 | 16 | 1/2 | 81,053 | +648,427 |
| h | 3 | −8 | 1/2 | 68,206 | −272,823 |
| k | 4 | 0 | 3 | 274,212 | 0 |
| ℓ | 5 | 0 | 3 | 3,643 | 0 |

1. **h** ist die letzte Stufe mit irgendeinem direkten Einfluss auf e. Die andere Kette des Paares gehört zur Vergangenheit von h, liegt aber nicht über diesem e. Für beliebige zusätzliche Orte nach h gilt nₑ ≥ 3, womit die Summe aller ihrer Beiträge zu e stets ≤ 0 ist. Schon nach k bleibt sie exakt null.
2. **g** ist die letzte Stufe mit positivem Beitrag zu e. Für die sechs g als direkte Eltern gilt mit x = 1/64 und y ≈ 0,048558

       Mₚ(u) = 137/2 + 6[16u² − 9(u−x)² + (u−y)²].

   Auf dem Intervall von 0,6 bis 0,8 ist Mₚ positiv, streng wachsend und zulässig, denn die Ableitung ist 6(16u+18x−2y) und der obere Endwert liegt unter 101. Der Prüfer klammert 16uMₚ−T mit entgegengesetzten Vorzeichen ein. Es gibt genau eine Wurzel in diesem Intervall. Alle sechs e verschwinden als Lastträger, zugleich werden f durch −9(u−x)Mₚ und g durch (u−y)Mₚ belastet.
3. **e** bleibt die letzte zulässige eigene Stufe, wenn ein einzelner neuer Ort gleichzeitig alle 18 Zielreaktionen auf null bringen soll. Der Beweis folgt in N211.

**Gegenprobe zur Reichweite.** Ein p über dem ersten ℓ und dem e eines anderen Paars bei u=3 hat Mₚ ≈ 55,881. Der Beitrag am fremden e beträgt +167,643, an den beiden e des abgeschlossenen Paars genau null. Kenntnis eines fremden Abschlusses ist mit positiver Wirkung vereinbar. Bei ℓ des eigenen Paars kann g noch einen negativen Beitrag erhalten.

## N211 · Alle Kandidaten für eine Einzelgeburt

Für ein Ziel-e muss ΔRₑ = T > 0 gelten. Bei zulässigem Gewicht ist das nur für nₑ = 0 oder 2 möglich. Im zweiten Fall sind die Zwischenorte genau f und g. Es folgt n(f) = 1 für f, somit ΔR(f) < 0, im Widerspruch zur geforderten Erhaltung der f-Nullstelle. Alle sechs e müssen daher direkt unter p liegen. Ein weiterer direkter Elternort hätte ebenfalls einen streng positiven Beitrag. Die neun h, k, ℓ und die f, g sind als zusätzliche Eltern ausgeschlossen, weil sie über mindestens einem Ziel-e liegen. Alle übrigen Orte gehören zu den 59 geschützten. Damit ist das Ideal für eine Einzelgeburt mit allen Vorgaben eindeutig, auch unter Einbezug der anderen Arme und Zweige. Die Gleichung u(137/2+6u²)=T besitzt die einzige positive Lösung in (4,667115850, 4,667115852). Dies bestätigt den ursprünglichen Seitenort. Die Eindeutigkeit gilt für dieses feste Gerüst und diese Vorgaben.

**Abdeckung der Zählung.** Mindestens ein Ort aus den 18 Zielorten oder den neun Paarfortsetzungen muss vorkommen. Zusätzlich sind genau deren benötigte Vorfahren erlaubt. Alle sechs e teilen 19 ältere Orte. Je Paar gibt es entweder 4² Kombinationen der beiden Präfixlängen 0 bis 3 oder beide vollständigen Tripel mit h, h und k oder h, k und ℓ. Das ergibt 19³−1 = 6858 verschiedene Ideale. Der Prüfer kontrolliert die Abgeschlossenheit und zählt alle strikten Intervalle zum neuen Ort aus der Ordnung. Nur 2⁶ = 64 Ideale besitzen strukturell das richtige Vorzeichen bei allen e, sofern Mₚ positiv ist. Nur eines davon erhält alle f. Diese beiden Filter sind zeitunabhängig.

Als zusätzliche gemeinsame Zeitprobe dient u=3. Von 6858 Fällen fallen 1603 wegen Mₚ < 0 aus. Bei allen 5255 zulässigen Fällen berechnet der Prüfer sämtliche Reaktionen und kontrolliert die Summenregel. 5234 lassen die 59 ursprünglichen Nebenorte unverändert. Das Zählen sortierter Sechsertupel der nₑ mit −1 für Abwesenheit ergibt 191 Profile. Bei u=3 erreicht kein Fall auch nur eine e-Nullstelle. Das ist keine Aussage für andere Zeiten. Erweiterungen mit mehreren Geburten sind durch die Eindeutigkeit des Einzelanschlusses nicht ausgeschlossen.

### Rechengenauigkeit

Gitterweite 10⁻²⁰. Die alten g-Zeiten werden wie in N199 durch Vorzeichen der kubischen Gleichung eingeschlossen. Die Gitterwerte für k und ℓ liegen innerhalb von 10⁻¹⁸ der zertifizierten Zeiten aus N200. Für jede Differenz dᵢ mit Betrag kleiner als 21 ist der Fehler höchstens 2·10⁻¹⁸. Damit ist der Fehler in M kleiner als 86·16·42·2·10⁻¹⁸ < 10⁻¹². Für zulässige M < 529 ist der Fehler je Reaktionsbeitrag kleiner als 16(21·10⁻¹² + 529·2·10⁻¹⁸), für alle Beiträge je Ort zusammen kleiner als 10⁻⁷. Der Prüfer verwendet ausschliesslich ganze Zahlen und rationale Vergleiche mit Abstand zu den Entscheidungsgrenzen. Im Lauf stehen abgerundete Gitterwerte nach Multiplikation mit der angegebenen Zehnerpotenz. Exakte Nullstellen folgen aus den Gleichungen und Vorzeichenbeweisen.
