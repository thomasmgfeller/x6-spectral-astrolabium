# N223 · Welche Anzahl bevorzugt die Wirkung?

[Prüfer](test.py) · [Ausgabe](Lauf.txt) · [Referenzordnung und Zertifikat](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/kontrolle/Herleitung.md)

## Die additive Konstante zählt

Für die hier untersuchte Variante II übernehmen wir die dynamische Einzelwirkung aus [N73](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/pruefung/n73_74/Herleitung.md) und [N159](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/reaktion/Herleitung.md). Dⱼ ist die Summe der quadrierten Zeitabstände zu strikten Vorgängern, gewichtet mit c = (1,−9,16,−8,0,…), indiziert durch die Anzahl strikter Zwischenorte. Setze z = 1062/137, σ = z²/4096 und Mⱼ = 137/2 + Dⱼ. Dann ist S die Summe der Spalten

    Lⱼ = 1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2
       = 1024(wⱼ−zMⱼ/4096)² + 16 − σ Mⱼ²/4.

Nur die vier ersten Gewichte stehen fest bei 1/8. Der zugehörige Wert der ersten Zeile bleibt Teil der Summe. An jedem anderen Ort liefert Stationarität in w bei 0 < zM/4096 < 1 das eindeutige Gewichtsminimum w = zM/4096. Dieses Minimum gilt bei festem Anschluss und festen Zeiten. Es macht die Zeitreaktionen nicht automatisch null. Der 100er-Aufbau enthält vorgegebene Zeiten mit offenen Lasten, ausdrücklich auch am Schlussort s.

Bei festem N darf für Zeitableitungen der freien Spalten die Konstante 16 je Ort entfallen. Beim Zahlenvergleich beträgt ihr Zuwachs **16 pro Geburt**. In der Normierung der Zielreaktionen erhält man für m zusätzliche unvergleichbare maximale Kopien mit identischer Vergangenheit, Zeit und stationärem Gewicht

    ΔS/σ = m (16/σ − M²/4).

Denn kein alter Term und kein Intervall zu einer anderen Kopie ändert sich. −mM²/4 allein beschreibt die um 16 je freier Spalte verschobene Wirkung in diesen Einheiten. Für S gilt ΔS/m = 16 − 1024w². Der Vorzeichenwechsel liegt genau bei w = 1/8. Die Konstante ändert also sogar das Ergebnis des Vorzeichentests bei q.

## Vollständige Spalten und Randlasten

Im Doppelweg gelten die Zeiten, Ordnungen und Grenzen aus N216. Die Rechnung ergibt gerundet S₇₇ = −231,72648638 und S₁₀₀ = −646,73656804, also eine Differenz von −415,01008166. Das sind Modellwerte der angegebenen Summe. R bezeichnet die Ableitung von S/σ. Pro Schichtbeitrag erhält der Vorgänger i den Zusatz z wⱼ cᵢⱼ (tⱼ−tᵢ)/σ und j das Negative. Die Summe der Änderungen einschliesslich neuer Orte und fester Zeitränder verschwindet. Das ist keine Energieerhaltungsaussage.

| Rolle | Anzahl im Anbau | w | L je Ort | R je Ort im fertigen Aufbau |
|---|---:|---:|---:|---:|
| h | 3 | 0,131706 | −1,762801 | −2462,562658 |
| k | 6 | 0,127804 | −0,725979 | −7127,950092 |
| ℓ | 6 | 0,171428 | −14,092739 | +12450,917565 |
| q | 3 | 0,118588 | +1,599282 | −6991,549004 |
| r | 3 | 0,156103 | −8,953142 | −734,074334 |
| p | 1 | 0,380011 | −131,874149 | −5477,557137 |
| s | 1 | 0,422596 | −166,873650 | −15342,119656 |

Hier ist L zugleich der Preis in S für eine jeweils zusätzliche, unbeobachtete maximale Kopie. Die Ausgabedatei nennt alle geänderten Reaktionen für eine solche Kopie der Rollen p, k, q, r und s. Kopiert wird die Vergangenheit. Vorhandene Nachfolger des Originals erhalten keine neuen Eltern. Bei p steigt jedes der sechs e um 942,861002. Ein zusätzliches k trifft beide Tripel seines Paars. Beide Störungen lassen jeweils zwölf Zielnullen übrig. Die 59 übrigen ursprünglichen Werte bleiben in allen geprüften Versuchen erhalten.

