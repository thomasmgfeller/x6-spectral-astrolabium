# X6-SCALE I1.10 · Kausale Herleitung der Erhaltung von Uhr 3 und Gewicht 19

**22. Dezember 2026 · Offene Variante A · Interner mathematischer Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/) · [Drei Lösungen vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung.html) · [Bericht](X6_SCALE_I1_Kausale_Erhaltung.pdf) · [Prüfpaket](X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip) · [Beweise und Prüfprogramme](pruefung/) · [SHA-256](SHA256SUMS)

## Welche Rolle spielt der Zeitpunkt der Wahl?

[I1.9](../x6_scale_i1_erhaltungsbedingungen_v1_0/) zeigte, dass die Uhr bei 3 und das Gewicht bei 19 unter exakter Stationarität alle direkten Vorgänger zweier gleich gewichteter Ausgänge festlegen. I1.10 untersucht, wann eine Teilung beide Werte bewahrt.

1. Die Ereignisse 3 und 19 erzeugen je eine Aufzeichnung aus ihren eigenen Feldern und ihrer jeweiligen Vergangenheit.
2. Erst danach wird frei entschieden, ob ein Ausgang bleibt oder zwei unvergleichbare Ausgänge mit je halbem Gewicht entstehen. Für beide Einstellungen muss jeder auftretende frühe Zustand eine normierte Fortsetzung besitzen. Die Wahl darf frühere Verläufe weder nachträglich aussortieren noch umgewichten.
3. Die Regel für einen einzelnen Ausgang aus [I1.6](../x6_scale_i1_wachstumsregel_v1_0/) liefert bei festem Eingang eine eindeutige Referenz. Damit liegen die beiden Aufzeichnungen auf einem festen Wertepaar. Bei der Teilung bleibt ihre Verteilung gleich. Folglich bleiben auch die Uhr bei 3 und das Gewicht bei 19 erhalten.

Der [Beweis](pruefung/kausal.md) benutzt eine virtuelle Verschiebung der frühen Uhren 1 und 2 im Verhältnis 3 zu 4. Der Beitrag des Gewichts bei 16 fällt in der zweiten Differenz exakt weg. Die Änderungen der beiden Aufzeichnungen entsprechen jeweils der zugehörigen Feldänderung mit dem Faktor −23/128. Dies erlaubt eine rechnerische Kontrolle, ohne eine physikalische Messvorschrift vorauszusetzen.

| Stamm vor Teilung | Direkte Eltern jedes Ausgangs unter diesen Voraussetzungen |
| --- | --- |
| N25 | 23 |
| N26 | 11, 13, 23 und 24 |

## Wo liegt die Grenze der Herleitung?

Die stationären Gleichungen allein lassen [weitere exakte Lösungen](pruefung/zeugen.md) zu. Bei gleicher früher Präparation und gleichem Gewicht an 16 unterscheiden sich die Ordnungen V0 und V1 nur durch die direkte Verbindung von 13 zu einem Ausgang. Die frühen Werte der Uhr bei 3 und des Gewichts bei 19 unterscheiden sich in beiden Lösungen.

Die kausale Bedingung erklärt die Erhaltung bei einer späten Wahl. Die ursprüngliche Kalibrierung und die Auswahl der Einzelregel bleiben offen. Das Modell belegt weder einen rückwärts gerichteten Signaltransport noch eine physikalische Realisierung der Aufzeichnungen. Die [gemeinsamen Schranken für endliche Fehler](pruefung/kausal.md) schliessen die verstärkte Prüfung der Reste bei 17 und 20 aus I1.9 ein.

## Nachrechnen

Der [Vorwärtsversuch](pruefung/versuch.py) verwendet die unveränderten I1.6-Polynome. Für 168 Eingaben wurden je vier frühe Reihenfolgen und drei mögliche Abschlüsse untersucht. Die 504 Abschlüsse liefern in 17 136 Gleichungsprüfungen dieselben Reste wie die jeweilige Referenz. Angaben zu den einzelnen Fällen stehen im [Protokoll](pruefung/Lauf.txt).

Das [Prüfpaket](X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip) vollständig entpacken und im Verzeichnis **X6_SCALE_I1_Kausale_Erhaltung** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Offline-Prüfung nutzt nur die Standardbibliothek. Sie kontrolliert alle 247 SHA-256-Werte und vergleicht den neuen Lauf und den [Referenzlauf](pruefung/Referenzlauf.txt) mit den archivierten Protokollen. Der optionale Anzeigetest mit **python3 -IBS anzeige_test.py --zeugen** benötigt zusätzlich Node.js.

SHA-256 des vollständigen Archivs

~~~text
b862c8519e01410c0d8f470782b6bf273af8277f1533509d4dda8209a32a9076
~~~
