# N839 und N841 · Was ändert der dritte Kontakt?

[Interner Prüfplan](Pruefplan.md) · [Originalkern](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/pruefung/kern.py) · Variante II, Λ = 0 vorgegeben

## N839 · Eine notwendige Bedingung für zwei reine Eingänge

**Bereich.** Eine endliche, nichtleere Menge neuer freier Orte wird über zwei verschiedene maximale Kontakte X₁ und X₂ gesetzt. Die einzigen direkten Eingänge aus der alten Ordnung sind diese Kontakte. Jeder neue Ort hat mindestens einen davon in seiner Vergangenheit. Die Stammuhren bleiben wie in [N831–832](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/pruefung/Algebra.md). Die Gewichte sind positiv und die Zeitordnung strikt. Die Höhe zählt die grösste Anzahl **neuer** Orte auf einer Kette.

Für i ≺ j sei cᵢⱼ = Cₙ, wobei n alle verschiedenen Orte im offenen Intervall zählt. Es gilt C = (1, −9, 16, −8), danach null. Setze cᵢⱼ = 0 für fehlende Relationen, mⱼ = Lwⱼ in den Reaktionen und

    Fⱼ = Σᵢ cᵢⱼ(tⱼ−tᵢ)
    Rⱼ = −mⱼ Fⱼ + Σₖ mₖ cⱼₖ(tₖ−tⱼ).

**Erster Ort.** Ein minimaler neuer Ort U mit Uhr u hat nur X als direkte Eltern. Er erhält von einem einfach benutzten Zweig −9(u−r)+16(ℓ−q), von einem doppelt benutzten Zweig 8(u−r)−8(r−q). Dabei ist ℓ < q < r. Jeder direkte Kontakt trägt weniger als u−r bei. Damit gilt für einen gelesenen Kontakt Fᵤ < −17(u−r). Für zwei mit s gemeinsamen Eltern gilt Fᵤ < (−34+26s)(u−r).

Bei s = 0 oder 1 ist also Fᵤ für **jeden** minimalen neuen Ort negativ. Gleiches gilt unabhängig von s, sobald U nur einen Kontakt erhält. Dann verlangt Rᵤ = 0 einen strikt negativen Beitrag von mindestens einem Nachfolger. Nur n = 1 oder 3 kommt infrage. Die Existenz eines solchen Intervalls allein genügt nicht. Insbesondere kann bei Höhe höchstens zwei kein solcher Beitrag auftreten, egal wie viele parallele Nachfolger gewählt werden.

**Sonderfall s = 2.** Bei Höhe höchstens zwei bleibt der Fall, dass alle minimalen neuen Orte beide X erhalten. Hat ein neuer Ort V weitere neue Vorgänger, so sind diese k ≥ 1 Orte Uᵢ sämtlich direkte Eltern von V. Schreibe v für seine Uhr, uᵢ für die ihrer Vorgänger und x₁, x₂ für die Kontaktuhren. Zwischen jedem X und V liegen k Orte, zwischen jedem gemeinsamen r und V genau k+2. Somit

    Fᵥ = Σᵢ(v−uᵢ) + Cₖ[(v−x₁)+(v−x₂)] + 2Cₖ₊₂(v−r).

Für k = 1 ist Fᵥ < −15(v−r). Für k = 2 oder k ≥ 4 ist Fᵥ positiv. Für k = 3 gilt Σᵢ(v−uᵢ) < 3(v−x₁), sodass Fᵥ negativ ist. V ist maximal und müsste Fᵥ = 0 erfüllen. Falls alle neuen Orte minimal sind, erzwingen die positiven direkten Nachfolgerbeiträge an beiden freien X nach der unten angegebenen Kontaktgleichung x₁,x₂ > T. Damit folgt an jedem maximalen U bereits Fᵤ > 16[(u−r)−(r−q)] > 0 wegen T > 2r−q. Auch diese Gleichung scheitert.

Damit gibt es für reine Zweikontakteingänge bis Höhe zwei bei beliebiger Breite keine gemeinsame freie Lösung. Der letzte Fall benutzt die freien X-Gleichungen. Der Beweis umfasst keine weiteren Stammleitungen, keine erzwungenen Uhren und keine hinreichende Bedingung für höhere Schaltungen.

