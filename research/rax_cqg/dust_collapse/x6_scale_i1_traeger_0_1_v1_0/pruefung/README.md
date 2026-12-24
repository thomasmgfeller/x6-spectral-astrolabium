Zur Nachrechnung das [vollständige Prüfarchiv](../X6_SCALE_I1_22_Pruefpaket.zip) mit allen Referenzen entpacken. Diese Einzeldateien dienen der Durchsicht.

# X6-SCALE I1.22 · Physikalischer Informationsträger zwischen Ereignis 0 und 1

Versuch vom 24. Dezember 2026 · Offene Variante A · Interne Modellprüfung · **P3 HOLD**

Ereignis 1 erhält im bisherigen Staubmodell für jeden Quellenanteil a denselben Eingang 1/8. Wir prüfen deshalb einen mechanischen Zeiger mit eigener Bewegungsgleichung. Seine Richtung gibt das bei 0 vorbereitete a wieder. Ein interner Takt führt den Zeiger bis zur Ablösung vom Sender. Die Gesamtenergie des vorbereiteten Systems beträgt während der ganzen Übertragung 1/8 in Modelleinheiten. Bei Empfang entfallen 1/16 auf den laufenden Takt und 1/16 auf das Potenzial. Wer den Takt anhält, muss seine Energie und seinen mechanischen Impuls aufnehmen.

**Entscheidend ist die Einbindung in die Wirkung.** Als Zusatz verändert der Träger die Reaktionen bei 0 und 1 um +1/8 und −1/8. Ersetzt er den zeitabhängigen Anteil der ersten Verbindung, bleiben für die vorgeschriebene Dauer T = 1 der Wirkungswert und alle ersten Ableitungen erhalten. Die gemischte Ableitung der beiden Uhren ändert sich. Bei T = 1,01 wird dieselbe Nachricht gelesen, während die Reaktionen gegenüber der alten Gleichung um −1/800 und +1/800 abweichen.

[Interaktiver Versuch](../X6_SCALE_I1_22.html#rechner) · [Druckfassung](../X6_SCALE_I1_22.pdf) · [Neue Prüfungen](Lauf.txt) · [Referenzlauf](Referenzlauf.txt)

| Frage | Herleitung | Programm |
|---|---|---|
| Welche Information liefern die bestehenden Felder? | [Frühe Wirkung und Quellen](bestand22/Bestand.md) | [bestand.py](bestand22/bestand.py) |
| Lassen sich positive Zusatzlasten kompensieren? | [Hamiltonsche Variation und lineare Vergleichsklasse](grenze22/Grenze.md) | [grenze.py](grenze22/grenze.py) |
| Wie bewegt sich der Zeiger? | [Potenzial, Kraftgrenzen, Energie und Auslauf](Mechanik.md) | [traeger.py](traeger.py) |
| Was bleibt von der ursprünglichen Wirkung erhalten? | [Erste Variation und Belastungsprobe](Mechanik.md) | [nachweis.py](nachweis.py) |
| Was passiert bei einem gestörten Start? | [Rückwirkung und Rückhub](Mechanik.md) | [dynamik.py](dynamik.py) |
| Wie lässt sich ein vorbereitetes 19-Bit-Wort kopieren? | [Getrennter Versuch mit Schaltarbeit](kopie22/Kopie.md) | [kopie.py](kopie22/kopie.py) |

## Nachrechnung ohne Netzwerk

Das Archiv vollständig entpacken. Im Ordner `X6_SCALE_I1_22` genügt für die wissenschaftlichen Prüfungen Python 3.12 mit Standardbibliothek. Eigene Ausgaben ausserhalb des Prüfverzeichnisses speichern.

~~~sh
python3 -IBS verify.py
~~~

Der [Prüfer](verify.py) vergleicht den Dateibestand und die [SHA-256-Prüfsummen](SHA256SUMS). Danach rechnet er die [neuen Versuche](pruefung.py) und die eingebetteten Vorgänger nach und vergleicht beide Protokolle zeilenweise. Das dauert mehrere Minuten. Mit `python3 -IBS verify.py --kurz` entfällt die Neuberechnung der früheren Studien. Die Programme kontrollieren die Zahlen und Identitäten der analytischen Nachweise.

### Ein Signal verfolgen

~~~sh
python3 -IBS traeger.py 7.5e-10 1/2
python3 -IBS traeger.py 7.5e-10 1
python3 -IBS dynamik.py 0 4096 1e-6
~~~

Die ersten beiden Aufrufe geben die exakte Bahn zur Halbzeit und bei Empfang aus. Eingaben sind a, die verstrichene Zeit und optional der Taktversatz. Bei Empfang hat der Zeiger die Lage (4/5, 3/5). Aus 4/5 geteilt durch 1 + 3/5 folgt x = 1/2. Multipliziert mit 1,5 · 10⁻⁹ ergibt dies das ursprüngliche a.

Der dritte Aufruf startet die numerische Gegenrechnung mit der normierten Senderlage x = 0, 4096 Schritten und dem seitlichen Anfangsfehler 10⁻⁶ am Zeiger. Die Ausgabe enthält die vier Endlagen in der Reihenfolge x, y₁, y₂, z, dann ihre Geschwindigkeiten und separat die maximale Energiedrift geteilt durch w.

Optional prüft `python3 -IBS ansicht.py` mit Node.js den in den Bericht eingebetteten Rechner. Der [Vergleich](ansicht.py) kontrolliert 25 929 Paare aus Quelle und Zeit, 31 Empfangsdauern und drei Tasten mit nachgebildeten Bedienelementen. Er prüft die angezeigten Zahlen, die Position des Zeigers und die Energiebalken. Die Darstellung im Browser ist davon ausgenommen.

## Voraussetzungen und Grenzen

Der Nachweis betrifft das vorbereitete klassische System auf einer ausgewählten Verbindung. Der Apparat ist eine neue Modellannahme. Er benötigt bei 0 die normierte Quellenlage, einen geladenen leeren Zeiger und einen laufenden Takt. Das Gerät hat entlang der Verbindung einen eigenen Zustand. Die Auswahl des Ziels unter gleichartigen Nachfolgern, die Herstellung der Präparation, ein realer Messkontakt und der Weitertransport zu 2 und 3 sind offen. Die Rechnung gibt keine Energiekosten in SI-Einheiten an.

Für den Anschluss an I1.21 gelten Modus L, W = 2049, 1941 ≤ D ≤ 1942,75, |a| ≤ 1,5 · 10⁻⁹, exakte Schalterdaten und die beiden vorab festgelegten zentralen Hilfsuhrenpaare. Die Abschätzung für die Ausgangssumme bei 3 setzt eine anschliessende fehlerfreie Weitergabe voraus. Der kontinuierliche Zeiger und die separat berechnete digitale Kopie sind zwei verschiedene Geräte. Eine unabhängige Replikation steht aus.

## Bezugsstand

Der Ordner [ref](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/README.md) enthält das unverändert entpackte [Prüfpaket I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/) aus [PR 624](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/624).

- SHA-256 des I1.21-Archivs `b425300b1a64858d4dce62c742541019b29d004fc865d4861c2d505b0087c34e`
- SHA-256 des eingebetteten `ref/SHA256SUMS` `559173d8940ca02df0c83a6eb8255d2245eca0f4dbfe024c7096e99b685b6480`

[Lizenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/LICENSE) · [Hinweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/NOTICE)
