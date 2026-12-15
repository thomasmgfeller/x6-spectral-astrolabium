# Was lässt sich vor Ereignis 9 über die Randreaktion sagen?

X6 · CST-DUST · 15. Dezember 2026 · Mathematische Modellprüfung

## 1 · Das Ergebnis am offenen Fallpaar

Die [Vorstudie #534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534) fand zwei Zustände mit identischen Gewichten w₈ = w₉ = 0,0037, aber verschiedenen Reaktionen auf einen Gewichtstausch. Der Kontrast der Widerstandslängen war in beiden Fällen null. Wir vergleichen die Randzeit T = 9,25 mit T + h = 9,50. Dabei bezeichnen 8 und 9 Ereignisse, T und T + h bezeichnen zwei Einstellungen derselben Uhr bei 9.

**Acht Uhren bis einschliesslich Ereignis 8 genügen, um die Änderung der Reaktion für eine vorgegebene Zeitverschiebung zu berechnen.** Die Messung benötigt keine Gewichte. Die in der Tabelle gezeigte Vorhersage verwendet ausschliesslich Uhren der jeweils ersten Lösung sowie die vorgegebenen Zeiten. Erst zur Kontrolle werden die Reaktionen der beiden vollständigen Lösungen ausgewertet.

| Ordnung und Fälle | Vorhersage ΔR | Neu berechnete Differenz | Absoluter Fehler |
|---|---:|---:|---:|
| N25 · A14 und A23 | 40,95589220 | 40,95589566 | 0,00000346 |
| N26 · A41 und A50 | 40,95639774 | 40,95640120 | 0,00000346 |

R ist die Steigung der ursprünglichen Wirkung, wenn w₈ um a wächst und w₉ um a sinkt. Bei N25 steigt R von 484,414510 auf 525,370406. Eine ausgleichende Zusatzwirkung bräuchte daher eine um rund 40,955896 **negativere** Tauschsteigung. Diese Zahlen sind normierte Wirkungsableitungen. Eine Umrechnung in Newton ist nicht gegeben.

Zwei Fragen sind zu trennen. Für die **Änderung** bei zwei geplanten Uhrzeiten gibt es eine rein zeitgeometrische Auslese. Für den **absoluten Wert**, bevor die Uhr bei 9 bekannt ist, rekonstruieren wir die Ausgangsgrössen aus früheren Gewichten und Zeiten. Dazu müssen bestimmte innere Gleichungen der gesamten Lösung gelten.

## 2 · Die geometrische Messgrösse

Auf den beiden kausalen Mengen N25 und N26 liegen die Ereignisse 7, 8, 9 und 10 auf einer Kette mit jeweils einem unmittelbaren Vorgänger ab 8. Die Zahl der strikten Vorgänger identifiziert die vier Stellen eindeutig mit 18, 19, 20 und 21. Die Nummern sind Bezeichner. Insbesondere liegen 14 und 22 kausal vor 7.

Am Ereignis 7 werden die früheren Uhren nach der Anzahl k der strikt dazwischenliegenden Ereignisse gruppiert. Für jede Schicht werden die Summe Sₖ der verstrichenen Zeiten dᵢ = t₇ − tᵢ und die Summe Qₖ ihrer Quadrate gebildet.

| k | Ereignisse | Beitrag zu β |
|---|---|---|
| 0 | 14, 18, 19, 22 | 16 S₀ |
| 1 | 12, 13 | −8 S₁ |
| 2 | 11, 16, 17, 20 | 0 |

Bei 8 kennt man zusätzlich x = t₈ − t₇. Die wirksame Länge L₈ ist ein gewichteter erster Zeitmomentwert. Sie ist in allen untersuchten Fällen positiv. Eine hinreichende Bedingung dafür ist x > 0 und 2 S₀ ≥ S₁.

    β = 16 S₀ − 8 S₁
    L₈ = (39 x + β) / 40
    z = T − t₈
    ΔR = 20 [(L₈ + z + h)² − (L₈ + z)²]

L₈ misst den zeitlichen Abstand von 8 zum Scheitelpunkt der quadratischen Antwortkurve. Der Scheitelpunkt muss kein Ereignis der Ordnung sein. Mit festgehaltenen übrigen Feldern liegt die Ableitung bei 40 (L₈ + z). Dies erklärt, warum selbst ein identisches Gewichtspaar verschiedene Reaktionen haben kann. Es ist eine effektive zeitliche Länge in der Einheit der Modelluhr. Sie ist von der Widerstandsmetrik aus #534 zu unterscheiden.

**Woher kommt der Faktor 20?** In der übernommenen Wirkung I ist der Gewichtsanteil −Σⱼ wⱼ Fⱼ / 2 mit Fⱼ = 19 + Σᵢ cᵢⱼ (tⱼ − tᵢ)². Die Kopplungen der beiden Zielspalten kommen ausschliesslich aus den Schichtgewichten 1, −9, 16, −8, danach null. Die sechs markierten Sonderkopplungen liegen ausserhalb dieser zwei Spalten. Bei 9 tragen 8, 7, vier Uhren aus Schicht 0 und zwei aus Schicht 1 zum quadratischen Koeffizienten bei. Somit ist dieser Koeffizient in F₉ gleich 1 − 9 + 4 · 16 − 2 · 8 = 40. Die Hälfte davon bleibt in der Tauschsteigung. Der konstante Term 19 fällt heraus.

    α = −9 S₀ + 16 S₁ − 8 S₂
    γ = (25 Q₀ − 24 Q₁ + 8 Q₂) / 2
    B₈ = 37 x² + (β − α) x + γ
    R = (F₉ − F₈) / 2 = B₈ + 20 z (2 L₈ + z)

Diese Gleichheit gilt für beliebige Zeiten in der angegebenen Kopplungsstruktur. Sie folgt durch Ausmultiplizieren. Die Identität ist in Weg.agrees bewiesen. B₈ ist der fortgesetzte Wert bei z = 0. Für die Differenz entfällt B₈ vollständig. Von 8 nach 9 reichen für die lokale Auswertung L₈, B₈ und der Bezug t₈. Auf den beiden Ordnungen ist 9 selbst der gemeinsame Empfänger der hierfür nötigen Daten. Der Umweg über die zwei unvergleichbaren Endereignisse aus #534 entfällt.

## 3 · Kausale Übertragung und Messfehler

Die Alternative zur Auswertung einer vollständigen Geschichte ist ein konkretes Protokoll auf den unmittelbaren Kanten der Ordnung. Jede Quelle meldet ihre Kennung und die Uhrzeit. Jeder Zwischenschritt ergänzt seine Kennung. Am Empfänger zählt für jede Quelle die Vereinigung aller übermittelten Zwischenkennungen. Eine Zeitdifferenz kann auch entlang jedes Pfads durch Addition der Linkdifferenzen gewonnen werden. Die Summen müssen sich bei mehreren Wegen zur selben Quelle decken.

Eine einfache Addition aller eingehenden Meldungen zählt 16, 17 und 20 jeweils doppelt. Für die zehn bekannten Quellen an 7 genügen drei Links, es treffen 13 relevante Wegmeldungen ein. Soll die Gruppierung ohne vorgegebene Quellenliste aus den Meldungen entstehen, sind für dieses Verfahren fünf Links erforderlich.

| Maximale Pfadlänge bis 7 | Wegmeldungen | Fehler bei der Ermittlung der drei Schichten |
|---|---:|---|
| 3 | 25 | 1, 4 und 5 fälschlich enthalten |
| 4 | 33 | 1 fälschlich enthalten |
| 5 | 41 | richtige Schichten in N25 und N26 |

Für die vollständige Rekonstruktion des Vergangenheitskegels stehen 57 Pfadmeldungen über höchstens acht Kanten bis 7 zur Verfügung. Die formale Prüfung deckt die relevanten Schichten, die Pfade bis Tiefe fünf und die anschliessenden Links ab. Python kontrolliert zusätzlich sämtliche Pfade und Zeitsummen. Vorausgesetzt sind verlässliche Kennungen, Weiterleitung ohne zusätzliche Laufzeit im Modell und vergleichbare Zeitmarken. Dies ist ein endliches Übertragungsmodell. Eine in X6 mikroskopisch hergeleitete Signaldynamik und ein physischer Uhrenabgleich stehen aus.

**Direkter Rechenweg für zwei Einstellungen.** Setze T und T + h in der gleichen Einheit und mit demselben Ursprung wie die acht Uhren an. Der Ausdruck verwendet den geplanten Wert T. Er enthält keine spätere Beobachtung aus der zweiten Lösung.

    C = 9 t₇ − 16 (t₁₄ + t₁₈ + t₁₉ + t₂₂) + 8 (t₁₂ + t₁₃) − t₈
    ΔR = h (40 T + 20 h + C)

Eine gemeinsame Verschiebung aller Uhren einschliesslich T ändert das Ergebnis nicht. Bei einer Skalierung der Zeiteinheit um k skaliert R mit k². Die Fehlerkoeffizienten der acht Uhren summieren sich im Betrag zu 90. Bei unabhängig möglichen Abweichungen bis ε ist der zusätzliche Fehler höchstens 90 · |h| · ε. Diese Grenze wird bei passenden Vorzeichen erreicht. Die programmierten Einstellungen T und h gelten dabei als exakt.

Für ε = 0,0002 und |h| ≤ 0,5 folgt ein Messfehler von höchstens 0,009. Hinzu kommt für die 88 untersuchten Vergleiche eine rechnerisch eingeschlossene Abweichung unter 0,0000081 durch die erneute Lösung. Zusammen bleibt der Fehler unter der gewählten absoluten Toleranz 0,01. Für einen anderen Versuchsbereich ist die zweite Schranke neu zu bestimmen.

## 4 · Der Test gegen einen konstanten Schichtbeitrag

Für die Vergleichsrechnung haben wir das Modell dreimal ausgewertet. Das erste Verfahren verwendet β aus den sechs früheren Uhren der Schichten 0 und 1 und den Bezug bei 7. Das zweite setzt β in jedem Fall auf den Wert der N25-Referenz aus #534. Das dritte lässt β ganz weg. Die übrigen Terme und die Zeitvorgaben sind identisch. Die Toleranz 0,01 bezieht sich auf den absoluten Fehler von ΔR und wurde als Rechenziel gewählt.

| Gruppe | Vergleiche | Gemessenes β | Festes β | Ohne β |
|---|---:|---:|---:|---:|
| A · veröffentlichte Lösungen | 40 | 40 | 40 | 0 |
| B · zusätzliche Zeit- und Gewichtswerte | 24 | 24 | 24 | 0 |
| C · veränderte Sollzeit an 3 | 24 | 24 | 0 | 0 |
| Gesamt | 88 | 88 | 64 | 0 |

Die ersten 64 Vergleiche zeigen, dass ein früherer Beitrag nötig ist. Sie unterscheiden eine direkte Auslese kaum von einer konstanten Eichung. Deshalb wurde der dritte Versuch nach der Analyse von A und B ergänzt. Er ist explorativ.

**Welche Änderung trennt die Modelle?** In Gruppe C ist w₈ = w₉ = 0,0037. Wir verschieben die Sollzeit des Stellers bei 3 um δ und lassen die Zeiten der vier Steller bei 15, 17, 20 und 22 wie in #533 mitreagieren. Aus dem alten Stellerterm −K (t₃ − 19/6)² / 2 folgt eine zusätzliche Zeitreaktion K δ bei 3. Die Kopplungen, das Messgesetz, die Vorzeichen und die Schwelle bleiben gleich. Die sechs Prüfzeilen bei 7 und die drei bei 8 enthalten diese Zusatzreaktion nicht.

| N25 · t₉ von 9 auf 9,5 | Vorhersage | Lösungsdifferenz | Fehler mit festem β |
|---|---:|---:|---:|
| δ = −0,006 | 79,685280 | 79,685287 | 0,273502 |
| δ = −0,003 | 79,547563 | 79,547570 | 0,135784 |
| δ = +0,003 | 79,277825 | 79,277831 | 0,133954 |
| δ = +0,006 | 79,145576 | 79,145583 | 0,266203 |

Der grösste Fehler des geometrischen Verfahrens in C ist kleiner als 0,000007. Beim festen Referenzwert liegen die Fehler zwischen 0,06697 und 0,27351. Auch das nachträgliche Anpassen einer beliebigen gemeinsamen Konstanten hilft nicht. Zieht man den bekannten Zeitanteil ohne β ab, unterscheiden sich die beiden Extremfälle bei h = 0,5 in jeder Ordnung um mehr als 0,53. Ein gemeinsamer konstanter Ersatz würde in mindestens einem dieser beiden Fälle um mehr als 0,265 fehlen.

**Was blieb fest?** Pro Einstellung T übernehmen wir die zugehörigen Randdaten aus #534. Bei N25 sind dies die Fälle A05, A14 und A23, bei N26 A32, A41 und A50. Für festes T unterscheiden sich die Rechnungen nur in der Stellervorgabe und den dadurch neu bestimmten inneren Feldern. Zwischen zwei T-Werten können auch t₈, t₁₀, t_T und w₁₀ variieren. Hier bezeichnet t_T die Uhr des letzten Ereignisses N−1. Das vermeidet eine Verwechslung mit einer kontrollierten Intervention ausschliesslich an 9. Der direkte Vergleich bezieht sich auf die stationären Lösungen bei gleichem Gewichtspaar.

Ein gesonderter Versuch mit den sonst eingefrorenen Randdaten von A14, δ = −0,006 und t₉ = 9 liefert w₆ zwischen −0,003454977596421 und −0,003454977596420. Diese lokale Lösung ist unzulässig. Sie wurde als Gegenprobe gespeichert. Explorative Starts am anderen Zeitast bei 18 und geänderte Anfangszeiten ergaben ebenfalls keine für den Transfer verwendete Familie. Daraus folgt kein allgemeiner Ausschluss anderer Lösungen.

## 5 · Frühere Rekonstruktion des absoluten Werts

Für unbekanntes t₉ kann dieselbe Vergangenheit bei frei wählbarer Verzögerung nicht beide Reaktionen vorhersagen. Weg.two_delays beweist diese Mehrdeutigkeit für L₈ > 0. Die nächste Rechnung benutzt zusätzliche Bedingungen. Die veröffentlichten Lösungen sind im Inneren stationär. Damit sind in den früheren Feldern bereits Informationen über die späteren Randbedingungen enthalten.

Sei P die Vergangenheit von 7 einschliesslich 7. Für jedes i in P summieren wir die ausgehenden abzüglich der eingehenden Beiträge cᵢⱼ wⱼ (tⱼ−tᵢ) innerhalb von P. Dies ergibt Jᵢ(P). Die Differenz rᵢ = Jᵢ(Soll) − Jᵢ(P) wird am Schnitt berechnet. Der Sollwert ist null mit Ausnahme von J₇(Soll) = 2²¹ [t₇−t₀−7(t₁−t₀)]. Das Modell verwendet t₀ = 0, t₁ = 1. Die übrigen Daten für diesen Schritt sind in P verfügbar.

Die sechs betrachteten Zeilen enthalten ausserhalb von P ausschliesslich drei Zielspalten. Das gilt trotz der zusätzlichen Seitenzweige. Definiere Uⱼ = wⱼ (tⱼ−t₇). Für jede Zeile i sind die Einträge der Tabelle mit Uⱼ + dᵢ wⱼ zu multiplizieren und zu summieren. Das Ergebnis ist rᵢ.

| Zeile | 8 | 9 | 10 |
|---|---:|---:|---:|
| 11 | −8 | 0 | 0 |
| 12 und 13 | 16 | −8 | 0 |
| 14 und 18 | −9 | 16 | −8 |
| 7 | 1 | −9 | 16 |

Durch die zwei Punkte (dᵢ, rᵢ) bei 12 und 13 lege man die Gerade p + m d. Bei 14 und 18 heisse sie q + k d. Unterschiedliche Zeitwerte je Paar und die positiven Ausgangsgewichte erlauben die folgenden Divisionen.

    U₈ = (r₇ + 23 p/8 + 2 q)/29
    w₈ = (−r₁₁/8 − U₈)/d₁₁
    U₉ = 2 U₈ − p/8                 w₉ = 2 w₈ − m/8
    U₁₀ = (23 U₈ − 2 p − q)/8       w₁₀ = (23 w₈ − 2 m − k)/8
    tⱼ = t₇ + Uⱼ/wⱼ

Bei 7 nutzt das Verfahren die Gewichte an 7, 11, 12, 13, 14 und 18. Ohne Zeile 7 bleibt in den fünf übrigen Gleichungen eine freie Richtung. Bei 8 kennen wir bereits x. Dann reichen die Zeilen 11, 12 und 13 und die Gewichte an 7, 11, 12, 13 und 14. Wir setzen w₈ = −r₁₁ / [8 (x + d₁₁)] und U₈ = x w₈. Daraus folgen w₉, U₉ und t₉. Die Zeitsteuerung bei 7 und die Schätzung von 10 entfallen.

**Stabilität.** Die Tabelle gibt jeweils hinreichende Genauigkeiten für einen absoluten Fehler unter 0,01 in R an. Die Grenzen stammen aus rationaler Intervallrechnung für alle 97 Zustände. Bei 7 und 8 gilt die angegebene Fehlerschranke separat für jede übergebene Zeit und jedes übergebene Gewicht in den jeweiligen Modelleinheiten. Die Kopplungen und Stellerparameter bleiben exakt.

| Auslese | Eingangsfehler bis | Obergrenze für den Fehler von R |
|---|---:|---:|
| Bei 7 mit sechs Gewichten | 10⁻¹⁴ | 0,004645 |
| Bei 8 mit fünf Gewichten | 10⁻¹⁰ | 0,002126 |
| Bei 9 nur aus Uhrzeiten und Schichten | 10⁻⁶ | 0,002265 |

Die exakte Rekonstruktion aus früheren Daten ist empfindlich, insbesondere durch die Verstärkung 2²¹ bei 7. Der Rechner bei 8 für zwei bekannte Einstellungen aus Abschnitt 3 benötigt wesentlich weniger Präzision. Die stationäre Inversion ist weder ein Beweis einer kausalen Anfangswertdynamik noch eine Möglichkeit, frei wählbare spätere Eingriffe vorwegzunehmen.

## 6 · Die unvermeidliche Rückwirkung auf die Uhr

Ein Zusatz zur Wirkung soll die Tauschsteigung R aufheben. Betrachte dafür bei sonst festgehaltenen Feldern das Rechteck aus dem Tauschparameter a und dem Zeitabstand z. Wenn die Zusatzwirkung D(a,z) für alle a im Intervall die Ableitung −R(z) besitzt, folgt durch Integration über die Tauschrichtung

    D(a₁,z) − D(a₀,z) = (a₀−a₁) R(z).

Bei differenzierbarer Abhängigkeit von z erzwingt das eine Differenz der zusätzlichen Zeitreaktionen J = ∂D/∂z. Die Verwendung von J in dieser Formel bezieht sich nur auf den Zusatz.

    J(a₁,z) − J(a₀,z) = (a₀−a₁) · 40 (L₈ + z)
    max (|J(a₁,z)|, |J(a₀,z)|) ≥ |a₁−a₀| · 20 |L₈ + z|.

Für die beispielhafte Breite a₁−a₀ = 0,0004 beträgt die punktweise Untergrenze an den untersuchten Mittelpunkten rund 0,02966 bis 0,03478. Die einfachste scharfe Konstruktion D = [(a₀+a₁)/2−a] R(z) erreicht die Schranke. Sie ist ein mathematischer Vergleich, keine unabhängig begründete physikalische Randwirkung. Der Satz verlangt eine Kompensation über ein ganzes Tauschintervall in einer Zeitumgebung. Bei einem einzelnen Zustand folgt diese Pflicht nicht. Eine schwächere Rechteckfassung benötigt keine zweiten Ableitungen.

**Konsequenz für P3.** Es gibt nun eine geometrische Auslese der benötigten Tauschreaktion und eine quantitative Bedingung an jedes glatte Ausgleichsgesetz dieser Klasse. Die gleichzeitige Lösung von Zeit- und Gewichtsgleichungen, die physikalische Herkunft eines Randfreiheitsgrads und die globale Raumzeitmetrik bleiben offen. P3 bleibt auf HOLD. Der nächste entscheidende Test ist ein gekoppelter Randfreiheitsgrad mit eigener Dynamik, bei dem beide Gleichungen samt früheren Reaktionen erneut gelöst werden.

## 7 · Prüfverfahren und Grenzen

Die Eingaben stammen aus dem unveränderten Archiv von #534. Es enthält #533 und dessen Vorstudien. Die früheren Fälle behalten ihre Nummern. N25 und N26 bezeichnen die Ereigniszahl. R25 und R26 sind die Referenzen. A enthält 47 zulässige von 54 publizierten Fällen. Die sieben dort ausgeschlossenen lokalen Lösungen bleiben ausgeschlossen. B ergänzt je Ordnung die Gewichtspaare (365,365), (375,375), (360,380), (380,360) in Einheiten 10⁻⁵ und die Zeitwerte 73/8, 75/8, 77/8. Die 24 neuen Fälle sind zulässig. Das Messprogramm und das B-Raster wurden vor ihrer Berechnung festgelegt. C umfasst 24 veränderte Vorbereitungen und sechs Kontrollen mit δ = 0. Die sechs Kontrollen reproduzieren die Ausgangsvektoren exakt und werden nicht doppelt gezählt.

Die 97 verschiedenen Messpakete werden nach ihrem SHA-256 geordnet. Die Prognosefunktionen erhalten nur den jeweils erlaubten Teil der Zeiten, Gewichte und Kopplungen. Die vollständige Wirkung liefert danach die Kontrollwerte. Die 88 Zeitvergleiche verbinden innerhalb einer Gruppe alle zulässigen Paare mit gleicher Ordnung, gleichen Zielgewichten und gleicher Stellervorgabe. Diese Vergleiche teilen Ausgangszustände und sind statistisch abhängig. Die Untersuchung ist eine interne Konsistenz- und Transferprüfung. Die Formel ist aus der zu prüfenden Wirkung hergeleitet. Eine unabhängige Bestätigung der Wirkung durch physikalische Messdaten steht aus.

**Formale Prüfung.** Lean 4.24.0 und Mathlib prüfen 55 neue Sätze in sieben Modulen. Ordnung kontrolliert die Vorgängermasken, die Schnittzeilen und die beiden Wirkungsspalten. Inversion und Schluss verbinden die sechs beziehungsweise drei stationären Zeilen mit dem tatsächlichen Ausdruck für R. Weg und Signal beweisen die geometrische Formel, die Fehlergrenze und deren Schärfe. Potential prüft die Zeitreaktion. Zertifikat kontrolliert alle 88 gerundeten Vergleiche im Lean-Kernel. Eine Zeile enthält acht Uhren auf zwölf Dezimalstellen, T in Achteln, h in Vierteln und zwei nach aussen gerundete Grenzen für die Zieländerung. Python erzeugt diese Zeilen erneut und vergleicht sie mit dem Lean-Quelltext.

**Numerische Prüfung.** Die Lösungen und die Übergabe der Messdaten an Lean werden in Python geprüft. Bei B sind wie in #534 die vier Stellerzeiten fixiert und die Variablen t₈, t₁₀, die letzte Zeit und w₁₀ frei. Bei C werden die inneren Zeiten und Gewichte einschliesslich der Stellerzeiten neu berechnet. Eine gerundete Näherungsinverse M der Jacobi-Matrix A dient nur als Vorschlag. Für das innere Residuum g, die aus den Kopplungen summierte Lipschitzgrenze L und den Würfelradius r = 10⁻⁴⁰ prüft das Programm mit exakten Brüchen

    q = ‖1−MA‖∞ + ‖M‖∞ L r < 10⁻¹⁸
    ‖M g‖∞ + q r < r.

Damit existiert jeweils eine eindeutige Lösung im betreffenden Würfel. Die globale Eindeutigkeit ist offen. Für die beiden älteren Referenzen gilt der übernommene Radius 10⁻²⁸. Die Fehlerintervalle enthalten die Unsicherheit der Lösung und die betrachteten Eingangsfehler. Das Prüfpaket enthält die Rechenprogramme, alle Eingaben und numerischen Einschliessungen. Lean formalisiert die Identitäten und die ganzzahligen Vergleiche. Die Einschliessung der nichtlinearen stationären Lösungen ist ein separater rechnerischer Nachweis.

## 8 · Quellen und Prüfprotokoll

- [Uhrenkontrast, Versuchsdaten und Kontrollgleichungen aus #534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b4cc3ac2ba101058500aa7eccc02058e50b3e799/research/rax_cqg/dust_collapse/p3_uhrenkontrast_8_9_v0_1)
- [X6-Randwirkung und endliche Variation aus #533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533)
- [Referenzlösungen und Steller aus #527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527)
