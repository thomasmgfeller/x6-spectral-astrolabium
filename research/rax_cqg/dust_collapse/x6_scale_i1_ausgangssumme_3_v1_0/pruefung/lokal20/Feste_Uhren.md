# I1.20 · Vorgegebene Hilfsuhren und die verbleibende Unsicherheit bei 3

**Die beiden Hilfsuhren lassen sich vorab festlegen, wenn jeder Zweig seinen eigenen Versatz verwenden darf.** Dann bestimmen die stationären Gleichungen die Uhr bei 3 eindeutig. Die Schalterdaten allein reichen weiterhin nicht für diese Rechnung. Identische Hilfsuhren führen in beiden Zweigen zu einer Verletzung der Zeitordnung.

## Versuchsbedingungen

Es gilt die [Drei-Enden-Architektur von I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/Nachweis.md) im Modus L mit W = 2049, 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 · 10⁻⁹. Das Hauptende hat die Eltern 23 in N25 und 23, 24 in N26. Es trägt das Gewicht H/2 bei H = 2⁻²⁰. Seine Uhr T bleibt frei. Die beiden Hilfsenden mit den direkten Eltern (2,17) und (2,20) tragen je H/4. Wir setzen

$$
U=8-\delta,\qquad V=8+\delta,\qquad S=2^{21},\qquad Z=S(t_3-19/6)\in[-32,34].
$$

Die Uhr bei 3 wird in der gemeinsamen stationären Rechnung bestimmt. Die frühere affine Vorgabe C für Z entfällt. Die Versätze orientieren sich an den Ergebnissen aus I1.19. Die folgenden Bänder sind hinreichend und erheben keinen Anspruch auf maximale Breite. Ein fester Versatz aus dem jeweiligen Band bleibt bei allen D und a zulässig.

| Stamm | Bereich von 10¹⁴ δ, einschliesslich der Grenzen | Offenes Intervall für Z | Offenes Intervall für T | Offenes Intervall für A₃ |
|---|---:|---|---|---|
| N25, s = −1 | 895 bis 897 | (−2,835 bis −2,818) | (16,52 bis 16,56) | (0,2069 bis 0,2227) |
| N26, s = +1 | 504 bis 506 | (−2,917 bis −2,900) | (11,58 bis 11,61) | (0,1254 bis 0,1414) |

**Gegenprobe.** Für jedes |δ| ≤ 10⁻¹⁴, also auch für U = V = 8, ergibt sich auf beiden Zweigen zwingend X₁₀ − w₁₀t₇ < −0,35 bei X₁₀ = w₁₀t₁₀ und w₁₀ > 0. Damit wäre t₁₀ < t₇ trotz 7 ≺ 10. Die Eindeutigkeitsprüfung unten schliesst eine andere zulässige Lösung aus. Aus der Verschiedenheit der beiden positiven Bänder allein folgt kein Ausschluss aller gemeinsamen Versätze.

## Welche Grösse bleibt bei 3 unbekannt?

Nach der ursprünglichen Bilanz ist die vorzeichenbehaftete Ausgangssumme

$$
A_3 = Z-1+t_3+(9-t_2)/8,\qquad t_2=2+32/S.
$$

Bei D = 1941 und den Bandmitten δ₋ = 8,96 · 10⁻¹² und δ₊ = 5,05 · 10⁻¹² liefert die Rechnung die folgenden strikten Einschlüsse. In jeder Zeile stimmen die strikte Vergangenheit von 3 einschliesslich der Felder bei 0, 1, 2, die Schaltervorgaben sowie die Hilfsuhren überein. Der Quellenanteil a an 17, 20 und 22 wird bei 3 als unbekannt vorausgesetzt.

| Stamm | A₃ mit a = −1,5 · 10⁻⁹ | A₃ mit a = +1,5 · 10⁻⁹ |
|---|---|---|
| N25 | (0,22236206 bis 0,22236214) | (0,22237176 bis 0,22237184) |
| N26 | (0,14103918 bis 0,14103926) | (0,14104939 bis 0,14104947) |

Setze α = a/(1,5 · 10⁻⁹). Für jedes feste D und δ im jeweiligen positiven Bereich gilt **auf dem ganzen Intervall** −1 ≤ α ≤ 1

$$
4{,}84975\cdot10^{-6}<\partial_\alpha A_3<4{,}84999\cdot10^{-6}\quad(\mathrm{N25}),
$$

$$
5{,}10551\cdot10^{-6}<\partial_\alpha A_3<5{,}10556\cdot10^{-6}\quad(\mathrm{N26}).
$$

