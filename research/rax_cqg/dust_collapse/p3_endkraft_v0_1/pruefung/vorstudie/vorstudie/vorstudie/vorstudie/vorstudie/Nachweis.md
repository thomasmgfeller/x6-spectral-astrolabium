# Auswertung der Federprobe

## 1. Was wird verändert?

Die zwei Federn koppeln die frei beweglichen Zeitmarken 1 und 2 an ihre bisherigen Sollwerte. Mit K = 2²¹ und Λ₀ = 2⁵⁶ sei a = Λ₁/Λ₀ und b = Λ₂/Λ₀. Zum ursprünglichen Wirkungsfunktional kommt der Term

    −Λ₁(t₁−1)²/2 − Λ₂(t₂−2−32/K)²/2.

Für jedes Paar werden alle freien Zeiten und Gewichte bei festem W und denselben Material- und Quellenparametern neu bestimmt. Zwei Vergleiche sind zu unterscheiden.

- Die Rückwirkung wird gegen die ursprüngliche Lösung mit fest eingespannten Zeiten 1 und 2 bei derselben Last gemessen.
- Die Verbesserung wird gegen die Federprobe mit a = b = 1 bei derselben Last gemessen. Sie entspricht bei W = 2042 der F46-Probe aus #546.

Das Raster verbindet 13 gemeinsame Stärken von 2⁵⁰ bis 2⁶², die 49 Kombinationen der geraden Exponenten, Einzeländerungen, Verhältnisse von 8 bis 16 bei drei Skalen und einen gesonderten Durchgang mit dem Verhältnis 64/5. Hinzu kommt das Paar (2, 1/2). Überlappungen werden einmal gezählt. Bei nicht ganzzahligen Federwerten gilt die nächste ganze Zahl gemäss raster.py. Beide Lasten durchlaufen dieselben 104 Paare. Nach einem ersten Durchgang mit 103 und 10 Einstellungen wurde der Vergleich vervollständigt. Die Wahl des Gitters und der Auswertung ist explorativ. Die zweite Last ist eine interne Kontrolle an denselben 63 Fällen.

## 2. Was kann der Leser sehen?

Die strikte Vergangenheit von 8 enthält in beiden Ordnungen die Ereignisse 0 bis 7, 11 bis 20 und 22. Die Referenz t₀ ist null. Der Leser erhält 18 Zeitmarken mit je 46 Nachkommastellen und Radius 5 · 10⁻⁴⁷ sowie W und die beiden Federstärken. Bekannt bleiben die beiden möglichen Kantenlisten, die festen Gewichte, Sollwerte und der Zeitmassstab. Der Hauptversuch variiert ausschliesslich die beiden Federstärken.

Die Zeitreaktionen an 1 und 2 sind Λ₁(t₁−1) und Λ₂(t₂−2−32/K). Diese Zeilen ersetzen zusammen mit den anderen Zeitgleichungen das Materialgesetz bei der Gewichtsbestimmung. Die summierte Zeile 7 entfällt. Aus den freien Gewichtsgleichungen an 21 und 23 folgen zwei quadratische Gleichungen. Man prüft beide zulässigen Wurzeln an 21 in N25 und N26 und die jeweils verbleibende Wurzel an 23. In N26 ist 24 ein Zwilling von 23. Für die unbekannten Kettenzeiten verwendet man die Momente wⱼtⱼ. Die Herleitung aller 19 Spalten und der Kantenbeiträge steht in vorstudie/Nachweis.md, Abschnitte 2, 3 und 5.

Die 19 linearen Zeilen pro Zweig werden mit nach aussen gerundeten Intervallen auf einem Gitter von 10⁻⁷² ausgewertet. Eine Näherungsinverse H des Systems M erfüllt für die gesamte Messzelle δ = ‖I−HM‖∞ < 1. Damit ist M invertierbar. Für den Vorschlag y und die rechte Seite f beträgt der Fehler höchstens ‖H(f−My)‖∞/(1−δ). Dreimaliges Einsetzen in die Fehlergleichung verfeinert die Grenzen komponentenweise. Ausserhalb der erlaubten Gewichte oder der kausalen Ordnung liegende Zweige scheiden aus. Pro Messpaket verbleibt genau einer. Die Existenz der synthetischen Lösung wird getrennt geprüft.

