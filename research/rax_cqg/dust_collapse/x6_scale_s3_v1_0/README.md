# X6-SCALE S3 · Minimale notwendige Zusatzstruktur

**19. Dezember 2026 · Version 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.html) · [PDF, 5 Seiten](X6_SCALE_S3_Minimalstruktur.pdf) · [Reproduktionspaket](X6_SCALE_S3_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Welche Markierungen müssen erhalten bleiben?

Die fünf bisherigen Markierungen an den Orten 0, 1, 2, 3 und 7 ergeben 32 mögliche Auswahlen. Eine gemeinsame Regel für N25 und N26 sieht nur das Ziel mit seiner markierten Vergangenheit und bei einer Verbindung den geprüften Eingang. Die Zahlen der Orte bezeichnen die Archivbeispiele. Die Zuordnung verwendet weder Ereignisnummern noch spätere Daten, Uhren, Impulse oder stationäre Lösungen.

| Aufgabe | Kleinste Auswahl | Erfolgreiche Teilmengen |
| --- | --- | ---: |
| Eigene S2-Rolle jedes Ereignisses | 1 und 3 | 8 von 32 |
| Art jeder Verbindung am Ziel mit ungeordnetem Quellenpaar | 3 | 16 von 32 |
| Feste asymmetrische A7-Kopplung | keine möglich | 0 von 32 |

Die beiden Ketten bis 4 und 16 sehen ohne die Marke an 3 gleich aus. Ihre letzten Verbindungen verlangen verschiedene Kopplungen. Für die frühe Unterscheidung von 1 gegenüber 17 und 20 ist zusätzlich die Marke an 1 nötig. Der Tausch von 17 und 20 erhält die gesamte Ordnung und alle fünf Marken. Er schliesst die feste Bevorzugung eines Eingangs allein aus diesen Daten aus.

[Die 32 Kombinationen ausprobieren](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.html#wahl) · [Gegenbeispiele](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.html#zeugen) · [Lokale Konstruktion](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s3_v1_0/X6_SCALE_S3_Minimalstruktur.html#regeln)

S3 rekonstruiert die Rollen aus den Vorgängern. Ein blosses Entfernen der Marken im unveränderten [S2-Programm](../x6_scale_s2_v1_0/pruefung/lokal.py) reicht nicht. Die Wirkung bleibt unverändert, es kommen keine physikalischen Freiheitsgrade hinzu. N25 und N26 enthalten dieselbe Gerätegeometrie. Die Herkunft der Markierungen und die Kopplungsstärken bleiben offen.

## Offline nachrechnen

Das ZIP entpacken und im Ordner X6_SCALE_S3 oder im [Prüfverzeichnis](pruefung/) mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Zwei getrennte Verfahren liefern dieselben Klassen und Konflikte für 51 Ereignisse und 85 direkte Verbindungen. Beide lokalen Regeln wurden auf allen 976 vorgängerabgeschlossenen Teilmengen geprüft. Eine externe Replikation steht aus.

[Anleitung](pruefung/README.md) · [Masken](pruefung/Masken.csv) · [Ergebnisse](pruefung/Ergebnisse.json) · [Zeugen](pruefung/Zeugen.json) · [Quellen](pruefung/Quellen.json) · [S1](../x6_scale_s1_v1_0/) · [S2](../x6_scale_s2_v1_0/)

## SHA-256 der Forschungsdateien

~~~text
55f0e4daf62386377425c7096dc3902a436a22c2f2eb349cd769627a20ef7b0f  X6_SCALE_S3_Minimalstruktur.html
e44990c2d533991cb634d8cf6ce797cb7900cb12e60bffd558c1c7a3850e5074  X6_SCALE_S3_Minimalstruktur.pdf
ccdcd92f7e5d30b9b79dcaa5942565fc2c265cf9bf148a07f4cd9e711005d8d2  X6_SCALE_S3_Pruefpaket.zip
~~~
