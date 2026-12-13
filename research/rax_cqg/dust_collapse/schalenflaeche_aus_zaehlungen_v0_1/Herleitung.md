# Geometrie, zwei unabhängige Kanäle und statistische Grenzen

## Vom Radarweg zum radialen Zweivolumen

Auf einem synchronen sphärischen Kragen im Materialsystem sei ds²=−dT²+L(T,χ)²dχ²+S(T,χ)²dΩ². Die beiden Materialgrenzen sind bei festen χ. Die radiale Lichtgeschwindigkeit folgt aus |dT|=L dχ, mit zwei radialen Nullwegen bei Zeiten T₊(χ), T₋(χ) im Fenster der Dauer Δ. Daher ist die gemessene Umlaufdauer d = ∫[L(T₊,χ)+L(T₋,χ)]dχ. Aus |∂T log L|≤λ folgt für jedes T im selben Fenster e^(−λΔ) d/2 ≤ ℓ(T) ≤ e^(λΔ) d/2. Diese Schranke benötigt weder separierbare Metrikfunktionen noch das homogene Staubgesetz. Zeitdauer und radiale Eigendicke werden hier in Einheiten c=1 verglichen.

Bedeutet n die aufgerundete Taktzahl plus eine Störung aus {−1,0,1}, so liefert die Auflösung F das konservative Intervall [(n−2)/F,(n+1)/F] für d. Die durch die Drift und die Takthülle erhaltenen Dickengrenzen heissen w₋ und w₊. Das radiale Zweivolumen B=∫ℓ(T)dT liegt zwischen Δw₋ und Δw₊. Mehrdeutige Materialmarker, ein unvollständiger Rückweg und ein fehlender Vollkugelnachweis sperren den Leser.

## Die Grenzfläche aus einer positiven Mittelung

Für die volle Kugel gilt V₄=4π∫∫S² L dχ dT, also q²=V₄/(4πB). Der Winkelradius wächst radial mit 0≤∂ℓS≤1 und nimmt zeitlich mit −1≤∂T S≤0 ab. Mit R*=S(T*,χ_aussen) gilt im gesamten Fenster R*−w₊ ≤ S ≤ R*+Δ. Daraus folgt q−Δ ≤ R* ≤ q+w₊. Für die untere Grenze wird q mit grösstem B und kleinstem V₄ bestimmt, für die obere umgekehrt. Die positive Radiusuntergrenze bzw. null und die Radiusobergrenze werden quadriert und mit 4π multipliziert. Die so erhaltene Fläche benötigt keine Kenntnis der Masse oder einer einprogrammierten Radius-Zeit-Kurve.

## Kalibrierte Zählung

Bei unabhängigem X~Poisson(ρV₄) und Y~Poisson(ρV_ref) mit V_ref=1 gilt durch Division der gemeinsamen Wahrscheinlichkeitsmasse durch die Poisson-Wahrscheinlichkeit der Summe: X gegeben X+Y=n ist binomialverteilt mit p=V₄/(V₄+1). Somit V₄=p/(1−p), einschliesslich der gemeinsamen unbekannten Detektionsdichte ρ. Der Leser invertiert pro Ende die Clopper-Pearson-Binomialtests mit Fehlerbudget 0,05/18. Die Vereinigungsschranke liefert über neun Geometrien pro Serie eine simultane Überdeckung von mindestens 0,95. Diese statistische Aussage bezieht sich auf das vorausgesetzte Messmodell, insbesondere gleiche Dichte im Gebiet und in seiner Eichmessung. Die Uhrvarianten erweitern die Hülle deterministisch. Die Beta-Quantile werden numerisch berechnet, gegen separate binomiale Schwanzwahrscheinlichkeiten geprüft und nach aussen gepuffert. Der Simulationsvergleich ist numerisch, keine zertifizierte Intervallarithmetik für sämtliche Bibliotheksoperationen.

## Die drei Vorwärtsmodelle

