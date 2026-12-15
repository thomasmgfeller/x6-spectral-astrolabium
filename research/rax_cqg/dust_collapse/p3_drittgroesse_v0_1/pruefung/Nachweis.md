# Die dritte Messgrösse an den Ereignissen 8, 9 und 10

X6 · CST-DUST · 15. Dezember 2026 · Herleitung und Prüfung am endlichen Modell

## 1 · Welche Information fehlte?

**Wir messen, wie sich die Gewichtskraft ändert, wenn die Uhr am selben Ereignis kurz verschoben wird.** Diese Steigung h lässt sich aus der X6-Wirkung berechnen, bevor die drei Zielgewichte bekannt sind. In beiden Referenzgeschichten ergänzt sie die bisherigen zwei Kraftspalten zu drei linear unabhängigen Spalten.

Die physikalische Konsequenz ist am deutlichsten bei einer Laständerung am ersten Glied. Für festgehaltene Vorgänger und unveränderte Gewichtslasten sagt allein h₈ mit dem bekannten Massstab s voraus, um wie viel sich der Gewichtsunterschied ändert. Im Modell wechselt sogar die Reihenfolge der Gewichte.

| Referenz | w₉−w₈ anfangs | Änderung bei ΔF₈ = −1/8 | w₉−w₈ danach |
|---|---:|---:|---:|
| N25 | +0,000716369 | −0,001050604 | −0,000334234 |
| N26 | +0,000818354 | −0,001050606 | −0,000232253 |

**Was damit gelöst ist.** Für von aussen vorgeschriebene Lasten gibt es auf dem untersuchten regulären Zweig eine gemeinsame, aus der Wirkung abgeleitete Antwort für Takte und Gewichte. Sie berücksichtigt, wie die frühere Uhr auf spätere Glieder wirkt. Alle 28 geänderten Lastfälle bestehen die Gegenrechnung.

**Was offen bleibt.** Das alte Federgesetz bleibt mit den Referenzen unvereinbar. Auch eine Erweiterung um drei gemeinsame lineare Koeffizienten scheitert. Das neue Ergebnis beschreibt eine erzwungene Randantwort. Welche innere Dynamik im geschlossenen X6-System genau diese Lasten erzeugt, bleibt ungeklärt. Die Versuche sind Modellrechnungen.

## 2 · Von der Wirkung zur Messvorschrift

Die [Vorstudie zum Strom an 7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/538) benutzt dieselben Referenzen mit 25 beziehungsweise 26 Ereignissen. Die Nummern sind Kennungen in der partiellen Ordnung. Die Kette 7 → 8 → 9 → 10 endet bei 10. In den verwendeten Graphen besitzt keines der letzten drei Ereignisse einen Nachfolger ausserhalb der Kette.

Wir übernehmen den Massstab s = w₇ ≈ 0,003931808594 sowie die Koeffizienten C einschliesslich der sechs festen Korrekturen aus [der X6-Randwirkung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533). Die folgenden Grössen gelten in den normierten Modelleinheiten. U enthält die bisherigen Steller V. Ein zusätzliches dynamisches Randfeld geht in diese Messung nicht ein.

    U = −½ Σⱼ wⱼ [19 + Σₗ≺ⱼ Cₗⱼ (tⱼ−tₗ)²] − V
    pᵢ = tᵢ−tᵢ₋₁           yᵢ = wᵢ/s           dᵢ = yᵢ−pᵢ
    fᵢ = −∂U/∂pᵢ = −Σⱼ₌ᵢ¹⁰ ∂U/∂tⱼ
    gᵢ = −∂U/∂yᵢ = s/2 [19 + Σₗ≺ᵢ Cₗᵢ(tᵢ−tₗ)²]

d ist die Abweichung d* aus der Vorstudie. Wer pᵢ allein ändert, verschiebt alle Uhren von i bis 10 gemeinsam. Für die neue Messung ändert man allein tᵢ und hält die anderen Uhren fest. Ableiten der Gewichtskraft ergibt das vorzeichenbehaftete erste Zeitmoment der eingehenden Schichten.

    hᵢ = ∂gᵢ/∂tᵢ = −∂²U/(∂tᵢ ∂yᵢ)
       = s Σₗ≺ᵢ Cₗᵢ (tᵢ−tₗ)
    Kᵢ = ∂hᵢ/∂tᵢ          (K₈,K₉,K₁₀) = s (−35,40,−24)
    hᵢ(tᵢ+u) = hᵢ(tᵢ) + Kᵢ u
    gᵢ(tᵢ+u) = gᵢ(tᵢ) + hᵢ(tᵢ) u + Kᵢ u²/2

