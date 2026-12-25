# I1.26 · Zwei Eingaben vor der Schalterwahl

**Ergebnis.** Ein mechanisches Paar von Anzeigen kann beide vorbereiteten Angaben bis 2 führen, sofern die Energiezufuhr aus I1.23 vorhanden ist. Die Herkunft dieser Energie bleibt eine eigene Bedingung. Ein endliches Wort kann den exakten Schalter auf dem Kontinuum nicht ersetzen. Für zwei präzise Näherungsaufgaben lassen sich hingegen die minimalen festen Wortlängen beweisen.

## 1 · Vertrag und Quellen

Wir übernehmen aus I1.21 die offene Variante A im Modus L. Es gelten W = 2049, U = 8 − δ und V = 8 + δ mit δ = 8,96·10⁻¹² in N25 und 5,05·10⁻¹² in N26. Vor der Wahl des Zweigs liegen bei 0 die unabhängigen Parameter

$$
x=(D-1941{,}875)/0{,}875,\qquad v=a/(1{,}5\cdot10^{-9}),\qquad (x,v)\in[-1,1]^2
$$

vor. Der Sender kennt die zwei Modellgesetze, aber keine spätere Wahl. Die Nachricht erreicht 2 über 1. Erst dann kommt s = −1 (N25) oder +1 (N26) hinzu. Ein einzelnes festlanges Wort ist die einzige variable Mitteilung. Der Empfänger weiss s bei der Auswertung, ohne dass es bei 0 codiert wird. Keine Seiteninformation durch Ankunftszeiten, Registerwahl oder bereits bekannte D-Werte ist erlaubt. Wir betrachten deterministische, fehlerfreie Übertragung mit exakter Auswertung. Gezählt werden Nutzbits, keine Messgeräte oder Rechenkosten.

Die Quellen stehen im entpackten I1.23-Archiv unter ref/ref im dortigen Hauptverzeichnis. Siehe Genauigkeit.md und genau.py für die Kontraktionsrechnung, kanal.py für die auszuwertenden Koeffizienten und herkunft21/Herkunft.md für die Schaltergeraden. Das dort mit der vollständigen stationären Lösung verglichene Polynom ist

$$
H_s(x,v)=\sum c^{(s)}_{ij}x^iv^j,\qquad |A_{3,s}-H_s|<\epsilon=10^{-18}.
$$

Der Schalter verlangt

$$
j_s(x)=0{,}3585245+0{,}0298695s+(0{,}00635995+0{,}00004045s)\,0{,}875(1+x).
$$

Da beide Steigungen positiv sind, ist schon eine der Geraden injektiv. Keine endliche Nachricht kann j für jedes reelle D exakt liefern. Das gilt auch für eine beliebig grosse Menge rationaler D mit unbegrenzten Nennern. Die 19 Bit von I1.21 betreffen nur a bei exaktem D.

Wir testen deshalb getrennt die Schwelle T = 10⁻¹¹ in A₃ und als **zusätzlichen Vergleich** dieselbe strenge Schranke auch im Schalterwert. Ein angenäherter Sollwert ist keine exakte Lösung für die wahre Präparation. Die A₃-Fehler beziehen sich auf die Voraussage für die ursprüngliche Quelle. Die Rückwirkung eines tatsächlich verstellten Schalters auf eine neu gelöste Ordnung wäre eine separate Rechnung.

## 2 · Genau 49 Bit für die gemeinsame Näherung von A₃ und j₂

Sei Qₙ die Ersetzung eines Werts aus [−1,1] durch die Mitte seiner gleich breiten Zelle. Der Index ist min(n−1, floor(n(z+1)/2)), die Mitte (2i+1−n)/n. Mit X = 2³⁰, Y = 2¹⁹, k = 1530 und B = 1 + k/X übermittelt 0 die Indizes für

$$
\hat x=Q_X(x),\qquad \hat v=B Q_Y((v-k(x-\hat x))/B).
$$

Die zweite Eingabe bleibt im Intervall. Wegen B(1−1/Y) < 1 gilt auch |v̂| < 1. Die Korrektur nutzt die gegenläufigen Steigungen in x und v. Mit h = x−x̂ ist v−v̂ = kh+r, |r| ≤ B/Y. Der Empfänger erhält somit D und a mit Fehlern höchstens 0,875/X und 1,5·10⁻⁹(k/X+B/Y). Die Geraden und Polynome werden erst mit der rekonstruierten Eingabe und dem lokal gewählten s ausgewertet.

