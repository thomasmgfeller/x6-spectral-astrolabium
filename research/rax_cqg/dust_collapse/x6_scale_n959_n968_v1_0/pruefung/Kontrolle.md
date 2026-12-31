# N960 und N962 · Zwei Kraftrichtungen und eine Spur bei zentriertem B

[Prüfplan](Pruefplan.md) · [Eigenständige Rechnung](kontrolle.py) · [Bruchwerte](kontrolle.json)

**Beide Kraftstossgrenzen sind bestätigt.** Die gewählte Feder beschleunigt und bremst auf derselben Bahn. Auch ein anfangs zentriertes B hinterlässt bei zulässig ausgelenktem R im Arbeitsvorrat eine exakte Antwortspur. Der Befund betrifft das Modell und setzt keinen realen Energiesensor voraus.

## Eingänge und erste Grenze

Es gelten ρ = 1, μ = 5·10⁻¹¹, ε = 10⁻⁶, η = 10⁻⁵, ℓ = 5·10⁻⁸, L = 3,40925·10⁻⁶. In der neuen Stufe messen wir τ ab t₂, T = t₃−t₂, S = q+r, U = S′, G = μU′ und J = ∫|G| dτ. Der Index 2 oder 3 bezeichnet hier die jeweilige Schaltkante. Das Integral bezieht sich auf eine Summe von Relativkoordinaten. Die räumlichen Impulse beider Paare können jeweils erhalten bleiben.

Zuerst gilt wie in [N949](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fa972b1e758ee0c087c4f0a38f3879e4852a7902/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/pruefung/Grenze.md) für den direkten Fall 003120210/64 mit r(0)=ε und v(0)=0 nach [N940](ruecklauf.json)

    q₂ ≥ q_min > 3,428069·10⁻⁶,    |u₂| ≤ u_max < 0,000022321.
    T ≤ T_max = 9ε/(1−η) + ℓ.
    μ(S₃−S₂−T U₂) = ∫(T−τ) G dτ.

Bei S₃ ≤ L+ε muss J ≥ μ[(q_min−L)/T_max−u_max] > 1,028·10⁻¹³ gelten. Ohne Summenweg ist G null. Der alte Ausschluss bleibt gültig.

## Andere Präparation für die kürzeste Frist

In der gleichen Matrix ergibt Tripel 64 die positive freie Antwort. Wie bei der [synchronen Kontrolle](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/pruefung/Probe.md) starten die B-Körper bei ±ε mit den jeweiligen Geschwindigkeiten +η und −η. Die beiden direkten Kontakte von A haben gleiche Zeiten und Koeffizient 0,002. Das Relativtempo von B bleibt bis zur Übergabe mindestens 2η, da A mit mindestens 0,0198 eintritt und der Kontakt die Geschwindigkeiten angleicht. Die alte Feder startet ohne Hub und beide Hebel haben Wert 1000. C startet zentriert in Ruhe. Im elastischen Puls teilen sich die Tempi im Verhältnis (1+cos ωτ) zu (1−cos ωτ). Damit ist q−h/1000 ab dem Einrücken bis t₂ nicht fallend. Seine Ableitung ist erst das C-Tempo, dann das B-Tempo und im alten Rücklauf null.

Aus [Kontakt](kontakt.json), [Speicherdauer](elastik.json) und der Hubgrenze des geschlossenen Zweigs folgt mit den jeweiligen Untergrenzen für Übergabezeit, freies Tempo und Speicherdauer

    q₂ ≥ 2ε + 2η t_Ü,min + u_frei,min t_Speicher,min − |h|_max,Ende / 1000
       > 3,506041·10⁻⁶.

R läuft bis t₂ frei. Nun wählen wir r(0)=ε und v(0)=η. Der Schieber startet bei −ε mit Tempo 1+η. Die Markenfehler sind (0,+ε,−ε), die Verzögerungen (0,ℓ,0). Dieselbe Bahn liefert

    t₁ = 0,010005/(1+η),  t₂ = 0,010030/(1+η)+ℓ,  t₃ = 0,010035/(1+η).
    T = 5ε/(1+η)−ℓ,   D = S₂−L−ε = q₂+ηt₂−L,   D/T > 0,0398166.

Die Endlagen erfordern U ≤ −D/T zu einem Zwischenzeitpunkt. Mit U₂ ≥ η−u_max und U₃ ≥ −0,000970 folgt für den Betrag der negativen Kraft integriert vor diesem Zeitpunkt sowie die positive Kraft integriert danach

    J₋ ≥ μ(D/T+U₂) > 1,9902·10⁻¹²
    J₊ ≥ μ(D/T+U₃) > 1,9423·10⁻¹²
    J ≥ J₋+J₊ > 3,9325·10⁻¹².

Partielle Integration liefert unabhängig von der Lage dieses Zeitpunkts

    ∫(2τ/T−1) G dτ = μ[2(S₂−S₃)/T + U₂ + U₃] > 3,9325·10⁻¹².

