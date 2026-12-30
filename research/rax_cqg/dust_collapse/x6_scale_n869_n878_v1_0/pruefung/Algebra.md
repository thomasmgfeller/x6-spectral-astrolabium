# N869–N871 · Die Last am Eingang und die Bewegung am Ausgang

[Prüfplan](Pruefplan.md) · [Gleichungen des Ausgangsmodells](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/19b1e1b200cceef20650647357866e2fc1251440/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/pruefung/Algebra.md) · [Intervalle aus N866](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/19b1e1b200cceef20650647357866e2fc1251440/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/pruefung/bilanz.json)

## N869 · Warum die ursprüngliche Stütze vom Unterbau abhängt

Die Striche bezeichnen Ableitungen nach der Hilfszeit λ. Variante II mit vorgegebenem Λ = 0. Die Ordnung bleibt fest. Für eine freie Gewichtsspalte mit Endargument t und Vorgängeruhren tᵢ schreiben wir

    A = 137/2,   L = 280576/531,   C = (1, −9, 16, −8, 0, …)
    cᵢⱼ = Cₙ  mit n Orten im offenen Intervall i ≺ j
    mⱼ(t) = L wⱼ(t) = A + Σᵢ cᵢⱼ(t−tᵢ)²
    Fⱼ(t) = Σᵢ cᵢⱼ(t−tᵢ)
    Vⱼ(t) = mⱼ(t)²/4 − L²/256.

Das reduzierte Potential liefert am Ende −mⱼFⱼ und am jeweiligen Vorgänger +mⱼcᵢⱼ(t−tᵢ). Die Einheitsträgheit der Uhren und die Bewegung durch diese Kräfte sind Zusatzannahmen. Die acht fest gewichteten Stammspalten bleiben unverändert.

Schreibe z für Z, u für eine der drei zunächst identischen U und y für W. Vor der Änderung wirkt auf jede freie U-Uhr

    R_U = −m_U(u) F_U(u) + m_W(y−u)
    m_W = A + 3(y−u)² − 8(y−z)²
    F_W = 3(y−u) − 8(y−z)
    y″ = f(y,u,z) = −m_W F_W.

In m_W(y−u) steht m_W als Faktor. Bei U gehen neben Z die drei X mit Koeffizient −9 und die erreichbaren Stammbeiträge ein. Teilen sich die X einen Vorgänger, so ändert sich die Zahl der Zwischenorte in dessen Intervall bis U. Entsprechend ändern sich m_U und F_U. Zum Festhalten wäre die Kraft −R_U erforderlich. Bei W fehlen die direkten Beiträge der Vorgänger von Z wegen der drei parallelen U. Der Umweg über die Bewegung der U bleibt offen.

Bei konstantem z, Start aus Ruhe und gleichen U ist am Start

    P = ∂ᵧf = 5m_W − 2F_W²
    Q = ∂ᵤf = 3m_W + 6(y−u)F_W
    y⁽⁴⁾ = P f + Q R_U.

Die Ableitung nach u verschiebt alle drei U gemeinsam. Die Terme der zweiten Ableitungen von f fallen wegen der verschwindenden Geschwindigkeiten weg. Mit y−u = 0,02 und y−z = 0,05 gilt m_W = 68,4812, F_W = −0,34 und Q = 205,4028. Der Term P f ist profilunabhängig. Die folgenden gröber gefassten Einschliessungen stammen aus N866 (RU_initial).

| Gemeinsame direkte Eltern der drei X | R_U(0) je U |
|---:|---:|
| 0 | [705,03629 / 705,03630] |
| 1 | [788,69497 / 788,69498] |
| 2 | [868,63986 / 868,63987] |

Daher unterscheidet sich die vierte Ableitung trotz gleichem Z. Das ist ein Hindernis für die verlangte Gleichheit der Bahnen ab Start. Für analytische Lösungen auf dem gemeinsamen Zeitbereich schliesst es auch identische Bahnen auf jedem offenen Teilfenster aus.