Im Messfenster ist die Zeitstufe aus PR #427 bereits abgeschlossen. Mit χ∈[10−1/64,10] und a=(1−kT)^(2/3), k=(3/2)√(2M/1000), gilt S=aχf. Klassisch sind f=g=1. Bei der Winkelverformung gilt f=1−(χ/10)²/5, g=1. Bei der volumenkompensierten Verformung gilt dasselbe f und g=f^(−2). In allen Fällen ist L=ag. Das Vierervolumen faktorisiert in 4π ∫a³dT ∫gχ²f²dχ. Bei der dritten Geometrie ist g f²=1 punktweise. Am Rand gilt in beiden verformten Geometrien S=(4/5)S_klassisch und A=(16/25)A_klassisch. Die ursprüngliche radiale Metrik ist beim zweiten Modell unverändert. Vor dem zeitlichen Übergang können alle Verformungen glatt auf f=g=1 gesetzt werden. Die Einsteingleichungen wurden für die beiden kinematischen Kontrollen nicht vorausgesetzt.

Im Intervall ist ∂ℓS=(1−3c(χ/10)²)/g für c=0 bzw. 1/5, also zwischen 0 und 1. Maximum von |∂T log L| ist 2k/[3(1−kT*)] ≤ 0,120 und |∂T S| ≤ 20k/[3(1−kT*)^(1/3)] <1. Die Rechnungen kontrollieren beide Grenzen für jede Masse. Das Zeitintegral von a³ ist das Integral einer quadratischen Funktion. Für den Radarweg wird die konforme Weglänge 2∫g dχ analytisch verwendet. Eine zweite Rechnung integriert beide Nullwege als Anfangswertprobleme, das Vierervolumen per verschachtelter Quadratur. Alle 27 archivierten klassischen Radiusreferenzen aus PR #427 wurden den drei zutreffenden Zielwerten zugeordnet und unabhängig verglichen.

## Was fehlende Winkelabdeckung mathematisch kostet

Sei η=V₄,Winkel/V₄,klassisch≈0,6404996091. Der Faktor ist für alle drei Massen gleich, weil sich der Zeitfaktor kürzt. Eine richtungsselektive Erfassung des Raumwinkelanteils η im klassischen Modell erzeugt somit bei identischer Dichte dieselbe Poisson-Verteilung wie die volle verformte Schale. Die Radarzeiten sind bereits gleich. Für ein gemeinsames positives Zahlenpaar von Zielwerten A und 16A/25 ist der kleinste mögliche maximale relative Fehler (1−16/25)/(1+16/25)=9/41. Für beliebige zufällige Schätzer mit identischer Verteilung in beiden Welten folgt dieselbe untere Schranke für die maximalen mittleren relativen Absolutfehler durch Konvexität. Die fehlende Abdeckung betrifft hier das beobachtete Zählgebiet, nicht den eingeprägten Staubrand.

Kennt man wenigstens einen effektiven unteren Akzeptanzanteil p, so liegt V₄ bei gleichen beobachteten Zählungen zwischen der ursprünglichen Untergrenze und der ursprünglichen Obergrenze geteilt durch p. Gegenüber dem oberen Flächenwert h reicht die konservative Erweiterung h/p, denn (q/√p+w)² ≤ (q+w)²/p. Für [l,h/p] ist eine relative Halbbreite von 5 % äquivalent zu p ≥ 19h/(21l). Der grösste so berechnete Wert beträgt in den hochaufgelösten Archivmeldungen 0,9595574. Der Wert ist datensatz- und verfahrensabhängig. Ein Test mit unbekannter, räumlich oder zeitlich veränderlicher Effizienz benötigt eine eigene Begründung der effektiven Schranke und der Zählstatistik.

## Nachprüfbare Bezugspunkte

- [PR #427 und seine zwei Echo-Geometrien](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/427)
- [Frühere Zeitblock-Auslese von Volumen und vorgegebenem radialem Zweivolumen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d8a2514a1e9c8c88546276fce0e8835933bd8c0b/research/rax_cqg/dust_collapse/zeitblock_schalenflaeche_und_n19_verfeinerung_v0_1)
- [Materielle Stütze des klassischen Projekt-Staubballs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d8a2514a1e9c8c88546276fce0e8835933bd8c0b/research/rax_cqg/dust_collapse/material_current_surface_v0_1)
- [NIST Technical Note 2119, exakte Clopper-Pearson-Intervalle](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2119.pdf)
- [Poisson-Zählung im Raumzeitvolumen im CST-Kontext](https://doi.org/10.1140/epjp/s13360-023-04202-y)