Dies ist eine exakte Änderung bei festen Vorgängerzeiten. Kᵢ bezeichnet hier die lokale Krümmung von g, unabhängig vom bisherigen Stellerparameter 2²¹. Für h braucht man die Abstände zu den Vorgängern, die Kopplungen und s. Keines der Gewichte w₈, w₉, w₁₀ und keine Zielabweichung d gehen in diese Formel ein.

### Vier virtuelle Messungen

Für U(σ,τ) versetzen wir tᵢ um σa und wᵢ um τsb. Dabei sind σ und τ jeweils +1 oder −1. Die vier Werte eliminieren alle Terme, die nur von einem der beiden Eingriffe abhängen.

    hᵢ = [U(−,+) + U(+,−) − U(+,+) − U(−,−)] / (4ab)

Die gleichzeitige Zeit- und Gewichtsabhängigkeit ist quadratisch in der Zeit und linear im Gewicht. Daher stimmt der Quotient für endliche a,b ≠ 0 exakt mit der Ableitung überein. Getestet wurden a = b = 1/1024 an allen Zentren sowie 1/2048 an beiden Referenzen. Die zentrierten Einzelmessungen von f und g verwenden dieselbe alte Wirkung. Das virtuelle Instrument hat Zugriff auf die Modellzustände. Der Auswerter erhält nur p,f,g,h.

Bei einem Fehler von höchstens ε pro Wirkungswert kann der Fehler von h bis ε/|ab| betragen. Bei 1/1024 entspricht dies dem Faktor 1 048 576. Exakte Bruchrechnung vermeidet hier Auslöschung. In einer tatsächlichen Messung müsste man zusätzlich fremde gemischte Beiträge zur Wirkung trennen und das Rauschen begrenzen.

## 3 · Wie unabhängig ist h?

### Drei Messwerte auf derselben Kette

| Ereignis | h in N25 | h in N26 |
|---|---:|---:|
| 8 | −0,467803498 | −0,467802245 |
| 9 | +0,617154823 | +0,595542984 |
| 10 | −0,521275713 | −0,520269174 |

Die zwei bisherigen Spalten f,g konnten d nicht darstellen. Für eine dritte Spalte verlangte die Vorstudie (f × g) · h ≠ 0. Die folgende Übersicht enthält die Determinanten mit den Ereignissen als Zeilen.

| Test | N25 | N26 |
|---|---:|---:|
| det[f,g,d] | −0,189758868 | −0,127979734 |
| det[f,g,h] | −0,077039586 | −0,067720621 |

### Unabhängige Änderungen bei festem Takt

Bei festen p und t₇ variieren wir die früheren Uhren paarweise. Für 8 wählen wir 11 und 16, für 9 die Uhren 12 und 13, für 10 die Uhren 14 und 18. Jedes Paar besitzt in seiner Zielspalte den Koeffizienten −8 und in allen späteren Zielspalten null. Für die Abstände A und B dieser Vorgänger zum Ziel hat der Ableitungsblock von (gᵢ,hᵢ) die Determinante

    (−s C₁ A)(−s C₂) − (−s C₂ B)(−s C₁) = s² C₁ C₂ (A−B).

Alle drei Blöcke sind regulär. Durch die Nullen in den späteren Spalten ergibt sich eine Blockdreiecksmatrix. Die Ableitung von f nach y ist zusätzlich Hᵀ aus Abschnitt 5. Ihre Determinante ist h₈h₉h₁₀. Zusammen hat die Abbildung der sechs Vorgängeruhren und der drei Gewichte y auf (g₈,h₈,g₉,h₉,g₁₀,h₁₀,f₈,f₉,f₁₀) Rang neun. Die neun Variablen sind hier unabhängig verstellbar. Der Rang gilt für diesen Versuchsaufbau und ist keine Aussage über neun freie Änderungen innerhalb der stationären Gesamtlösungen.

### Zwei verschiedene Antworten bei gleichem p, f und g

