# X6-SCALE I1.20 · Ausgangssumme bei Ereignis 3 mit festen Hilfsuhren

24. Dezember 2026 · Offene Variante A · Interne Modellprüfung · **P3 HOLD**

Für den Drei-Enden-Aufbau aus I1.19 lassen sich zwei je Zweig fest vereinbarte Hilfsuhren über den ganzen betrachteten L-Bereich beibehalten. Bei gleichen Schalterdaten und verschiedenen, bei 3 unbekannten Quellenanteilen sind aber verschiedene Ausgangssummen zwingend. Eine universelle frühe Wahl aus den bisherigen Daten ist in dieser Klasse ausgeschlossen.

[Interaktiver Bericht](../X6_SCALE_I1_20.html) · [Druckfassung](../X6_SCALE_I1_20.pdf) · [Laufprotokoll](Lauf.txt) · [Referenzlauf](Referenzlauf.txt)

| Frage | Beweis | Programm |
|---|---|---|
| Welche Erhaltungsbedingungen scheitern? | [Schnittbilanz](Bilanz.md) | [bilanz.py](bilanz.py) |
| Reichen die drei unmittelbaren Kinder? | [Zusätzlicher Anteil](anteil20/Nachweis.md) | [anteil.py](anteil20/anteil.py) |
| Kann dasselbe Paar beide Zweige tragen? | [Trennende Ungleichung](Versatz.md) | [versatz.py](versatz.py) |
| Was erzwingt ein Wechsel des Quellenanteils? | [Sekantenbeweis](schranke20/Sekanten.md) | [sekante.py](schranke20/sekante.py) |
| Gibt es vollständige, eindeutige Lösungen? | [Feste Uhren](lokal20/Feste_Uhren.md) | [fest.py](lokal20/fest.py) |
| Wie genau ist eine frühe Näherung? | [Fehlerzertifikat](lokal20/Rechner.md) | [frueh.py](lokal20/frueh.py) |

## Rechnen ohne Netzwerk

Die Einzeldateien auf GitHub dienen der Durchsicht. Für die Nachrechnung bitte das [vollständige Archiv](../X6_SCALE_I1_20_Pruefpaket.zip) mit allen Vorgängerdateien und den unveränderten Prüfsummen verwenden.

Archiv vollständig entpacken. Im Verzeichnis `X6_SCALE_I1_20` mit Python 3.12 ohne Optimierung ausführen. Der vollständige Lauf kann mehrere Minuten dauern. Protokolle ausserhalb des Prüfverzeichnisses ablegen.

~~~sh
python3 -IBS verify.py
~~~

Der [Prüfer](verify.py) kontrolliert den Dateibestand und alle [SHA-256-Einträge](SHA256SUMS). Er vergleicht die Ausgaben der fünf Programme und der eingebetteten Vorgängerrechnung zeilenweise. Für eine verkürzte Prüfung der neuen Rechnungen samt Dateiprüfung gilt `python3 -IBS verify.py --kurz`. Die analytischen Beweise gehören zum Nachweis. Die Protokolle prüfen die darin benutzten Zahlen und Ungleichungen.

~~~sh
python3 -IBS lokal20/frueh.py -1 0.328655
python3 -IBS lokal20/frueh.py 1 0.388394 1.5e-9
~~~

Der erste Aufruf erhält nur die Stellung s und den Sollwert j₂. Der zweite nutzt eine zusätzliche Meldung a. Beide verwenden exakt dieselbe Vorschrift wie der interaktive Rechner für den entsprechenden Zweig mit seinem festen zentralen Hilfsuhrenpaar. Dezimalzahlen mit Punkt eingeben. Die [optionale Prüfung](ansicht.py) mit `python3 -IBS ansicht.py` benötigt Node.js mit BigInt. Sie vergleicht 80 802 Kombinationen in einer Nachbildung der Bedienelemente mit rationaler Python-Arithmetik. Sie prüft keine grafische Darstellung.

## Datengrundlage und Grenzen

Im vollständigen Prüfarchiv befindet sich der Ordner `ref/`. Er enthält das entpackte, unveränderte [Archiv I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/) aus [PR 622](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/622).

- SHA-256 des I1.19-Archivs `6e91ccba6742590bb541a8a534a5a80795b8484d5638dc1be07404abfd662bbf`
- SHA-256 des eingebetteten `ref/SHA256SUMS` `40480b749056e43bf58f3f645e402b5032683159cae5a11094b43c31a8f17209`

Die positiven Halbversätze sind an I1.19 orientiert. Nur die zwei Hilfsuhren sind vorab eingestellt, die Hauptuhr bleibt frei. Die Zusatzinformation a gehört nicht zur bisherigen lokalen Eingabe bei 3. Eine realisierte Übertragung von a, eine physikalische Auswahl der Hilfswerte und eine unabhängige Replikation stehen aus.

[Lizenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/LICENSE) · [Hinweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/NOTICE)