Der Leser läuft im Hauptversuch in einem eigenen Prozess. Nur die vier Dateien aus leser liegen im temporären Arbeitsordner. Die Auswertung der Materialgleichungen ist zusätzlich gesperrt. Erst danach prüft das Hauptprogramm, ob alle acht Intervalle die jeweilige Referenz einschliessen. Die Trennung schützt vor versehentlicher Übergabe von Referenzen. Die Berechnung der simulierten Zeiten selbst nutzt weiterhin das gesamte stationäre Materialmodell.

## 3. Was bedeutet genauer?

Für ein Federpaar und eine der 63 Präparationen steht w⁰ für das eingespannte Gewicht, w für das Gewicht im Federzustand und [l, h] für das ausgegebene Intervall. Das Maximum läuft jeweils über die Ereignisse 4, 11, 12, 13, 14, 16, 18 und 19.

    R = maxⱼ |wⱼ − w⁰ⱼ|
    U = maxⱼ (hⱼ − lⱼ)
    E = maxⱼ |(hⱼ + lⱼ)/2 − wⱼ|

R erfasst die Änderung der acht Gewichte durch das Messgerät. U ist die volle Breite der berechneten Einhüllung und kann konservativ sein. E misst die tatsächliche Abweichung der Intervallmitte vom simulierten Federzustand für genau diese Rundung. Eine kleinere Breite garantiert keinen kleineren Fehler der Mitte. Für die Abweichung der Mitte vom eingespannten Zustand gelten die Grenzen R−E und R+E in der Maximumsnorm. Ein kleiner Wert von E allein reicht dafür nicht.

R und E schliessen die Radien der jeweiligen Referenzen ein. R, E und die Grenzen für die ursprünglichen Steller werden nach oben, die Intervallenden nach aussen auf 10⁻⁴⁸ gerundet. Bei R und E liegen zwischen dem tatsächlichen Maximum und dem gespeicherten Wert weniger als zwei Einheiten dieses Gitters. Strikte Vergleiche dieser Werte verlangen daher mehr als zwei Einheiten Abstand. U vergleicht die tatsächlich ausgegebenen Breiten. Raster.csv maximiert je Kennzahl über 63 Fälle. Ein kleineres Maximum ist eine andere Forderung als eine Verbesserung in jedem einzelnen Fall. Keine dieser beiden Forderungen impliziert eine Verbesserung an jedem der acht Ereignisse. Die Zahlen beschreiben die Stichprobe ohne statistische Verallgemeinerung.

## 4. Nachweis der neuen Gleichgewichte

Das Verfahren arbeitet mit der Maximumsnorm und der induzierten maximalen Zeilensumme. F ist der ursprüngliche Gradient für die freien Variablen, ergänzt um die beiden neu freien Zeitzeilen. x₀ ist das gespeicherte Zentrum des eingespannten Falls. Für die Verschiebung d werden die beiden oberen Zeilen des neuen Systems als dᵢ−Fᵢ(x₀+d)/Λᵢ geschrieben. Alle übrigen Zeilen sind die entsprechenden Zeilen von F. Die Lösung bleibt unter dieser Skalierung unverändert.

Man bilde A aus der Jacobi-Matrix J am Zentrum, indem man die ersten zwei Zeilen durch die entsprechenden Einheitszeilen ersetzt. Die Näherungsinverse H ist auf D = 10⁸⁴ gespeichert. Der Defekt η = ‖I−HA‖, die Normen hₜ und hᵦ der ersten zwei bzw. der restlichen Spalten von H und die Norm M der ersten zwei Zeilen von J werden rational geprüft. Es gelten η < 10⁻⁶⁵, hₜ < 4 · 10⁶, hᵦ < 60 000 und M < 300.