## N870 · Welche Zusatzkräfte diese Abhängigkeit erhalten

Bleiben die ursprünglichen Spalten, die Einheitsträgheiten der U und die W-Gleichung erhalten, setze uⱼ″ = R_Uⱼ + Gⱼ. Im obigen Versuch ist der Beitrag der U am Start nun

    (Q/3) Σⱼ (R_Uⱼ + Gⱼ) = Q R_U + (Q/3) Σⱼ Gⱼ.

Schon eine profilunabhängige Summe der drei Startkräfte lässt die Differenzen unverändert. Dies erfasst stetige Regler mit gleichen internen Startdaten, die anfangs nur identische Uhrwerte und Geschwindigkeiten sehen. Vorausgesetzt sind reguläre Bahnen mit den verwendeten Ableitungen. Die Aussage erfasst keine beliebigen Kraftsensoren, impulsiven Eingriffe oder geänderten kinetischen und potentiellen Kopplungen.

Bei der Federkontrolle trägt jeder Anschluss eine zusätzliche freie Masse mit Koordinate a. Es gilt

    u″ = R_U + 1000(a−u),    1000 a″ = −1000(a−u)
    a(0) = u(0),    a′(0) = u′(0) = 0.

Die Anfangskraft verschwindet. Die rechte Seite ist polynomial. Für jede gemeinsame Existenzstrecke gilt daher das analytische Argument aus N869. Die Kontrolle scheitert an A, unabhängig von der späteren Federbewegung. Das ist eine analytische Widerlegung und keine numerische Zeitreihe.

## N871 · Zwei bewegliche Koordinaten pro U

Die untersuchte Erweiterung ändert die Kraftübertragung gezielt. Jeder der drei U-Orte erhält einen frei gleitenden Eingang v der Trägheit M = 1000. Die Ausgangsuhr u hat weiter Trägheit eins. Beide beginnen bei T + 0,53 aus Ruhe. Es gibt weder eine Verbindung zu einem festen Lager noch eine Feder zwischen den beiden Koordinaten. Die Aufteilung lässt sich mit dem relativen Weg ξ = v−u schreiben.

    K_U = u′²/2 + M(u′+ξ′)²/2
    V_U = m_U(u+ξ)²/4 − L²/256.

Die kinetische Matrix in (u,ξ) hat die erste Zeile (1+M,M), die zweite (M,M) und Determinante M > 0. Sie ist positiv definit. Die Spalte W verwendet weiterhin u. Der Anschluss benötigt ausschliesslich die bisherigen Schichtdifferenzen an seinen Eingängen, den relativen Weg und den vorhandenen W-Anschluss. Kein Zeitplan und kein Profilwert steuern die Bewegung. Die Schichtkoeffizienten sind dieselben fest verdrahteten Koeffizienten wie zuvor.

Schreibe mᵥ = m_U(v), Fᵥ = F_U(v). Variation nach u und ξ ergibt je U

    (1+M)u″ + Mξ″ = −mᵥ Fᵥ + m_W(y−u)
    M(u″+ξ″)      = −mᵥ Fᵥ.

Somit bewegen sich beide Koordinaten frei unter ihren jeweiligen Kräften.

    u″ = g(y,u,z) = m_W(y−u),     M v″ = −mᵥ Fᵥ.

Die frühere Eingangslast beschleunigt jetzt den Schieber. Jeder Vorgänger i erfährt +mᵥ cᵢU(v−tᵢ). Die Summe dieser Kräfte gleicht M v″ genau aus. Der Ausgang tauscht seinen Impuls über die W-Spalte aus. Die drei Eingänge laufen untereinander gleich, ebenso die drei Ausgänge, jeweils durch Eindeutigkeit und gleiche Anfangsdaten. Für die gewählten X mit xᵢ = T+hᵢ folgt zusammen mit Z und W

    hᵢ″ = −16mᵢ hᵢ + m_Z(z−xᵢ) − 27mᵥ(v−xᵢ)
    z″  = −m_Z F_Z + 3mᵥ(v−z) − 8m_W(y−z) + G_Z
    y″  = −m_W F_W.

