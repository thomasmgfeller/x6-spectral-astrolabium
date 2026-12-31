# N959 · Verbindlicher Prüfplan für den zusätzlichen internen Kraftweg

31. Dezember 2026 · CST-DUST-MC-001 Variante II · Λ = 0 vorgegeben · P3 HOLD. Modellgrössen. Grundlage ist [#699](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/fa972b1e758ee0c087c4f0a38f3879e4852a7902/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/pruefung). Dessen Pruefplan.md und Altplan.md einschliesslich der vollständigen Vorstufe, aller Toleranzen und Lastgrenzen bis H = 0,010 und bis zum zweiten Schaltende t₂ gelten weiter. N943 und N953 bleiben STOP, ihre gesperrten Folgeschritte bleiben NOT_RUN.

## Hypothese und Aufbau

Kann eine zweite, gleichsinnig übersetzte Feder mit Dämpfer beide Relativlagen neutralisieren, während C sein Signal behält und eine lokale Entladung den Arbeitsrest von der Antwort unabhängig macht? Geprüft wird dieselbe ab H getrennte Empfangseinheit. Kein Tausch, kein Eingriff von aussen, keine Rückstellung der Vorstufe angenommen.

Je zwei Körper B, R mit Masse je 10⁻¹⁰, reduzierte Masse μ = 5·10⁻¹¹ je Paar, ρ = 1, ν = μ/2. q,u und r,v sind Relativlagen und Relativtempi. R startet mit ruhender Mitte bei null, |r(0)| ≤ ε = 10⁻⁶, |v(0)| ≤ η = 10⁻⁵ unabhängig, frei bis t₂. B und C wie bisher. Schieber der Masse eins ab Start x in ±ε mit Tempo 1 ± η, Marken 0,010004 / 0,010028 / 0,010035 mit je unabhängig ±ε und Verzögerungen in [0, ℓ], ℓ = 5·10⁻⁸. Erste positive Querung je Marke löst lokal aus. t₁ bis t₂ wie N940. Ab t₂ alter Hub h fest, C frei, beide neuen Wege gemeinsam bis t₃ aktiv. t₂ spätestens 0,010031 und t₃ spätestens 0,010038. Die sieben Millionstel Nennzeit bewahren den bisherigen Spielraum für C und erlauben viele Dämpfungszeiten.

## N960 · Kraftgesetz

Zwei symmetrische masselose Differentialgetriebe mit festen Nullabständen aus der Geometrie, eines mit umgekehrter R-Übersetzung. Keine Mittenkraft. Für z=q−r und S=q+r jeweils eine zuschaltbare Feder mit viskosem Dämpfer. Für y=z,S gilt F_y=−K_y y−D_y y′, K_y=ν a_y b_y, D_y=ν(a_y+b_y). Auf die beiden B-Körper wirken ±(F_z+F_S), auf R ±(F_S−F_z). Damit G=μS″=2F_S. Alle vier Raten unabhängig, je Bahn konstant, in Millionen pro Modellzeit

    a_z ∈ [3,4;3,6]   b_z ∈ [3,8;4,0]   (N950)
    a_S ∈ [4,4;4,6]   b_S ∈ [4,8;5,0].

Die schnellere Summenbewegung soll den bisherigen freien Drift vor der engsten Frist abbauen. Herstellungsfehler in den Raten wie bisher, keine zusätzlichen unabhängigen Fehler in K und D. Zu Beginn und nach Öffnen sind beide neuen Federn entspannt. Keine Impulssprünge, alte ideale lokale Schaltkanten mit endlichen Arbeitsbuchungen und ohne zeitlich aufgelöste Umschaltung.

## N961 · Arbeit, Wärme und Information

Der interne Vorrat W(0)=10⁻⁶ hat einen unberührten Teil 9,5·10⁻⁷ und einen aktiven Teil E(0)=5·10⁻⁸. Letzterer bezahlt bei t₂ die Summe der beiden Spannenergien V=Σ K_y y²/2. Bis t₃ entlädt ein lokales Verlustglied den verbleibenden aktiven Teil in Q. Modell eines symmetrischen internen Energiespeichers mit linearer Relaxation E′=−λE, λ unabhängig in [1,0;1,1]·10⁶. Das gibt mehrere Zeitkonstanten zur Angleichung ohne Antwortabfrage. Währenddessen Q′=λE+Σ D_y(y′)². Bei t₃ fliesst V vollständig nach Q, Entladung aus, E bleibt am Gerät. Keine zusätzliche Löschung und keine freie Entsorgung. Q startet in [0,10⁻⁶], enthält auch N940 und wird bei t₃ isoliert. Nur C und Q dürfen die Antwort behalten. W einschliesslich E, Federenden, Mitten, Halter, Abgriffe, Schieber und Schalter zählen zur gemeinsamen Prüfung. Energie und Impuls aller Teile, Schaltarbeit, Kraftspitzen, Grenzen der Idealisierung und Rückwirkung ausweisen.

## N962 · Kriterien und Gegenproben

- Am Ende |q| ≤ 3,40925·10⁻⁶, |u| ≤ 0,00096, |r| ≤ ε, |v| ≤ η, |h| ≤ ε. Ab Abruf durchgehend |q_C| ≤ 3,40925·10⁻⁶ und |u_C| ≤ 0,00096 bei neutraler Antwort, sonst korrekte Richtung mit 0,0093 ≤ |u_C| ≤ 0,025. Während der neuen Stufe |q|,|r| < 10⁻⁵, |h| < 10⁻⁴, Einzelwege < 0,041, Schieber |x| < 0,011, Einzelkräfte im Bewegungsgesetz < 25 000, Einzelenergien < 1. E,W ≥ 0, Q am Ende ≤ 2·10⁻⁶.
- Gemeinsame Messboxen an identischen Nicht-Signal-Präparationen bei Ja und Nein, insbesondere synchron direkt mit zentriertem B und mit q(0)=2ε, jeweils u(0)=r(0)=v(0)=0. Für q,r,h unabhängig ±ε wie die mechanischen Marken, für Relativtempo ±η wie die Präparation und für Impulse mit zugehöriger Masse skalieren. Modellauflösung. Überlappung belegt keine exakte Löschung. Disjunkte Anzeigen widerlegen Neutralität. Ohne spezifizierte Auflösung ist exakte Unabhängigkeit erforderlich, insbesondere bei W. Auch exakte Restspuren unter der Auflösung benennen.
- Gesamte gemeinsame Fehlermenge mit 55 Matrizen, 296 Eingaben, 13 320 Zuordnungen, fünf Ansteuerungen, Null, Kreuzung und Unterbruch an beiden Verbindungen. Rationale oder gesichert nach aussen begrenzte Hüllen und unabhängige Gegenrechnung. Kontrollen ohne Summenweg, N943, N953 und 003120210/64. Alte Kraftstossschranke und vermutete Verschärfung für den synchronen direkten Fall mit r(0)=ε, v(0)=η, x(0)=−ε, Tempo 1+η, Fehlern +ε,−ε und Verzögerungen ℓ,0 an Marken 2,3 unabhängig herleiten. Betragsintegral, Spitze und beide Kraftrichtungen auf derselben Bahn prüfen.

## N963 · Bindende Regel

PASS ausschliesslich bei gemeinsamem Nachweis aller Bedingungen, STOP bei einem zulässigen Gegenbeispiel, sonst OFFEN. Keine Lockerung nach Auswertung. Datierten Entscheid samt Nachweisstand separat vor jeder Folgeprüfung festschreiben. Nur bei PASS folgen N964 erneute Nutzung derselben Zelle, N965 identische Folgeeingabe zunächst Null nach gegensätzlichen Vorgeschichten und wechselnde Eingaben, N966 kumulierte Information, Wärme und Drift, N967 Wiederholungsgrenze. Sonst einzeln NOT_RUN. N968 immer als Abschluss. Keine Gleichsetzung einer einzelnen Rückstellung mit einem Zyklus.
