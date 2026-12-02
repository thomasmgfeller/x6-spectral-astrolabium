# Schritt 3 · Staubentwicklung und Replikation des H7-Gegenpaars

Am gemeinsamen Stand von [PR #431](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/431) wurden zwei verschiedene Fragen bearbeitet. Im Staubballteil wird die Wahrscheinlichkeit eines Randempfangs aus einer festgelegten klassischen Bewegung und einer stochastischen Materiepräparation berechnet. Im H7-Teil liegen ein separat versendbarer ergebnisblinder Auftrag und eine exakte interne Vergleichsrechnung für zwei siebenelementige Ordnungen vor. Stand 2. Dezember 2026.

## Klassische Kontrolle am frühen Rand

Am reservierten Schnitt T_b=(7/16)(5√5/3) geht es um mindestens eine Nachricht, die den fest mitgeführten Randempfänger seit dem Start erreichen kann. Die vorgegebenen Anfangsdaten sind R₀=10, M=1/4,1,4 und homogene marginal gebundene Staubmaterie. Für die Primärkontrolle wurde die passive Emissionsrate auf 256 je Masse und Eigenzeit festgelegt. M stammt dabei aus der Präparation. Die physische Masse eines Kausalsatzes wird in diesem Versuch nicht geschätzt.

| M | R(T_b) als Nebenziel | Vorhergesagter Randempfang | Simulation bei 4096 Realisationen | Exaktes 95-%-MC-Intervall |
|---:|---:|---:|---:|---:|
| 1/4 | 9,63201020 | 5,5825 % | 236/4096 · 5,7617 % | 5,0677–6,5197 % |
| 1 | 9,25685060 | 21,8245 % | 868/4096 · 21,1914 % | 19,9486–22,4755 % |
| 4 | 8,48255505 | 68,1061 % | 2811/4096 · 68,6279 % | 67,1818–70,0474 % |

Vertrag, analytischer Rechenweg und Prognosedatei wurden vor dem Öffnen der Zielrechnung lokal gehasht. Die numerische Referenz wurde im selben Projektauftrag durch einen separaten Bearbeiter aus den Modellgleichungen implementiert. Sie erhielt die Vorhersagewerte nicht. Die feinen, archivierten Referenzwerte sind auf zwölf Dezimalstellen gerundet. Der grösste absolute Abstand der Empfangswahrscheinlichkeiten zu diesen Zahlen beträgt weniger als 4,5·10⁻¹³; vereinbart waren 2·10⁻⁸. Das ist Rechenübereinstimmung in derselben Theorie, keine Messung eines realen Kollapses oder zertifizierte absolute Diskretisierungsfehlerschranke.

Direkttransport und unterteilter Transport wurden an jedem der drei Zwischenschnitte für jede Masse geprüft. Die Berechnung umfasst neu entstehende Relationen zwischen Ereignissen beider Segmente. Die Poisson-Zerlegung mit ungeordnetem Randmass wurde analytisch für alle Ereigniszahlen und rational an sechs Ereigniszahlen geprüft. Umbenennungen und gemeinsame Rotation erhalten das Resultat. Eine zweite, ebenfalls schnittkonsistente Regel mit derselben Anfangsrate liefert bei M=4 eine Empfangschance von 69,2093 %. Die Wahl der Emissionsdynamik ist somit für den Befund relevant.

Ein reproduziertes endliches Gegenbeispiel am echten Projektpräfix 1564 liefert bei denselben N13-Marginalen unterschiedliche lokale Zweiganteile. Für den Anteil A unter den Alternativen A und B ergibt sich die Schranke 1/8 für den schlimmsten absoluten Fehler einer einzigen gemeinsamen Vorhersage auf den beiden positiven Zeugen. Eine physische CST-DUST-Übergangsregel, Etappe 6 und P3 bleiben offen. Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf NOT_RUN.

## H7 an Dritte weitergeben

Das separate ZIP «H7-Replikationsauftrag-ohne-Ergebnis» enthält Auftrag, beide Matrizen und Lizenzhinweise. Wer eine ergebnisblinde Nachrechnung vornehmen möchte, beginnt mit diesem ZIP und dokumentiert seinen Befund vor dem Öffnen des Gesamtpakets. Für den Abgleich enthält h7/ die exakte lokale Berechnung. Die drei charakteristischen Polynome wurden unmittelbar aus der Leibniz-Formel über die Permutationen berechnet. Beide Ordnungen liefern die acht Felder derselben H7-Signatur. Die 5040 Kandidaten für eine gerichtete Isomorphie scheitern alle. Ein Zeuge besitzt ein isoliertes Element, der andere keines. Dieses Ergebnis betrifft das vorgegebene einzelne Gegenpaar und war im Repository bereits belegt. Eine externe Person oder Fachgruppe hat diese Vorlage im Rahmen dieses Arbeitsschritts noch nicht bearbeitet.

## Offline-Prüfung

Referenzumgebung: Python 3.12, NumPy 2.3.5 und SciPy 1.17.0. H7 allein benötigt lediglich Python 3 mit Standardbibliothek. Die Vorhersage verwendet Dezimalarithmetik und die H7-Berechnung ganze Zahlen. Simulation und Raumzeitquadratur verwenden Gleitkommazahlen. Der Referenzprüfer verwendet für numerische Reproduktionen explizite Toleranzen.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python3 -B pruefen.py
```

- dynamik/Vertrag.json, vorhersage.py, Vorhersage.json und Vorhersage-SHA256.txt legen den Vorhersageweg offen. dynamik/Herleitung.md enthält die Gleichungen und das Einpunktgegenbeispiel. transport.py, Transportkontrolle.json und Monte-Carlo.csv enthalten die Kompositionstests und alle 12 288 simulierten Historienzähler.
- referenz/rand_referenz.py und Randreferenz.json enthalten den separaten ODE- und Ringintegrationsweg.
- h7/auftrag/ enthält die Blindaufgabe. h7/abgleich/ enthält Originalquellen, Prüfsummen und die erwartete Signatur. Das Gesamtpaket und dieser Bericht sind für eine ergebnisblinde externe Bearbeitung als Einstieg ungeeignet.
- quellen/Praefix1564.zip ist das unveränderte Projektarchiv. Sein vollständiger rationaler Gewichtsprüfer wird erneut ausgeführt. quellen/Klassische_Referenz.md dokumentiert den ursprünglichen Staubballbenchmark.
- Abgleich.json gibt den Fehler gegenüber der archivierten Referenz und die rationale Gewichtsgrenze aus. Kurzbericht.pdf fasst beide Teilversuche zusammen.

Quellen am festen [Repository-Stand e905d26](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e905d2633cfb07cc0fb72bb42a33c650f011e41a): [Klassische Massenreferenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e905d2633cfb07cc0fb72bb42a33c650f011e41a/research/rax_cqg/dust_collapse/early_areal_radius_two_masses_v0_1), [vier austauschbare Marken am Präfix 1564](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e905d2633cfb07cc0fb72bb42a33c650f011e41a/research/rax_cqg/dust_collapse/prefix_1564_four_mark_extension_v0_1), [H7-Vollatlas](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e905d2633cfb07cc0fb72bb42a33c650f011e41a/research/lorentz_n7_complete).
