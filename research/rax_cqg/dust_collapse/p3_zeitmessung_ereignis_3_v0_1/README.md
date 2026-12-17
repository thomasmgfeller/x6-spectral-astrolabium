# CST-DUST · Zeitmessung an Ereignis 3 bei frei reagierender Umgebung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitmessung_ereignis_3_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitmessung_ereignis_3_v0_1/pruefung/X6_Zeitmessung_E3.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_zeitmessung_ereignis_3_v0_1/X6_Zeitmessung_E3_Pruefpaket.zip) · [Herleitung](pruefung/Nachweis.md)

**17. Dezember 2026 · Anschluss an [#542](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/542)**

Die Gleichgewichtsbedingung für w₄ schliesst den bisherigen Zeithub von 1/16 aus. Bei getrennten kleinen Lasten an 3 und 4 reagiert die Zeit an 3 mit entgegengesetzten Vorzeichen. Das Verhältnis von rund −0,602309 ergibt sich aus der geometrischen Beziehung zwischen den beiden Zeiten. Die frühere direkte Eichung von w₄ entfällt.

In einem separaten Versuch lesen wir acht Kräfte bei W = 2042 und 2054 sowie die Zeit an 3 bei W = 2042 ab. Ziel ist das Vorzeichen von w₉ − w₈ bei W = 2051. Die Auswertung mit den feinsten geprüften Kraftauflösungen liefert allein 19 von 39 bisherigen Entscheidungen, mit der Zeitmessung 39 von 39. Die 66 Suchbereiche aus der Vorstudie und eine ideale Rundung mit bis zu 17 Nachkommastellen sind dabei vorausgesetzt.

Alle zwölf neuen Grenzfälle bleiben offen. In zwei Paaren erzwingen identische Anzeigen bei entgegengesetzten Vorzeichen die Enthaltung. Selbst die vier zusätzlichen Zeiten unter Last stimmen paarweise gerundet auf allen geprüften Rastern von einer bis 34 Nachkommastellen überein. Die exakten Zielunterschiede sind sehr klein.

**P3 bleibt auf HOLD.** Die 51 Modellgeschichten sind keine unabhängige Stichprobe. Die stationären Gleichungen ergeben keine dynamische Signallaufzeit. Offen bleiben die physikalisch relevante Auflösung, die Abdeckung des ganzen zulässigen Bereichs und ein realisierbarer Messweg.

## Reproduktion

Im Unterordner [pruefung](pruefung/) oder nach Entpacken im Verzeichnis X6_Zeitmessung_E3 mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --jobs 4
~~~

Der Lauf prüft die SHA-256-Listen und berechnet die 102 Lastpfade, 204 Endablesungen, Gegenpaare, gerundeten Messmeldungen und Intervalle neu. Die Option <code>--with-base</code> rechnet auch die Vorstudien nach. Die äussere Liste lässt sich im Studienordner mit <code>sha256sum -c SHA256SUMS</code> kontrollieren.

- [Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt)
- [Zeitschranke](pruefung/t3hold/Nachweis.md) · [Gegenbeispiele](pruefung/t3pair/Nachweis.md) · [Paarvergleiche](pruefung/t3/vergleich.json)
- [Lastantwort](pruefung/t3/antwort.json) · [Messwerte](pruefung/t3/messungen.json) · [Intervalle](pruefung/t3/intervalle.json)
- [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>f41afe67abf30c08b0271e33ad892fed1f58abf64fab5e98324d2f6563ebda22</code>