### Bedingte Nichtwiederkehr

Ein von null verschiedenes Fᵤ kann zum Gleichgewicht gehören. In der Kette U ≺ V verlangt es sogar Fᵤ = mᵥ(v−u)/mᵤ > 0. Für eine Aussage über Bewegung ist eine Zusatzannahme nötig. Übertrage versuchsweise nur das Bewegungsgesetz aus [N590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md#L91-L97) auf einen freien Empfänger j, mit Einheitsträgheit und ohne Zusatzkraft. Bleibt Rⱼ an **demselben** Ort während der gesamten Bahn strikt positiv, gilt in der Hilfszeit λ für jedes vollständig durchlaufene Intervall der Länge P > 0

    tⱼ″ = Rⱼ
    tⱼ′(λ+P) − tⱼ′(λ) = ∫[λ,λ+P] Rⱼ(ξ) dξ > 0.

Eine periodische Wiederkehr des Gesamtzustands samt Geschwindigkeiten ist ausgeschlossen. Ein strikt negatives Vorzeichen genügt analog. Bei den beiden Schaltungen aus N833 ist der positive Ort eindeutig wählbar, solange sämtliche Vorzeichenvoraussetzungen fortbestehen. N590 selbst untersuchte andere Anfangsdaten und gab auch die alten Uhren frei. Weder die Erhaltung der Voraussetzungen unter dieser Freigabe noch eine periodische oder aperiodische Entwicklung bei Wachstum ist hier bewiesen. Ein einzelnes Teilsignal könnte sich wiederholen.

## N841 · Drei gewählte X und zwei feste Zweigenden

### Wirkung und Schichten

Die folgenden Gleichungen nutzen den [Schichtansatz N650–657](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/163f4f9b6eaf5778fae228417d87b303484eaa43/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md#L209-L278). A = 137/2, L = 280576/531. An einem freien Ort j ergibt die Gewichtsvariation

    mⱼ = A + Σᵢ cᵢⱼ(tⱼ−tᵢ)²
    Sⱼ = 1024(wⱼ−1/8)² − wⱼ[19+(1062/137)(mⱼ−A)]/2
    ∂Sⱼ/∂wⱼ = 0  ⇔  wⱼ = mⱼ/L,    0 < mⱼ < L.

Die Zeitableitung der Gesamtwirkung liefert bis auf eine gemeinsame positive Normierung die Reaktionen oben. Für festes Gewicht bleibt in der Reaktion der Koeffizient Lwⱼ erhalten. Auf einem von Z erreichten Zweig folgen rückwärts ab r genau q, zweimal ℓ und zweimal κ. Im Originalkern heisst κ die Uhr v. Bei n Zwischenorten oberhalb von r lautet die quadratische Spaltensumme

    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−κ)².

Die zwei direkten r liefern jeweils H₀. Die übrigen erreichten Zweige liefern Hₙ mit n gleich der Anzahl dort ausgewählter Kontakte. Ein ausgelassener Zweig trägt nichts bei, auch kein H₀. Bezeichne mit n₁, n₂, n₃ die Zahlen der einfach, doppelt und dreifach genutzten Zweige. Auf jeder Seite werden drei Kontakte auf höchstens zwei Zweige verteilt. Bis auf Tausch bleiben (2,1) oder (3,0). Daher existieren genau die drei unten aufgeführten Profilformen. Die sechs übrigen X sind mit Z unvergleichbar und bleiben an ihren stationären Zeiten.

### Gemeinsame Gleichungen

Setze xᵢ = T+hᵢ für die drei gewählten X und tZ = T+D. Aus H₀′(T) = 0 folgt

    T = (r−9q+32ℓ−16κ)/8,    M = A + 2H₀(T)
    mᵢ = A + 2H₀(xᵢ) = M + 16hᵢ²
    P(t) = 2H₀(t) + n₁H₁(t) + n₂H₂(t) + n₃H₃(t)
    c = A + P(T),    b = P′(T)/2,    a = 3 + P″(T)/2
    mZ = c + 2bD + aD² − 2D Σᵢ hᵢ + Σᵢ hᵢ²
    RZ = −mZ(b + aD − Σᵢ hᵢ) = 0
    Rᵢ = −16(M+16hᵢ²)hᵢ + mZ(D−hᵢ) = 0.

Die sechs nicht gewählten Kontakte haben nur den ersten Term ihrer Zeitgleichung. Daher erzwingen positive Gewichte dort h = 0. Die Verschiebungen der drei gewählten Kontakte sind wegen D > hᵢ und mZ > 0 strikt positiv. Bei gemeinsamem mZ und D wächst die linke Seite von

    (16M+mZ)hᵢ + 256hᵢ³ = mZ D

streng monoton, denn M > 43. Folglich sind alle drei hᵢ gleich h, auch ohne Symmetrie der Gesamtordnung. Eine unsymmetrische Lösung im zulässigen Bereich ist ausgeschlossen.

### Existenz und Eindeutigkeit

Alle Profile haben a ≥ 3. Mit RZ = 0 gilt

    D = (3h−b)/a,    g = D−h > 0
    mZ(h) = c + 3h² − (b−3h)²/a
    f(h) = 16(M+16h²)h − mZ(h)g = 0
    g′ = 3/a − 1 ≤ 0,    mZ′ = −6g < 0.

Bei h > 0 und g > 0 fällt mZ streng, das Kontaktgewicht wächst streng. Zusammen mit 0 < mZ < L und 0 < M+16h² < L bleibt ein Intervall oder die leere Menge. Auf dem Intervall gilt f′ = 16M + 768h² + 6g² − mZ g′ > 0. Damit ist höchstens eine gemeinsame Wurzel pro festem zulässigem Stammzustand möglich.

| (n₁,n₂,n₃) | Gemeinsame Eltern | a | b gerundet | mZ(0) gerundet | f(0) | f(1/20) |
|---|---:|---:|---:|---:|---:|---:|
| (2,2,0) | 0 | 17 | −4,791715 | 34,493136 | < −9 | > 26 |
| (1,1,1) | 1 | 10 | −9,361494 | 24,686925 | < −23 | > 12 |
| (0,0,2) | 2 | 3 | −13,931273 | −33,635852 | entfällt | entfällt |

Die Randwerte folgen durch Einsetzen der einschliessenden Stammwerte des Kerns. In den ersten beiden Zeilen sind auf [0,1/20] durchgehend g > 0,24 und 24 < mZ < 35 sowie 43 < M+16h² < 44. Die Vorzeichen sichern eine innere Wurzel. In der dritten Zeile ist g konstant positiv, mZ für alle h ≥ 0 strikt negativ. Auch dort gibt es keinen übersehenen zulässigen Zweig. Das Profil entspricht drei verschiedenen Kopien desselben Elternpaars.

### Reaktionen der Stämme und Last

Die Intervalle der alten Ordnung ändern sich nicht. Für jeden früheren Stammort u mit festgehaltener Uhr tᵤ beträgt die Änderung gegenüber dem 207er-Zustand

    ΔRᵤ = Σᵢ cᵤᵢ [mᵢ(T+h−tᵤ) − M(T−tᵤ)] + cᵤZ mZ(T+D−tᵤ).

Die Summe läuft nur über die drei gewählten X. Unterhalb der beiden κ pro Zweig sind alle neuen Koeffizienten null. Die 118 frühen Reaktionen und die 36 Ziele bleiben damit unverändert. Beide p sind unvergleichbar mit den neuen Anschlüssen. Die Lastkontrolle lässt sich auch grob nach oben abschätzen. Jeder Zweig trägt zuvor drei identische Kontaktbeiträge, unabhängig von der Matrix. Die Ausgangsbeträge an κ, ℓ, q, r liegen im Kern jeweils unter 1 450. An diesen Orten gelten 0 < T+h−tᵤ < 1,61 und 0 < T+D−tᵤ < 2,6 für wirksame Beiträge. Mit |cᵤⱼ| ≤ 16 und mᵢ−M < 0,04 folgt

    |ΔRᵤ| < 3·16·(44/20 + 0,04·1,61) + 16·35·2,6 < 1 600.

Damit bleibt der bisherige Spitzenbetrag am geschützten A6 von rund 22 324,013 unter 25 000. Die Rechnung setzt die unveränderten Stammzeiten voraus und liefert keine Bahn zu diesen stationären Zuständen.
