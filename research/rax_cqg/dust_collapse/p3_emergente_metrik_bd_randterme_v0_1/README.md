# Emergente Metrik, Randterme und Staubkollaps

**X6 · CST-DUST · Modellprüfung vom 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktives Gutachten](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1/X6_Metrikpruefung.html) · [Gutachten auf GitHub](Gutachten.md) · [Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1/X6_Metrikpruefung_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Staubkollaps](../README.md)

## Wie weit trägt die Schichtregel von Benincasa und Dowker?

Die Studie prüft an den beiden endlichen Ordnungen aus [Autonomie 5](../p3_autonomie_ereignis_21_v0_1/README.md), was sich aus einer lokalen Schichtsumme über die Raumzeitgeometrie ableiten lässt. Die 76 Parameterfälle stammen aus zwei Modellreihen. Sie sind keine statistische Stichprobe.

| Prüfung | Befund unter den Annahmen des Gutachtens |
|---|---|
| Bilanz bei Ereignis 21 | Bei N26 schliesst die stationäre X6-Bilanz den unveränderten Schichtkoeffizienten 1 auf 22 → 21 aus. Dies gilt für alle 76 Fälle im untersuchten Impulsbereich. Für N25 bleibt die Frage mit diesem Argument offen. |
| Empfindlichkeit | Wird der Zusatz zum Koeffizienten isoliert um 10⁻⁶ erhöht, entfällt für k = ±1 in beiden Reihen die reelle Zeitwurzel bei 21. |
| Signatur | An den Ereignissen 4, 5, 6, 12, 16 und 19 hat die punktweise unverschmierte Form höchstens zwei positive Eigenwerte. Für die Signatur (−+++) braucht sie drei. |
| Randterme | Der Beitrag des untersuchten Ordnungsschnitts zur dimensionslosen Zählform beträgt +27 bei N25 und −67 bei N26. Die Identifikation mit einer materiellen Stauboberfläche bleibt offen. |

Der Ausschluss betrifft die eingesetzten X6-Gleichungen. Er lässt die Frage nach einer gemittelten Metrik und einem dynamischen Kontinuumslimes offen. Die klassischen Oppenheimer–Snyder-Vergleiche trennen den marginal gebundenen Kollaps vom Start aus Ruhe bei endlichem Radius. Die Studie weist keine dieser Dynamiken für X6 nach.

## Reproduktion

Im ausgecheckten Studienverzeichnis mit CPython 3.12 oder 3.13 ausführen. Die Rechnungen benötigen nur die Standardbibliothek. Der optionale Anzeigetest verwendet Node.js 24.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py
python3 -B verify.py --full --node
```

Der Schnelltest vergleicht die Prüfsummen und die archivierten Kopien des HTML-Berichts und des Gutachtens. Der Standardlauf reproduziert alle drei Ergebnisdateien bytegenau und kontrolliert die Schwelle über einen zweiten Rechenweg. Die Option `--full` prüft die Vorgängerrelationen und Sollwerte gegen das [Originalarchiv aus #527](../p3_autonomie_ereignis_21_v0_1/X6_Autonomie_Schritt_5_Pruefpaket.zip). Mit `--node` werden alle 76 Anzeigen geprüft.

Das ZIP enthält die unveränderte interne Fachprüfung einschliesslich Eingabedaten, Prüfprogrammen, Ergebnistabellen, Lizenz und Herkunft. Nach dem Entpacken im Verzeichnis `X6_Metrikpruefung` genügen `python3 -B pruefung.py` und `python3 -B gegenprobe.py`. Eine externe Replikation steht aus.
