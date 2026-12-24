# X6-SCALE I1.21 · Kausale Übertragung der Quelleninformation von Ereignis 0 zu Ereignis 3

24. Dezember 2026 · Offene Variante A · Interne Modellprüfung · **P3 HOLD**

Der Vorwärtslauf aus I1.6 hat bereits einen Weg für den Quellenanteil a. Ereignis 0 muss ihn bei der Präparation kennen. Ereignis 1 gibt die Meldung weiter. Sie erreicht 2 vor der Schalterwahl und 3 danach. In beiden Zweigen ist 0 → 1 → 2 → 3 der einzige Weg über unmittelbare Nachbarn. Eine erst an 17, 20 oder 22 getroffene Wahl kann Ereignis 3 nicht erreichen.

Bei exakt bekannten Schalterdaten und den festen zentralen Hilfsuhrenpaaren aus I1.20 reichen **510 554 unterscheidbare Meldungen** über a für beide Zweige aus. Weniger genügt bei der gewählten absoluten Fehlerschranke von 10⁻¹¹ für die Ausgangssumme A₃ nicht. Das sind 19 Bit bei fester Wortlänge. Mit allen 524 288 Codes bleibt der Fehler unter 9,739 · 10⁻¹². Ein endliches Alphabet für eine einzelne Meldung kann nicht jedes reelle a exakt wiedergeben.

[Bericht mit interaktivem Rechner](../X6_SCALE_I1_21.html) · [Druckfassung](../X6_SCALE_I1_21.pdf) · [Laufprotokoll](Lauf.txt) · [Referenzlauf](Referenzlauf.txt)

| Frage | Herleitung | Programm |
|---|---|---|
| Wo ist a bereits vorhanden? | [Präparation und Vorwärtslauf](herkunft21/Herkunft.md) | [herkunft.py](herkunft21/herkunft.py) |
| Welche Ereignisse erreichen 3? | [Kausalordnung und Geburtsfolgen](wege21/Wege.md) | [wege.py](wege21/wege.py) |
| Können die frühen Einzelbeiträge a tragen? | [Flüsse und Schnittmomente](strom21/Strom.md) | [strom.py](strom21/strom.py) |
| Wie wird die Meldung weitergegeben? | [Versuchsvertrag](Genauigkeit.md) | [kanal.py](kanal.py) |
| Warum sind es genau 19 Bit? | [Fehlerzertifikat und Mindestzahl](Genauigkeit.md) | [genau.py](genau.py) |
| Was passiert an Zellgrenzen und bei Ausfall? | [Kontrollversuch](../X6_SCALE_I1_21.html#s4) | [versuch.py](versuch.py) |

## Rechnen ohne Netzwerk

Die Einzeldateien auf GitHub dienen der Durchsicht. Das [vollständige Archiv](../X6_SCALE_I1_21_Pruefpaket.zip) enthält alle Vorgängerdateien und die ursprünglichen Prüfsummen. Die Links zu älteren Nachweisen führen hier zu den veröffentlichten Fassungen im Stand von I1.20.

Das Archiv vollständig entpacken und im Ordner `X6_SCALE_I1_21` mit Python 3.12 ohne Optimierung arbeiten. Die Standardbibliothek genügt. Eigene Ausgaben ausserhalb des Prüfverzeichnisses speichern.

~~~sh
python3 -IBS verify.py
~~~

Der [Prüfer](verify.py) kontrolliert den Dateibestand und die [SHA-256-Prüfsummen](SHA256SUMS). Er rechnet die neuen Prüfungen und die Vorgängerrechnung nach und vergleicht beide Protokolle zeilenweise. Der vollständige Lauf dauert mehrere Minuten. Mit `python3 -IBS verify.py --kurz` entfällt die Neuberechnung der Vorgängerstudien. Die analytischen Argumente sind Teil des Nachweises. Die Programme prüfen die dazugehörigen Zahlen und Identitäten.

### Einzelne Übertragung

~~~sh
python3 -IBS kanal.py 1941 -1.5e-9 -1 524288
python3 -IBS kanal.py 1941 -1.5e-9 1 510554
python3 -IBS kanal.py 1941 -1.5e-9 1
~~~

Die Argumente geben D, a, die spätere Schalterwahl s und optional die Stufenzahl an. Dezimalzahlen mit Punkt oder Brüche eingeben. Der Sender erhält keine Schalterwahl. Ohne Stufenzahl wird der eingegebene Bruch verlustfrei weitergegeben. Auch dann wertet der Empfänger für A₃ und t₃ eine Näherungsformel mit zertifizierter Fehlerschranke aus. Er benötigt keine Dateien neben dem Skript.

Mit Node.js und BigInt prüft `python3 -IBS ansicht.py` zusätzlich den [eingebetteten Rechner](ansicht.py). Der Test vergleicht die angezeigten Werte in allen 42 210 Einstellungen mit rationaler Python-Arithmetik und prüft die Rückstellung. Er bildet die Bedienelemente im Speicher nach. Die grafische Darstellung wird dabei nicht getestet.

## Bezugsstand und Geltungsbereich

Der Ordner `ref/` im Prüfarchiv von I1.21 verweist auf die Nachweise aus [I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/README.md). Er enthält das unverändert entpackte [Prüfpaket I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/) aus [PR 623](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/623).

- SHA-256 des I1.20-Archivs `327acc2ef5ffe6053e864775926d265b4aa7c3aed22a3f0dc297b7d1e2ea0fea`
- SHA-256 des eingebetteten `ref/SHA256SUMS` `1f1ce98ec226b70fa4e6b166a85d73bea770c0c77dfb36d59d6adab768b2d79b`

Geprüft ist der Modus L mit W = 2049, 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 · 10⁻⁹. Beide Hilfsuhren bleiben je Zweig im Voraus festgelegt. Die Hauptuhr bleibt frei. Die Meldung beeinflusst die tatsächlichen Quellenimpulse nicht. Für die Auswertung ist der Sollwert j₂ massgeblich. Eine spätere Messung der ganzen Reaktion ist unzulässig.

Die Annahme eines kopierbaren Zustands stammt aus der früheren Rechenregel. Die bisherigen Uhren, Gewichte und unveränderten Einzelbeiträge liefern dafür keinen physikalischen Träger. Die Erzeugung des Zustands, seine Energiebilanz, die Rückwirkung beim Auslesen und eine unabhängige Replikation bleiben offen.

[Lizenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/LICENSE) · [Hinweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/NOTICE)
