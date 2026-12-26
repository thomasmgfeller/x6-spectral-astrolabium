# N29 · Wie viele Unterscheidungen braucht der Radius?

Die Anfangsordnung von N19 stellt bei fester Präparation kein frei wählbares Massentripel bereit. Wir identifizieren die dortige Ladung weder mit einer P3-Masse noch mit einem Gewicht der Wirkung. Die folgende Frage ist konditional. Wenn ein Leser für verschiedene Massen bis auf eine Nachricht dasselbe sieht, wie viele mögliche Nachrichten braucht er mindestens?

Quelle sind der [Vertrag, Abschnitt 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) und die [frühere Zweimassenprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/early_areal_radius_two_masses_v0_1). Neu sind die drei Klassen über das ganze Raster und der Vergleich mehrerer Fehlerschranken.

## Exakter Entscheid

Für die klassische Referenz mit G=c=1, x=T/(5√5/3), M in {1/4,1,4} gilt R³=1000(1−√M x/4)². Aus dem marginal gebundenen Einfall folgen |v|²=2M/R und |a|=M/R². Die sechsten Potenzen aller drei positiven Grössen sind rational. Für zwei Werte u ≥ v überschneiden sich ihre geschlossenen Bänder bei relativer Toleranz e genau dann, wenn (1−e)⁶u⁶ ≤ (1+e)⁶v⁶. Eine Gruppe besitzt einen gemeinsamen Schätzwert genau dann, wenn alle Paare sich schneiden, denn die grösste Untergrenze darf die kleinste Obergrenze nicht überschreiten. Bei mehreren Grössen prüfen wir dies pro Koordinate. Das Programm zählt alle möglichen Zuordnungen für die kleinste ausreichende Alphabetgrösse auf und kontrolliert die Schranke durch maximal viele paarweise getrennte Sollbereiche. In der Ausgabe steht 001 für eine gemeinsame Anzeige der ersten beiden Massen und eine eigene Anzeige für die dritte.

| x | nur R, 2,5 % | nur R, 5 % | nur R, 10 % | R, Betrag von v und a, 5 % |
|---|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 3 |
| 1/4 | 2 | 1 | 1 | 3 |
| 1/2 | 2 | 2 | 1 | 3 |
| 3/4 | 3 | 2 | 2 | 3 |
| 1 | 3 | 3 | 2 | 3 |

Am halben Zeitfenster erzwingen die beiden äusseren Radien A ≥ B bei einem gemeinsamen Wert y mindestens (A−B)/(A+B) ≈ 7,424431 % relativen Maximalfehler. Gleichsetzen der beiden Fehler liefert y=2AB/(A+B). Am Ende benötigt schon der Radius drei unterscheidbare Zustände, also zwei Bit bei fester binärer Wortlänge. Das ist eine Informationsgrenze für diesen Leser. Weder fordert sie physische Bits in der Materie noch verbietet sie verschiedene Anfangsgeometrien oder andere zugängliche Massendaten. Im Vakuum bleiben Radius 10 und beide Ableitungen null.

Die Dreiergruppe mit v und a ist eine zusätzliche Diagnose. P3 verlangt unter anderem Dichte, H, ä/a und Unsicherheiten. Kein physischer Datensatz wurde erzeugt. Die bekannten Referenzwerte sind offen. Eine verdeckte Vorhersage ohne eigenständige Dynamik wäre unzulässig.
