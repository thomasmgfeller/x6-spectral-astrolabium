# N949 und N952 · Was eine freie Referenz leisten kann

[Prüfplan](Pruefplan.md) · [Rationale Rechnung](grenztest.py) · [Schranken](grenztest.json)

Im alten Abgriff führt h′ = A q′ bei konstantem A ≠ 0 zu einer festgehaltenen Differenz q − h/A. Die neue Stufe hält h fest und gibt q einen eigenen Kraftweg. Dabei entsteht eine zweite, unabhängige Einschränkung. Sie betrifft den gemeinsamen Ort in den beiden **Relativkoordinaten**, nicht die räumliche Bewegung der vier Körper als Ganzes.

## Notwendige Bedingung

Setze τ = t − t₂ und lasse eine beliebige positive endliche reduzierte Referenzmasse ρμ zu. Für jedes Kraftgesetz mit μq″ = F und ρμr″ = −F gilt in der neuen Stufe

    q(t) + ρ r(t) = q₂ + ρ r₂ + τ (u₂ + ρ v₂).

Durch Integration gilt das auch für stückweise stetige Kräfte. Vorausgesetzt sind unveränderte Vorstufe, kein zusätzlicher Impuls beim Schalten und dieselben zulässigen Anfangsdaten, Zeiten und Endbänder. Im registrierten Modell ist ρ = 1. Die beiden gewünschten Lagen erzwingen q₃* + ρ r₃* ≤ L + ρε mit L = 3,40925·10⁻⁶ und ε = 10⁻⁶. Der Stern bezeichnet hier B und R am dritten Schaltende, nicht den Empfänger C.

Setze R schon am Gesamtstart auf r = +ε und v = 0. Diese erlaubte Wahl bleibt bis t₂ unverändert. Beim direkten Beispiel 003120210/64 aus [N940](ruecklauf.json) gilt q₂ ≥ 3,428069·10⁻⁶, |u₂| < 0,000022321 und T = t₃ − t₂ < 9,051·10⁻⁶. Damit

    q(t₃) + ρ r(t₃) − (L + ρε) = q₂ + T u₂ − L > 1,8617·10⁻⁸.

Der Referenzterm fällt auf beiden Seiten weg. Das verletzt die gemeinsame notwendige Bedingung sogar bei perfekter Wahl des zeitlichen Kraftverlaufs. Die Aussage für andere Massen ist eine analytische Folgerung mit denselben Randbedingungen. Sie gehört nicht zu den 13 320 Zuordnungen. Bereits bei ρ = 1 liefert sie einen registrierten STOP-Grund. [Die explizite Lösung](Modell.md) weist bei R aus der Ruhelage null zusätzlich nach, welche Einzellage scheitert.

## Mindestanforderung an einen anderen Mechanismus

Würde eine zusätzliche generalisierte Kraft G = μ(q″ + ρr″) entlang dieser Summe zugelassen, müsste ihr gewichtetes Integral den Überschuss kompensieren. Da der Betrag des Zeitgewichts T−τ höchstens T ist, wäre bei gleichem Zeitbudget

    ∫₀ᵀ |G| dτ ≥ μ (q₂ + T u₂ − L) / T > 1,028·10⁻¹³

notwendig. Das ist eine Schranke für den absoluten generalisierten Kraftstoss in den Modellkoordinaten. Der räumliche Nettoimpuls kann weiterhin null sein. Weder Existenz noch Informationsabfuhr einer solchen Konstruktion sind damit bewiesen. Andere Anfangsbänder, längere Laufzeiten oder ein zusätzlicher Kraftweg liegen ausserhalb des Ausschlusses.