Die übrigen X bleiben bei T. G_Z verschwindet in C. In A und B ergänzt G_Z die innere Reaktion auf 2b. Für jeden Stammort werden die drei betroffenen Spalten ebenfalls bei v ausgewertet. Die 198 Stammorte benötigen weiter die Gegenkräfte zu ihren vollständigen Reaktionen. Die paarweise Aufhebung gibt die Kontrolle

    Σᵢ hᵢ″ + z″ + 3u″ + 3M v″ + y″ = Σ Stammkräfte von aussen + G_Z.

Die Gewichtskontrolle bei u ist eine zusätzliche Diagnose. Nur die Spalte bei v wirkt auf die Dynamik. Beide Wege müssen zwischen Z und W bleiben, gegeneinander sind sie ungeordnet. Die graphische Abschirmung der W-Spalte bleibt erhalten. Das Signal von Z erreicht W durch den direkten Schichtterm mit Koeffizient −8. Es läuft nicht durch eine mechanische Kopplung von v nach u. Die exakte Trennung beruht auf dem idealen Wegfall dieser Kopplung, nicht auf einer unendlich grossen Trägheit. Die endliche Trägheit begrenzt die Drift des Eingangs und beeinflusst über die Rückwirkung auch Z. Eine Herleitung dieser Aufteilung aus der unveränderten Ein-Uhr-Wirkung fehlt.

## N872 · Analytische Kontrolle der Differenz

Bei vorgegebenem z ist das Paar (y,u) mit rechten Seiten (f,g) geschlossen. Seine Startdaten sind für alle Eingaben gleich. Die polynomialen Gleichungen sind lokal Lipschitz-stetig. Die eingeschlossenen Ortsbereiche begrenzen auch die Kräfte und damit auf dem endlichen Intervall die Geschwindigkeiten. Damit erhält man eindeutige Fortsetzung und bei gleicher Vorgabe exakt dieselben Ausgangsbahnen. Das beweist A auf dem durch die Rechnungen gesicherten Zeitraum.

Vergleiche mit der Lösung (yᵣ,uᵣ) für konstantes z₀ und bewegliche Ausgänge. Setze e = y−yᵣ, q = u−uᵣ, d = z−z₀. Die Anfangsdifferenzen und Anfangsgeschwindigkeiten verschwinden. Neben P und Q gelten

    N = −∂z f = 8m_W + 16(y−z)F_W
    ∂ᵧg = Q/3,    ∂ᵤg = −m_W − 6(y−u)²,    ∂z g = 16(y−z)(y−u).

Begrenze auf einer gemeinsamen konvexen Hülle die beiden absoluten Zeilensummen der Ableitungen nach (y,u) durch B und die Beträge der beiden z-Ableitungen durch D. Für H = 0,010 und B H²/2 < 1 setze

    K = (D H²/2)/(1−B H²/2).

Bei festem Vorzeichen der Z-Beschleunigung wächst |d| monoton. Für jedes t ≤ H ist das Supremum S(t) von max(|e|,|q|) bis t durch zweimalige Integration beschränkt.

    S(t) ≤ (t²/2)(B S(t) + D |d(t)|) ≤ K |d(t)|.

Die letzte Schranke folgt durch Auflösen nach S(t) und Einsetzen der erhaltenen Schranke in den mittleren Ausdruck. Für σ = sgn(z″) in einem Signalversuch und N ≥ N₀ > B K folgt durch Integration der Ableitungen längs der Verbindungsstrecke

    −σ e″ ≥ (N₀ − B K)|d|
    −σ e(t) ≥ (N₀ − B K) min|z″| t⁴/24.

Dies kontrolliert beide Vorzeichen im ganzen Fenster einschliesslich der Rückwirkung des beweglichen Ausgangs. Im Nullversuch gilt e = 0 exakt. Die Schranken für die Hülle, die Z-Beschleunigungen und den Fehler der externen Referenz sind zusätzlich rechnerisch zu prüfen.
