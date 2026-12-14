# Etappe 2.14 · Markierte Kausalstrukturen

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_markierte_kausalstrukturen_v0_1/X6_Etappe_2_14.html) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_markierte_kausalstrukturen_v0_1/X6_Etappe_2_14_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Etappe 2.13](../p3_bilanz_21_v0_1/README.md) · [Staubkollaps](../README.md)

## Welche Information fehlt der Quelle?

Eine vorab gesetzte Marke unterscheidet die Rollen von 17 und 20. Welche Impulse die beiden Plätze benötigen, lässt sich damit allein in den geprüften Lösungen noch nicht vorhersagen.

In der strukturellen Vergangenheit von 21 lassen sich die Plätze 17 und 20 bei gleicher Sollzeit vertauschen. Die Kante von 17 nach 18 ist um ε = 10⁻¹¹ schwächer gekoppelt als jene von 20 nach 18. Das Ereignis 18 ist mit 21 unvergleichbar. Von den 976 Idealen der beiden Ordnungen enthalten 578 beide Plätze. In genau den 242 davon, die auch 18 enthalten, verletzt der Tausch die ursprüngliche Kopplung.

Für die ursprünglichen Gleichungen gilt mit G = Σⱼ c₂₀,ⱼ wⱼ die Identität (1 + αG)(p₂₀ − p₁₇) = ε w₁₈ (t₁₈ − t₁₇). Beide Faktoren 1 + αG und w₁₈ (t₁₈ − t₁₇) sind unter den im Bericht genannten Bedingungen positiv. Eine deterministische Regel, die sich bei Umbenennungen entsprechend mitverändert, kann daher aus den symmetrischen lokalen Daten die beiden benötigten Einzelimpulse nicht zuweisen.

## Drei Varianten pro Auftrag

| Kopplung nach 18 | Impulsdifferenz p₂₀ − p₁₇ | Zeit bei 21 |
|---|---|---|
| A · Original | positiv | Referenz |
| B · gespiegelte Rollen | negativ | bei zugeordneten Lösungen exakt gleich wie in A |
| S · beide Koeffizienten auf ihrem Mittelwert | null | in allen 3’210 Fällen von A getrennt |

Die Feldprüfung umfasst 3’210 übernommene Originalzentren, deren Spiegelungen und 3’210 neu berechnete symmetrische Lösungen. Gegenüber A wechseln weder Zweig noch Fensterentscheidung. In allen 310 Gruppen bei fester Reihe, Nachgiebigkeit, Ordnungsgrösse und k sinkt die affine Dimension der Impulsvektoren von vier auf drei.

Bei gleichem Stellwort und gleichen deklarierten frühen Einstellungen enthalten 24 von 180 Klassen der gezielten Grenzreihe unterschiedliche Fensterurteile für die Fortsetzungen. In der Hauptreihe sind es 0 von 444 Klassen. Dieser Vergleich variiert die Fortsetzung und ist von der Änderung der beiden Kopplungen zu unterscheiden. Bei zusätzlich bekannter Ordnungsgrösse erfordern die drei Endzeiten in allen 1’070 Klassen drei verschiedene Impulsvektoren.

Ein zusätzlicher positiver Maximalpunkt mit den direkten Vorgängern 18 und 21 genügt strukturell als gemeinsamer Empfänger. Seine Feldgleichungen wurden in dieser Etappe nicht gelöst. Die stationäre Rechnung sichert lokale Lösungen. Globale Eindeutigkeit, eine gemeinsame kausale Anfangspräparation und eine unabhängige Replikation bleiben offen.

## Reproduzieren

Im ausgecheckten Studienverzeichnis mit Python 3.12 oder 3.13 und der Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py --full
```

Der äussere Prüfer vergleicht die veröffentlichten SHA-256-Werte, die Berichtskopie im Archiv und die separat angebotene HTML-Datei. Er entpackt das geprüfte ZIP in einen temporären Ordner. Der Schnelltest kontrolliert unter anderem die Struktur, die Einteilung der Fälle und die Rangzeugen. Der vollständige Test führt zusätzlich alle 9’630 Variantenprüfungen mit beiden rationalen Einschlussverfahren aus und vergleicht die Ergebnisdateien byteweise. Er verwendet bis zu vier lokale Prozesse und benötigt keine Netzverbindung. Die letzte Zeile nennt PASS und P3 HOLD.

Das Archiv enthält alle nötigen Auszüge aus [#521](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/521) einschliesslich der Herkunfts- und Lizenzhinweise. Für den optionalen Vergleich mit dem unveränderten Eingangsarchiv den folgenden Befehl im entpackten Ordner X6_Etappe_2_14 ausführen. Dazu das [Originalarchiv von 2.13](../p3_bilanz_21_v0_1/X6_Etappe_2_13_Pruefpaket.zip) in dessen übergeordneten Ordner legen.

```sh
python3 -B verify.py --full --original ../X6_Etappe_2_13_Pruefpaket.zip
```

Die README im ZIP erläutert die Zahlendarstellung, die Fehlerschranken und die nachträglichen Kontrollen. Der Prüfbericht enthält die 3’210 Fälle und lässt sich offline öffnen.
