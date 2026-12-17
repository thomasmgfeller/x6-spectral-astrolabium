# Woher kommen die Randlasten, wenn die Vorgeschichte mitreagiert?

X6 · CST-DUST · 15. Dezember 2026 · Stationäre Rückwirkung an 7 bis 10 und am Nebenast

## 1 · Ergebnis und physikalische Grenze

**Im gekoppelten Modell lassen sich alle sechs Randlasten und die Reaktion am Nebenast gemeinsam berechnen.** Geändert wird allein die frühere Anregung W an Ereignis 3. Die Zeiten, die Gewichte und das Randfeld reagieren gemeinsam. Bei der Hauptwahl κ = 128 beträgt die Gewichtsänderung für dieselben Laständerungen rund 31 % des Werts bei festgehaltener Umgebung.

Der Unterschied zwischen beiden Rechnungen ist physikalisch relevant. Der [frühere Trennversuch aus #539](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/539) ergab bei einer direkten Zusatzlast von −0,09 an 8 verschiedene Vorzeichen für w₉−w₈. **Beim Lösen der Halterungen werden in beiden fortgesetzten Lösungen vier innere Gewichte negativ.** Auch die zugelassene Stellkraft wird weit überschritten. Diese Vorzeichen eignen sich deshalb nicht als Nachweis für frei reagierende Geschichten.

| Rechenweg | Was er beantwortet |
|---|---|
| Alte Lasten aus #539, Umgebung freigegeben | Kann die frühere Trennprobe die Stellgrenze und die Positivität einhalten? |
| Randfeld aus #536, Eingriff an 3 | Welche Lasten entstehen im gekoppelten Gleichgewicht? |
| Neue Laständerungen auf festgehaltene Umgebung übertragen | Wie gross ist der Anteil der Rückwirkung am Resultat? |

**Welche Voraussetzungen bleiben?** Das verwendete Randfeld, sein Trägheitsparameter, seine Steifigkeit und drei frühere Stellerbedingungen sind Modellannahmen. Die Rechnungen legen keine eindeutige Materialwahl aus der nackten Volumenwirkung fest. Vollständig bedeutet hier, dass alle in diesem Modell freien Variablen ihre stationären Gleichungen erfüllen. Wir vergleichen stationäre Geschichten. Eine zeitaufgelöste kausale Entwicklung und eine physikalische Masse sind damit nicht nachgewiesen.

## 2 · Was bei 7 zurückwirkt

Es gelten die beiden Ordnungen N25 und N26, dieselbe Reihe H mit Index 32 und die korrigierten Schichtkoeffizienten aus [#533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533). T = N−1 ist der Endpunkt des Nebenasts. Die Nummerierung folgt der archivierten Ordnung. Alle Grössen haben Modelleinheiten.

    Cᵢⱼ = 1, −9, 16, −8, 0 für 0, 1, 2, 3, ≥4 Zwischenereignisse
    U = −½ Σⱼ wⱼ [19 + Σᵢ≺ⱼ Cᵢⱼ (tⱼ−tᵢ)²] − V
    Jᵢ = ∂U/∂tᵢ                     Aᵢ = ∂U/∂wᵢ

An den Paaren (15,16), (16,18), (17,18) und (18,7) wird jeweils 10⁻¹¹ abgezogen, an (22,7) zusätzlich gegenüber dem Schichtwert 89/8. An (22,21) wird 19969/256 addiert. V bezeichnet die bisherige Stellerenergie. J enthält hier ihre Reaktion. Die Anfangszeiten t₀ = 0, t₁ = 1, t₂ = 2+32/K bleiben vorgegeben. Fest sind auch w₀ bis w₃ = 1/8, s = w₇ ≈ 0,003931808594, w_T = 2⁻²⁰ und die Nullgewichte auf Z = (15,17,20,22).

    K = 2²¹          zⱼ = tⱼ−τⱼ für j in Z          r = Σⱼ zⱼ/5
    V = K/2 [(t₃−19/6)² + (t₇−7)² + r² + Σⱼ (zⱼ−r)²]
        − (W−2048)(t₃−19/6)
    Pⱼ = K(zⱼ−r)        |Pⱼ| ≤ 10⁻⁷

Alle anderen Zeiten und Gewichte werden im Gleichgewicht neu gelöst. Hinzu kommen beim Randfeld vier Feldwerte. Das ergibt 41 freie Variablen in N25 und 43 in N26. Die Reaktionen an den drei festen Anfangszeiten sind frei. Positive Gewichte ausserhalb Z, die obere Gewichtsgrenze eins und die strikte kausale Zeitordnung werden kontrolliert.

### Arbeit und Gegenkraft

Setze pᵢ = tᵢ−tᵢ₋₁ und yᵢ = wᵢ/s für i = 8, 9, 10. Die Zeitlast fᵢ verrichtet Arbeit an pᵢ und die Gewichtslast gᵢ an yᵢ. Lassen wir der Vollständigkeit halber einen äusseren Term −δ(t₇−t₀) zu, ergibt die Variation

    J₇−f₈−δ = 0
    Jᵢ+fᵢ−fᵢ₊₁ = 0          f₁₁ = 0 am formalen Ende
    Aᵢ+gᵢ/s = 0
    fᵢ = −Σⱼ₌ᵢ¹⁰ Jⱼ           gᵢ = −s Aᵢ           δ = Σⱼ₌₇¹⁰ Jⱼ.

Insbesondere muss die erste Linklast mit umgekehrtem Vorzeichen an 7 angreifen. Die Feldrechnung hat δ = 0. Die Einzelkraft f₈ ist trotzdem deutlich von null verschieden. Die Vorgeschichte verändert sich, so dass J₇ = f₈. Der in [#538](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/538) bestimmte Nettostrom bezog sich auf andere, fest vorgegebene frühere Zustände.

### Warum blosses Freigeben nicht genügt

Bei 10 gibt es keinen Nachfolger. Mit dⱼ = t₁₀−tⱼ ist die letzte Zeitreaktion

    G₁₀ = d₉−9d₈+16d₇−8(d₁₄+d₁₈+d₁₉+d₂₂)
    J₁₀ = −w₁₀ G₁₀.

Wegen 0 < d₉ < d₈ < d₇ und d₁₄,d₁₈,d₁₉,d₂₂ ≥ d₇ folgt G₁₀ < −16d₇. Für w₁₀ > 0 ist also f₁₀ < −16w₁₀d₇ < 0 erforderlich. Das gilt auch für eine veränderte Vorgeschichte. Mit freier Endzeit und ohne jede zusätzliche Endreaktion ist Stationarität ausgeschlossen. Die Ungleichung bestimmt das Vorzeichen und eine Mindeststärke, jedoch keine eindeutige Quelle.

## 3 · Was aus der Trennprobe wird

### Die Fortsetzung der alten Referenzen

Bei festgehaltenem t₇ bleibt unsichtbar, welche Halterung die Kraft an 7 aufnimmt. Um den Wechsel sauber zu testen, ergänzen wir je einen konstanten Reaktionsterm an 7 und T, ohne neue Steifigkeit. So bleibt das alte Zentrum bei Zusatzlast λ = 0 bis auf seine numerische Ungenauigkeit erhalten. Es gibt keine Behauptung einer eindeutigen Fortsetzung.

    U_ref = U + Σᵢ (fᵢ⁰ pᵢ + gᵢ⁰ yᵢ)
            + f₈⁰ (t₇−t₀) − J_T⁰ (t_T−t₀) + λ p₈.

Die hochgestellten Nullen bezeichnen die alten Messwerte, J₇⁰ verschwindet bis auf die zertifizierte Zentrenungenauigkeit. Der Anker f₈⁰ gleicht den alten Eingangsterm aus und bleibt beim Eingriff konstant. Seine Werte sind −0,212961044 und −0,213664487. Damit beantworten wir eine Kontrollfrage mit bekannten Ausgangslasten. Diese Werte gehen nicht in die Herleitung mit dem Randfeld ein.

| Bei λ = −0,09 | N25 | N26 |
|---|---:|---:|
| w₉−w₈ mit Halterungen | −0,000040065349 | +0,000061917314 |
| w₉−w₈ mit freier Rückwirkung | −0,000040065322 | +0,000061917336 |
| Grösste absolute Stellkraft | 0,130703755 | 0,130703910 |
| Negative Gewichte bei | 6, 11, 12, 13 | 6, 11, 12, 13 |

Wer nur die Gewichte an 8 und 9 abliest, übersieht damit den Verlust der Zulässigkeit im Inneren. Die mathematischen Nullstellen erfüllen die stationären Gleichungen, scheitern aber an den Nebenbedingungen. Die lokal geprüften Lösungen bei −0,09 müssen nicht über einen einzigen regulären Ast mit dem Ausgangspunkt verbunden sein.

### Eine Grenze auf dem vom Ausgangspunkt ausgehenden Ast

Eine eigene Intervallprüfung schliesst für jedes |λ| ≤ 7 · 10⁻⁸ eine lokale Lösung ein. Auf dem gesamten Bereich bleiben die Gewichte positiv, die Ordnung erhalten und w₉−w₈ > 0,0007. Bei |λ| ≤ 6,9 · 10⁻⁸ sind alle Steller zulässig. Bei λ = −7 · 10⁻⁸ liegt bereits P₂₂ über der Grenze.

| Stellerprüfung | N25 | N26 |
|---|---:|---:|
| Obergrenze bis zum Betrag 6,9 · 10⁻⁸ | 9,954 · 10⁻⁸ | 9,954 · 10⁻⁸ |
| Untergrenze für P₂₂ bei −7 · 10⁻⁸ | 1,00975 · 10⁻⁷ | 1,00977 · 10⁻⁷ |

Bei einer stetig wachsenden negativen Belastung wird die Grenze also erstmals zwischen diesen beiden Beträgen erreicht. Eine zulässige Fortsetzung auf diesem Ast bis zum alten Vorzeichenwechsel ist ausgeschlossen. Für andere Anker oder andere Zweige folgt daraus kein globales Verbot.

## 4 · Die Lasten aus dem Randfeld

Wir verwenden das [Feldmodell aus #536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) mit κ > 0, m = 4, eᵢ = pᵢ−1 und ρᵢ = yᵢ−1. Ein Glied hat die Wirkung

    Lᵢ = κ/2 [m(qᵢ−qᵢ₋₁)² − (qᵢ−eᵢ)² − (qᵢ−ρᵢ)²].
    q₇ = a            S_R = L₈+L₉+L₁₀ − κm b q₁₀ + L_T.
    L_T = κ/2 [m(q_T−c)² − (q_T−e_T)² − q_T²]
    e_T = (t_T−t₀)/8−1.

Die drei Daten a,b,c beschreiben Eingang, Endsteigung und Nebenast. Die Gesamtrechnung verwendet U + S_R. Der erste Term in Lᵢ koppelt benachbarte Feldwerte. Die beiden weiteren Terme vergleichen das Feld mit der Linkzeit und dem normierten Gewicht. Die Gleichheit der zwei Steifigkeiten und die Darstellung des Nebenasts durch eine Stufe sind übernommene Annahmen.

### Elimination der vier Feldwerte

Bei festen Zeiten und Gewichten liefert die Variation nach den drei q die Matrix B. Für d = 2m−2 und z = m−2 gilt

    B q = (m a, 0, m b)ᵀ − e − ρ
    B = ((d,−m,0), (−m,d,−m), (0,−m,z))
    det B = m³−12m²+20m−8                (m−2) q_T = m c−e_T.

Bei m = 4 ist die Determinante −56. Beide Teilsysteme sind eindeutig lösbar. Die Ableitung des eingesetzten stationären Felds trägt zur ersten Variation keinen weiteren Term bei, weil die vier Feldableitungen verschwinden. Die effektiven Lasten lauten damit

    q = B⁻¹[(m a,0,m b)ᵀ−e−ρ]
    f = κ(q−e)            g = κ(q−ρ)           L_T′ = κ(q_T−e_T)/8
    J_T + L_T′ = 0.

L_T′ bezeichnet die Reaktion auf t_T. Die gleich grosse Gegenreaktion liegt bei 0. Die sechs Kettenlasten verändern die inneren Zeiten und Gewichte, die ihrerseits e und ρ verändern. Durch erneutes Einsetzen bei jeder Gleichungsauswertung wird diese Rückwirkung berücksichtigt.

### Welche Daten gehen vor dem Eingriff ein?

Bei W₀ = 2048 gelten wie in #536 die drei Stellerbedingungen P₁₅ = P₂₂ = P₁₇+P₂₀ = 0. Äquivalent sind t₁₅ = τ₁₅, t₂₂ = τ₂₂ und t₁₇+t₂₀ = τ₁₇+τ₂₀. Alle vier Stellerkraftgleichungen bleiben erhalten. Als zusätzliche Unbekannte im reduzierten Gleichungssystem dienen q₈, q₁₀ und q_T. Aus der mittleren Feldgleichung und den übrigen drei Zeilen ergibt sich

    q₉ = [m(q₈+q₁₀)−e₉−ρ₉]/(2m−2)
    a = 2q₈−q₉−(f₈+g₈)/(κm)
    b = q₁₀−q₉−(f₁₀+g₁₀)/(κm)
    c = q_T−(2q_T−e_T)/m.

Das reduzierte System hat 37 oder 39 Unbekannte. Zum Start setzen wir die drei Linkzeiten auf eins, die drei Gewichte auf denselben Wert s, t_T auf 10 und die freien Feldwerte auf null. Die übrigen Newton-Startwerte sind grobe Näherungen für den bekannten inneren Zweig. Die Vorwärtsrechnung übernimmt die Graphen und festen Vorgaben. Die gespeicherten Ausgangszeiten, Zielgewichte und Lasten aus #539 übergeben wir ihr nicht. Die Startschätzung und die Wahl des Zweigs sind keine Beweise globaler Eindeutigkeit.

| Ausgangsdaten bei κ = 128 | N25 | N26 |
|---|---:|---:|
| a | −0,041965180 | −0,040942612 |
| b | +0,024647890 | +0,024006959 |
| c | +0,272854775 | +0,036528933 |

Für die Eingriffe werden a,b,c auf 30 Nachkommastellen festgeschrieben. Diese gerundeten Werte definieren die dann verwendete Präparation. Auch bei W₀ erfolgt der nachfolgende Vergleich mit dieser Präparation. Bei Änderung von W werden weder die drei Bedingungen nochmals erzwungen noch die Feldparameter neu angepasst. Der gewählte Stellerzustand bei W₀ ist eine Kalibrierbedingung. Dass er dynamisch aus reinen Anfangsdaten entsteht, ist offen.

## 5 · Was eine frühere Anregung am Rand auslöst

Die erste und dritte Zahl jeder Zeile geben die Last bei W₀ an. Daneben steht jeweils ihre Änderung bei W = 2060 in Millionsteln. κ = 128 und m = 4 bleiben unverändert. Für den Nebenast wird die Reaktion auf die Uhr t_T angegeben.

| Last | N25 | Änderung × 10⁶ | N26 | Änderung × 10⁶ |
|---|---:|---:|---:|---:|
| f₈ | −0,221442477 | +0,933442 | −0,221372132 | +0,933691 |
| f₉ | +0,098588470 | −0,861221 | +0,098968302 | −0,861675 |
| f₁₀ | −0,478039783 | +1,123426 | −0,477536855 | +1,122460 |
| g₈ | −0,573768656 | +3,926503 | −0,573920754 | +3,927201 |
| g₉ | +1,116995839 | −5,105806 | +1,117068040 | −5,106067 |
| g₁₀ | −1,122314041 | +3,958949 | −1,121930742 | +3,958123 |
| L_T′ | −0,000192316 | −0,000080 | +0,000208169 | +0,000175 |

Bei den geprüften positiven Änderungen von W steigen f₈, f₁₀, g₈ und g₁₀. Dagegen sinken f₉ und g₉. Bei negativen Änderungen kehren alle sechs Richtungen um. Dass eine Anregung an 3 mehrere Lasten gleichzeitig ändert, unterscheidet diesen Versuch vom direkten Eingriff an 8.

### Die Änderung der Gewichte

Für feste Präparation verschwindet der konstante Anteil der Feldgleichung in der Differenz. Ist Δ die Änderung gegenüber W₀, gilt exakt

    Δq = −B⁻¹(Δe + Δρ)
    Δf = κ(Δq−Δe)            Δg = κ(Δq−Δρ)
    D = w₉−w₈
    ΔD = s [Δe₉−Δe₈ + (Δf₉−Δg₉−Δf₈+Δg₈)/κ].

Die letzte Identität zerlegt die Gewichtsänderung in den Beitrag der Linkzeiten und den Beitrag der Kräfte. Sie gilt auch für endliche Änderungen. Bei W = 2060 trägt der erste Term in N25 rund 4,83336 · 10⁻¹¹ zu insgesamt 2,70654 · 10⁻¹⁰ bei. Die Lasten sind an die Lösung gekoppelt. Die Identität allein ist deshalb noch kein unabhängiger Vorhersagealgorithmus.

### Gegenrechnung bei denselben sechs Lasten

Wir übertragen die sechs tatsächlich entstandenen Laständerungen auf den jeweiligen Ausgangszustand. Für diesen Vergleich halten wir die früheren Variablen fest und lösen die sechs verbleibenden Gleichungen mit dem Leser aus #539. Das dynamische Randfeld wird dort durch die bereits bestimmten Lasten ersetzt. Beide Rechnungen beginnen mit demselben Gewichtsunterschied.

| W von 2048 auf 2060 | N25 | N26 |
|---|---:|---:|
| D bei 2048 | +0,0000420203765 | +0,0000395037448 |
| ΔD bei gehaltenen Vorgängern | +8,68162 · 10⁻¹⁰ | +8,68959 · 10⁻¹⁰ |
| ΔD mit Rückwirkung | +2,70654 · 10⁻¹⁰ | +2,70664 · 10⁻¹⁰ |
| Quotient gehalten / frei | 3,20764 | 3,21047 |

Die Gewichtsdifferenz selbst ist also bereits im Ausgangszustand deutlich grösser als ihre Änderung. Der Faktor bezieht sich nur auf die Änderung. Die geringere Antwort ist ein Vergleich zweier Gleichgewichte. Sie belegt keine dissipative Dämpfung im Zeitverlauf.

## 6 · Wie weit trägt die Vorhersage?

Die drei Werte κ = 64, 105 und 128 ergeben sechs Präparationen für die beiden Ordnungen. 64 und 128 stammen aus der früheren Studie. 105 wurde bewusst nahe der in [#537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/537) untersuchten Gewichtsübereinstimmung gewählt. Der Vergleich testet die Empfindlichkeit und ist keine unabhängig bestimmte Materialkonstante.

| κ | D bei W₀ in N25 | D bei W₀ in N26 | Nachgewiesener zulässiger W-Bereich |
|---|---:|---:|---|
| 64 | −1,494317 · 10⁻⁴ | −1,521226 · 10⁻⁴ | 2042 bis 2054 |
| 105 | +3,953465 · 10⁻⁸ | −2,513457 · 10⁻⁶ | 2042 bis 2054 |
| 128 | +4,202038 · 10⁻⁵ | +3,950374 · 10⁻⁵ | 2036 bis 2060 |

Über jedes angegebene kontinuierliche Intervall bleibt das jeweilige Vorzeichen erhalten. Die Grenzen sind hinreichende Bereiche. Die maximal zulässigen Intervalle wurden hier nicht optimiert. Für κ = 105 unterscheiden sich die beiden Ordnungen bereits bei W₀. Diese Reihenfolge ist derjenigen der alten direkten Trennprobe entgegengesetzt. Sie hängt von der Modellwahl ab.

Getrennt nachgerechnet werden W = 2036, 2042, 2048, 2054, 2060. Von den 30 Lösungen liegen 22 innerhalb der Stellgrenze. Die acht ausgeschlossenen Lösungen betreffen in beiden Ordnungen bei κ = 64 und 105 jeweils die zwei äusseren W-Werte. Unter den 22 zulässigen Lösungen befinden sich sechs Ausgangszustände und 16 Änderungen. Bei diesen Änderungen ist die Antwort mit gehaltenen Vorgängern um einen Faktor zwischen 2,19 und 3,22 grösser. Bei jedem Wechsel der Steifigkeit wird die Ausgangspräparation aus den gleichen drei Bedingungen neu bestimmt. Das isoliert keinen reinen Effekt von κ.

### Direkte Gegenprobe auch am dynamischen Rand

Um den Beitrag der Feldwahl zu prüfen, addieren wir bei W₀ und κ = 128 den Term λp₈ zur gekoppelten Wirkung. Das Feld reagiert diesmal ebenfalls. Diese vier Zusatzproben gehören nicht zu den 30 W-Fällen.

| λ | Grösster Betrag der Steller in N25 | In N26 | Befund |
|---|---:|---:|---|
| −0,002 | 6,9862 · 10⁻⁸ | 7,1220 · 10⁻⁸ | beide zulässig |
| −0,09 | 3,1452 · 10⁻⁶ | 3,2063 · 10⁻⁶ | beide ausgeschlossen |

Mit dem dynamischen Rand bleiben die Gewichte auch bei −0,09 positiv. Beide Differenzen D bleiben positiv. Die grösste Stellreaktion beträgt mehr als das 31-Fache der Grenze. Hier liegt also ein anderer Ausschlussgrund als bei den vier negativen Gewichten im Versuch mit alten Lasten vor.

## 7 · Wie die Rechnung kontrolliert wird

### Was mathematisch unter Rückwirkung zu verstehen ist

Im linearisierten Gesamtsystem bezeichne u die Änderungen aller anderen freien Variablen einschliesslich Feld und Nebenast. z bezeichnet die sechs Änderungen der Zeiten und Gewichte an 8 bis 10. A,B,C,D sind hier Blöcke der Ableitung des gesamten Gleichungssystems.

    A u + B z = r           C u + D z = s₀
    u = A⁻¹(r−B z)
    (D−C A⁻¹B) z = s₀−C A⁻¹r.

Der Term C A⁻¹B enthält die über die inneren Variablen vermittelte Antwort. Der rechte Term C A⁻¹r überträgt die Anregung an 3. Beide sind für den Vergleich mit einem gehaltenen Rand zu unterscheiden. Wir prüfen die Invertierbarkeit von A, D und der gesamten Ableitung an allen sechs Ausgangszuständen. Für jeden Block liefert die Normschranke für den Defekt der numerischen Inversen einschliesslich Zustandsunsicherheit einen Wert unter 0,00035. Damit ist auch das Schur-Komplement regulär. Die endlichen Änderungen werden mit den nichtlinearen Gleichungen geprüft.

### Vorhersage und getrennte Vollrechnung

Nach der reduzierten Bestimmung der Präparation verwenden wir die quadratische Entwicklung aus #537 für das volle gekoppelte System. R(x,W) sind alle 41 oder 43 Gleichungen, M ist eine angenäherte Inverse am Ausgangspunkt und Q₂ der quadratische Anteil von R in x.

    λ = (W−2048)/13
    V₁ ≈ −13 M E₃                V₂ ≈ −M Q₂(V₁,V₁)
    x̂ = x₀ + λ V₁ + λ² V₂

E₃ greift nur an der Zeitgleichung von Ereignis 3 an. Die Lasten folgen durch Einsetzen in die Feldkräfte. Für |λ| ≤ 1 ist M R(x̂,W) höchstens vom Grad vier. Die fünf Auswertungen bei 0, ±1/2 und ±1 bestimmen die Koeffizienten mit rationaler Rechnung. Die Zeilenschranken für den Fehler verwenden auch die Änderung der Ableitung im Radius 10⁻¹¹. Für die sechs Präparationen bleibt das vorkonditionierte Residuum unter 2,02 · 10⁻¹⁴, der Kontraktionsfaktor unter 0,0042. Damit liegt die Lösung in der geprüften Umgebung und ist dort eindeutig. Für die Steller und das Vorzeichen in Abschnitt 6 werden engere komponentenweise Schranken benutzt.

Vor dem Vergleich werden Lasten, ihre Änderungen und die Stellgrenzen als Intervalle gespeichert und mit SHA-256 erfasst. Die Breite jedes der 210 prognostizierten Lastintervalle liegt unter 5 · 10⁻¹⁴. Die Vergleichsrechnung startet mit dem archivierten Startvektor des ursprünglichen Feldprogramms und löst die vollen Gleichungen einzeln für jeden W-Wert. Die Intervalle umfassen sowohl die Reaktionen aus der Volumenwirkung als auch die Feldkräfte. Der Fingerabdruck belegt die unveränderte Rechenfolge innerhalb des Tests. Er ist keine externe Vorregistrierung.

### Zweite Auslese nur aus der früheren Region

Von jeder Kontrolllösung werden 16 Zeiten und 10 Gewichte aus der kausalen Vergangenheit bis einschliesslich 7 auf 30 Nachkommastellen gerundet. Dazu kommen W und die festen Modellvorgaben. Mithilfe der Schnittgleichungen aus #537 werden die spätere Ordnung aus den zwei Kandidaten, die Feldparameter und die Reaktionen rekonstruiert. Die grösste obere Fehlerschranke der sechs Kettenlasten gegenüber der direkten Rechnung bleibt unter 1,5 · 10⁻²¹. Diese frühen Daten stammen bereits aus einem Gleichgewicht mit Rückwirkung. Dieser Vergleich prüft die Auslese aus denselben Geschichten.

### Prüfung beim Lösen der Halterungen

Für Abschnitt 3 verwenden wir die lineare Näherung entlang der Zusatzlast mit einer Umgebung vom Radius 10⁻¹⁴. Das Residuum auf dieser Geraden ist quadratisch, die Ableitung affin. An den zwei Endpunkten und in der Mitte bestimmen wir die Koeffizienten und schliessen den gesamten Bereich durch eine gleichmässige Kontraktion mit Faktor unter 0,000135 ein. Die Lösung hängt dort stetig vom Parameter ab. Für die grösseren Lasten werden separate kleine Umgebungen um Newton-Zentren geprüft.

### Formaler Umfang

Lean 4.24.0 und Mathlib prüfen 58 Sätze. Feld behandelt die Feldelimination und die virtuelle Arbeit. Schnitt beweist die Eingangsbilanz und den Ausschluss des unbelasteten positiven Endes. Start behandelt die Stellerbedingungen und die Präparation. Rueckwirkung beweist die vollständige lineare Elimination und die endliche Änderung des Gewichtsunterschieds. Zahlen prüft im Lean-Kernel gerundete Vorhersagen, Vorzeichen, Verstärkungsgrenzen und Kontrollen des alten Lastversuchs.

Python prüft mit rationalen Intervallen die konkreten Graphen, die Lösungsbereiche, die Stellgrenzen und die ungerundeten Reaktionen. Der numerische Gesamtbeweis wurde nicht vollständig nach Lean übertragen. Beide Rechenwege sind interne Modellprüfungen. Sie sind keine unabhängige physikalische Messung.

## 8 · Welche Frage bleibt entscheidend?

**Die Randlasten sind im gewählten Feldmodell aus einer gemeinsamen stationären Lösung hergeleitet.** Die positiven Endgewichte benötigen eine Gegenreaktion, selbst wenn wir die gesamte frühere Dynamik freigeben. Bei der zulässigen Anregung an 3 ändert sich die Last an allen drei Stellen. Die Rückwirkung verkleinert die daraus folgende Änderung von w₉−w₈.

**Die bisherige X6-Volumenwirkung wählt die Materialparameter nicht eindeutig.** Schon κ = 64 und κ = 128 mit denselben früheren Stellerbedingungen führen in beiden Ordnungen zu entgegengesetzten Gewichtsunterschieden. Die Bedingungen bestimmen für diese Fälle je eine lokale Präparation. Sie legen die Steifigkeit nicht fest.

Der nächste unterscheidende Versuch sollte κ und m durch eine früher zugängliche Antwort festlegen, bevor ein Zielgewicht oder eine Last an 8 bis 10 bekannt ist. Geeignet zu prüfen wäre die Änderung der vier Stellerkräfte auf zwei verschiedene kleine Anregungen an 3. Zu zeigen wäre zunächst, ob diese Antworten bei unbekannter Präparation die Parameter eindeutig unterscheiden und welche Auflösung nötig ist. Erst dann wäre eine Vorhersage der Gewichtsreihenfolge ohne Auswahl der Steifigkeit prüfbar. **P3 bleibt auf HOLD.**