Das Integral des Gewichtsbetrags ist T/2. Daraus folgt sup |G| > 1,5889·10⁻⁶. Alle diese Bedingungen sind notwendig. Sie setzen unveränderte Vorbereitung, Zeitfenster und stetige Geschwindigkeiten voraus.

## Unabhängige Endkontrolle und wirklicher Vorzeichenwechsel

Für y = S,z und die zugehörigen Raten a,b löst die Rechnung das Anfangswertproblem mit H(τ) = (exp(−aτ)−exp(−bτ))/(b−a). Es gilt

    y  = [(b exp(−aτ)−a exp(−bτ))/(b−a)] y₂ + H y′₂
    y′ = −ab H y₂ + H′ y′₂.

Beide alten Zweige und der freie Vorlauf von R liefern |y₂| ≤ X < 6,063·10⁻⁶ und |y′₂| ≤ P < 0,000032321. Die Rechnung halbiert jedes a-Intervall, lässt b frei im ganzen Band und begrenzt den Nenner durch b_min−a_max des Teilbereichs. Sie nutzt für beide Exponentialterme die kürzeste Dauer und für H nur den positiven Term als obere Grenze. Rücktransformation liefert für den gesamten Fehlerkasten |q₃|, |r₃| < 3·10⁻¹² und |u₃|, |v₃| < 7,1·10⁻⁶ für B und R. U am Ende ist im Betrag kleiner als 1,59·10⁻⁷.

Auf der eben bezeichneten kurzen Bahn gilt bei τ=0+ bereits G = −μ[ab S₂+(a+b)U₂] < −0,00486. Bei d = 2·10⁻⁷ ist H(d) als Faltung mindestens d exp(−bd). Aus |H′(d)| ≤ 1+bd folgt U(d) < −7,15. Das spätere Endtempo verlangt positive Kraft nach d. Durch Integration vor und nach d folgt für diese Feder J ≥ μ[U₂ + U₃ − 2U(d)] > 7,14·10⁻¹⁰.

## Zweite Gegenprobe zur Information

Jetzt starten B und C zentriert in Ruhe. Beide Kontakte bleiben direkt und synchron, die Hebel gleich 1000 und der anfängliche Hub null. R beginnt bei r = +ε oder −ε in Ruhe. **Innerhalb jedes Ja/Nein-Paars bleibt r gleich.** Für q an t₂ gilt mit σ als Vorzeichen der Antwort

    l = 1,309·10⁻⁶ < σq < 1,46·10⁻⁶ = H_q.

Unten genügt dieselbe Rechnung mit σ(q−h/1000) ohne die zwei B-Startterme. Oben summiert der Code die Beträge der Wege im A-Kontakt (höchstens halbes A-Tempo mal maximale Kontaktdauer einschliesslich Verzug), beim freien Speichern, im Puls, beim Nachlauf und im alten Rücklauf. Die 64 positiven und 232 negativen direkten Eingaben erlauben je Referenzlage 14 848 Vergleiche, beispielsweise 003120210/64 und 012111210/13.

Setze k = K_S+K_z ≤ 935 und g = K_S−K_z ≥ 168. Beide Federn zusammen kosten beim Eingriff V(q,r) = k(q²+r²)/2 + g q r. Auch k X²/2 bleibt unter der aktiven Startreserve. Für Δ = W_Nein−W_Ja folgt bei identischem Schieber, gleichen Raten und gleichem λ

    exp(λT) Δ(r) = k(q_Ja²−q_Nein²)/2 + g r (q_Ja−q_Nein).
    sign(r) exp(λT) Δ(r) ≥ 2·168 ε l − 935(H_q²−l²)/2 > 2,44·10⁻¹⁰.

Selbst mit dem grössten λ und T gilt |Δ(r)| > 1,16·10⁻¹⁴ für beide Referenzlagen. Subtrahiert man zusätzlich die beiden Paarunterschiede, fällt der quadratische Anteil heraus. Mindestens einer der Beträge ist grösser als 2,08·10⁻¹⁴. Die Regel zur exakten Unabhängigkeit ist damit bereits an W verletzt. Eine gemeinsame Nullanzeige anderer Koordinaten kann diese Spur nicht ausschliessen. Ihre technische Auslesbarkeit bleibt ungeklärt.

Die Rechnung verwendet nur ältere Eingangsdaten, keine Resultate der neuen Hauptrechnung. Für 0 ≤ x < 32 schliesst die positive Exponentialsumme bis Grad 80 mit Rest höchstens (x⁸⁰/80!) x/(81−x) nach Kehrwertbildung exp(−x) ein. Alle Vergleiche erfolgen mit Brüchen. Die Endhüllen in der JSON-Datei sind auf 24 Nachkommastellen nach oben gerundet.
