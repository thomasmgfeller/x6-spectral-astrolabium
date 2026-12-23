# X6-SCALE I1.18 · Wachstumsregel bei 2, Einzelrolle von 6 und Gewichtsunterschied Δ

**23. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Eine zusätzliche koordinierte Wachstumsregel kann die Einzelrolle vor der Geburt der drei Geschwister erzeugen. Die beiden frühen Schalterausgaben allein bestimmen den Gewichtsunterschied der ursprünglichen Paarregel nicht. Die Vorausberechnung ohne spätere Messung gelingt bei Kenntnis der vollständigen Präparation und der stationären Gleichungen des ganzen Modells.

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/X6_SCALE_I1_18.html) · [Forschungsbericht](X6_SCALE_I1_18.pdf) · [Prüfpaket](X6_SCALE_I1_18_Pruefpaket.zip) · [Beweise und Rechenprogramme](pruefung/README.md)

## Was die Wachstumsregel hinzufügt

Aus der [Symmetrie in I1.17](../x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Symmetrie.md) folgt, dass die unmarkierte Vergangenheit keinen der drei gleichartigen Plätze auszeichnet. [Ereignis 2 vergibt zwei Paaraufträge P und einen Einzelauftrag E](pruefung/Rolle.md). Ereignis 3 vermittelt sie. Erst in der Darstellung heisst der Träger von E die 6. Die beiden P werden Eltern von 11, E und 11 werden Eltern von 12. Bei bereits benannten Plätzen verlangt Symmetrie in der Verteilung eine gemeinsame Zuteilung mit Wahrscheinlichkeit 1/3 je Einzelplatz.

Mit den Gewichten x je P und y für E gilt

$$
M=2x+y, \quad Δ=x-y, \quad x=(M+Δ)/3, \quad y=(M-2Δ)/3.
$$

## Vorhersage und Gegenprobe

Die [Projektion](pruefung/Projektion.md) berechnet zuerst die Summe M und die Uhr bei 3. Die Differenz ergibt sich danach aus den ausgehenden Kopplungen. Sie benötigt keine später gemessenen Uhren und keine Gewichtstabelle. Der Stamm, die Zeitäste und die Paarregel bleiben vorgegeben. An 216 Punkten wurden 7 344 Originalgleichungen mit maximalem Rest unter 9,06 · 10⁻⁸⁹ geprüft.

Die [Direktregel](pruefung/start18.py) setzt Δ gleich der halben Differenz der beiden bei 2 vorbereiteten Ausgänge. Für L bei D = 1941, a = 0 und W = 2049 ergeben sich folgende gerundete Werte.

| Schalter | Δ direkt | Δ aus der Paarregel |
|---|---:|---:|
| −1 | −0,029869500000 | −0,061695580377 |
| +1 | +0,029869500000 | +0,003068629182 |

Die [Fehlerschranke](pruefung/Grenzen.md) gilt in jedem zulässigen Parameterbereich. Für mindestens eine der beiden Schalterstellungen übersteigt der absolute Fehler 0,00250. Alle 108 Zweigpaare bestätigen dies. Der [Vergleich gleicher Schalterausgaben](pruefung/Eingaben.md) erklärt, warum eine andere Funktion allein dieser Ausgaben das Problem ebenfalls nicht allgemein löst.

## Was eine geänderte Endregel erlaubt

Eine [zusätzliche Architektur mit 18 offenen Enden](pruefung/Wachstum.md) lässt bei M = 1/8 und t₃ = 19/6 jeden Unterschied −1/8 < Δ < 1/16 zu. Bei dieser Uhrenwahl muss die gewichtete mittlere Enduhr über 39 000 Modelleinheiten liegen. Mit 2 in jeder Endvergangenheit gilt sogar die Untergrenze 48 558. [Zwei weitere Konstruktionen](pruefung/Zusatz.md) lösen die Uhr und die Gewichtssumme bei veränderten Anschlüssen mit.

Die Rollenwahl, die Direktregel und die erweiterte Endarchitektur sind zusätzliche Annahmen. Eine eindeutige lokale Herleitung von Δ und die unabhängige Replikation bleiben offen.

## Reproduktion

Das [Prüfpaket](X6_SCALE_I1_18_Pruefpaket.zip) vollständig entpacken und im Ordner **X6_SCALE_I1_18** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 431 SHA-256-Werte und die Daten der Ansicht. Er vergleicht beide neu berechneten Ausgaben mit den Protokollen von I1.18 und I1.17. Optional prüft **python3 -IBS ansicht.py --node** mit Node.js alle 18 Kombinationen aus Modus, Vorzeichen und Einzelrolle.

| Datei | SHA-256 |
|---|---|
| [X6_SCALE_I1_18.html](X6_SCALE_I1_18.html) | `f1618fd425f2252da30974539a6c9555ae2f3c18d0fc63cffc5d04c96fd6320b` |
| [X6_SCALE_I1_18.pdf](X6_SCALE_I1_18.pdf) | `679e5b54ea1ba5df5563048f87279f950fcbe6798011fca9f46faa09d47dffda` |
| [X6_SCALE_I1_18_Pruefpaket.zip](X6_SCALE_I1_18_Pruefpaket.zip) | `4c01f5436fb74f736b570531a549f4452768f3813eaefef059953ad4294b9dbe` |

[Prüfprotokoll](pruefung/Lauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
