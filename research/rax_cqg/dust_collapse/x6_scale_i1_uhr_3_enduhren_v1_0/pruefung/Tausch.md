# I1.19 · Vier Enden mit denselben Uhrenwerten

**Satz.** In der offenen Variante A des N26-Stamms bei L, D = 1941, a = 0, s = +1 und W = 2049 gibt es bei fester vollständiger Ordnung und festem Gewicht jedes Endes ein Kontinuum verschiedener Uhren bei 3, sogar bei festem gewichteten Mittel aller vier Enduhren. Zusätzlich gibt es Paare mit exakt derselben ungeordneten Liste der vier Enduhren. In jeder solchen Gegenprobe sind die Werte den vier strukturell unterschiedlichen Enden anders zugeordnet. Sie sind nicht einzeln an ihrer Adresse festgehalten.

## Bedingungen

Die beiden Welten P und Q verwenden dieselben Sollreaktionen und Felder an den strikten Vorgängern 0, 1 und 2. Die vier neuen, unvergleichbaren Enden E₀ bis E₃ ersetzen das einzelne Ende. Damit gibt es 29 Ereignisse. Jedes Ende trägt H/4 für H = 2⁻²⁰ und hat 23 und 24 als direkte Eltern. Hinzu kommen der Reihe nach keine weiteren Eltern, 11, 13 sowie 11 und 13 zusammen. Die Stellen 11 und 13 haben unterschiedliche Vorgängerzahlen. Eine Umbenennung, die die zu prüfenden Uhren vertauscht, erklärt den Effekt nicht. Der Aufbau ist eine Erweiterung gegenüber der ursprünglichen Paarregel.

Setze mit u ∈ [−1,1] und v = ρu die vier Uhren in P auf

$$
(T+b+d,\ T-b+v,\ T-b-v,\ T+b-d).
$$

Q erhält diese Liste in umgekehrter Reihenfolge. Die Variablen b und d sind für beide Lösungen dieselben. Das Mittel ist identisch T. Die Liste darf mit u variieren. Weder T noch u werden als bei 3 beobachtbare Daten vorausgesetzt. Sie dienen dazu, die Gegenprobe zu verschärfen.

| Familie | Festes T | ρ | Strikte Grenzen jeder Enduhr | Untere Steigung k | Obere Schranke für den Radius von t₃ |
|---|---:|---:|---:|---:|---:|
| I | 8,41010984 | 0,009 | 8 und 9 | 8,46 · 10⁻¹² | 3 · 10⁻²¹ |
| II | 8,41010983967644 | 0,000009 | 8,409 und 8,411 | 8,46 · 10⁻¹⁵ | 3 · 10⁻²⁶ |

Die Zentren der Mitteluhr und die Amplituden wurden bei einer numerischen Suche nach geeigneten Gegenbeispielen gewählt. Sie sind keine Modellkonstanten.

## Nachweis der beiden Familien

[tausch.py](tausch.py) erzeugt die Ordnung durch Abwärtsschluss der Eltern und bildet die Koeffizienten aus der Zahl der Zwischenereignisse mit den sechs festen Sonderkopplungen. Für die 34 inneren Unbekannten pro Welt stehen je 13 Zeitgleichungen und 22 Reaktionsgleichungen zur Verfügung. Die gemeinsamen b und d ergänzen das System auf 70 Gleichungen in 70 Unbekannten. Die 34 Grössen umfassen 18 Uhren bzw. Uhrenprodukte und 16 Gewichte. Die drei Stellen 8, 9, 10 führen jeweils das Produkt aus Gewicht und Uhr. Ihre Gewichte sind positiv. Der Prüfer kontrolliert die Zeitordnung durch Kreuzmultiplikation, alle Gewichtsschranken, die Nullstellen der Gewichte und die Vorzeichen der Zeitäste. Die Ausdrücke für die vier Endzeiten sichern die Gleichheit der Listen bereits als Polynomidentität.

Die Methode entspricht der [affinen Intervallrechnung](lokal19/Nachweis.md). Ein rationaler Mittelpunkt wird bei u = 0 gesucht. Die lineare Korrektur in u liefert das affine Zentrum y(u). Für die jeweilige Abweichung h gilt die Fixpunktgleichung

$$
h=\Phi(h,u)=h-P F(y(u)+h,u).
$$

P ist eine rationale Näherung der inversen Ableitung. Die gewichtete Maximumsnorm verwendet positive, für das ganze Parameterintervall feste Radien rᵢ. Durch Summation der absoluten Monombeiträge folgen die gemeinsame Bildschranke m < 0,801 und die gleichmässige Kontraktionsschranke q < 0,41. Somit existiert je Parameter eine eindeutige Lösung in der geprüften Box. Die Invertierbarkeit von P folgt aus der von P mal der Jacobi-Matrix. Alle Prüfungen erfolgen mit Brüchen. Gleitkommazahlen dienen nur der Wahl der Radien.

## Weshalb die Uhren strikt auseinanderlaufen

Bei u = 0 vertauscht der Wechsel P ↔ Q mit d ↦ −d beide Gleichungsblöcke und erhält die Box. Das Programm prüft die Symmetrie der Polynome, Mittelpunkte und Radien exakt. Aus der Eindeutigkeit innerhalb dieser Box folgt t₃(P) = t₃(Q) bei u = 0.

Da jedes Monom von Φ höchstens zweiten Grad hat, beträgt die Norm der partiellen Ableitung nach u höchstens 2m. Der Vergleich der Fixpunktgleichungen an zwei Parameterstellen liefert

$$
\|h(u)-h(u')\|_r \le \frac{2m}{1-q}|u-u'| < 3|u-u'| \quad (u\ne u').
$$

Die Steigungen der affinen Zentren liegen für die Uhr in P unter −k−3r₀ und für Q über k+3r₃₄. Die Korrektur kann daher die Richtung nicht ändern. Für jedes u > 0 gilt t₃(Q)−t₃(P) > 2ku. Für u < 0 vertauschen sich die Rollen. Das ist ein Kontinuumsbeweis. Einzelne Stichproben sind dafür nicht erforderlich.

Bei u = 1 ergibt die Intervallauswertung in Familie I einen Abstand zwischen 1,69291237341 · 10⁻¹¹ und 1,69291237419 · 10⁻¹¹. In II liegt er zwischen 1,69291238 · 10⁻¹⁴ und 1,69291239 · 10⁻¹⁴. Jede gemeinsame deterministische Schätzung hat im ungünstigeren der beiden Fälle mindestens den halben Abstand als Fehler. Die Aussage gilt auch für den grösseren erwarteten Absolutfehler bei identischer Zufallsverteilung. Das folgt durch Mitteln der Dreiecksungleichung. Es bleibt möglich, durch ein neues Gesetz nur eine Fortsetzung zu erlauben.

Alle Endwerte und die affinen Koeffizienten stehen mit ganzzahligen Einschlüssen im [Prüfprotokoll](Lauf.txt). Bei den Koeffizienten ist die ausgegebene Zahl die Abrundung nach Multiplikation mit 10²⁴. Die Endpunktintervalle sind nach aussen auf Einheiten von 10⁻²² gerundet.
