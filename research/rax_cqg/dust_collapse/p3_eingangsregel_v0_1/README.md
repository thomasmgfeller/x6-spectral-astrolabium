# CST-DUST · Eingangsregel und Endkraft im Uhrvergleich

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_eingangsregel_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_eingangsregel_v0_1/X6_Eingangsregel.html) · [Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_eingangsregel_v0_1/X6_Eingangsregel_Pruefpaket.zip) · [Offline nachrechnen](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#560](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/560) · P3 offen**

## Was ändert sich durch die Endkraft?

Zwei Verläufe haben bis einschliesslich Ereignis 9 die gleichen Eingangsdaten und Messwerte. An Ereignis 10 fällt in einem Verlauf die Endkraft weg. Im lokalen Modell sinkt dadurch die Federenergie. Der aktive Hub wird kürzer und der Rücklauf länger. Die mechanische Dauer wächst bei Nulllast um 0,14 %, während das X6-Feldintervall um 1,70 % schrumpft. Der relative Fehler steigt von +1,4364 % auf +3,3410 %.

Die Trägheit I = 1,45 · 10⁻⁶ aus der [Vorstudie](../p3_federausloeser_v0_1/README.md) bleibt fest. Der Gang wird an 9 geeicht. Die Tabelle zeigt nach aussen gerundete Fehlerintervalle über alle unabhängigen Lasten von −10⁻⁶ bis +10⁻⁶ an 8, 9 und 10.

| Vorbereitung | Mit Endkraft | Ohne Endkraft |
| --- | ---: | ---: |
| Lokal, U₇ = −0,034 | 1,435 bis 1,438 % | 3,340 bis 3,342 % |
| N25, W = 2048 | 1,628 bis 1,631 % | 3,319 bis 3,321 % |
| N26, W = 2048 | 1,553 bis 1,556 % | 3,343 bis 3,345 % |

Die sechs Hauptbedingungen umfassen vier lokale Fälle mit zwei Startwerten und zwei Endkräften sowie zwei stationär vorbereitete Fälle. Die Abschaltversuche bei N25 und N26 sind nachträgliche Kontrollen mit jeweils unveränderter Vorgeschichte. Die lokalen Fälle setzen feste frühe Zeiten, ein Stromgesetz und die Wahl der frühesten kausalen Wurzel voraus.

## Grenze der Modelluhr

Für das lokale Fallpaar A und B liegt der bestmögliche grösste absolute Fehler bei gemeinsamer Trägheit zwischen 3,150 % und 3,152 %. Über die sechs Hauptbedingungen sind es 3,261 % bis 3,264 %. Selbst wenn zusätzlich ein einziger gemeinsamer Gang frei optimiert wird, liegt der grösste Fehler im Optimum über 2,309 % und unter 2,310 %.

Die Schätzung verwendet den mechanischen Kontakt an 10. Die Feldanzeige an 10 wird dem Leser erst danach vorgelegt. Diese Modellstudie lässt die physikalische Herleitung der Endkraft sowie die gemeinsame Bestimmung von Masse, Eigenzeit und Arealradius offen.

## Nachrechnung

Das ZIP enthält alle 551 Dateien in [pruefung](pruefung/), davon 525 unverändert aus #560. Im entpackten Ordner X6_Eingangsregel mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Prüflauf](pruefung/Prueflauf.txt)
- [Lokale Vorbereitung](pruefung/schnitt.py) · [Stationäre Vorbereitung](pruefung/referenzen.py) · [Versuche](pruefung/versuche.py) · [Leerkontrolle](pruefung/leerprobe.py)
- [Verläufe](pruefung/daten/Verlaeufe.json) · [Messanzeigen](pruefung/daten/Anzeigen.json) · [Schranken](pruefung/daten/Schranken.json) · [Randwechsel](pruefung/daten/Randwechsel.json)
- [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages fügt die drei Teile zum Originalarchiv zusammen. Im Studienordner des Repositorys lässt sich diese Datei unabhängig rekonstruieren.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Eingangsregel_Pruefpaket.zip.00[123] > X6_Eingangsregel_Pruefpaket.zip
echo '48b66c6a76881923e43d2033c6de0ac0ab69a2d643198226e3c3ce00ce36a80b  X6_Eingangsregel_Pruefpaket.zip' | sha256sum -c -
~~~