Bei festen Parametern ist F quadratisch. Für jede Kante (a,j) liefert der Rest mit u = dⱼ−dₐ die Beiträge Cₐⱼ u δwⱼ und −Cₐⱼ u δwⱼ zu den beiden Zeitzeilen sowie −Cₐⱼ u²/2 zur Gewichtszeile. Die Rechnung wertet diese Terme auf skalierten Ganzzahlen aus. Alle Cₐⱼ sind auf D exakt. Die Fehler bei F(x₀), beim linearen und quadratischen Term, bei der Division der zwei oberen Zeilen sowie aus höchstens 50 abgerundeten Koeffizienten mit ‖d‖ < 10⁻⁵ ergeben zusammen weniger als 10/D je Zeile. Das letzte Produkt mit H fügt höchstens 1/D je Zeile hinzu.

Wie in #546 haben die 20 gekoppelten Referenzen den Radius 10⁻⁶² und die übrigen 43 den Radius 10⁻⁷⁰. Für F, T, U und V werden die Parameter (κ, κm, κma, κmb, κmc) verwendet, für C die drei Quellen. Der Parameterradius ε ist hier 10⁻⁶² und für feste Parameter null. In diesen Koordinaten ist F affin in den Parametern. Die ersten zwei Zeilen sind parameterunabhängig. Für die unteren Zeilen gelten die Schranken L < 640 für die Änderung der Jacobi-Matrix mit dem Zustand, B < 500 für die Parameterableitung am Zentrum und wie in der Vorstudie 10⁶ für die gemischte Ableitung. Die zusätzlichen linearen Rückstellterme ändern die zweiten Ableitungen nicht.

Sei ρ = 10⁻⁵⁴, h = ‖d‖ + ρ und u der zuletzt berechnete, mit D skalierte Korrekturvektor. Für die Fixpunktabbildung am berechneten Federzustand prüft das Programm in jedem Fall

    α = η + hₜ(M+Lh)/min(Λ₁,Λ₂) + hᵦ(Lh+10⁶ε)
    β = (‖u‖+1)/D + 10(hₜ+hᵦ)/D + hᵦ(B+10⁶h)ε
    α < 1     und     β + αρ < ρ.

Damit existiert genau eine Lösung in der geprüften Box für die jeweiligen Parameter. Globale Eindeutigkeit ausserhalb der Box bleibt offen. Über alle 13 104 Zustände gelten α < 0,229 und β < 2,32 · 10⁻⁵⁵. Die Prüfung umfasst die kausale Ordnung, Gewichtsgrenzen und die Eindeutigkeit der Rundung jeder Zeitmarke. Der Radius wurde gegenüber der ersten Rechnung verkleinert, um auch eine nahe Rundungsgrenze eindeutig zu entscheiden. Ein gesonderter Vergleich setzt 40 ausgewählte Zustände unmittelbar in den rationalen Gradienten und seine Jacobi-Matrix ein.

Die vier bisherigen Steller an Z = {15,17,20,22} werden mit vᵢ = tᵢ−τᵢ geprüft. Ihre maximale Reaktion ist P = maxᵢ |K(vᵢ−Σⱼ∈Z vⱼ/5)|. Die Schranke enthält zusätzlich 2Kρ. Die Grenze 10⁻⁷ betrifft diese vier Steller. Sie ist keine Obergrenze für die Reaktionen der beiden zusätzlichen Federn oder den gesamten Energieaufwand.

## 5. Warum sich die beiden Federn unterschiedlich auswirken

Die erste Ableitung nach den normierten Nachgiebigkeiten 1/a und 1/b am eingespannten Zustand liefert für jedes Gewicht

    wⱼ − w⁰ⱼ ≈ c₁ⱼ/a + c₂ⱼ/b,
    cᵢⱼ = (A⁻¹)ᵥᵢ Fᵢ(x₀) / Λ₀.

Hier bezeichnet v die Spalte des Gewichts im Zustandsvektor bzw. die zugehörige Zeile der Inversen. Der Ausdruck folgt durch Differenzieren der normierten Gleichgewichtszeilen bei verschwindender Nachgiebigkeit. Für die Auswertung wird A⁻¹ durch H ersetzt. Bei einem Radius s des eingespannten Zustands sei δ₀ = η + hᵦ(Ls + 10⁶ε). Da der Betrag der ersten beiden Gradientenkomponenten kleiner als 4 ist, beträgt die Unsicherheit der berechneten Koeffizienten vor Speicherung höchstens

    (hₜ+hᵦ) [4δ₀ + (M+Ls)s] / [(1−δ₀)Λ₀] < 10⁻⁴⁹.

