# Relationale Kausalstrukturen · Kapitel I, Fassung 1.2 und Kapitel II, § 5

Thomas Gfeller · X6 Spectral Astrolabium · 13. Dezember 2026

[Kapitel I lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/) · [Kapitel II öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/#s5) · [Manuskript als PDF](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Relationale_Kausalstrukturen_v1_2.pdf) · [Prüfbericht 1.2](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Pruefbericht_v1_2.html) · [Reproduktionspaket als ZIP, 16,7 MB](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Kapitel_I_II_Pruefpaket_v1_2.zip)

Kapitel I führt die §§ 1–4 zusammen. Lemma 1 erklärt, wann eine Einschränkung des Hassegraphen dieselbe Ordnung ergibt wie die Einschränkung auf den positiven Träger. Die Sätze 1a–c behandeln Umrechnung, Empfangsort und Eindeutigkeit der Auswertung. Die Sätze setzen keine Herleitung der Ordnung aus der NQK voraus.

Kapitel II beginnt auf Seite 9 mit dem Link 20 → 18. Die Änderung der vollen Ordnung erhält die Projektion auf positive Ereignisse. Bei festgehaltenen Feldern ändert sich die stationäre Gleichungszeile am Ziel um −(y₁₈ − y₂₀)². Die numerische Gegenprobe umfasst 256 archivierte Bereiche. Eine erste Neulösung verletzt drei Zeitvergleiche. Eine physikalisch zulässige Alternative und eine Erklärung der 66/96-Mehrdeutigkeit bleiben offen.

**Status** · Die interne Nachrechnung und die Reproduktion auf Google Colab sind bestanden. [Prüfbericht zum Colab-Lauf](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Colab_Pruefbericht_v1_2.html) · [Drittprüfung ohne Musterergebnisse](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Drittpruefung_v1_2.zip) · [Notebook und Nachweise](colab/README.md). Externe Replikation ausstehend. P3 bleibt auf HOLD.

![Links der ursprüngliche und rechts der veränderte Hassegraph im relevanten Ausschnitt](Quellen/null.svg)

## Grafiken und Manuskript

| Abbildung | SVG | PDF |
|---|---|---|
| 1 · Forschungsmodell | [Vektorgrafik](Quellen/map.svg) | [Druckfassung](Quellen/map.pdf) |
| 2 · Vergleich der Uhren | [Vektorgrafik](Quellen/sieben.svg) | [Druckfassung](Quellen/sieben.pdf) |
| 3 · Signalwege zu 21 | [Vektorgrafik](Quellen/wege.svg) | [Druckfassung](Quellen/wege.pdf) |
| 4 · Der Link 20 → 18 | [Vektorgrafik](Quellen/null.svg) | [Druckfassung](Quellen/null.pdf) |

[Offline-HTML](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Relationale_Kausalstrukturen_v1_2.html) · [Manuskriptquelle](Quellen/Text.txt) · [XeLaTeX](Quellen/buch.tex) · [Frühere Kantenprüfung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Kantenpruefung.html) · [Fassung 1.1](../kapitel_i_v1_1/README.md)

Die Lesefassung auf GitHub Pages ergänzt die unveränderte Offline-Ausgabe um Links zu den Materialien. Die Druckfassung umfasst 14 Seiten. Die bearbeitbaren Quelldateien übernehmen die Anordnung des Manuskripts. Kopf- und Fusszeilen sowie die Box «Lesehinweis» sind Zusätze der fertigen PDF-Ausgabe.

## Nachrechnung

[Ergebnisse](Ergebnis.json) · [Prüfprotokoll](Pruefprotokoll.txt) · [Prüfsummen der GitHub-Dateien](SHA256SUMS)

Der [vollständige Download](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/X6_Kapitel_I_II_Pruefpaket_v1_2.zip) ist das unveränderte Offline-Paket mit der SHA-256-Prüfsumme

cc654aa08bd21e09cec0c5bb79dfaa63176b5849ac2ee044ce85f192d6eb25af

Nach dem Entpacken im Ordner X6_Kapitel_I_II_v1_2 den Befehl <code>python3 -B verify.py</code> ausführen. Getestet mit Python 3.12.16 und der Standardbibliothek. Der Prüfer kontrolliert auch das ursprüngliche Kapitel-I-Archiv 1.1 und die Kantenprüfung. Der reguläre Lauf nutzt die archivierten Einschliessungen. Er löst keinen erneuten Volltest aller verschachtelten Vorstudien aus.

Im Git-Checkout kann derselbe Befehl direkt in diesem Verzeichnis verwendet werden. Der zusätzliche Prüfer für das Repository kontrolliert SHA256SUMS und die sechs Archivteile, vergleicht die übernommenen Einzeldateien und führt das Originalprogramm aus dem ZIP in einem temporären Ordner aus. Die Webausgabe enthält den zusammengefügten Download. Manuell lässt er sich in diesem Verzeichnis wie folgt wiederherstellen.

~~~sh
sha256sum --check SHA256SUMS
cat X6_Kapitel_I_II_Pruefpaket_v1_2.zip.00[1-6] > X6_Kapitel_I_II_Pruefpaket_v1_2.zip
echo 'cc654aa08bd21e09cec0c5bb79dfaa63176b5849ac2ee044ce85f192d6eb25af  X6_Kapitel_I_II_Pruefpaket_v1_2.zip' | sha256sum --check
~~~
