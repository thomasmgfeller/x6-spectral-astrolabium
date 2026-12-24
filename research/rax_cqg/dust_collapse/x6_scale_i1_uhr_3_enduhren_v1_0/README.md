# X6-SCALE I1.19 · Kausale Entstehung der Uhr bei Ereignis 3 unter beschränkten Enduhren

24. Dezember 2026 · Offene Variante A · Interne mathematische Untersuchung · **P3 HOLD**

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/) · [Uhrenrechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.html#s4) · [Tauschversuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19.html#s5) · [Bericht als PDF](X6_SCALE_I1_19.pdf) · [Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/X6_SCALE_I1_19_Pruefpaket.zip)

Bei der Geburt von Ereignis 3 stehen die Schalterstellung und der Sollwert bei Ereignis 2 zur Verfügung. Genügen diese Angaben, wenn die Uhren an den Enden beschränkt bleiben müssen?

- **Drei offene Enden.** Im Modus L mit W = 2049, 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 · 10⁻⁹ setzt die zusätzliche Regel C die Uhr bei 3 in beiden Zweigen früh fest. Alle drei Enduhren bleiben unter 17. Die übrigen Felder werden gemeinsam stationär bestimmt.
- **Vier offene Enden.** Zwei Lösungen mit derselben Präparation, Ordnung und denselben Endgewichten besitzen dieselben vier Endwerte in verschiedener Zuordnung. Selbst im Intervall von 8,409 bis 8,411 unterscheiden sich die Uhren bei 3.
- **Grenzen.** Eine Obergrenze legt die Uhr bei 3 nicht eindeutig fest. Bei unveränderter Fortsetzung der Regel auf D = 1939,25 in N26 und D = 1944,50 in N25 würde das Gewicht bei 10 negativ. Eine allgemeine physikalische Auswahlregel bleibt offen.

## Nachrechnung

Das [vollständige Archiv](X6_SCALE_I1_19_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_19` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Lauf prüft 454 SHA-256-Einträge, die neuen Rechnungen und die eingebettete I1.18-Referenz. Die Nachweise und Programme für I1.19 stehen auch [einzeln im Repository](pruefung/). Das Archiv enthält zusätzlich die früheren Eingaben und die vollständige Verzeichnisstruktur für den Lauf. Eine unabhängige Replikation steht aus.

[Protokoll](pruefung/Lauf.txt) · [Referenzlauf](pruefung/Referenzlauf.txt) · [Prüfsummen](SHA256SUMS) · [Quellprüfsummen](pruefung/SHA256SUMS) · [Vorgänger I1.18](../x6_scale_i1_wachstum_2_delta_v1_0/)
