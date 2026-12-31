# N952 · Zwei bewegliche Paare und eine erhaltene Summe

[Prüfplan](Pruefplan.md) · [Rechnung](probe949.py) · [Rationale Grenzen](probe949.json)

**Am erlaubten Start 003120210/64 erreicht die Referenz r > 2,2523·10⁻⁶ bei einer Grenze von 10⁻⁶.** Der gemeinsame Zielbereich ist schon aufgrund der Summe der Lagen unerreichbar.

## Prüfung ohne Lösung des neuen Federproblems

Schreibe S = q + r und P = μ(u + v). Diese Summe zweier Relativimpulse ist vom räumlichen Gesamtimpuls der vier Körper zu unterscheiden. Aus den beiden entgegengesetzten Kräften folgt P′ = 0. Die Schaltkanten übertragen keinen Impuls. Für Δ = t₃ − t₂ gilt daher exakt

    S(t₃) = q(t₂) + r(t₂) + Δ P(t₂)/μ.

Die Marke bewegt sich auf derselben Schieberbahn. Der Anfangsort fällt in der Differenz weg. Mit ε = 10⁻⁶, η = 10⁻⁵ und ℓ = 5·10⁻⁸ gilt

    (7ε − 2ε)/(1 + η) − ℓ ≤ Δ ≤ (7ε + 2ε)/(1 − η) + ℓ.

Für die [Vorbereitung des Zeugen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/pruefung/Probe.md) starten die B-Körper bei (+ε,−ε) mit (+η,−η). Beide Anschlüsse sind direkt, die A–B-Kontakte synchron mit Koeffizient 0,002. Wähle die alten Hebel beide 1000, C zentriert in Ruhe und den Hub zu Pulsbeginn null. Die freie Antwort ist positiv. Die Referenz startet mit r(0) = ε und v(0) = 0. Diese Randwerte sind zugelassen.

Bis zur Übergabezeit T an B gilt u ≥ 2η, da die synchrone Kopplung die B-Differenz in Richtung der grösseren positiven A-Differenz bewegt. Der anschliessende freie Speicherabschnitt mit Dauer τ hat mindestens das Tempo L aus [kontakt.json](kontakt.json). Beim elastischen Puls mit Eintrittstempo U sind u und u₃ gleich U(1 ± cos(ωt))/2 und damit beide nichtnegativ. Für I = q − h/1000 gilt I′ = u₃ im Puls, I′ = u danach bei geklemmtem Hub und I′ = 0 im Rücklauf. Folglich

    q(t₂) ≥ 2ε + 2η T + L τ − |h(t₂)|/1000 > 3,50508·10⁻⁶.

Die Rechnung verwendet die unteren Zeitgrenzen aus kontakt.json und [elastik.json](elastik.json) und die Schranken für Hub und Tempo aus [ruecklauf.json](ruecklauf.json). Mit |u(t₂)| < 0,000023 und Δ < 10⁻⁵ folgt

    S(t₃) > 4,5048·10⁻⁶ > (3,40925 + 1)·10⁻⁶.

Damit scheitert die gemeinsame Rückstellung unabhängig vom genauen Verlauf der neuen inneren Kraft, solange diese die obige Impulssumme erhält. Der Schluss betrifft die wirklichen Modelllagen. Die Toleranz einer Anzeige ändert die zulässigen Betriebsgrenzen nicht.

## Welches Paar verfehlt das Band?

Mit z = q − r erfüllt y = z′ + b z die Gleichung y′ = −a y. Einmalige Integration von z′ + b z = y ergibt für α = 3,4·10⁶ und Anfangswerte am zweiten Schaltende

    |z(t₃)| ≤ exp(−αΔ) (|z₂| + Δ (|u₂| + b|z₂|)).

