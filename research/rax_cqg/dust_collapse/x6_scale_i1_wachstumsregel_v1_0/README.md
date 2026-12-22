# X6-SCALE I1.6 · Kausale Wachstumsregel für Gewichte und Endverknüpfung

**22. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/) · [Interaktiver Modellversuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.html) · [Bericht](X6_SCALE_I1_Wachstumsregel.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Wachstumsregel.tex) · [Prüfpaket](X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Eine frühe Wahl bestimmt den weiteren Verlauf

In der [Referenz I1.5 aus #602](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/) blieb die letzte Verbindung frei wählbar. Damit reichten die gemeinsamen frühen Daten in N26 für eine sichere Gewichtsprognose bei 16 nicht aus. I1.6 bindet die Endverknüpfung bereits an die Schalterwahl bei 2. Zusammen mit der vorbereiteten Quelleninformation legt sie die beiden über 15 weitergegebenen Beträge fest. Bei 16 und 19 entstehen daraus die Gewichte. Im weiteren Verlauf bleibt jedes Gewicht unverändert.

Für Modus L, D = 1941, a = 0 und W = 2049 liefert die Rechnung vierten Grades die folgenden gerundeten Werte.

| Schalter bei 2 | Zweig | Gewicht bei 16 | Gewicht bei 19 | Direkte Eltern des Endereignisses |
| --- | --- | ---: | ---: | --- |
| −1 | N25 | 0,04893073269771 | 0,00667096890645 | 23 |
| +1 | N26 | 0,04095346750856 | 0,00653591080211 | 11, 13, 23 und 24 |

Aus jeweils einem Gewicht und den Daten der Quellenuhren können die Empfänger bei 18 und 21 die [Schalterwahl und den Stellwert zurücklesen](pruefung/ruecklesen.md). Bei 21 bestimmt die Wahl, ob mit 4, 5 und 6 ein gemeinsames Kind oder zwei entstehen. Für das Endereignis genügt im ersten Fall eine Meldung von 23. Im zweiten Fall verlangt die [Paarregel](pruefung/abschluss.md) ausser den Meldungen von 23 und 24 noch die von 11 und 13.

## Was zusätzlich vorausgesetzt wird

- Auch die Grundform mit 23 und 24 als einzigen Eltern des Endereignisses ist in N26 zulässig. Erst die Zusatzforderung, bei zwei Kindern eine feste Ergänzung über den gesamten geprüften Bereich zu verwenden, erzwingt 11 und 13 gemeinsam.
- 4, 5 und 6 haben dieselbe Vergangenheit und dieselben eingehenden Kopplungen. Bei D = 1941 unterscheiden sich die stationären Gewichte von 4 und 6 dennoch um mehr als 0,00306. Die [Unterscheidung eines Paars und eines Einzelplatzes](pruefung/geschwister.md) muss früh vorbereitet sein.
- Die [Koeffizienten](pruefung/Felder.json) sind vor dem Lauf aus den vollständigen stationären Gleichungen beider Modellordnungen [hergeleitet](pruefung/herleitung.md). Die physikalische Herkunft der Rollen, der Signale und der Kalibrierung bleibt offen. Die Übertragbarkeit auf neue Ordnungen ist ungeprüft.

Bei festem Modus und Zweig, unabhängig variierenden Eingaben D, a und W und ohne weitere variable Information am Empfänger sind [zwei stetige reelle Signale](pruefung/signalzahl.md) für das Gewichtspaar nötig. Bei a = 0 genügt ein Signal, um beide bisherigen Toleranzen einzuhalten. Die [Zahl unterscheidbarer Nachrichten](pruefung/quellen.md) bei anderen Nebeninformationen ist eine eigene Frage.

## Prüfung und Reproduktion

Der [Vorwärtslauf](pruefung/vorwaerts.md) wurde für 174 Eingaben mit je drei Geburtsfolgen geprüft. Alle 522 Läufe bestanden. Die direkte Kontrolle erfasste 5 916 Gleichungen. Für die gesamten Bereiche der sechs Kombinationen aus Modus und Zweig bleibt der Betrag jeder vorgeschriebenen Gleichungsabweichung bei Gesamtgrad vier unter 7 · 10⁻²¹. Die offenen Zeilen bei 8, 9, 10 und dem Endereignis bleiben ausgenommen.

Das [vollständige Prüfarchiv](X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_Wachstumsregel` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Hauptprüfung verwendet die Standardbibliothek. Sie prüft die SHA-256-Werte und wiederholt die Rechnungen einschliesslich der Referenz I1.5 und ihrer Vorstudien. Der erforderliche Ordner `ref` liegt im ZIP-Archiv. Die [Leseansicht der Programme](pruefung/) enthält das [Prüfprotokoll](pruefung/Lauf.txt) und das [Referenzprotokoll](pruefung/Referenzlauf.txt). Die optionale Prüfung mit Node.js und `python3 -IBS anzeige_test.py` kontrolliert die Anzeigelogik für 57 088 Eingaben. Eine unabhängige externe Replikation steht aus.

~~~text
a796e382c3fb81ec89867c084cca702c568fdbd5ce8b7b39c5f6da45b5be31cb  X6_SCALE_I1_Wachstumsregel.html
03a94015ebc271cda4635a4f977eb97063fa6dc40bafd360193b6952cc423ddc  X6_SCALE_I1_Wachstumsregel.pdf
2af4db4e13b803afdebc135a882878afbf5e298b9163f2e2e97f52f65a8b5fba  X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip
~~~
