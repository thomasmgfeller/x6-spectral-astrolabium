# X6-SCALE · Was muss eine kausale Uhr erklären?

**Integrationsprüfung · N25 und N26 · 21. Dezember 2026 · Version 1.0 · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/) · [Leser 18 vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0/#leser) · [Gutachten als PDF](X6_SCALE_Integrationspruefung.pdf) · [LaTeX-Quelle](X6_SCALE_Integrationspruefung.tex) · [Prüfpaket](X6_SCALE_Integrationspruefung_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Was folgt aus der Wirkung?

In der offenen stationären Variante A kann auf den vorhandenen Kausalpaaren weder J noch −J die vollständige Divergenz eines nichtnegativen Vorwärtsstroms sein. Der Ausschluss gilt bei unveränderten Reaktionen an allen Knoten einschliesslich der Ränder. Eigene Materiequellen, zusätzliche Anschlüsse, Speicher und andere konstitutive Gesetze bleiben offen.

- Für Ausgang minus Eingang ist am maximalen Ereignis 10 jede solche Divergenz höchstens null. Die S1-Reaktion erfüllt dagegen J₁₀ > 15 w₁₀ (t₁₀ − t₇) > 0.
- Für die Gegenrichtung gilt am abgeschlossenen Schnitt {0,1} die rationale Schranke J₀ + J₁ > 1,045. Die Summe von −J über diesen Schnitt ist negativ. Bei einem nichtnegativen Vorwärtsstrom kann sie nur null oder positiv sein.

Die zweite Schranke verwendet die Zeitintervalle der [Anfangsreaktionen](../p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md). Der zusätzliche Beweis mit den beiden Schnitten steht auf Seite 4 des Gutachtens. Die Reaktionsbilanz allein begründet keine Erhaltung physikalischer Energie.

## Was unterscheidet zwei Leser?

ε = 10⁻¹¹ ist der Abstand der A7-Linkwerte am Leser 18. Die beiden positiven Breiten h∗/3 und h∗ reproduzieren alle 22 Archivfälle in Wirkung und erster Ableitung. Im [S2-Versuch](../x6_scale_s2_v1_0/pruefung/X6_SCALE_S2_Kopplungen.md) mit halbierter kleinster Impulsdifferenz gilt x = h∗/2.

| Breite | Resultat bei x = h∗/2 |
| --- | --- |
| h∗/3 | Die scharfe Auswahl greift. Unter den geprüften Randbedingungen gibt es keine zulässige Lösung. |
| h∗ | In beiden Ordnungen existieren Lösungen mit den Anteilen 75 % und 25 %. Den blossen gewichteten Zeitquadraten fehlt 3Dh∗/8 in der Wirkungsklammer. |

Die Zuordnung der Leserbreite zu einer physikalischen Skala und die kausale Erzeugung der Gewichte an 16 und 19 bleiben offen. Die Vorschläge für eine spätere Untersuchung I1 sind ein Arbeitsprogramm. Der Zweiwegtest zur Dekohärenz ist ein separates mathematisches Gegenbeispiel.

## Prüfung wiederholen

Den [geprüften Projektstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/82aba6315f1efe80142fc8fdce946612312449a5) oder eine Version mit unveränderten Eingabedateien benutzen. Vom Wurzelverzeichnis des Repositorys aus mit Python ab 3.11 ausführen.

~~~sh
P=research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0
(cd "$P" && sha256sum -c SHA256SUMS && cd pruefung && sha256sum -c SHA256SUMS)
python3 -IBS "$P/pruefung/verify.py" .
python3 -IBS "$P/pruefung/kontrolllauf.py" .
~~~

Das kleine ZIP enthält die Gegenprüfung und die Anleitung. Für die eigene Gegenprüfung ohne lokale Projektkopie gibt es nach dem Entpacken den Aufruf `python3 -IBS verify.py --online`. Dieser lädt vier nach SHA-256 geprüfte JSON-Dateien. Die vollständige Wiederholung der publizierten Teilrechnungen benötigt die lokale Projektkopie.

[Prüfanleitung](pruefung/README.md) · [Eigene Ergebnisse](pruefung/Ergebnisse.json) · [Kontrolllauf](pruefung/Kontrolllauf.txt) · [Eingaben](pruefung/Dateistand.json)

Die interne Nachrechnung bestätigte 1’408 Zertifikate und 22 lokale Lösungen. Die S2-Rechnung lieferte eine bytegleiche Ergebnisdatei. Eine unabhängige externe Replikation und die physikalische Bestätigung stehen aus.

## Anschlüsse

[S1](../x6_scale_s1_v1_0/) · [S2](../x6_scale_s2_v1_0/) · [S3](../x6_scale_s3_v1_0/) · [S4](../x6_scale_s4_v1_0/) · [Autonomie 6](../p3_autonomie_6_v0_1/) · [Autonomie 7](../p3_autonomie_7_v0_1/) · [RAX-CQG](../../../../docs/research/rax/cqg-v0.1/ARCHITECTURE.md) · [Reserveabfluss](../x6_scale_reserveabfluss_v1_0/)

## SHA-256 der Downloads

~~~text
c36d00d6eec183cc7307e53ad8a80650fcfe57ea5df2a36ed7fa0a9dea159e31  X6_SCALE_Integrationspruefung.pdf
2e55c6433f3442ef151f7c509b3c2cbb27ac41785fe9a454adf1e1735892983a  X6_SCALE_Integrationspruefung_Pruefpaket.zip
~~~

