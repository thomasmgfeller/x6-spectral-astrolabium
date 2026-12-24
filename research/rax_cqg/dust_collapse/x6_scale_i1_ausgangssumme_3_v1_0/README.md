# X6-SCALE I1.20 · Die Ausgangssumme bei Ereignis 3 mit festen Hilfsuhren

24. Dezember 2026 · Offene Variante A · Interne mathematische Untersuchung · **P3 HOLD**

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20.html#rechner) · [Bericht als PDF](X6_SCALE_I1_20.pdf) · [Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/X6_SCALE_I1_20_Pruefpaket.zip)

Welche Information braucht Ereignis 3, um die Summe seiner ausgehenden Beiträge vorherzusagen? In [I1.19](../x6_scale_i1_uhr_3_enduhren_v1_0/) durften sich die beiden Hilfsuhren bei fester Summe anpassen. Hier legen wir beide Uhren vorab fest. Die Hauptuhr bleibt frei.

- **Hilfsuhren.** Für jeden Zweig gibt es ein eigenes Intervall fester Einstellungen. Im untersuchten Aufbau mit drei Enden und Enduhren bis 17 scheidet ein gemeinsames Paar für N25 und N26 aus.
- **Erhaltung.** Die geprüften Erhaltungsbedingungen verfehlen den notwendigen Bereich der Ausgangssumme A₃. Schon bei festen Hilfsuhren, gleichem Schalter und denselben frühen Reaktionen erzwingen zwei verschiedene Quellenanteile a unterschiedliche Werte von A₃. Dieser Anteil ist in den bisherigen Angaben bei Ereignis 3 nicht enthalten.
- **Vorhersage.** Ist a bekannt, liegt der Fehler des Rechners vor dem Runden für beide zentralen Uhrenpaare unter 10⁻¹¹. Die Näherung stammt aus den vollständigen stationären Gleichungen. Wie die zusätzliche Information rechtzeitig zu Ereignis 3 gelangen könnte, bleibt offen.
- **Geltungsbereich.** Die positiven Ergebnisse gelten auf den angegebenen Zeitästen in Modus L mit W = 2049, 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 · 10⁻⁹. Eine unabhängige Replikation steht aus.

## Nachrechnung

Das [vollständige Prüfarchiv](X6_SCALE_I1_20_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_20` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Lauf prüft 477 SHA-256-Einträge und wiederholt die neuen Untersuchungen sowie die eingebettete Referenzrechnung I1.19. Die Python-Standardbibliothek genügt. Die optionale Zusatzprüfung `python3 -IBS ansicht.py` vergleicht mit Node.js alle 80 802 Reglereinstellungen des Rechners mit einer rationalen Python-Rechnung.

[Beweise und Programme](pruefung/) · [Protokoll](pruefung/Lauf.txt) · [Referenzlauf](pruefung/Referenzlauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Einzeldateien](pruefung/SHA256SUMS)
