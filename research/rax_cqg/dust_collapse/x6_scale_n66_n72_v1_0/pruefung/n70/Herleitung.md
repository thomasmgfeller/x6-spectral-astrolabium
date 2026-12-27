# N70 · Was bliebe ohne Kenntnis der absoluten Entfernungsskala messbar?

**Entscheid.** Eine eigene astronomische X6-Vorhersage wird zurückgestellt. Schon zwei klassische Hintergründe mit demselben lokalen Kollaps und H₀ verlangen verschiedene Werte einer skalenfreien radialen Messgrösse. Die aktuelle Kettenregel liefert keine physikalisch begründete Auswahl oder Wahrscheinlichkeitsverteilung über diese Hintergründe.

## 1 · Eine direkt prüfbare Mehrdeutigkeit

Als Kontrollfamilie dienen die homogenen expandierenden Staublösungen aus [N15, Abschnitte 2 und 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/n15_kosmologische_expansion_v0_1/README.md). Der frühere Anschlussbeweis betrifft ein lokales Zeitfenster. Für die folgenden Funktionswerte setzen wir **zusätzlich** die homogenen Hintergrundgesetze bis zu den jeweiligen Rotverschiebungen fort. Wir rekonstruieren weder die Vorgeschichte des Balls noch Lichtbahnen durch seine Oberfläche. Der Vergleich betrifft ideale Hintergrundfunktionen.

Bei M = 1, H₀² = 1/32000 und gewähltem heutigem äusserem Anschlussradius R ≥ 40 ist Ω = 2M/(R³ H₀²) = (40/R)³. Für Λ = 0 und 1+z = 1/b folgt auf dem expandierenden Ast

    E²(z) = H²(z)/H₀² = Ω(1+z)³ + (1−Ω)(1+z)² = (1+z)²(1+Ωz).

Die radiale Hubble-Distanz ist D_H(z) = c/H(z). Für die geometrische Kontrolle darf man auch D_H(z)/r_d verwenden, sofern r_d eine gemeinsame, rotverschiebungsunabhängige Länge je Modell ist. Ein physikalischer Schallhorizont wird aus den reinen Staubhintergründen nicht hergeleitet. Für 0 ≤ z₁ < z₂ setzen wir

    Q = [D_H(z₁)(1+z₁) / (D_H(z₂)(1+z₂))]² = (1+Ωz₂)/(1+Ωz₁).

Der Vorfaktor c/(H₀ r_d) fällt weg. Die Ableitung nach Ω beträgt (z₂−z₁)/(1+Ωz₁)² > 0. Die lokalen Eingaben und H₀ lassen daher in der angegebenen Familie die gesamte Menge

    1 < Q ≤ (1+z₂)/(1+z₁)

zu. Ein konkretes Beispiel verwendet z₁ = 1/2 und z₂ = 1 als rechnerische Stützstellen. Sie wurden für einfache Brüche gewählt und stellen keine beobachteten Messpaare dar.

| R | Ω | D = V V̈ / V̇² heute | Q |
|---|---|---|---|
| 40 | 1 | 1/2 | 4/3 |
| 50 | 64/125 | 218/375 | 189/157 |

Für eine Vorhersage q aus den identischen lokalen Eingaben liefert die Dreiecksungleichung

    max(|q−4/3|, |q−189/157|) ≥ 61/942.

Der Mittelpunkt 1195/942 erreicht diese Grenze. Über die gesamte Familie (1,4/3] beträgt der kleinste erreichbare schlechteste Fehler, als Supremum verstanden, sogar 1/6. Dafür wählt man 7/6. Der linke Grenzwert 1 ist beliebig gut erreichbar. Diese Schranken gelten für die **absolute Abweichung in Q** bei jeweils einer gemeinsamen Punktschätzung. Sie sind keine statistischen Unsicherheiten. Die Modelle müssen dazu keine gleichen Chancen haben. Der Nachweis betrifft die angegebenen lokalen klassischen Eingaben. Er behauptet keine Übereinstimmung aller mikroskopischen X6-Daten zweier vollständiger Universen.

## 2 · Gleiche unendliche Gabel und verschiedene Entfernungsformen

Die Zusatzmodelle aus [N69, Abschnitt 2](../n69/Herleitung.md) zeigen eine zweite Mehrdeutigkeit. Hier stimmen sogar die konkret eingebettete zweifache Gabel aus N68, ihre Uhren, der Abstand der mitbewegten Armpositionen in der auf x = 0 normierten Raummetrik und die heutige Expansionsrate überein. Die beiden Modelle sind rein kinematisch und unabhängig von der klassischen Anschlussfamilie. Mit 1+z = 1/b und E = b′/b folgt

    E₁(z) = 1,    E₂(z) = 1−z   für 0 ≤ z < 1.