Eine endliche Gegenprobe verändert nur zwei frühe Uhren und ein Gewicht. Setze A = t₈−t₁₁, B = t₈−t₁₆ und drehe dieses Abstandspaar mit u = ±1/1024.

    A′ = [(1−u²)A−2uB]/(1+u²)
    B′ = [2uA+(1−u²)B]/(1+u²)
    y₈′ = y₈ h₈/h₈′

A²+B² bleibt erhalten, A+B ändert sich. Dadurch bleibt g₈ gleich und h₈ ändert sich. Die Anpassung von y₈ hält den Beitrag y₈h₈ zu f₈ exakt fest. Die beiden anderen Ereignisse behalten ihre Kräfte. In allen vier Gegenproben sind sämtliche p,f,g exakt gleich, alle kausalen Zeitabstände bleiben positiv und der Gewichtsunterschied ändert sich. In N25 beträgt die Änderung bei positivem u rund −3,219 · 10⁻⁷. Die veränderten frühen Uhren werden von aussen gehalten.

**Grenze der Unabhängigkeit.** Bei vollständig fixierten Vorgängern ist hᵢ²−2Kᵢgᵢ konstant. Auf einem festgelegten Vorzeichenzweig bestimmt gᵢ dann auch hᵢ. Die gemessene Steigung trägt Information über die Vorgeschichte. Einen zusätzlichen frei propagierenden Freiheitsgrad beweist sie damit nicht.

## 4 · Warum drei feste Konstanten scheitern

Im [bisherigen Federmodell](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) folgt fᵢ−gᵢ = κdᵢ. Bei den beiden alten Referenzen widersprechen alle sechs Zeilen einer positiven Steifigkeit. Eine gemeinsame Erweiterung dᵢ = αfᵢ + βgᵢ + γhᵢ kann wegen des vollen Rangs jede einzelne Dreiergruppe exakt interpolieren. Welche Koeffizienten fordert sie?

| Geschichte | α | β | γ |
|---|---:|---:|---:|
| N25 | 1,867411 | −1,116529 | 2,463135 |
| N26 | 1,523525 | −0,689138 | 1,889819 |

Mit den Konstanten aus N25 sind die Fehler d−d̂ in N26 der Reihe nach +0,000795, +0,123594 und −0,156049. Das Scheitern hängt auch bei gemeinsamer Anpassung nicht allein von der Wahl der ersten Referenz ab.

### Untergrenze für jede gemeinsame Wahl

Nehmen wir die drei Zeilen von N25 und Zeile 10 von N26. Wir bilden die 4×3-Matrix M aus f,g,h. Der Vektor b enthält die Determinanten nach Streichen jeweils einer Zeile mit alternierendem Vorzeichen, beginnend mit Plus. Entwicklung einer Determinante mit doppelter Spalte ergibt bᵀM = 0. Für jeden Koeffizientenvektor θ folgt

    maxᵢ |dᵢ−(Mθ)ᵢ| ≥ |bᵀd| / Σᵢ |bᵢ| > 0,07689004438.

Der Prüfer untersucht alle 15 Vierergruppen und verwendet die stärkste nachgewiesene Untergrenze. Sie ist eine Schranke für dieses lineare Gesetz in den gewählten d-Einheiten. Sie schliesst keine allgemeinen nichtlinearen Gesetze aus.

## 5 · Die Kopplung zwischen den Ereignissen

Bei festgehaltener Umgebung ist der von p und y abhängige Teil der alten Wirkung genau −Σᵢ yᵢgᵢ(p). Folglich ist H = ∂g/∂p die Matrix, welche die Uhrenänderungen auf Änderungen der Gewichtskräfte abbildet. Zur Zeitkraft trägt ihre Transponierte bei.

    δU = −(Hᵀ y) · δp − g · δy             f = Hᵀ y
    H₈₈ = h₈             H₉₉ = h₉             H₁₀,₁₀ = h₁₀
    H₉₈ = h₉−s p₉       H₁₀,₉ = h₁₀−s p₁₀
    H₁₀,₈ = h₁₀−s p₁₀+9s(p₉+p₁₀)          Hᵢⱼ = 0 für j > i

Ein Beispiel erklärt den Korrekturterm. Bei Änderung von p₈ laufen t₈ und t₉ gemeinsam. Der Abstand t₉−t₈ bleibt konstant. Deshalb muss sein Beitrag s p₉ aus h₉ entfernt werden. Der Faktor 9 in der letzten Zeile folgt aus C₈,₁₀ = −9. Alle anderen gemeinsamen Verschiebungen werden analog berücksichtigt.

