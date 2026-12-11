# P3 · Kausalprüfung auf N25 und N26

**11. Dezember 2026 · Retrospektive Prüfung am [Projektstand d6089ee1fd1f](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/d6089ee1fd1f7e1a8229bc8505988944132db79f).**

Bei 496 Einzelentfernungen kippt das Vorzeichen der Seitenbilanz auf N25 nur bei Ereignis 23 und auf N26 nur bei 23 oder 24. Nach einer solchen Entfernung auf N26 verletzen alle 32 Varianten mit festgehaltenen übrigen Feldern die lokale Bilanz an Ereignis 21. Der Befund isoliert eine Abhängigkeit von der Schichtzählung. Eine dynamische Erklärung erfordert erneut gelöste Feldgleichungen.

[Bericht im Browser lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kausalpruefung_v0_1/X6_Kausalpruefung.html) · [Originales Prüfpaket](X6_Kausalpruefung_Pruefpaket.zip) · [SHA-256-Prüfsummen](SHA256SUMS)

## Messgerät und Zeitauflösung

Der Einbau der passiven Empfangsstation auf N26 verschiebt das algorithmisch gewählte Transportziel von Ereignis 10 zum Empfänger G. Seine native Bilanz beträgt null. Die Seitenbilanz ist bereits vor dem Einbau negativ.

Ein zusätzlicher hypothetischer Ablesefehler von höchstens einem Takt lässt in 10 von 115 Fallpaaren mit möglichen gemeinsamen Anzeigen keine einheitliche Massenschätzung innerhalb von ±2 % zu. Die ursprünglichen 32 idealen Lichtpulsversuche bleiben bestanden.

P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.

## Offline nachrechnen

Das ZIP enthält die Originaleingaben, die exakten Ergebnisse und zwei Auswertungen mit gemeinsamem Datenimport. Nach dem Entpacken im Ordner `X6_Kausalpruefung` mit Python ab 3.10 und der Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B nachpruefen.py > neu.json
cmp neu.json ergebnisse.json
python3 -B gegenprobe.py
```

Der Dateivergleich bleibt bei Übereinstimmung stumm. Die Gegenprobe bestätigt 496 Einzeleingriffe, 32 lokale Bilanzen, 16 Zusatzkontrollen und 10 kritische Taktpaare. Die Prüfungen nutzen dieselben Archive. Eine externe Replikation steht aus.

Der Schlussvermerk im unveränderten Bericht beschreibt den Zeitpunkt des internen Abgleichs vor dieser GitHub-Veröffentlichung.

[Ausgangsstudie zu Ereignis 7](../p3_ereignis_7_und_strombilanz_v0_1/README.md) · [Lichtpuls-Blindversuch](../p3_lichtpuls_blindpilot_v0_2/README.md) · [Forschungsübersicht](../README.md)
