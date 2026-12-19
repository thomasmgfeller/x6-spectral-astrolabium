# X6-SCALE · Störung an Speicheradresse 18

**19. Dezember 2026 · Fassung 1.0 · CST-DUST · Variante A · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0/X6_SCALE_Stoerung18.html) · [PDF, 10 Seiten](X6_SCALE_Stoerung18.pdf) · [Reproduktionspaket](X6_SCALE_Stoerung18_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

Kann ein einzelner Kraftstoss die Daten an Adresse 18 verschieben, ohne die früheren Feldgleichungen zu verletzen? Beim [Reaktionsspeicher für zwei Geburten aus #582](../x6_scale_reaktionsspeicher_v1_0/) bewirkt schon die Auslenkung um 1/1000 einen Fehler von 1/32 000 oder 1/16 000 in einer Kombination der Zeitgleichungen. Eine spätere Korrektur kann deren zwischenzeitliche Verletzung nicht verhindern.

## Zwei Versuche, zwei Ergebnisse

* **Stoss im Halt** (1 ≤ s ≤ 2). Der exponierte Anschluss ist bereits entkoppelt. Ein geschützter Kern trägt die Feldreaktion. Nach der Übergabe stimmen Lage und Geschwindigkeit des Anschlusses wieder exakt mit dem Kern überein. Im Beispiel mit Impuls 1/128 verbleibt die Störenergie 1/2048 im Puffer.
* **Neuer Stoss während der Übergabe** (2 < s < 3). Auf der bis zum Stoss ungestörten Bahn verhindert jeder von null verschiedene ideale Einzelimpuls am exponierten Anschluss die geforderte exakte Fortsetzung. Im Halt gilt diese Einschränkung für einen direkten Stoss auf den Kern.

Die [Herleitung in den Abschnitten 01 bis 09](pruefung/Forschungsbericht.md) gibt die Bewegungsgleichungen, die Betriebsgrenze und ein notwendiges Kriterium für andere Entwürfe an. Die Konstruktion benötigt zwei zusätzliche skalare Freiheitsgrade und eine Haltestufe. Die dimensionslose Grundenergie steigt von 73/25 auf 292/25. Die Rückstellung des Puffers, die autonome Wahl der Geburtslasten und die Ableitung der Mechanik aus S1 bleiben offen.

## Reproduktion

Die [entpackten Dateien](pruefung/) stimmen mit dem ZIP überein. Nach dem Herunterladen im Ordner `X6_SCALE_Stoerung18` oder in diesem Checkout unter `pruefung/` ausführen.

```sh
python3 -IBS verify.py
```

Der Standardlauf mit Python 3.12 prüft die SHA-256-Werte, startet die eingebettete Vorarbeit und berechnet alle vier neuen Ergebnisdateien bytegenau neu. Der [Prüfablauf](pruefung/README.md) beschreibt auch den Kurzlauf. Für den Standardlauf sind weder externe Python-Pakete noch Netzwerkzugriff nötig.

| Kontrolle | Umfang |
| --- | --- |
| [Gebietsgrenzen](pruefung/daten/Grenzen.json) | 52 Ausgangsboxen × 4 zweite Anschlüsse × 4 Lastpaare |
| [Übergabe](pruefung/daten/Uebergabe.json) | 520 Umkehrungen und 17 exakte Tabellenwerte zum Testpuls |
| [Mechanik](pruefung/daten/Variation.json) | 288 Variationen, 49 Massenmatrizen und 98 Einheitsimpulse |
| [Gegenproben](pruefung/daten/Gegenproben.json) | Beide Laststärken und beide Impulsvorzeichen |

Die 832 Kombinationen sind aus der Vorarbeit übernommen. Die Intervallaussagen beruhen auf dem analytischen Beweis. Die rationalen Stichproben ergänzen ihn. Externe Replikation und vollständige Lean-Prüfung stehen aus.

**SHA-256 des ZIP-Archivs**

```
f9523e545f6af6ad33866048957ce9e7baad9cf8ebc4f4136b2c3debf0e699db
```

[Apache-2.0](pruefung/LICENSE) · [Herkunft und weitere Lizenzhinweise](pruefung/NOTICE) · [Prüfsummen im Paket](pruefung/SHA256SUMS)