Denn b₂′ = 2b₂−1. An den idealen Hintergrundpunkten z₁ = 1/4 und z₂ = 1/2 ergibt das Q₁ = 25/36 und Q₂ = 25/81. Wir verwenden die Hintergrundfunktionen. Die vorhandenen diskreten Ereignisse sind keine Messstationen bei diesen Rotverschiebungen. Die Gabel liefert folglich selbst unter einer gemeinsamen Zeiteichung und mit Horizont keine eindeutige radiale Form innerhalb dieser kinematischen Klasse. Dies sagt nichts darüber aus, welche Geometrien eine vollständig gekoppelte Theorie zulassen würde.

## 3 · Welche zusätzliche Information genügen würde

Innerhalb der Staubfamilie aus Abschnitt 1 erlaubt die lokale Volumenform einer homogenen äusseren komovierenden Zelle die Umkehrung

    Ω = 4−6D = (Q−1)/(z₂−Qz₁).

Denn V ist proportional zu b³ und die Staubgleichung gibt am Bezugszeitpunkt b̈/H₀² = −Ω/2. Es folgt D = 2/3 − Ω/6. Eine unabhängig abgeleitete Dimension, messbare Staubeigenzeit, geeignete Zelle und deren Volumenentwicklung könnten daher an beiden Hintergründen kontrolliert werden. D aus einer bereits gewählten kosmologischen Lösung einzusetzen würde nur diese Annahme zurückgeben. Der Zusammenhang verwendet Λ = 0 und die gewählten Raumgeometrien. Er lässt sich weder auf beliebige dunkle Energie noch auf beliebige inhomogene Gebiete übertragen.

Die in [N69](../n69/Herleitung.md) geprüften Darstellungen von getrennten oder vollständig verbundenen Armen wählen keinen der beiden Hintergründe aus. Die untersuchten asymptotischen Einbettungen scheitern unter den dort genannten Bedingungen an beiden Staubhintergründen. Die Einzellinie lässt beide zu. Die neuen lokalen Reaktionsschranken liefern weder D noch eine Zuordnung von Emission und Beobachtung zu z.

## 4 · Datennutzung und Abbruch

Der [frühere Projektvergleich](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/everpresent_lambda_priorrobustheit_v0_1/README.md) hat 13 DESI-DR2-BAO-Grössen und 1 590 unkalibrierte Pantheon+-Lichtkurven mit ihren ausgewählten Kovarianzen für ein externes Modell ausgewertet. Diese Daten gelten bereits als gesehen. Hier wurden keine Beobachtungswerte geladen oder angepasst. Die Brüche oben sind nachprüfbare Konsequenzen gewählter Referenzlösungen und keine vorab festgelegten eigenen Naturvorhersagen.

Für einen künftigen empirischen Vergleich müsste X6 zunächst H(z) oder eine vorab gewichtete Verteilung von Historien liefern. Ergänzend braucht es die räumliche Geometrie und den Lichttransport für die transversale und die Leuchtkraftdistanz. Skala, Supernova-Nullpunkt, Messauswahl, volle Kovarianzen und Entscheidungskriterien sind vor der Prüfung festzulegen. Der Quotient idealer Hintergrundfunktionen ersetzt keine gemeinsame Likelihood der Messdaten. Ein bestätigender Test nach Modellauswahl erfordert unabhängige Daten.

Für Gammastrahlenblitze fehlen eine aus X6 abgeleitete Ausbreitungsgleichung für Photonen, eine Zuordnung zu gemessenen Energien und eine Vorhersage der Laufzeitdifferenz unter Berücksichtigung möglicher Emissionsverzögerungen. Eine Folge von Uhren oder eine diskrete Ordnung allein liefert diese Grössen nicht. Es wird keine Lorentz-Grenze auf X6 übertragen.

**Physikalischer Prüfstand.** [CST-DUST-MC-001 v0.1.0](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) bleibt unverändert. Mangels eines geschlossenen, dynamisch gekoppelten 4D-Modells bleibt der übernommene Stand für MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION jeweils HOLD. Pilotradien 0/8 und P3 0/60, jeweils NOT_RUN. Es wurde keine neue physikalische Entscheidung erzeugt.

## Nachrechnung und Fachquellen

[Prüfer](test.py) und [Protokoll](Lauf.txt) kontrollieren beide Beispielpaare und 210 Kombinationen aus zehn Rotverschiebungspaaren, sieben Anschlussradien und drei Normierungen mit rationaler Arithmetik. Der allgemeine Schluss folgt aus der Monotonie. Der Prüfer schätzt keine empirischen Parameter.

[DESI DR2 II, insbesondere Gleichung 5](https://arxiv.org/html/2503.14738v1) · [Pantheon+](https://arxiv.org/abs/2202.04077) · [LHAASO zu GRB 221009A](https://doi.org/10.1103/PhysRevLett.133.071501)
