# CST-DUST · Gewichtsunterschied und Uhrensignal

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gewicht_und_uhr_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gewicht_und_uhr_v0_1/pruefung/X6_Gewicht_und_Uhr.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_gewicht_und_uhr_v0_1/X6_Gewicht_und_Uhr_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#543](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/543)**

Auf den 51 untersuchten stationären Zweigen ändern sich die Differenz D = w₉ − w₈ und der Zeitkontrast A = t₉ − 2t₈ + t₇ gemeinsam, wenn allein die Last W an Ereignis 3 von 2050 bis 2052 variiert wird. Der Betrag der Änderung von A liegt zwischen dem 44,62- und dem 46,36-Fachen der Änderung von D. Bei 20 der 51 Lastverläufe kehrt sich die Gewichtsfolge um, ohne dass die beiden Takte gleich lang werden.

Bei einem angenommenen Fehler von höchstens 5 · 10⁻¹⁸ je Zeitmarke sind Änderungen von D über 8,965 · 10⁻¹⁹ auf demselben Lastverlauf sicher unterscheidbar. Zwei neue Gegenpaare haben innerhalb jeder Ordnung bei gleichem Material und geänderter Präparation exakt das gleiche A und entgegengesetzte Vorzeichen von D.

## Auslese im Zielzustand

Beide Verfahren unterscheiden alle 51 bisherigen Fälle und die vier zusätzlichen Geschichten bei der angegebenen Rundung. Die Nachkommastellen sind getestete Auflösungen in Modelleinheiten.

| Eingaben bei W = 2051 | Zeiten | Steifigkeit κ |
|---|---:|---:|
| 14 Zeitmarken bis Ereignis 10 | 19 | 15 |
| Vollständiger Uhrensatz und bekannte Ordnung | 26 | entfällt |

**P3 bleibt auf HOLD.** Die Untersuchung verwendet synthetische Gleichgewichte und Daten aus dem Zielzustand. Eine autonome Prognose und ein physikalischer Grenzwert für Radius, Masse oder Horizont bleiben offen.

## Reproduktion

Im Verzeichnis [pruefung](pruefung/) oder nach Entpacken im Ordner X6_Gewicht_und_Uhr mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die Option <code>--with-base</code> rechnet die Vorstudie #543 zusätzlich nach. Für die äussere Prüfsummenliste im Studienordner genügt <code>sha256sum -c SHA256SUMS</code>.

- [Lastpfade und Messgrenzen](pruefung/last/Nachweis.md) · [Gegenbeispiele](pruefung/gegenprobe/Nachweis.md) · [Vergleich](pruefung/vergleich.json)
- [14 Zeitmarken](pruefung/lokal/Nachweis.md) · [Vollständiger Uhrensatz](pruefung/rekonstruktion/Nachweis.md) · [Eingabebeispiele](pruefung/beispiele/)
- [Prüfprogramm](pruefung/verify.py) · [Protokoll](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>1a045d69ac744469526e4136c191a9033632daf89c6b459b9a1cc5c8406cb664</code>
