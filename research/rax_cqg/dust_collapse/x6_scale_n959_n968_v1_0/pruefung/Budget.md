# N961 · Das Verlustglied schwächt die Antwortspur in W ab

[Prüfplan](Pruefplan.md) · [Rationale Rechnung](budget.py) · [Daten](budget.json)

**Die Energiereserven reichen für den einzelnen Eingriff. Der Arbeitsvorrat W verletzt die geforderte Unabhängigkeit.** Bei identischer versetzter B-Präparation bleibt nach einer Nein-Antwort mehr Energie am Gerät als nach einer Ja-Antwort. Alle Zahlen sind Modellgrössen.

## Energiekonto ab H

Die Rechnung beginnt mit der abgetrennten Empfangseinheit aus [N941](senke.json). Die bis H entstandene Vergleichswärme von 62,7729 bis 89,2687 Millionsteln bleibt separat in der Vorstufe. Deren Zustände und frühere Schaltarbeit werden nicht durch Q übernommen. Für die Mitten der Paare seien cᵢ die Geschwindigkeiten und für den Schieber sei x′ das Tempo. Mit μ = m/2, ν = μ/2, W = 9,5·10⁻⁷ + E und χ = 1 nur während des neuen Eingriffs gilt die konstante Summe

    m(c_B² + c_C² + c_R²) + μ(u² + u_C² + v²)/2 + k h²/2
    + x′²/2 + χ V + W + Q,     V = (K_z z² + K_S S²)/2.

Bis t₂ gelten die Flüsse von N940 mit Q′ = μγu² während des alten Rücklaufs. R ist frei und E bleibt bei E₀ = 5·10⁻⁸. Bei t₂ gehen V₂ aus E in die beiden Federn. An keiner Schaltkante ändern sich die Körperimpulse. Zwischen t₂ und t₃ gilt für die Relativbewegung von B und R

    L = μ(u²+v²)/2 = ν(z′²+S′²)/2
    L′ = (F_z+F_S)u + (F_S−F_z)v = F_z z′ + F_S S′
    (L+V)′ = −D_z z′² − D_S S′²
    E′ = −λE,     Q′ = D_z z′² + D_S S′² + λE.

Am Ende fliesst V₃ vollständig in Q. Die beiden neuen Federn sind entspannt, die Dämpfer und das Verlustglied getrennt. Für T = t₃−t₂ folgt einschliesslich beider Schaltungen

    E₃ = (E₀−V₂) exp(−λT),     Q₃−Q₂ = E₀−E₃ + L₂−L₃.

V₃ darf nicht nochmals zur rechten Seite addiert werden. Die obere Grenze für Q nutzt L₃ ≥ 0 und die gemeinsame Eingangshülle beider Verdrahtungszweige aus [N942](ruecklauf.json).

| Konto | Schranke |
|---|---:|
| Arbeit V₂ aus E | < 1,718496·10⁻⁸ |
| Aktiver Vorrat unmittelbar danach | > 3,281504·10⁻⁸ |
| Öffnungswärme V₃ ≤ V₂ + L₂ | < 1,718496·10⁻⁸ |
| Verbleibendes W einschliesslich E₃ | 9,500015·10⁻⁷ bis 9,503542·10⁻⁷ |
| Endinhalt Q samt Anfangswert und N940 | < 1,049999·10⁻⁶ |
| Kontinuierliche Wärmeleistung beider Dämpfer und des Verlustglieds | ≤ 0,38044 |
| Energie der abgetrennten Einheit einschliesslich Schieber | < 0,500013 |

Die beiden Schaltungen buchen endliche Energie auf idealisierten Zeitkanten. Die Leistungsgrenze in der Tabelle gilt nur zwischen den Kanten. Das Modell begrenzt keine reale Spitzenleistung beim Ein- oder Ausrücken.

## Kräfte, Impulse und Hilfsteile

Für jede Mode y aus z und S ist (ν y′² + K_y y²)/2 monoton nicht zunehmend. Aus |y₂| ≤ |q₂| + ε + η max(t₂) und |y′₂| ≤ |u₂| + η folgen |y| < 6,1·10⁻⁶, |z′| < 24 und |S′| < 30. Die Rechnung verwendet bei der Weggrenze die jeweils feste Steifigkeit, die beim Teilen der potentiellen Anfangsenergie durch K_y wegfällt. Daraus folgen |u|, |v| < 27 während des Eingriffs. Für die Endbänder sind die engeren [Zeitlösungen](Kraft.md) massgeblich.

