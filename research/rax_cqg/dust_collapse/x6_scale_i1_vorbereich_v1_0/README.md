# X6-SCALE I1.4 · Was kann Ereignis 2 vorab festlegen?

**22. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/X6_SCALE_I1_Vorbereich.html) · [Bericht](X6_SCALE_I1_Vorbereich.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Vorbereich.tex) · [Prüfpaket](X6_SCALE_I1_Vorbereich_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Frühe Einstellung und stationäre Gewichte

Die gemeinsame strikte Vergangenheit von 3, 16 und 19 besteht aus 0, 1 und 2. Eine zusätzliche Kopplung an die Reservebilanz des Schalters bei 2 setzt W = 2049 für alle drei Modi L, B und U in N25 und N26. Eine zweite Auslese liefert bei derselben Bilanz einen anderen Wert. Die Wahl der Kopplung bleibt eine Modellannahme.

Der [Schnittbeweis](pruefung/schnitt.md) zeigt, dass bei unbekannten Flüssen über den Rand eine offene Umgebung des Gewichtspaars mit den lokalen Gleichungen verträglich ist. Zwei negative Flusssummen sind erforderlich. Das [globale Verfahren](pruefung/feld.py) bestimmt beide Gewichte ohne gespeicherte Antworten. Es verwendet die vollständigen stationären Gleichungen und die Randvorgaben. Eine kausale Materie-Uhr-Dynamik bleibt offen.

## Zusätzliche Information über die Quellen

Der Versuch erhöht die Impulse bei 17 und 20 je um a/2 und vermindert den bei 22 um a. Dabei gilt |a| ≤ 1,5 · 10⁻⁹. Der Fall a = 0 entspricht der [Vorstudie I1.3](../x6_scale_i1_gewichte_v1_0/). Bei verborgenem a kann eine Änderung von W allein beide Gewichte im geprüften Bereich nicht exakt konstant halten.

Für absolute Fehler unter 2,2 · 10⁻⁹ bei 16 und 5,3 · 10⁻¹¹ bei 19 gelten die folgenden Mindestzahlen. Die Codierung setzt voraus, dass a bei 0 bereitsteht und der Empfänger Modus, Zweig, d und Grundgesetz kennt.

| Verfahren | Zum Regler bei 2 | Zum Gewichtsempfänger |
| --- | --- | --- |
| Festes W | Keine Meldung | 9 Symbole in N25 oder 10 in N26 |
| Geregeltes W | 7 Stufen | 1 Vorzeichenbit, ohne Kenntnis der Stufe oder des geregelten W |

Beide Varianten benötigen vier zusätzliche Bits bei getrennter Codierung fester Länge. Die Prognose für den Vertreter einer Intervallhälfte ist im Allgemeinen keine exakte Lösung für die tatsächliche Präparation.

## Offline nachrechnen

Das [vollständige Prüfarchiv](X6_SCALE_I1_Vorbereich_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_Vorbereich` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Hauptprüfung braucht nur die Standardbibliothek. Die [Leseansicht der Programme](pruefung/) enthält den [Schnittbeweis](pruefung/schnitt.md), [84 Referenzfälle](pruefung/Beispiele.json) und das [Prüfprotokoll](pruefung/Lauf.txt). Die benötigten Modell- und Hilfsdateien aus dem [Referenzstand #600](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6c04a8bc019a59fd5e5e2a25f11ef8c309e29544) liegen im ZIP-Archiv. Die optionale Anzeigeprüfung mit Node.js und `python3 -IBS anzeige_test.py` kontrolliert 36’012 Einstellungen, 84 Stufenwahlen und 24 Vertreterpaare bei D = 1941. Eine externe Replikation steht aus.

~~~text
e05aa70078037bc568cf1fbe0f78d48e3659daf546d82c566a9f61ddd3148ae6  X6_SCALE_I1_Vorbereich.html
c666d274f98e7b951931a4b00bc24f700c009a25ab7f4a78050eccd161a09cc4  X6_SCALE_I1_Vorbereich.pdf
96905cc6926d9aee4b19a790cccd33ed0e1992015043b3c378e6132a1b94df2a  X6_SCALE_I1_Vorbereich_Pruefpaket.zip
~~~