### Eindeutige Gewichte

Wenn h₈h₉h₁₀ ≠ 0, lassen sich die Gewichte ohne angepasste Kraftkonstanten bestimmen.

    y₁₀ = f₁₀/h₁₀
    y₉  = (f₉−H₁₀,₉ y₁₀)/h₉
    y₈  = (f₈−H₉₈ y₉−H₁₀,₈ y₁₀)/h₈
    d   = y−p                 w₉−w₈ = s(y₉−y₈)

Die Rückwärtsreihenfolge löst ein lineares Gleichungssystem. Aus ihr folgt kein rückwärts laufender physikalischer Prozess. Wer nur die Diagonale h benutzt und yᵢ = fᵢ/hᵢ setzt, unterschätzt y₉ um rund 0,8603 in N25 und 0,8804 in N26.

**Warum die Rekonstruktion allein nicht genügt.** Der gemessene Wert f enthält bereits die Wirkung der Gewichte. f = Hᵀy ist eine Identität der ursprünglichen Wirkung. Sie ersetzt keine unabhängige Quelle für f. Deshalb ändern wir im nächsten Versuch die vorgegebenen Lasten und berechnen die neue Antwort, bevor die Vergleichslösung ausgewertet wird.

## 6 · Belastungsversuch mit sechs freien Randvariablen

Wir halten alle Zeiten und Gewichte ausser denen an 8, 9, 10 fest. Zur alten Wirkung addieren wir die Arbeit F · p + G · y. Die sechs stationären Gleichungen lauten dann f = F und g = G. Die Ausgangslasten sind die an der jeweiligen Referenz gemessenen f und g. Damit wird das Referenzniveau übernommen. Die Änderungen ΔF und ΔG sind Versuchsparameter.

Je Referenz erhält jede der drei Zeitlasten einzeln ±1/8 und jede der drei Gewichtslasten einzeln ±1/32. Hinzu kommen zwei simultane Eingriffe mit ΔF = ±(1,−1,1)/16 und ΔG = ±(−1,1,1)/32 mit gleichem Gesamtvorzeichen. Das ergibt 14 Fälle je Ordnung. Die Wahl der Amplituden dient der Untersuchung eines möglichen Vorzeichenwechsels. Dies ist ein interner Test ohne externe Vorregistrierung.

### Zuerst die Uhren

Schreibe uᵢ = tᵢ′−tᵢ und Tⱼᵢ = tᵢ−tⱼ. Nur frühere Ereignisse j aus der Kette mit 8 ≤ j < i können sich mitbewegen. Die Entwicklung des Quadrats in gᵢ ergibt ohne Restterm

    ΔGᵢ = hᵢ uᵢ + Kᵢ uᵢ²/2
           + (s/2) Σⱼ Cⱼᵢ [uⱼ²−2(Tⱼᵢ+uᵢ)uⱼ].
    aᵢ = hᵢ−s Σⱼ Cⱼᵢ uⱼ
    bᵢ = ΔGᵢ+s Σⱼ Cⱼᵢ (Tⱼᵢ uⱼ−uⱼ²/2)
    aᵢ uᵢ + Kᵢ uᵢ²/2 = bᵢ

Für i = 8, 9, 10 nacheinander wählen wir die Lösung mit unverändertem Vorzeichen der korrigierten Steigung. In allen geprüften Fällen sind aᵢ und hᵢ gleichgerichtet und die Diskriminante ist strikt positiv.

    rᵢ = sign(aᵢ) √(aᵢ²+2Kᵢbᵢ)           uᵢ = 2bᵢ/(aᵢ+rᵢ)
    hᵢ′ = rᵢ            pᵢ′ = pᵢ+uᵢ−uᵢ₋₁            u₇ = 0

### Dann die Gewichte

Mit H′ aus p′ und h′ folgt y′ aus H′ᵀ y′ = F+ΔF. Die vorhergesagten Intervalle für Takte, Steigungen, Gewichte, Abweichungen und Gewichtskontrast werden gespeichert. Bei reinen Zeitlasten ist u = 0 auf diesem Zweig. Dann gilt exakt Δy = (Hᵀ)⁻¹ ΔF. Für diese Änderung genügen die Ausgangsuhren, h, s und die Laständerung. Weder alte Gewichte noch die alte Zeitkraft werden benötigt.

    Nur ΔF₈ verändert      Δ(w₉−w₈) = −s ΔF₈/h₈
    Gleichstand bei        ΔF₈ = (w₉−w₈) h₈/s