Der kleinste erreichbare maximale Absolutfehler für ein gemeinsames A₃ ohne Kenntnis von a ist bei gegebenem Zweig, D und δ exakt die halbe Differenz der beiden Randwerte. Das folgt aus Monotonie und Dreiecksungleichung. Die Mitte erreicht das Optimum, wenn die beiden globalen Randrechnungen zur Verfügung stehen. Wegen der Intervalllänge zwei liegt dieser Fehler in denselben strikten Grenzen wie die Ableitung. Die entsprechenden Fehler für t₃ ergeben sich durch Division durch S + 1. Die Grenzen sind keine Obergrenze für den Fehler beliebiger anderer Vorhersageverfahren.

## Nachweis mit rationalen Schranken

[fest.py](fest.py) ergänzt die 34 bzw. 36 Gleichungen aus I1.19 um die Vorgabe für U und fügt Z + 3 als Unbekannte hinzu. Die Zeile U + V = 16 bleibt erhalten. Insgesamt stehen damit 35 bzw. 37 Gleichungen in ebenso vielen Unbekannten zur Verfügung. Die drei unabhängigen Parameter D, a und δ laufen jeweils normiert über [−1,1]. Für jede der vier Parameterboxen gelten die folgenden Schritte.

1. **Existenz.** Das quadratische System G erhält wie in I1.19 ein affines Zentrum c(p) und die korrigierende Abbildung Φ(v,p) = v − R G(c(p)+v,p). Eine rationale Näherungsinverse R und positive Radien rᵢ liefern in der gewichteten Maximumsnorm eine Selbstabbildung mit Bildschranke m < 0,801 und Kontraktionsschranke q < 0,00028. Alle Radien sind kleiner als 2,2 · 10⁻⁷. Die Invertierbarkeit von R folgt aus der von R mal der Jacobi-Matrix. Die eingeschlossene Lösung erfüllt die Originalgleichungen. In den beiden positiven Bändern prüft der Code alle Zeitrelationen durch Kreuzmultiplikation, die vier Nullgewichte, die positiven Gewichte und die Vorzeichen der Zeitäste. Die negative Gegenprobe prüft die Verletzung an 7 ≺ 10.

2. **Vergleich mit jeder zulässigen Lösung.** Sei v die eingeschlossene Korrektur und y die Korrektur einer beliebigen zulässigen Lösung zu denselben Parametern. Es gilt |vᵢ| ≤ rᵢ. Für die Gewichte reicht |yⱼ| ≤ 1, weil sowohl die affinen Zentren als auch die zulässigen Gewichte zwischen null und eins liegen. Für die letzte Koordinate Z + 3 reicht |yⱼ| ≤ 38. Für jede Uhr mit Zeitgleichung liefert die [Intervallrechnung aus I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) eine globale Schranke auf −32 ≤ Z ≤ 34. Nach Abzug des jeweiligen Zentrums ergibt sich eine Schranke Lⱼ ≥ |yⱼ|. In jedem quadratischen Korrekturmonom lässt sich mindestens ein Faktor j so beschränken. Der Code prüft diese Eigenschaft und verwendet
   $$
   |y_i y_j-v_i v_j|\le L_j|y_i-v_i|+r_i|y_j-v_j|.
   $$
   Die Koeffizientenbeträge ergeben zusammen mit den linearen Beiträgen eine nichtnegative Matrix B mit |y−v| ≤ B|y−v|, komponentenweise. Parameterbeträge sind höchstens eins. Für einen positiven ganzzahligen Vektor b prüft der Rechner exakt (Bb)ᵢ/bᵢ < 0,70 in jeder Zeile. Deshalb ist y = v. Dieses Argument gilt selbst dann, wenn der eingeschlossene algebraische Punkt eine Ordnungsbedingung verletzt. Die Aussage betrifft alle zulässigen Lösungen auf den festgelegten Ästen im gesamten Z-Bereich. Es wird keine Kontraktion des ganzen Zustandsraums behauptet.

3. **Ableitung.** Die Kontraktion und der implizite Funktionensatz liefern die Differenzierbarkeit bei festem D, δ. Sei hᵢ eine obere Schranke für den Betrag von ∂αΦᵢ bei festgehaltener Korrektur, gewonnen durch Summieren der Beträge der abgeleiteten Monome. Mit b₀ = maxᵢ hᵢ/rᵢ gilt für die gewichtete Norm von ∂αv die Schranke b₀/(1−q). Für die letzte Komponente n schärfen wir sie auf hₙ + q rₙ b₀/(1−q). Multiplikation mit 1 + 1/S begrenzt den Fehler der affinen Ableitung von A₃. Die angegebenen Intervalle folgen durch exakte Bruchvergleiche.

Zum Nachrechnen genügt im Paketverzeichnis der Aufruf `python3 -IBS lokal20/fest.py`. Gleitkommaarithmetik wird für einzelne Vorschläge verwendet. Die Ungleichungen zu Existenz, Eindeutigkeit, Zeitschranken und Ableitungen werden mit Brüchen geprüft. Der Nachweis liefert weder eine physikalische Herleitung des Versatzes noch eine autonome Bestimmung von A₃ aus dem Schalter.
