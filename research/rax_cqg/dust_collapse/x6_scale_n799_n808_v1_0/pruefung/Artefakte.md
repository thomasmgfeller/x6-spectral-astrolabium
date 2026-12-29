# Ergänzung zu N794 · Was sehen Intervallzahlen und gemeinsame Vergangenheiten?

Diese Prüfung zweier eingesandter Texte erfolgte nach [N803](N803.md). Die fünf Klassen sind im [Projektbericht zu #683](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n789_n798_v1_0) definiert. Das ist ein öffentlich dokumentiertes endliches Modell. Eine externe Bestätigung ist damit nicht verbunden. Die Kritik des zweiten Textes am Satzabbruch betrifft nur den ihm vorliegenden Ausschnitt.

## Welche Formel stimmt?

Wir schreiben Nₖ für die Zahl der strikten Paare x ≺ y mit k Orten strikt dazwischen. Also zählt N₀ Links. Die Schicht L₁ in [Benincasa und Dowker, Gl. (2), (3), (14)](https://arxiv.org/pdf/1001.2725) beginnt bei diesen Links. Die Schichten werden in der Literatur oft ab eins nummeriert. Für die lokale vierdimensionale Wirkung ohne separat angefügten Randterm gilt in der üblichen Normierung, vgl. [Dowker, Liu und Lloyd-Jones, Gl. (3)–(5)](https://arxiv.org/pdf/2501.00139v2),

    K = N − N₀ + 9N₁ − 16N₂ + 8N₃
    S_BDG / ℏ = (4/√6) (ℓ/ℓₚ)² K .

Hier bezeichnet ℓ die Diskretheitslänge und ℓₚ die rationalisierte Plancklänge (ℓₚ² = 8πGℏ bei c = 1). Die Klammer in Text 1 stimmt. Für seinen Vorfaktor muss auch das Längenverhältnis festgelegt sein. ℏ = 1 allein genügt nicht. Die Kombination N₀ − 2N₁ + 4N₂ − 8N₃ in Text 2 ist falsch. Ein N₄ bei Indexbeginn eins kann einfach die vierte Schicht sein. In [kern.py](kern.py) stehen die Koeffizienten 1, −9, 16, −8. In der Gleichung für die Kontaktuhr treten je Seite zwei gleichzeitige Beiträge der dritten und vierten Schicht auf. So entstehen 32 und −16. Das begründet keine Identifikation der gewichteten Uhrenwirkung mit einer Variation der reinen BDG-Wirkung.

Die Ordnungsfraktion zählt **alle** vergleichbaren Paare unter allen ungeordneten Paaren. Im flachen Minkowski-Intervall bei unabhängiger gleichmässiger Streuung bedingt auf N gilt für ihren Erwartungswert

    R = Σₖ Nₖ
    f(d) = Γ(d+1) Γ(d/2) / [2 Γ(3d/2)]
    f(4) = 24 / 240 = 1/10 .

[Roy, Sinha und Surya, Gl. (11)–(12)](https://arxiv.org/pdf/1212.0631) verwenden als f₀ die halbe Ordnungsfraktion, bezogen auf das Quadrat der erwarteten Punktzahl. Dafür gilt in 4D 1/20. Das ist keine exakte Umrechnung von R/N² in einer einzelnen endlichen Realisierung. Die 0,15 aus Text 1 scheitern bereits am Normierungstest f(1) = 1. Text 2 gibt die passende Gammafunktion an, verwendet aber die falsche Zählgrösse. Weder Links noch N₁ teilen wir durch die Zahl der Relationen.

## Exakte Zählung und formale Inversion

| Teilordnung | N | R | N₀ | N₁ | N₂ | N₃ | K | R / binom(N,2) | d formal ≈ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jede Endklasse | 207 | 4282 | 272 | 312 | 364 | 338 | −377 | 4282/21321 | 3,1592785 |
| Ein Stamm | 99 | 1853 | 127 | 147 | 164 | 151 | −121 | 1853/4851 | 2,3527175 |
| Strikte Kontaktvergangenheit | 64 | 868 | 70 | 78 | 80 | 70 | −24 | 31/72 | 2,1973412 |

Jeder Kontakt fügt 64 Relationen hinzu, darunter in den vier unteren Schichten 2, 2, 4 und 4. Damit kommen pro Kontakt −15 zu K hinzu. Die Vergangenheiten sind isomorph, als Mengen nur für gleiche Elternpaare identisch. Ein neues maximales Element liegt nie im Inneren eines Intervalls. Jedes neue Intervall endet daher an genau einem Kontakt und sein Inhalt liegt in dessen Vergangenheit. Somit ist sogar das **vollständige** Histogramm für alle Klassen identisch. Die Maximalität allein würde ohne die gleichen Schichtprofile nicht reichen. Unter den 35 maximalen Orten sind neun Kontakte.

[Direkte Zählung](bdg_dimension.py) und [unabhängiger Aufbau aus Elternlisten](intervallcheck.py) stimmen für alle exakten Einträge überein. [Daten](bdg_dimension.json) enthalten die ganzen Histogramme. Die letzte Spalte folgt numerisch aus f(d) = R/binom(N,2). Die 64 Orte zerfallen in zwei getrennte Mengen zu je 32. Sie bilden keinen einzelnen Alexandrov-Diamanten. Auch für die Stämme und die Gesamtordnung fehlt das zugrunde liegende Streumodell. Es folgt weder ein gemessener Raumzeitwert noch eine Kalibrierung gegen vier Dimensionen.

## Welche Information bleibt?

Sei M die 3×3-Matrix der Elternpaare mit allen Zeilen- und Spaltensummen drei. Unter den 36 ungeordneten Kontaktpaaren teilen D = Σ binom(Mᵢⱼ,2) beide Zweige. Pro Seite haben gleiche Zweige 32 und verschiedene 19 gemeinsame Vorfahren einschliesslich der jeweiligen Eltern, soweit gemeinsam. Es gibt 6 binom(3,2) = 18 gemeinsame Zweigverwendungen von Kontaktpaaren, wobei Zwillinge doppelt zählen. Daraus folgt

| Gemeinsame strikte Vorfahren | 38 | 51 | 64 |
|---|---:|---:|---:|
| Zahl der Kontaktpaare | 18 + D | 18 − 2D | D |

Damit unterscheiden sich die Ordnungen auch ohne Geburtsmarken. D = 0, 2, 3, 5, 9 entspricht jeweils 1, 18, 12, 18, 6 der 55 benannten Matrizen. Eine mögliche dimensionslose Konzentration wäre Σ(Mᵢⱼ/9)² = (9 + 2D)/81. Selbst hier skaliert die Erwartungsdifferenz mit 2/81. Eine beliebige Funktion von D hat nicht generell dieselbe Differenz wie D.

Die Behauptung k(k−1)/(3k−1) betrifft k zusätzliche vollständige Paarungen gegenüber einer gleichverteilten Zuordnung von 3k unterscheidbaren Anschlüssen je Seite bei **vorbereiteten** Stämmen. Unter unabhängigen Paarungen stimmen zwei Verwendungen desselben linken Zweigs rechts mit Wahrscheinlichkeit 1/3 überein, bei zufälliger Zuordnung ohne Zurücklegen mit (k−1)/(3k−1). Multiplikation der Differenz mit 3 binom(k,2) ergibt die Formel. Bei fester früherer Belegung fallen gemischte Terme im Mittel weg, weil jede zusätzliche Zelle in beiden Fällen den Mittelwert k/3 hat.

Im [Originaldatensatz](n794.json) ergibt die Neusummation der exakten Klassenmassen für E_X6[D] − E_CSG[D] den Wert 2/5 nach I mit k = 2, 3/4 nach den Stämmen mit k = 3 und **rund 0,706317** bei der Hauptrechnung ab leerer Ordnung. Dort zählen auch verzahnte Geburtsfolgen. Die einfache Anschlussformel ist dafür nicht bewiesen und bei k = 3 widerlegt. Es wurden die publizierten Masse neu ausgewertet, keine neue Wachstumsregel eingeführt.

## Physikalische Reichweite

Der Skalarterm der Kontinuumswirkung verwendet gᵃᵇ ∂ₐT ∂ᵦT beziehungsweise die entsprechende Kontraktion der angehobenen Gradienten. Ohne Zuordnung zu ρ, u, einer orientierten Fläche und einer Flussbilanz liefert er keinen Strom aus M. Die Zweigsummen bleiben selbst an beiden Extremen unverändert. Der [Quellen- und Randtest](Randpruefung.md) behandelt zusätzlich die mitbewegte Oberfläche, zeitartige Grenzen und die 55 Matrizen. Es gibt keinen belegten Schritt von D zu physikalischer Isotropie oder einer Kaustik. Die vorgeschlagene Schliessung der Vertragsaufgaben und die Freigabe von PST-FB-01 sind unbegründet. Der Zusatztest verändert weder Vertrag noch Nummerierung noch N803.
