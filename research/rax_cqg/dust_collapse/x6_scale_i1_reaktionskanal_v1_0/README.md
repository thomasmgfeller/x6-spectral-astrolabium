# X6-SCALE I1.12 · Herleitung des einzelnen Reaktionskanals aus der ursprünglichen X6-Randwirkung

**22. Dezember 2026 · Offene Variante A · Interner Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/) · [Impulse vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal.html) · [Bericht](X6_SCALE_I1_Reaktionskanal.pdf) · [Prüfpaket](X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip) · [Beweise und Prüfprogramme](pruefung/) · [SHA-256](SHA256SUMS)

## Reicht ein Signal für beide Enden?

**Die ursprüngliche X6-Randwirkung lässt zwei unabhängige Antworten zu.** [I1.11](../x6_scale_i1_randdynamik_v1_0/) untersucht einen Teiler, der nur ein veränderliches Signal empfängt. Ob die Wirkung selbst diese Einschränkung verlangt, lässt sich an zwei stationären Lösungen in N26 prüfen. In beiden hat Ende A die direkten Eltern 11, 13, 23 und 24. Jedes Ende trägt die Hälfte des ursprünglichen Endgewichts.

| Fall | Direkte Eltern von B | Unabhängige Antworten bei festen Endzeiten | Änderung bei B, wenn A seinen Impuls behält |
| --- | --- | ---: | --- |
| D1 | 11, 13, 23 und 24 | 1 | Genau null |
| D2 | 23 und 24 | 2 | Im untersuchten Vergleich betragsmässig über 3,69 · 10⁻¹⁷ |

Der [Rechenbeweis](pruefung/kanal.md) vergleicht innerhalb jedes Falls verschiedene zulässige Vorbereitungen. Beide Enduhren bleiben fest. Alle 35 stationären Gleichungen sind erfüllt. Der Nachweis gilt in den drei Eingabebereichen L, B und U für jede feste halbe Zeitdifferenz bis 1/128 im Betrag.

In D2 kann selbst ein beliebiger stetiger reeller Sender ohne weitere veränderliche Informationen beide Impulse nur näherungsweise übertragen. Auf der untersuchten Fläche liegt der kleinste erreichbare maximale Fehler zwischen 7,39 · 10⁻¹⁸ und 7,41 · 10⁻¹⁸. Die Werte sind dimensionslos. Das Modell macht damit keine Aussage über die Auflösung realer Messgeräte.

Bei **gleicher Vorbereitung** und gleicher halber Zeitdifferenz lassen sich stattdessen die Anschlüsse D1 und D2 vergleichen. Uhr 3 und Gewicht 19 sind in D2 strikt kleiner. Hier kann sich die mittlere Endzeit ändern. Aus dem Vergleich folgt keine zeitliche Richtung der Verursachung.

## Welche Zusatzbedingung reicht aus?

[Alle 221 694 ungeordneten Elternpaare](pruefung/spalten/rang.md) wurden vor einer erneuten stationären Lösung geprüft. Rang eins allein legt die Anschlüsse nicht fest. Reagieren beide Enden und bleibt ihre gemeinsame virtuelle Antwort ein von null verschiedenes Vielfaches der ursprünglichen, bleibt genau das Elternpaar der Einzelregel. Bei [stationär nachgestellter relativer Enduhr](pruefung/reduktion/reduktion.md) ohne zusätzlichen Geräteterm genügt alternativ ein ausgewählter Krümmungstest an vier Uhren. Warum ein physikalisches System eine dieser Bedingungen einhalten sollte, bleibt offen.

## Nachrechnen

Das [Prüfpaket](X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip) vollständig entpacken und im Verzeichnis **X6_SCALE_I1_Reaktionskanal** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Offline-Prüfung verwendet die Standardbibliothek. Sie kontrolliert 289 SHA-256-Werte, wiederholt die vier neuen [Teilprüfungen](pruefung/pruefung.py) sowie die Referenzprüfung und vergleicht beide Protokolle. Der optionale [Anzeigetest](pruefung/anzeige_test.py) mit **python3 -IBS anzeige_test.py** benötigt zusätzlich Node.js. Er prüft 242 406 Reglerkombinationen, sechs Festhaltetests und sechs Rückstellungen mit simulierten Bedienelementen.

SHA-256 des vollständigen Archivs

~~~text
aa0f907a289ddb0395c3844e46bcdf8c9e6588ad388c32592d5110e062418acd
~~~
