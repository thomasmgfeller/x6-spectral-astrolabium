# CST-DUST · Gegenkräfte am kausalen Schnitt

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gegenkraft_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gegenkraft_v0_1/pruefung/X6_Gegenkraft.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_gegenkraft_v0_1/X6_Gegenkraft_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#552](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/552) · P3 HOLD**

Eine Last an 8 kann eine Reaktion erfordern, deren Vorzeichen bei 16 noch unbekannt ist. Im untersuchten Modell erhält der Empfänger eine Kopie des alten Zeitwerts. Eine endliche Feder und ein vorwärts übertragener Impuls nehmen die Reaktion am aktuellen Schnitt auf. Frühere Zustände und die passive Materialmarkierung von 1/16 bleiben erhalten.

## Ergebnisse und Reichweite

| Prüfung | Ergebnis |
|---|---|
| Reaktionen für die vorgegebenen Felder aus #551 und #552 | Alle 96 Vektoren mit 832 Zeit- und 64 Materialkomponenten bestätigt |
| Rein eingehende Regel | 624 gleichzeitig gelöste Feder-Feld-Systeme bei zwei Steifigkeiten |
| Unveränderte Vergangenheit | 4 536 Schrittauswertungen mit 2 184 verschiedenen Präfixen je nach Verfahren und Präparation |
| Passive Marke | 40 Farbprüfungen und 1 700 Kantenvergleiche bei unveränderten Wegen und ausgeschaltetem Leser |
| Drei Lastorte und drei beobachtete Kanäle | Rang 3 in allen 16 Ableitungsmatrizen der zwei bisherigen Feldregeln |

Für die beiden früheren Feldregeln reproduziert die neue Kontaktregel die Gegenkräfte bei gleichen Feldern. Eine rein lokale Erzeugung der Felder verschiebt die unbelastete Zeit an 10 im Leitfall um rund −0,076398. Eine vorab aus der bekannten Kette berechnete quadratische Näherung verbessert die maximalen Zeit- und Impulsfehler gegenüber der linearen Näherung im untersuchten Lastgitter um mehr als den Faktor 100 000.

Die Gesamtsumme kann verschwinden, obwohl einzelne Impulse fortbestehen. Soll ein differenzierbarer Speicher allein die drei untersuchten Reaktionen zu 16, 12 und 14 wiedergeben, benötigt er nahe dem unbelasteten Zustand mindestens drei unabhängige reelle Grössen. Das ist eine Aussage zur Dimension der gespeicherten Information.

Die Kontaktkoordinaten und der Impulsträger sind zusätzliche Modellannahmen. Die Energieversorgung und die Kapazität bei wiederholten Eingriffen bleiben offen. **P3 bleibt auf HOLD.**

## Prüfung und Daten

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Gegenkraft mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die vollständige Prüfung umfasst auch #552, #551, #550 und #549. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> das äussere Verzeichnis.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Empfänger](pruefung/zelle/aufnahme.py) · [Simultane Lösung](pruefung/direkt.py) · [Markierung](pruefung/markentest.py) · [Rang](pruefung/rang.py)
- [Leitfall](pruefung/daten/Leitfall.json) · [Einzellasten](pruefung/daten/Einzellasten.json) · [Vergleich](pruefung/daten/Vergleich.json) · [Kontraktionszertifikate](pruefung/daten/Direkt.json) · [Rangprüfung](pruefung/daten/Rang.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des Archivs <code>3ce269d85522e4f134c673e14d221e1d8549158dfe5e7846fc12386c003e5655</code>