**Stärkeres Gegenbeispiel.** Jede weitere maximale s-Kopie hat dieselben zulässigen Eingangsdaten. Kein c zu den Zieltripeln ist ungleich null. Alle 18 Nullen und 59 geschützten Reaktionen bleiben selbst für beliebig viele solche Kopien erhalten. Wegen Lₛ < 0 besitzt S auf dieser Familie kein unteres Ende. Schon mit den Zielbedingungen allein erzwingt eine globale Minimierung daher kein einzelnes s. Dieses Ergebnis setzt frei vermehrbare offene Enden voraus. Eine Vorschrift für genau eine Schlussuhr, ein fixes N oder die Forderung freier Stationarität aller Zeiten ändert das Problem. Im letzten Fall scheitert bereits die Referenz an Rₛ ≠ 0.

Für frei wählbares m ab null mit fester Steigung bevorzugt Minimierung bei positiver Steigung null, bei negativer den grössten erlaubten Wert oder keinen endlichen Wert. Bei Steigung null gibt es keine Auswahl. Kein inneres m ist ein striktes Minimum. Ein Selektions- oder Wahrscheinlichkeitsgesetz ist damit nicht gegeben.

## Falls die Folgeorte die Kopien sehen

Eine andere Vorbereitung lässt das noch ungeborene s alle n zusätzlichen p als Eltern erhalten. Das ursprüngliche p bleibt ebenfalls Elternort. Sämtliche e liegen bereits wegen der Doppelwege ausser Reichweite. Mit d = 5,5−u und u als p-Zeit ab 13 gilt jetzt

    Mₛ(n) = Mₛ(0) + n d²,
    S(n)−S(0) = nLₚ − σ [2nMₛ(0)d² + n²d⁴]/4.

Die diskrete zweite Differenz ist −σd⁴/2. Die Linearität ist verloren. Im Prüfer liegt Mₛ(471) unter und Mₛ(472) über 4096/z. Das Gewicht erlaubt höchstens 471 **zusätzliche** solche Eltern. Die sechs e verfehlen schon bei einem Zusatz das Ziel. Die Obergrenze begründet keine physikalische Kapazität. Fertige Protokolle werden für diesen Vergleich nicht geändert.

## N221 und N223 · Welche Zahlen lassen sich im Nachhinein bestimmen?

Ein engerer Umkehrsatz nutzt die drei Zielgleichungen gemeinsam. Die sechs alten Zweige seien unverändert. Jedes h liegt unmittelbar über zwei verschiedenen g, jedes k über einem einzigen h und jedes ℓ über einem einzigen k. Jeder Seitenort p liegt über den sechs e. Weitere Summanden haben an den Zielorten Koeffizient null. Alle Rollen verwenden exakt die gemeinsamen Zeiten des 100er-Versuchs. Es wird weder eine Paarung noch eine Vielfachheit vorausgesetzt.

Fixiere einen Zweig. Seien a, b, c die Zahlen der von seinem g erreichten h, k, ℓ. Sei m die Zahl der p. Die Buchstaben H,K,L,P bezeichnen in diesem Abschnitt die M-Werte der vier Rollen, L hier also das normierte ℓ-Gewicht. Zeiten ab 13 sind x,y,t,v,w,u bei f,g,h,k,ℓ,p. Wegen der jeweiligen Elternlisten und identischen Eingangszeiten hängen diese M-Werte nicht von der Zahl der Geschwister ab. Die Beiträge verschiedener Kopien addieren sich. Subtraktion der bekannten Nullgleichungen für 1,2,2,1 ergibt aus f,g

    A(b−2) + B(c−2) = J(a−1),     C(b−2) + E(c−2) = N(a−1),
    A = 16(v−x)K,  B = −8(w−x)L,  J = 9(t−x)H,
    C = −9(v−y)K,  E = 16(w−y)L,  N = −(t−y)H.