Setze α = c₁₀ < 0, β = c₀₁ > 0, M = Σ i|cᵢⱼ|, N = Σ j|cᵢⱼ|, jeweils pro Zweig. Integration der Ableitung entlang der Verbindungsstrecke im Quadrat liefert

$$
|A_{3,s}-H_s(\hat x,\hat v)| <
\epsilon + \frac{|\alpha+k\beta|+M-|\alpha|+k(N-\beta)}{X}+\frac{NB}{Y}.
$$

| Zweig | absoluter Fehler A₃ unter | absoluter Fehler j₂ unter |
|---|---:|---:|
| N25 | 9,394·10⁻¹² | 5,150·10⁻¹² |
| N26 | 9,872·10⁻¹² | 5,216·10⁻¹² |

Bei unabhängig gerundeten 30 und 19 Bit ergibt N26 am Punkt (1,−1) eine Differenz der Polynome über 1,6879·10⁻¹¹. Auch nach Abzug von ε scheitert die Zielgenauigkeit.

**Untergrenze.** Bereits N26 liefert mit g = j′₊ und ∂ᵥH₊ ≥ 2β₊−N₊ > 0 ein injektives Bild (j₊,H₊) der Fläche mindestens 4g(2β₊−N₊). Pro Wort ist höchstens ein Rechteck der Fläche 4T(T+ε) abdeckbar, da demselben Wort dieselben Antworten folgen. Der Quotient erfordert wenigstens 285 927 313 973 336 Wörter, mehr als 2⁴⁸. Also sind 49 Bit minimal für diese gemeinsame Näherungsaufgabe. Das ist keine Mindestzahl für die exakte physikalische Übertragung.

## 3 · Genau 44 Bit für A₃ allein

Ohne Schaltergenauigkeit lässt sich die benötigte Datenmenge weiter eingrenzen. Dies ist eine Kontrollrechnung. Sie liefert allein keinen Ersatz für die Schaltervorgabe.

Die Abbildung (H₋,H₊) hat in jeder Zeile die Ableitungsintervalle

$$
-\partial_x H_s\in[2|\alpha_s|-M_s,M_s],\qquad
\partial_v H_s\in[2\beta_s-N_s,N_s].
$$

Alle unteren Grenzen sind positiv. Die Determinante ist negativ mit Betrag mindestens

$$
d=(2|\alpha_-|-M_-)(2\beta_+-N_+)-M_+N_->1{,}47368\cdot10^{-9}.
$$

Dies gilt auch für die über jede Strecke gemittelte Matrix, da die Einträge in denselben Intervallen bleiben. Zwei verschiedene Eingaben können somit nicht dasselbe Bild haben. Die Fläche beträgt mindestens 4d. Pro vorab gesendetem Wort belegen die zwei möglichen Antworten höchstens ein Quadrat der Fläche 4(T+ε)². Daher sind mindestens 14 736 804 745 478 Wörter nötig, mehr als 2⁴³. Die beiden Prognosen müssen auch bei alternativer späterer Wahl mit demselben Wort funktionieren.

Für die obere Schranke seien P und Q die Polynome H₋ und H₊ nach Abzug ihrer jeweiligen Konstanten. Setze ρ = α₊/α₋, r = Summe der absoluten Koeffizienten von P und b = entsprechende Summe für Q−ρP. Der lineare x-Term der Differenz fällt weg. Mit t = 9,99·10⁻¹² quantisiert der Sender P auf [−r,r] mit n = ceil(r/t) Zellen zur Mitte p. Dann quantisiert er Q−ρp auf [−b−|ρ|t,b+|ρ|t] mit m = ceil((b+|ρ|t)/t) Zellen zur Mitte q. Beide Fehler der rekonstruierten Werte p und ρp+q liegen höchstens bei t. Nach Ergänzung der Konstanten gilt t+ε < T. Das Paar hat 758 556 148 × 19 560 = 14 837 358 254 880 mögliche Indizes und passt in 44 Bit. Dieser Sender wertet beide fest vereinbarten Näherungsformeln vorab aus. Er benutzt keine realisierte Zieluhr und garantiert keine separate Rekonstruktion beider Quellenparameter.

