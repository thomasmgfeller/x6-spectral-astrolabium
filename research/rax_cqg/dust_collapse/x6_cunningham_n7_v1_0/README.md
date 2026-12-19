# X6 · Nachprüfung von wjcunningham7/causets #1

Stand 19. Dezember 2026. Der Zusatztest N7 gehört zu diesem eigenständigen Nachweis. Der Zenodo-Stand des Benchmarks 1.0 bleibt unverändert.

- [Issue und Korrekturvorschlag](https://github.com/wjcunningham7/causets/issues/1) mit unverändertem Text in issue1.md, abgesehen von Markdown-Titel und Zeilenenden
- [Originalheader](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/inc/Operations.h) aus wjcunningham7/causets, Stand 25f6f090f12da79f59c44b93738d90c2b0217c22
- [X6 Poset Benchmark 1.0](https://doi.org/10.5281/zenodo.25429899) mit dem Original-Prüfskript cpp/check_action.py
- [GitHub-Release](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/x6-poset-benchmark-v1.0)
- [Archivprüfung auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/50539949492)

## Reproduktion

Benötigt werden Python ab 3.10, die Standardbibliothek und für den zweiten Lauf ein C++17-Compiler. Der Quelltext des Fremdprojekts wird nicht mitgeliefert. Alle lokalen Eingaben bleiben unverändert.

1. Im entpackten Ordner die Prüfsummen und die vollständige N7-Zählung kontrollieren. Dieser Schritt funktioniert ohne Fremddateien.

```sh
sha256sum -c SHA256SUMS
python3 -IBS count7.py
```

2. Den X6-Benchmark und den zugehörigen Originalheader separat bereitstellen. Der erste Parameter ist der Ordner, der cpp/check_action.py und x6/ enthält. Den Pfad zum Header als zweiten Parameter übergeben.

```sh
python3 -IBS check_issue.py /path/to/X6_Poset_Benchmark_v1_0 /path/to/causets/inc/Operations.h
```

Das Skript kontrolliert vor dem Kompilieren beide Quellprüfsummen und vergleicht die Korrektur mit dem festen, geprüften Code aus Issue #1. Es verwendet nur temporäre lokale Dateien. Der Vergleich erfolgt für die Originalfunktion und die in zwei Zeilen geänderten Ausdrücke mit lokalem delta. Das Testgerüst verwendet die Mathematikersatzfunktionen aus dem X6-Prüfskript. Die Zusatzzählung prüft die Häufigkeiten jedes Intervallhistogramms auf zwei Wegen.

## Vergleichswerte

Die Ausgaben sind in count7.log und test.log dokumentiert. Compilerversion und letzte Stellen der Gleitkommawerte können je nach System variieren. Für N7 gelten 96’428 Ordnungen und 21’805 Änderungen je lokaler Dimension. Die mathematischen Grenzen stehen in X6_Cunningham_N7.html.

- SHA-256 des ursprünglichen Benchmark-ZIP im Release und im Zenodo-Archiv
  `4d506d568fd172ffa0d045edcc6b93b952b0e64fb0dc9df6a24485ad755164f2`
- SHA-256 des gesamten Zenodo-Downloads zum Zeitpunkt der Archivprüfung
  `6b0fe8ae627118caeac1493d3ae1a2609815c2e61454de553482e04b3bbaf8ba`
- SHA-256 der zu prüfenden Operations.h
  `013d7b7a19e8b39aee96051209ed67ad94a083be0fe44447278b37449d2c3e97`

Die beiden Python-Skripte stehen unter Apache-2.0. Die Rechte am externen Header verbleiben beim ursprünglichen Projekt.
