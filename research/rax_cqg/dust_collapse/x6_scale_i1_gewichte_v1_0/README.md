# X6-SCALE I1.3 · Gewichte bei 16 und 19

**21. Dezember 2026 · Interner Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/X6_SCALE_I1_Gewichte.html) · [Bericht](X6_SCALE_I1_Gewichte.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Gewichte.tex) · [Prüfpaket](X6_SCALE_I1_Gewichte_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Wann die frühen Daten genügen

Die [Vorstudie zur Verzweigung bei 2](../x6_scale_i1_anfangsreaktionen_v1_0/) gibt die drei Schaltervarianten L, B und U vor. Bei festem Gerät und bekannter Variante bestimmen die frühe Präparation d und der Impuls über 15 beide Gewichte eindeutig. Die offene S1-Variante A mit W = 2049 und Endgewicht 2⁻²⁰ besitzt für jeden Zweig genau eine zulässige stationäre Lösung. Die vier Ausgänge bei 8, 9, 10 und dem Endereignis bleiben offen.

| Variante | Geprüftes Intervall von d | Information des exakten Impulses allein |
| --- | --- | --- |
| L | 0,00193881 bis 0,00194807 | Bestimmt d und den Zweig |
| B | 0,001901 bis 0,002050 | Im Überlappungsbereich genügt ein zusätzliches Bit |
| U | 0,0019409995 bis 0,001941002 | Bestimmt nur den Zweig |

Der Grenzwert der gemeinsamen Reihen erfüllt alle 33 Gleichungen für N25 bzw. 35 für N26. Die Tafel bis Grad zehn erreicht bei exakter Auswertung einen absoluten Fehler unter 10⁻⁵¹ je Gewicht. Die frühere affine Näherung für L und B trifft das Paar an keiner Stelle exakt. Ein nachträglicher Wechsel der Ausgangswerte kann diesen Fehler wegen der Eindeutigkeit nicht beheben.

## Grenze der lokalen Erzeugung

Bei gleichem d, gleichem Signal und gleichem (J₀, J₁, J₂) erzwingt die Änderung von W von 2048,99 auf 2049,01 einen Anstieg beider Gewichte. Dieser beträgt mehr als 5,8 · 10⁻⁸ bei 16 und mehr als 1,436 · 10⁻⁹ bei 19. Liegt die Wahl allein bei Ereignis 3 und ist sie früh unbekannt, können die Empfänger die beiden Fälle nicht unterscheiden. Der Entwurf berücksichtigt die möglichen Fortsetzungen und Randbedingungen. Die physikalische Entstehung der Antwortfunktionen bleibt offen.

## Reproduktion

Das [vollständige Prüfarchiv](X6_SCALE_I1_Gewichte_Pruefpaket.zip) entpacken und im Ordner X6_SCALE_I1_Gewichte mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die isolierte Neuerzeugung benötigt keine gespeicherten Lösungspunkte. Die Hauptprüfung vergleicht 136’185 Koeffizienten einschliesslich Nulltermen und führt die Vorstudie erneut aus. Der zusätzliche Anzeigetest prüft 15’854 Reglerstellungen mit beiden Zweigen. Eine externe Replikation steht aus.

[Prüfprogramme](pruefung/) · [Protokoll](pruefung/Lauf.txt) · [Geprüfter Referenzstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/3e5ecd08595b8366520793f311a0ab09fc94ca33)

~~~text
75b51ba7b8dacde60943c33f64e5b9882e35f4d677fdd8639bb553316eac8b88  X6_SCALE_I1_Gewichte.html
81443e0601a8816b77226ec06e4a18ffdcb039380db1512b26b37ef6e7aee4e0  X6_SCALE_I1_Gewichte.pdf
233cf2e37f172b4ea97de6de0df5c9565fc351c44bed2e269ff61b2a8cb78da9  X6_SCALE_I1_Gewichte_Pruefpaket.zip
~~~
