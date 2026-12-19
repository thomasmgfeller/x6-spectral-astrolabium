# X6-SCALE · Kontinuierlich geschützte Übergabe

**19. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0/X6_SCALE_Uebergabe.html) · [PDF, 12 Seiten](X6_SCALE_Uebergabe.pdf) · [Reproduktionspaket](X6_SCALE_Uebergabe_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

Der [Störversuch an Adresse 18 aus #585](../x6_scale_stoerung18_v1_0/) liess offen, ob ein unbekannter Trefferzeitpunkt den Schutz während der laufenden Übergabe ausschliesst. Zwei erweiterte mechanische Konstruktionen erhalten die früheren Feldgleichungen und die Kernbewegung für alle zugelassenen Trefferzeiten. Die exponierte Adresse darf vorübergehend abweichen.

## Rückkehr zum Kern

| Frage | Variante A | Variante B |
| --- | --- | --- |
| Welche Störung ist zugelassen? | Kräfte und endlich viele Einzelstösse bei absolutem Gesamtimpuls bis 1/2 | Ein idealer Einzelstoss mit Betrag bis 1/2 |
| Wann darf sie eintreffen? | 1 ≤ s ≤ 3 | 1 ≤ s ≤ 3 |
| Wie erfolgt die Rückkehr? | Geplanter Abschluss bei s = 4 | Die Störung bewegt einen eigenen Schieber |
| Wie lange dauert es nach einem Stoss der Stärke 1/128 bei s = 2,5? | 1,5 Zeiteinheiten | Rund 103,886 Zeiteinheiten |

Der [Beweis in Abschnitt 02](pruefung/Forschungsbericht.md) zeigt für eine reguläre Mechanik, weshalb am bis zuletzt störbaren Endtermin keine exakte Rückkehr garantiert ist. Ein späterer Treffer während der direkten Rückkopplung kann den Kern erreichen. Im Beispiel ist 29/64 eine garantierte untere Schranke für die Geschwindigkeit der Hilfsuhr in A. Die Formulierung «kann auf 29/64 … absinken» in Abschnitt 07 ist als Schranke zu lesen. Für Gleichheit müssten |y| und |d| zugleich eins sein. Das ergäbe bereits eine potentielle Energie von 4 bei maximal zulässiger Gesamtenergie 2 für diese beiden Bewegungen. Die Schranke ist daher konservativ.

Die zweite Geburt erhält ein anderes Bewegungsprofil bei gleichem Beginn, Ende und Endwert. Die zusätzliche Uhr erhöht die dimensionslose Grundenergie von 292/25 auf 342/25. Rückstellung, unbegrenzte Wiederholung und physikalische Ableitung aus S1 bleiben offen.

## Reproduktion

Die [entpackten Prüfdateien](pruefung/) sind bytegleich mit dem Inhalt des ZIP-Archivs. In diesem Checkout unter `pruefung/` oder im entpackten Ordner `X6_SCALE_Uebergabe` ausführen.

```sh
python3 -IBS verify.py
```

Der [Standardlauf](pruefung/README.md) mit Python 3.12 und der Standardbibliothek benötigt kein Netzwerk. Er startet den Vorgänger und prüft die [Gebietsgrenzen](pruefung/daten/Grenzen.json), [Schaltzeiten](pruefung/daten/Schaltzeiten.json), [Gegenproben](pruefung/daten/Kontrollen.json) und [Variationen](pruefung/daten/Variation.json). Die 832 Kombinationen stammen aus der Vorarbeit. Die analytischen Argumente belegen die Aussagen für ganze Zeitintervalle. Externe Replikation und vollständige Lean-Prüfung stehen aus.

**SHA-256 des ZIP-Archivs**

```
0aa4c65b2c400543447c6406a9c79f6599dd2ca6ba9faffe2c26af195a1f7c30
```

[Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
