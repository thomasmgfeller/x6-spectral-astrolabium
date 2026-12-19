# X6-SCALE · Schnittstellenprüfung und kausale Erweiterung

**19. Dezember 2026 · Version 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/) · [Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html) · [PDF, 9 Seiten](X6_SCALE_Schnittstellen.pdf) · [Reproduktionspaket](X6_SCALE_Schnittstellen_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Bedingter Ausschlusssatz

Kann zur stationären Lösung ein einziges Ereignis hinzukommen, während die bisherigen Felder unverändert bleiben? Für die beiden Ordnungen der [Vorstudie #579](../x6_scale_a7_zweigwahl_v1_0/) ist dies unter den folgenden Voraussetzungen ausgeschlossen.

* Die alte Ordnung, sämtliche Rollen, Parameter, Felder und Pflichtgleichungen bleiben bestehen. Die bisherigen Randreaktionen dürfen sich ändern.
* Ein neues maximales Ereignis hat ein positives Gewicht unter eins und eine Zeit oberhalb der Zeiten aller seiner Vorgänger.
* Hinzu kommt genau ein gewöhnlicher S1-Term mit den Intervallkoeffizienten 1, −9, 16, −8 und danach null. Es gibt keine zusätzlichen Kräfte oder Änderungen alter Kopplungen.
* Zeit und Gewicht des neuen Orts werden beide frei variiert.

| Ausgangsordnung | Alle möglichen Vergangenheiten | Alte Zeitgleichung verletzt | Zulässig bei frei variierter neuer Zeit und freiem Gewicht |
|:--|--:|--:|--:|
| N25 | 470 | 466 | 0 |
| N26 | 506 | 502 | 0 |

Unter den je vier übrigen Vergangenheiten erfüllt nur die Menge aus 0 und 1 die neue Gewichtsgleichung bei zulässiger Zeit. Der erforderliche Zeitwert ist (√161 − 1)/8. Die Zeitreaktion ist dann das neue Gewicht mal √161, also positiv. Die Ausnahme erfordert daher eine neue vorgegebene Randzeit und veränderte Anfangsreaktionen.

[Beweis](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html#anbau) · [Randfall und Gegenproben](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html#rand) · [N25, alle Zeugen](pruefung/daten/N25_Erweiterungen.csv) · [N26, alle Zeugen](pruefung/daten/N26_Erweiterungen.csv)

Der Satz betrifft diese einzelne Ergänzung. Andere Wachstumsgesetze, Kompensationen oder reagierende ältere Felder bleiben offen. Die Rechnung belegt keinen physikalischen Signalfluss in die Vergangenheit.

## Datenaustausch und Vergleichsmodell

Der Rückweg über Python-causets erhält alle 395 Relationen und 85 Links. Die separat auf binary64 gerundeten Uhren liefern in 20 von 20 asymmetrischen Archivfällen fälschlich Gleichstand. Bei zuerst exakt berechneter Differenz bleiben alle 20 Richtungen erhalten.

Im flachen 1+1-Diamanten mit 100’000 unabhängigen gleichverteilten Punkten beträgt die Wahrscheinlichkeit mindestens eines Lesers mit der geforderten unmarkierten Vergangenheit rund 0,486726 Prozent. Die Rechnung erfasst die Form der Ordnung. Die autonome Auswahl des A7-Zweigs bleibt offen.

[Präzision](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html#zahlen) · [2D-Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schnittstellen_v1_0/X6_SCALE_Schnittstellen.html#motiv) · [Ausführlicher Beweis](pruefung/motiv2d/Beweis.md) · [Intervallgrenzen](pruefung/daten/Treffer.json) · [Übersicht](pruefung/daten/Befunde.json)

## Offline nachrechnen

Das ZIP entpacken und im Ordner X6_SCALE_Schnittstellen starten oder direkt das [Prüfverzeichnis](pruefung/) verwenden. Die 45 Dateien dort entsprechen dem ZIP-Inhalt bytegenau. Der Kern läuft unter Python 3.12 mit der Standardbibliothek und den beigefügten Originalmodulen.

~~~sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
~~~

Bei vorhandenem NumPy, SymPy und g++ wiederholt der folgende Befehl auch die Matrix-, Algebra- und C++-Kontrollen.

~~~sh
python3 -IBS verify.py --extra
~~~

Der Prüfer rechnet die eingebettete Vorstudie und elf neue Ausgaben nach. Die Breitenangabe in Abschnitt 05 ist eine numerisch geprüfte Schranke im untersuchten Bereich. Für die Zusatzkontrolle an jeder ganzen Grösse von 8 bis 100’000 kann im Prüfverzeichnis folgender Befehl ausgeführt werden.

~~~sh
python3 -BS -c 'import json, skalen; skalen.STEPS=range(8,100001); result=skalen.run(json.load(open("motiv2d/test.json"))["Diamant"]); print(len(result["Grenzen"]))'
~~~

**Prüfstatus.** Die Aussage im unveränderten Bericht zum Veröffentlichungsstand bezieht sich auf den Zeitpunkt des Versuchs vor dieser Freigabe. Die beiden Lean-4-Entwürfe sind ungeprüft. Die symbolische Gegenrechnung mit SymPy ist separat ausgewiesen. CausalSetZoology und Cunningham wurden im Quelltext untersucht. Die C++-Probe ist eigenständig. Die zwei unveränderten Python-causets-Module von Christoph Minz stehen unter der [beigefügten BSD-3-Clause-Lizenz](pruefung/python_causets/causets/LICENSE.md).

[Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Herkunft der Module](pruefung/python_causets/Quelle.json) · [Markdown](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Lean-Entwürfe](pruefung/formal/)

## SHA-256 der Forschungsdateien

~~~text
4b77dd206ff578a7925beb523b284e120aaa91d97b4b85d10d270dc65132f4a6  X6_SCALE_Schnittstellen.html
de657715100d76eb75d9ce5c675db4afdeddc3e23faf0d5583f060c301f1f867  X6_SCALE_Schnittstellen.pdf
dd860371da18017e3863f16a47394b0eb7551d7bff7629223ffc2bc1826b573a  X6_SCALE_Schnittstellen_Pruefpaket.zip
~~~