Die Determinante AE−BC ist positiv. Damit b−2 = α(a−1), c−2 = β(a−1) mit α ≈ 0,16071407 und β ≈ 0,03936835. Aus e folgt

    m−1 = γ(a−1),    γ = (8vKα − 16tH)/(uP),    −0,192 < γ < −0,190.

Für a = 0 läge m echt zwischen 1 und 2. Für a von 2 bis 6 läge m echt zwischen 0 und 1. Für a ≥ 7 wäre m negativ. Also erzwingt die Nichtnegativität und Ganzzahligkeit **genau a = 1, b = c = 2, m = 1**. Insbesondere müssen die h eine perfekte Paarung bilden. Welche Paarung und ob jedes k ein eigenes ℓ besitzt, bleibt offen. Auch die Anzahl q,r,s folgt daraus nicht. Die Vorgabe der Zeiten stammt bereits aus der erfolgreichen Doppelweg-Präparation. Der Satz ist ein Konsistenztest der Endreaktionen und kein zeitlich lokaler Erzeugungsmechanismus.

**Kontrolle der Zuordnung.** Im ersten Paar folgen beide ℓ demselben k, das zweite k bleibt ohne Nachfolger. q folgt weiterhin beiden ℓ. Vom g bis q liegen immer noch vier Zwischenorte. Die Zielnullen bleiben formal erhalten. Bei der ursprünglichen s-Zeit scheitert diese alternative Ordnung jedoch mit Mₛ ≈ 528,81127 > 528,39172 an der Zulässigkeit. Nur die separate Planung mit s bei 13 + 5,49 liefert Mₛ ≈ 526,04290 und einen zulässigen Gegenfall zur eindeutigen Zuordnung. Die s-Zeit beeinflusst den Umkehrsatz hier nicht.

## Weitere Wirkungsterme und Beleggrenzen

[N88](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/Entscheidung.md) trennt die dynamische Einzelwirkung von den historischen markierten Rand- und Hilfsimpulstermen aus [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md). Ein unveränderter Beitrag an festen alten Marken kürzt sich bei Differenzen. Eine neu gewählte Randmenge oder wechselwirkende Haltevorrichtung erforderte einen eigenen Term. Es gibt dafür in dieser Referenz keine Kosten- oder Massregel.

Als gesonderte Kontrolle würde der geometrische Zusatz aus [N51](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n51_n55_v1_0/pruefung/n51/Herleitung.md) bei festem Faktor G die Steigung um G(1−Σc) ändern. Dies ergibt −5G für p, +2G für k und −24G für s. Für G ≥ 0 bleibt der s-Ausschluss bestehen. Die Vorzeichen anderer Rollen können wechseln. Allgemein würde ein zusätzlicher Term B(N) den ersten Unterschied um B(N+1)−B(N) verändern. Eine nichtlineare Zahlabhängigkeit kann die Auswahl ändern, ist aber nicht aus den hier geprüften Feldableitungen bestimmbar. Weder ein solches Gesetz noch ein Historienmass noch eine Geräteenergie wurde eingesetzt.

## Numerischer Nachweis

Der Test rekonstruiert für jede Variante alle offenen Intervalle aus direkten Eltern, wertet die ungekürzte Summe in Brüchen aus und prüft die quadratische Ergänzung Spalte für Spalte. Zeitmitten für v,w,u sind die durch Kontraktion bestätigten Gitterwerte von N218, Radius 10⁻²⁴. Die alten g werden bis auf 10⁻⁴⁰ eingeschlossen. Die Koeffizienten α,β,γ sowie die Gewichtsgrenze mit vielen p werden durch rationale Intervalle geprüft, einschliesslich der Zeitunsicherheit. Für die direkt aufgebauten höchstens 105 Orte mit |c| ≤ 16, Abständen unter 21 und Differenzfehler ≤ 2·10⁻²⁴ liegt der M-Fehler unter 2·10⁻¹⁸. Daraus folgen bei |M| < 530 ein Fehler in S unter 10⁻¹⁴ und pro R unter 10⁻¹². Ausgabewerte sind gerundet. Zielnullen ergeben sich aus der unveränderten Referenz, den genau verschwindenden Schichtkoeffizienten und den Gleichungen, nicht aus einer numerischen Toleranz.