Bei Gewicht 16 ist c₁ negativ und c₂ positiv. Die individuellen Nulldurchgänge bei a/b = −c₁/c₂ liegen ungefähr zwischen 11,23 und 14,41. Für festes a wird der grösste lineare Betrag über die Fälle durch das Verhältnis r = a/b minimiert. Setze uᵢ = −c₁ᵢ und vᵢ = c₂ᵢ für die Fälle i an Gewicht 16. Die Bedingungen |uᵢ−rvᵢ| ≤ z sind genau dann gemeinsam erfüllbar, wenn alle unteren Intervallenden (uᵢ−z)/vᵢ unter allen oberen Enden (uⱼ+z)/vⱼ liegen oder diese berühren. Also gilt

    z_min = maxᵢ,ⱼ (uᵢ vⱼ − uⱼ vᵢ)/(vᵢ+vⱼ)
    r = (uᵢ + uⱼ)/(vᵢ + vⱼ) für ein maximierendes Paar.

Mit den gespeicherten Koeffizienten liegt r bei 12,68925 bzw. 12,68887. Das ist ein Hinweis für die Suche. Die Entscheidung beruht auf den vollständigen nichtlinearen Lösungen. Die Genauigkeit der Intervallmitte kommt in dieser Ableitung nicht vor.

## 6. Differenzuhr und Unsicherheiten

Die beiden frühen Zeilen an 17 und 20 unterscheiden sich nur sehr wenig. Ihre Differenz erfüllt die Identität aus #546

    (K + Σⱼ C₂₀,ⱼ wⱼ) Δ = −10⁻¹¹ w₁₈(t₁₈−t₁₇),   Δ = t₁₇−t₂₀.

Die Zeitdifferenz ist von der Grössenordnung 10⁻²⁰. Im Hauptraster gehen die Rundungsgrenzen beider Zeiten ein. Diff47 und Diff48 schneiden dieses Intervall mit einer separaten Anzeige von Δ, die vor dem Runden der Einzelzeiten aus der Referenz erzeugt wird. Dafür ist eine zusätzliche Messung erforderlich. Die Nachkommastellen beziehen sich auf Modelleinheiten.

Für die Phasenkontrolle bleibt der Schritt g = 10⁻⁴⁶ gleich. Das Messprogramm rundet auf g·(ganze Zahl + φ) und meldet weiterhin den Radius g/2. Bei G1 bis G3 gilt φ = m/4 für alle 18 Uhren, bei V1 bis V3 φ = (m·j modulo 4)/4 für Ereignis j und m = 1, 2, 3. Die Nullphase ist der Hauptversuch. Jede Phase vergleicht die sieben ausgewählten Paare und die Basis unter denselben Ablesebedingungen. Die sechs Alternativen prüfen die Empfindlichkeit ohne eine Verteilung der Fehler anzunehmen.

Tol30 bis Tol25 erweitern die beiden bekannten Konstanten unabhängig auf Λᵢ·[1−10⁻ᵉ, 1+10⁻ᵉ] für e = 30, 28, 26 oder 25. Die nominalen Zeitpakete bleiben gleich. Geprüft ist, was sich bei unsicherer Kenntnis der Konstanten noch aus diesen Daten einschliessen lässt. Die tatsächliche mechanische Streuung und die Realisierbarkeit der Eichung sind offen.

Die nachgelagerte Prüfung übergibt die acht Intervalle und frühen Zeiten an #545. Die Auslese des Vorzeichens von w₉−w₈ nach #544 verwendet zusätzlich 14 auf 19 Stellen gerundete Zeiten im eingespannten Zielaufbau bei W = 2051 und gleichem Material. Das bleibt eine spätere Auslese. Eine autonome frühe Vorhersage, ein physisches Experiment und die Freigabe der P3-Prüfpunkte stehen aus.
