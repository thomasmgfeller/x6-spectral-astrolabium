# X6-SCALE I1.9 · Minimale notwendige Erhaltungsbedingungen

**22. Dezember 2026 · Offene Variante A · Interner mathematischer Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/) · [Bedingungen vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen.html) · [Bericht](X6_SCALE_I1_Erhaltungsbedingungen.pdf) · [Prüfpaket](X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip) · [Beweise und Prüfprogramme](pruefung/) · [SHA-256](SHA256SUMS)

## Welche Werte legen die direkten Verbindungen fest?

[I1.8](../x6_scale_i1_endentscheidung_v1_0/) hielt alle inneren Uhren und Gewichte fest. Hier darf sich jedes freie Feld neu einstellen, bis auf die **Uhr bei 3** und das **Gewicht bei 19**. Stimmen diese beiden Werte mit der stationären Referenz aus [I1.6](../x6_scale_i1_wachstumsregel_v1_0/) überein, legen die exakten Gleichungen sämtliche direkten Vorgänger der beiden neuen Ausgänge fest.

Die Eingaben und Kopplungen bleiben unverändert. Die Ausgänge sind unvergleichbar und tragen je die Hälfte des bisherigen Endgewichts. Ihre Uhren dürfen voneinander abweichen. Die Bezeichnungen N25 und N26 geben die Anzahl Ereignisse vor der Teilung an.

| Stamm | Geprüfte Paare von Vorgängermengen | Direkte Vorgänger jedes Ausgangs | Rolle von 13 |
| --- | ---: | --- | --- |
| N25 | 102 378 | 23 | Kein Weg zu einem der Ausgänge |
| N26 | 119 316 | 11, 13, 23, 24 | Direkt mit beiden verbunden |

Pro Stamm bleibt [genau ein Paar](pruefung/kegel.md) möglich. Auch die übrigen Stammfelder stimmen mit der Referenz überein. Der Mittelwert der beiden Endzeiten entspricht der alten Endzeit. Die Differenz bleibt im Rahmen der Zeitordnung frei.

[Für jeden Einzelwert](pruefung/einzel.md) gibt es in N26 eine Lösung ohne beide direkten Verbindungen von 13. Damit ist zwei die kleinste Anzahl, wenn man einzelne Stammuhren oder Gewichte auswählt und eine Garantie für beide Stämme verlangt. Ob andere Paare ebenfalls genügen, bleibt offen. Mit den beiden zusätzlichen Prognosegrenzen aus I1.6 ist der Einzelfall des Gewichts bei 14 noch ungeklärt.

## Was kann bei endlicher Genauigkeit schiefgehen?

Trotz exakt gebundener Uhr 3 und exakt gebundenem Gewicht 19 können die Verbindungen von 13 fehlen, wenn jede Gleichung einzeln eine Abweichung bis 7 · 10⁻²¹ zulässt. In den [Gegenbeispielen](pruefung/paarrest.md) haben nur die Reaktionsfehler bei 17 und 20 entgegengesetzte, von null verschiedene Werte.

Eine [hinreichende gemeinsame Prüfung](pruefung/kegel.md) begrenzt zusätzlich die Differenz dieser Fehler auf 7 · 10⁻³². Sie verlangt auch Abstände zur exakten Referenz von höchstens 10⁻²² für die Uhr bei 3 und 10⁻¹⁷ für das Gewicht bei 19. Die gemeinsamen Kinder 23 und in N26 auch 24 müssen jeweils ein Gewicht von mindestens 10⁻²⁰ tragen. Der [unveränderte Vorlauf](pruefung/vorlauf.py) besteht die Zusatzprüfung in allen sechs Parameterbereichen. Die Optimalität der Grenzen bleibt offen.

**Offene Frage.** Welcher lokale Prozess erhält diese beiden Werte, ohne die spätere Endstruktur zu kennen? Die Untersuchung zeigt die Folgen dieser Bindung. Ihre physikalische Entstehung und eine unabhängige externe Replikation stehen aus.

## Nachrechnen

Das [Prüfpaket](X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip) vollständig entpacken. Im Verzeichnis **X6_SCALE_I1_Erhaltungsbedingungen** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Prüfung benötigt nur die Standardbibliothek. Sie kontrolliert 225 SHA-256-Werte und vergleicht die Rechnungen mit dem [Protokoll I1.9](pruefung/Lauf.txt) und dem [Referenzprotokoll](pruefung/Referenzlauf.txt). Der optionale Befehl **python3 -IBS anzeige_test.py --zeiten** prüft mit Node.js die interaktive Ansicht und die Zeitangaben.

SHA-256 des vollständigen Archivs

~~~text
a8cef3caea7ed66396693edd3e69fa6749be69cd657e20b2e3a98ffbea0d1500
~~~