## 4 · Mechanische Konstruktion und Rückwirkung

Wir erweitern die Apparatur um eine zweite Anzeige. Verwende zwei unabhängige Exemplare von Mechanik.md (I1.22) und Uebergabe.md (I1.23) mit je **halber Lagrangefunktion**, einschliesslich der Randterme. Das entspricht je u/2 und w/2 als Gewichten, u = w = 1/8 nominal. Beide Takte starten gleich und laufen auf den Sollbahnen unabhängig weiter. Die beiden Senderlagen sind x,v oder die vorab quantisierten x̂,v̂. Die Abbildung z ↦ (2z,1−z²)/(1+z²) liefert pro Eingabe eine Richtung mit Norm eins. An 1 kopiert jedes System allein die eigene Richtung auf ein leeres Ziel. An 2 gewinnt die getrennte Inversion y₁/(1+y₂) beide Angaben vor der Wahl zurück. Bei der 49-Bit-Variante sind dies 2⁴⁹ mögliche präparierte Paare. Die 44-Bit-Kontrolle benötigt diesen Aufbau nicht.

Halbierung aller Massen und Potenziale erhält die Bewegungsgleichungen für die Lagen. Die Massenmatrix ist blockdiagonal positiv definit. Die beiden Kraftfelder sind je halb so gross und global beschränkt wie in den zitierten Konstruktionen. Auf der Sollbahn trägt jeder Takt mechanischen Impuls u/2 und Energie u/4. Die kanonischen Endimpulse sind null, ebenso die Endimpulse der ruhenden Anzeigen. Vor dem Schnitt ist die Gesamtenergie u, nach dem Zufluss wL mit L = 65537/65536. Jede Reserve liefert (wL−u)/2. Die Schaltarbeit nach aussen verschwindet auf der Sollbahn wegen der identischen Potenzialhöhen in beiden Schaltfenstern. Die Summe der beiden benötigten Zuflüsse ist weiterhin 1/524288. Die beiden ersten Anzeigen bleiben erhalten. Weder Löschung noch Abbremsung wird vorausgesetzt.

Für A = t₁−t₀ und F = t₂−t₁ ist die summierte Differenz zur ursprünglichen Wirkung

$$
\Delta I=\tfrac12 u(A-1)^2+\tfrac12 w(F-L)^2.
$$

Mit d = A−1 und e = F−L sind die drei Uhrdifferenzen (−ud,ud−we,we), die beiden Gewichtsdifferenzen (d²/2,e²/2). Für die Gewichte ist die Kettenregel mit dem Faktor 1/2 pro Kopie nötig. Am Nennpunkt verschwinden alle ersten Differenzen, die Ableitungen der übrigen Felder bleiben unverändert. Die Wirkung auf der Sollfamilie ist richtungsunabhängig. Dies ergibt keine differenzierbare Quantisiermechanik an Zellgrenzen. Bei Vorladung ab 0 kommt erneut −(wL−u)A hinzu. Die Energiefrage verschwindet durch die Teilung nicht.

Der Aufbau setzt die Vorbereitung, zwei leere Ziele, geeignete Verbindungen und die offene Reserve voraus. Die Auswahl der Adressen, die physikalische Quantisierung, eine belastete Messung und die Ausführung des Schalters sind hier nicht nachgewiesen. Eine reine Verdrehung kostet bei gleichem Radius im abgelösten Ring keine zusätzliche Energie und kann dennoch den Wert verfälschen. Der mathematische Wortlängensatz garantiert keine Störfestigkeit.

## 5 · Prüfgrenze

test.py verwendet exakte Brüche zur Kontrolle der Flächenschranken, der Koeffizientenintervalle, der oberen Fehlergrenzen, beider Codierungen und der Halbierung der Wirkungen. Eine getrennte Auswertung über kanal.py prüft 242 Zweigfälle pro Code. Weitere 306 Bahnpaare und neun Variationsfälle kontrollieren die mechanische Konstruktion. Die Beweise für das Kontinuum stehen oben. Die Tests sind interne Prüfungen. P3 bleibt auf HOLD.