| Teil | Befund bis t₃ |
|---|---|
| B und R | \|F_z\| ≤ 0,006756 und \|F_S\| ≤ 0,0107075. Je Einzelkörper Kraftbetrag ≤ 0,0174635. Für die neue Stufe liegt das Integral des Kraftbetrags unter 1,580463·10⁻⁷ und der Betrag des Impulswechsels unter 1,350002·10⁻⁹. |
| Mitten | Innerhalb jedes Paares wirken entgegengesetzte räumliche Kräfte. Mittenimpulse bleiben ab H unverändert, Lagen driften frei. R-Mitte ruht. Einzelpositionen im Betrag unter 0,020355 bei B und 0,000123 bei R. |
| C | Seit Trennung kraftfrei. Die konservative Fortschreibung der alten Lagegrenze mit dem Maximaltempo über höchstens 9,050091 Millionstel ergibt \|q_C\| < 3,291·10⁻⁶, Einzelpositionen unter 0,000052. Richtung und Neutralität bleiben erhalten. |
| Alte Feder und Halter | Hub h ab t₂ fest im Band von ±10⁻⁶. Gegenkräfte je Ende ab t₂ höchstens 1,231125·10⁻¹¹, absoluter Stützimpuls je Ende ab H unter 7,974·10⁻¹⁵. Ruhende Klemmen leisten keine Arbeit. |
| Schieber und Abgriffe | Schieberimpuls unverändert, Betrag der Position unter 0,010039. Letzte Marke passiert, beide neuen Wege offen. Die idealen masselosen Getriebe haben keinen eigenen Bewegungsimpuls. |
| E, W und Q | Nur Q wird isoliert. Der Rest E₃ gehört weiterhin zu W. Die symmetrischen internen Energiekonten führen im Modell keinen räumlichen Impuls. |

Die Relativimpulse von B und R ändern sich um μΔu und μΔv. Ihre Summe ändert sich um das Integral von 2F_S. Das ist mit verschwindendem räumlichem Gesamtimpulswechsel vereinbar. Die Abstützung der alten Feder bleibt belastet. Weder identische Klemmorte noch eine Rückkehr des Schiebers zum Start werden vorausgesetzt. Innere Freiheitsgrade der Energiespeicher, Drehmomente und reale Auslöser bleiben ausserhalb dieser Modellbilanz.

## Gemeinsame Gegenprobe bei versetztem B

Wähle die freie direkte synchrone Teilfamilie, B an +ε und −ε in Ruhe, R im Ursprung in Ruhe. Alle Nicht-Signal-Parameter und Schieberfehler sind paarweise gleich. Ein Beispiel aus [den Zuordnungen](elastik.json) ist 003120210/64 für Ja gegen 012111210/13 für Nein. Für die gleichzeitigen direkten Kontakte können die Koeffizienten beide 0,002 sein, die alten Hebel beide 1000, C zentriert in Ruhe, Anfangshub null und der Schieber nominell. Die neue Ratenwahl ist auf beiden Bahnen identisch.

Aus [der früheren Vorzeichenrechnung](wiederlesen.json) folgt für das zentrierte B am zweiten Schaltende σq₂ ≥ A > 1,227405·10⁻⁶. Die Verschiebung von q(0) addiert sich bis t₂ unverändert zu q, da die Kontakte auf Geschwindigkeiten wirken, die alten Abgriffe an der momentanen Lage einrücken und der Hub von den Bewegungsdifferenzen abhängt. Für q(0) = 2ε folgt q_Ja ≥ 2ε+A und q_Nein ≤ 2ε−A. Die zulässige Hilfsbahn mit q(0) = −2ε liefert q_Nein ≥ 4ε−4,901869·10⁻⁶ über die durchgehende B-Hülle des verbundenen Zweigs. Diese Hilfsbahn dient nur der Schranke. Die verglichenen Bahnen beginnen beide bei +2ε.

Wegen r₂ = 0 sind z₂ = S₂ = q₂. Mit K_z ≥ 323, K_S ≥ 528 und |q_Nein| < 0,901869·10⁻⁶ ergibt sich für alle 64 × 232 = 14 848 Paare dieser Präparation

    V_Ja−V_Nein = (K_z+K_S)(q_Ja²−q_Nein²)/2 > 4,085981·10⁻⁹
    W_Nein−W_Ja = (V_Ja−V_Nein) exp(−λT) > 1,940224·10⁻¹³.

Für 0 < x = λT < 10 begrenzt die positive Taylor-Summe bis Grad 60 die Exponentialfunktion von unten. Der fehlende Rest ist höchstens der Term 61 geteilt durch 1−x/62. Kehrwerte und die beiden Dauergrenzen ergeben 0,00004748489 < exp(−λT) < 0,007083764. Der Abfluss schwächt die Differenz, kann sie aber in endlicher Zeit bei diesem Gesetz nie vollständig beseitigen.

Schon die Projektion des gemeinsamen Hilfszustands auf W widerlegt die vorgeschriebene exakte Unabhängigkeit. Das gilt auch dann, wenn sämtliche anderen Hilfsgrössen übereinstimmen würden. Der Test belegt keine technische Lesbarkeit dieses Unterschieds, keine Entropie in Bit und keine Aussage über alle möglichen Verlustgesetze. Eine mögliche gemeinsame Nullanzeige bei zentriertem B gehört zu einer anderen Präparation.