| Ergebnis | N25 | N26 |
|---|---:|---:|
| ΔF₈ bei Gleichstand | −0,085233056 | −0,097366854 |
| w₉−w₈ bei ΔF₈ = −1/8 | −0,000334234 | −0,000232253 |
| w₉−w₈ bei ΔF₈ = +1/8 | +0,001766973 | +0,001868960 |
| w₉−w₈ bei ΔG₉ = +1/32 | +0,000665919 | +0,000762938 |
| w₉−w₈ bei simultanem Plus | +0,001065911 | +0,001135071 |

Da h₈ negativ ist, vergrössert eine negative Zeitlast das Gewicht w₈. Alle drei Gewichte bleiben in jedem der 28 Fälle positiv. Genau zwei Fälle kehren die Reihenfolge um. Die Schwelle für den Gleichstand braucht den Ausgangskontrast. Die vorhergesagte Änderung bei gegebener Last kommt ohne ihn aus.

### Ein Eingriff, zwei entgegengesetzte Vorhersagen

Die beiden Schwellen begrenzen ein Intervall, in dem eine einzige Last die Referenzen unterscheidet. Nach Bestimmung der Schwellen haben wir ΔF₈ = −0,09 innerhalb dieses Intervalls gewählt. Die übrigen fünf Lasten bleiben jeweils auf ihrem Ausgangswert. Für diese Zusatzprobe berechnen wir beide Kontraste aus der Formel und lösen anschliessend die sechs ursprünglichen Randgleichungen getrennt.

| Referenz | Vorhersage w₉−w₈ | Neulösung w₉−w₈ | Reihenfolge |
|---|---:|---:|---|
| N25 | −0,000040065349 | −0,000040065349 | w₈ > w₉ |
| N26 | +0,000061917314 | +0,000061917314 | w₉ > w₈ |

Die Zusatzprobe nutzt die unterschiedlichen Ausgangskontraste und die gemessenen Steigungen. Die gleiche Laständerung erlaubt daher eine Prüfung durch das Vorzeichen allein. Für die absoluten Endwerte sind die Ausgangskontraste weiterhin erforderlich. Diese zwei nachträglich gewählten Fälle sind getrennt von der Serie mit 28 Laständerungen dokumentiert.

## 7 · Gegenrechnung und Reichweite der Beweise

### Welche Prüfungen bestanden haben

| Umfang | Prüfung | Ergebnis |
|---|---|---|
| 2 Referenzen | Zwei Pulsweiten gegen die Ableitung | exakt gleich |
| 52 Zustände | Messung, Rang, Rückrechnung | 40 zugelassen, 12 alte Ausschlüsse |
| 4 Änderungen der Vorgeschichte | Identische p,f,g bei geändertem h | alle vier unterscheiden d₈ |
| 28 Laständerungen | Sechs ursprüngliche Gleichungen neu gelöst | alle 28 bestätigt |
| 12 reine Zeitlasten | Gewichtsänderung ohne alte Gewichte und f | alle 12 bestätigt |

Die 52 Zustände sind die zwei Referenzen, 40 Nullfälle, acht Lastfälle und zwei Hilfsuhren aus der Vorstudie. Zwölf Nullfälle überschreiten die frühere Stellgrenze und bleiben ausgeschlossen. Sie dienen nur der algebraischen Prüfung. Alle 52 Determinanten det[f,g,h] liegen unter −0,053. Die 28 zusätzlichen Laständerungen verwenden ausschliesslich die beiden Referenzen. Die zwölf reinen Zeitlasten sind eine Teilmenge davon.

### Wie die Rechnungen getrennt sind

Die Messung verwendet symmetrische Differenzen der alten Wirkung an den archivierten Zustandszentren. Der Auswerter bekommt nach aussen gerundete Intervalle mit einem zusätzlichen Radius von 10⁻²³. Die direkte Auswertung der Quellintervalle prüft diese Eingrenzung. Der Auswerter benutzt ein festes s, die drei Kᵢ und die bekannten inneren Kopplungen. Er enthält weder die Zustände noch den Newton-Löser. Vor dem Vergleich erhält die Prognosedatei einen SHA-256-Wert. Er kontrolliert die Unverändertheit innerhalb des Laufs. Beide Rechnungen verwenden dieselbe Modellwirkung.

