# N180 und N186 · Welche Bewegung sagt die Krümmung voraus?

[Rechnung](test.py) · [Einschliessungen](Lauf.txt) · [Lasten](../last/Herleitung.md) · [Gegenprobe](../kontrolle/Herleitung.md)

Die stationären Gewichte M in Einheiten z/4096 ergeben die reduzierte Wirkung S*/s = −Σ M²/4 bis auf zeitunabhängige Terme, s = z²/4096. Wir variieren zwei Zeiten e₁,e₂ um u₁,u₂. Alle anderen Zeiten und die Ordnung bleiben fest. Dies vergleicht benachbarte Datensätze. Kein bereits gespeicherter Messwert wird überschrieben.

## Zwei Richtungen im Raum der Daten

Auf jedem gewählten Zweig ändern sich die Gewichte der drei Orte bei einer Verschiebung u um

    δU = −4u,   δV = −2xu+u²,   δW = 18yu−9u².

Für U folgt der lineare Term aus zweimal der Schichtsumme mit Gewichten (1,−9,16,−8) auf den Armabständen 3 bis 6. Beim gemeinsamen Anbau addieren sich die Beiträge beider Zweige zum jeweiligen Gewicht

    δH = Σᵢ (−32t uᵢ +16uᵢ²),   δK = Σᵢ (16v uᵢ −8uᵢ²).

Jeder Term −M²/4 liefert den Hesseblock −(∇M ∇Mᵀ + M ∇²M)/2. Mit I als Einheitsmatrix und B als Zweiermatrix aus lauter Einsen folgt

    A = −8−V−2x²+9W−162y²,
    C₇₇ = A I,
    C₇₈ = C₇₇ −16H I −512t² B,
    C₇₉ = C₇₈ +8K I −128v² B.

B hat die Eigenwerte 2 und 0 für die gleich- und gegenläufige Bewegung. Ein weiterer Ort nur über k ändert den Block nicht. Alle an e ansetzenden Intervalle zu ihm haben mindestens vier Zwischenorte. Die betroffenen Gewichte liegen strikt innerhalb ihrer Grenzen, die strikte Ordnung bleibt bei hinreichend kleinen Variationen erhalten.

| Orte | gleichläufig | gegenläufig | Befund auf der Zweierfläche |
|---|---:|---:|---|
| 77 | 905,933 | 905,933 | lokales Minimum |
| 78 | −271,545 | −207,545 | Gradient ungleich null |
| 79 kurz | 209,357 | 339,617 | lokales Minimum |
| 79 lang | −17 203,267 | −173,351 | lokales Maximum |

Der Prüfer halbiert rationale Intervalle. Bei festem v>t wächst vK−H/2 streng in y. Deshalb begrenzen die Wurzeln an den beiden y-Rändern die Lösung auf jedem der beiden Äste mit festem Vorzeichenwechsel. Wir verwenden an der Wurzel 8K=4H/v. Unabhängig davon prüft N188 beide Eigenwerte durch direkte Auswertungen der reduzierten Wirkung.

## Bewegung und Arbeit unter einer zusätzlichen Annahme

Ein einfaches Gegenbeispiel zur Eindeutigkeit erhält man, wenn man Kopien der Zeitwerte auf einem späteren Prüfstand als Koordinaten u benutzt. Wir setzen eine zusätzliche Laborzeit τ, positive Masse m, Energieeinheit α>0 und Potential αS*/s an. Auf jedem festen Stand der Ordnung lautet die linearisierte Gleichung

    m u″ = −α (r + C u) + F_ext,    r = ∇(S*/s) am Ursprung.

An 78 fordert das Festhalten je αJ Gegenkraft bei verschwindender Haltearbeit und Halteimpuls αJ Δτ. Bei Freigabe aus Ruhe ist die Anfangsbeschleunigung je −αJ/m. Für 79 kurz wäre ω² = αλ/m in jeder Eigenrichtung mit Krümmung λ, für 79 lang ergäbe sich exponentielles Wachstum kleiner Störungen. Bereits m und 4m ergeben bei identischen stationären Daten verschiedene Beschleunigungen und Frequenzen. Die Wahl des Potentials selbst sowie die augenblickliche Nachführung der Gewichte sind Zusatzannahmen.

Auf einem festen Stand ändert sich die Summe aus kinetischer und potentieller Energie mit F_ext · u′. Ein vorgegebener Wechsel bei stetiger Lage und Geschwindigkeit benötigt zusätzlich die Potentialdifferenz. Beim Einfügen von h am Ursprung wäre das −αH²/4 plus die Differenz der standabhängigen Energienullpunkte. Addiert man pro Ort eine Konstante, bleiben alle hier geprüften Zeitreaktionen identisch und die Schaltarbeit verschiebt sich. Selbst eine fest gewählte Wirkungsnormierung liefert noch keine mechanische Quelle oder einen Impulsüberträger. Daher wird keine Bewegung über den Ordnungswechsel als X6-Vorhersage integriert. Ein separat bilanziertes [Lesegerät](../geraet/Herleitung.md) vermeidet den Zugriff auf eine vergangene Uhr.