Hier wurde v₂ = 0 gewählt. Für |z₂| genügt die obere B-Lagegrenze plus ε. Eine positive Taylor-Teilsumme bis Grad 41 bei α·4,94·10⁻⁶ begrenzt exp(αΔ) von unten. Das ergibt |z(t₃)| < 1,1·10⁻¹⁰ und r(t₃) = (S(t₃) − z(t₃))/2 > 2,2523·10⁻⁶. Selbst die kleinste zulässige Anzeige von r liegt damit über der erlaubten Lagegrenze.

## Gegenkontrolle zur Auslesbarkeit

Nun starten B und R beide zentriert in Ruhe. Die übrige synchrone Präparation bleibt gleich. Für jede der 296 freien Auswahlen sei σ die Richtung der Antwort. Die vorangehende Monotonie gilt für σ I. Für die Untergrenze entfallen die Terme 2ε und 2η T. Für die Obergrenze genügt vom ersten Kontakt bis T die halbe maximale A-Differenz mal Kontaktdauer einschliesslich Schaltverzug. Anschliessend werden freie Speicherung, Pulshub der B-Lage, Drift und Rücklaufweg jeweils mit maximalem Betrag addiert. Dazu kommt in beiden Richtungen die Drift Δ |u₂|. Die exakten Grenzen ergeben

    1,309·10⁻⁶ < σ S(t₃) < 1,46·10⁻⁶.

Da die Differenz z auch hier unter 1,1·10⁻¹⁰ bleibt, tragen beide Lagen exakt das alte Vorzeichen. Bei je ±ε Messfehler ist für q, r und h jedoch gemeinsam die Anzeige (0, 0, 0) möglich. Der Fehler der Summe kann ±2ε betragen. Alle 64 × 232 = 14 848 entgegengesetzten Paare dieser Teilfamilie erlauben somit diese gemeinsame Lageanzeige. Dies beweist weder Löschung noch Ununterscheidbarkeit unter Hinzunahme der Impulse und des Arbeitsvorrats. Der Ausschluss über die Referenzlage im ersten Versuch bleibt davon unabhängig.

Die Gegenrechnung erzeugt die Matrizen aus drei Zeilen mit Summe drei, filtert die Spaltensummen und prüft für alle 55 Matrizen die Eltern der Tripel. Alle 13 320 Zuordnungen stimmen mit den gespeicherten Pulsdaten überein. Die Intervallschranken der Vorstufe stammen aus #698. Die neue Summenprüfung verwendet keinen numerischen Integrator und keine Ergebnisse der neuen Hauptrechnung.

## Gemeinsame Messbox einschliesslich Relativimpulsen

[Zusatzrechnung](anzeige.py) · [Zahlen](anzeige.json). Auf der eben geprüften zentrierten Teilfamilie setze zusätzlich den Schieber auf Nenntempo, Anfangsort null, Markenfehler und Verzüge null. Dann dauert der alte Rücklauf 24 und die neue Stufe 7 Millionstel. Der alte Normbeweis aus [ruecklauf.py](ruecklauf.py) liefert mit genau dieser Dauer T die Schranke U = 0,00231 (1 + 1009000 T) exp(−362000 T) < 10⁻⁵ für |u₂|. Wegen v₂ = 0 und der [Lösung für w](Modell.md) gilt am Ende |u|, |v| < 5,1·10⁻⁶. Beide Relativimpulse sind im Betrag kleiner als μ·5,1·10⁻⁶. Sie erlauben gemeinsam mit q, r und h die Anzeige null bei den festgelegten Fehlern. Der geklemmte Hub ruht. Bei identischer Schieberpräparation stimmen seine Lage, sein Impuls und die Schalterstellungen überein. Die masselosen Abgriffe haben keinen eigenen Bewegungsimpuls. Mitten, Klemmorte und W sind hier nicht als ununterscheidbar zertifiziert. Der getrennte Nachweis in [Haushalt.md](Haushalt.md) widerlegt die allgemeine Unabhängigkeit von W.