Für die gesonderte Kontrolle der 28 Lasten bleiben die früheren Variablen exakt auf den archivierten Zentren. Wir lösen in den drei Zeiten und drei unskalierten Gewichten. Zu den alten sechs Gradientenkomponenten kommen Fᵢ−Fᵢ₊₁ mit F₁₁ = 0 sowie Gᵢ/s hinzu, jeweils einschliesslich der Laständerung. Die Kontrolle verwendet die ursprüngliche Hesse-Matrix, ohne die Dreiecksformel aufzurufen.

Sei R der neue Sechsergradient, A seine Ableitung, M eine angenäherte Inverse und L die alte Lipschitzschranke für A. In der Maximumsnorm prüfen wir mit rationalen Zahlen am Newton-Zentrum x und Radius r = 10⁻³⁵

    q = ‖I−M A(x)‖ + ‖M‖ L r < 10⁻²³
    ‖M R(x)‖ + q r < r.

Die Abbildung z ↦ z−M R(z) ist dort eine Kontraktion. M ist wegen ‖I−M A(x)‖ < 1 invertierbar. Das liefert jeweils eine eindeutige Nullstelle in dieser Kugel. Die maximale obere Schranke für den Vergleich der Ausgangsgrössen bleibt bei den 52 Rückrechnungen und den 28 Lastfällen unter 2,86 · 10⁻²² in Modelleinheiten. Exakt verschwindende Zeitverschiebungen werden auf Einschluss der Null im Newton-Intervall geprüft. Die Genauigkeit betrifft die Lösung der Modellgleichungen. Experimentelle Präzision wurde nicht bestimmt.

### Lean und Mathlib

Lean 4.24.0 und Mathlib prüfen 57 Sätze. Puls behandelt Ableitungen, vier Messungen und Fehlerfortpflanzung. Rang beweist unter anderem die Gegenprobe, die Zweierblöcke und die allgemeine Fehlerschranke. Antwort enthält virtuelle Arbeit, Dreiecksform und Inversion. Last behandelt die gestörten Gleichungen, die Wurzelwahl und die lineare Antwort bei festem H. Zahlen prüft im Lean-Kernel gerundete Daten für 52 Determinanten, die Kontraste, die zwei Umkehrungen und die Schranke 0,07689 an vier Zeilen.

Die explorative Zusatzprobe bei −0,09 wird separat mit trennprobe.py geprüft. Die konkrete Graphzuordnung, die ungerundeten Intervallschranken, die neunvariable Rangprüfung und die Kontraktionstests werden mit Python und rationaler Arithmetik geprüft. Diese numerischen Teile sind nicht vollständig in Lean formalisiert. Die Begleitdateien enthalten den Axiomenbericht und den vollständigen Prüflauf einschliesslich der numerischen Vorstudien.

## 8 · Welche physikalische Frage jetzt entscheidet

**Kann die Vorgeschichte die Randlasten erzeugen, wenn sie selbst auf die Kette reagiert?** Im hier gelösten Versuch können die Halterungen der frühen Uhren Kräfte aufnehmen. Ihre Reaktionen werden beim Lastwechsel nicht auf null gesetzt. Die Strombilanz an 7 wird daher für die veränderten Zustände nicht als geschlossene Bilanz beansprucht.

Der nächste unterscheidende Test ist, die Halterungen der sonst freien inneren Variablen zu lösen und nur eine bereits früher definierte Anregung zu ändern. Die Laständerungen müssten aus den inneren Gleichungen und der Bilanz an 7 allein bestimmt werden, bevor die Gewichte an 8 und 9 ausgewertet werden. Für den Vergleich wären die neue Steigung h, die Richtung von w₉−w₈ und die Differenz zum Versuch mit festen Vorgängern gemeinsam aufzuzeichnen.

Die dritte Messgrösse besteht den Rangtest und macht die erzwungene Antwort berechenbar. Eine geschlossene Dynamik für die absoluten Lasten bleibt offen. **P3 bleibt auf HOLD.**
