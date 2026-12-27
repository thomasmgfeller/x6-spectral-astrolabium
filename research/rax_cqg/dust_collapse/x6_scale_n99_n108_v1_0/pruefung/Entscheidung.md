# N99–N108 · Was kann eine Zählung entscheiden?

27. Dezember 2026 · Entscheidung nach der internen Prüfung

**Die autonome astronomische Prognose bleibt ausgesetzt.** Aus der bisherigen Zeitwirkung lässt sich eine lineare Antwort auf eine eingesetzte Quelle berechnen. Eine inhärente physikalische Uhr und ein geschlossener kausaler Messbetrieb mit Quellen, Empfänger und Rand folgen daraus bislang nicht. Auch bei extern vorgegebener konstanter Dichte liefert ein endliches Raster von Intervallzahlen keine allgemeine Entscheidung über die Beschleunigung.

## Ausgangspunkt und Trennung der Versuche

Der Ausgangsstand ist [PR 646](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/646) auf [4b9115a](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0). ZIP-Prüfsumme, 24 interne Prüfsummen und sechs Ausgaben der Vorserie wurden mit Python 3.12.16 [reproduziert](Referenzlauf.txt). N98 lässt die Ableseregel und Streudichte frei. Wir nehmen beide Freiheiten getrennt in den Blick.

1. Die stationäre Gabel und ihre Anfangswertvariante verwenden die reduzierte Zeitwirkung von N80. Die Quelle ist eine äussere Last.
2. Die Schwinger auf dem Stationsgraphen von N93 veranschaulichen eine Ergänzung der Wirkung. Sie benötigen gehaltene Zeiten und liefern keine Metrik.
3. Die Poisson-Vergleiche verwenden externe homogene Raumzeiten. Die Zahlen n für Armlänge und Dichte und die Buchstaben F für Gabel oder vierte Potenz des Skalenfaktors haben nur lokale Bedeutung. Aus einer Armzahl wird keine Dichte berechnet.

## Prüfbilanz

| Schritt | Entscheidung und Grenze |
|---|---|
| [N99](dichte/Herleitung.md) | Für die Form von a bei bekanntem Produkt n a⁴ fehlt genau die Form von n oder eine äquivalente Einschränkung. Für die absolute Skala fehlt eine Zahl. Die Minimalität gilt in dieser Vergleichsklasse. Hinzu kommen im Geräteproblem eine Anfangswahl und die Dynamik der Halterungen. |
| [N100](dichte/Herleitung.md) | Bei freier Dichte lässt die konforme Kompensation alle Ordnungseingaben identisch. Jede nur daraus berechnete, identisch präparierte X6-Ausgabe ist ebenfalls identisch. Eine universelle konstante Dichte kann so nicht gegenüber den Alternativen begründet werden. Eine anders motivierte Dichtegleichung bleibt möglich. |
| [N101](uhr/Herleitung.md) | Die gleichförmige Gabel bleibt stationär. Die reduzierte Zeitwirkung hat bis 21 freien Zeiten je Arm ein lokales Maximum, ab 22 einen Sattel. Die [separate Rechnung](kontrolle/Herleitung.md) trennt gleich- und gegensinnige Auslenkungen. Keine materielle Eigenzeiteichung. |
| [N102](uhr/Herleitung.md) | Festgehaltene Enden erlauben Antworten auch am anderen Arm. Bei festem Anfang reagiert auf die Last an A₁ erst A₅ mit 1/332 pro Einheit. Die Fortschreibung hat wachsende Moden. Eine Übertragung zwischen getrennten Armen oder ein universeller Lichtkegel folgt nicht. |
| [N103](bilanz/Herleitung.md) | Im Zusatzmodell ist das Bit nach drei Schritten im Empfänger und die Rückwirkung nach sechs Schritten am Sender messbar. Die Geräteenergie einschliesslich Auslauf ist geschlossen. Bei zusätzlicher Gewichtskopplung gilt Δw = −σ·27/320000. Die X6-Haltelasten bleiben offen. Eine positive quadratische Erhaltungsgrösse für den gesamten ursprünglichen linearen Transferzustand scheitert. |
| [N104](dichte/Herleitung.md) | Beliebig kleine Diamanten mit exakt bekannten Mittelwerten ergeben n a⁴. Diese Inversion verlangt konforme Marken. Eine Rekonstruktion aus unmarkierter Ordnung allein ist nicht erreicht. |
| [N105](dichte/Herleitung.md) | Der statische Vierervolumenfaktor π/24 für die volle Dauer ist bestätigt. Der Minkowski-Grenzübergang einer X6-Dynamik bleibt NOT_RUN. |
| [N106](dichte/Herleitung.md) | Drei Mittelwerte genügen in der quadratischen Intensitätsfamilie. 81 Kontrollen. Bei konstanter Dichte bestimmt die Intensitätsform das Vorzeichen der Expansion, doch die Geburtsstatistik liefert keine eigene Dynamik für a. |
| [N107](dichte/Herleitung.md) | Exakt gleiches gemeinsames Gesetz der zehn Diamantenzahlen bei q(0) = ±1/2. Kleinere Intervalle können dieses konkrete Paar trennen. Die endliche Ununterscheidbarkeit gilt für die vorgegebenen Zählungen. Für komplette Punktdaten gilt stattdessen eine statistische Fehlerschranke. |
| [N108](probe/Herleitung.md) | Autonomer Test NOT_RUN, weil keine eindeutige X6-Messdynamik vorliegt. Separat vorab fixierte bedingte Kontrolle erfolgreich. 32 kubische Testfälle exakt, bei 32 quartischen Gegenproben verfehlen beide Zählextrapolationen ihr Ziel. Eine nachträgliche Warnregel ist getrennt ausgewiesen. |

Die Rechnungen bis N107 sind explorativ. Die Agenten rechneten innerhalb desselben Projekts. Die [Vorabfestlegung](probe/Plan.md) gilt nur für N108 im angegebenen Umfang. Es gab keine externe Replikation, astronomischen Daten, Kalibrierung oder Anpassung.

## Konsequenz

Eine prüfbare Fortsetzung wäre eine eigenständige Randdynamik, die die benötigten Kräfte an A₀ und A₁₄ aus den bisherigen Eingängen erzeugt. Vor einem kosmologischen Test braucht es ausserdem ein begründetes Gesetz für die Dichte und eine Grenze dafür, wie schnell die Geometrie variieren kann. Der konkrete Warnwert aus der Quartik und zusätzliche Zeitmarken sind Kontrollen für solche Annahmen.

Der [Staubballvertrag CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) mit SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34 gilt unverändert für den endlichen Staubball mit Λ = 0. MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben HOLD. Pilotradien 0/8, P3 0/60 NOT_RUN.

Zur Einordnung der Annahmen dienen [Surya zur Kausalmengentheorie](https://arxiv.org/abs/1903.11544), [Perlick zu Radarzeit und Entfernung](https://arxiv.org/abs/0708.0170) und [Hogg zu kosmologischen Distanzen](https://arxiv.org/abs/astro-ph/9905116). Die konkreten Ansätze und neuen Gegenbeispiele sind in den verlinkten Herleitungen angegeben.
