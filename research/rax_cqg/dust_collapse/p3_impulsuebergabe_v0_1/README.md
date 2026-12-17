# CST-DUST · Bleibende lokale Impulsübergabe bei wiederverwendbarem Schalter

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_impulsuebergabe_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_impulsuebergabe_v0_1/X6_Uebergabe.html) · [Vollständiges Prüfarchiv](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_impulsuebergabe_v0_1/X6_Uebergabe_Pruefpaket.zip) · [Nachrechnung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#556](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/556) · P3 HOLD**

## Ergebnis

In der [Vorstudie](../p3_schaltung_v0_1/README.md) kehrten die Rotorimpulse beim Rückstellen des Schalters auf ihre Ausgangswerte zurück. Jetzt koppelt ein einseitiges Reibmoment den bei Ereignis 10 mitgeführten Arbeitsrotor an einen zusätzlichen Empfänger. Dieser behält nach dem Öffnen der Kupplung seinen Drehimpuls. Er nimmt im zweiten Durchgang weiteren Impuls auf. Beide Perioden finden vor dem Abschluss derselben Zelle X statt. Frühere Ereignisse bleiben unverändert.

| Nach zwei Perioden | Λ = H | Λ = 4H |
|---|---:|---:|
| Bleibende Teilübergabe bei ausreichender Laufzeit | 276 / 276 | 276 / 276 |
| Übertragener Anteil am anfänglichen Impulsbetrag | 16,91 bis 24,70 % | 20,53 bis 38,74 % |
| Vorrat wächst bei ausreichender Laufzeit | 276 / 276 | 248 / 276 |
| Beide Perioden passen bei angenommenen gleich langen Zeiteinheiten | 252 / 276 | 224 / 276 |
| Vollständige Entladung von Kanal 10 | 0 | 0 |

Vier weitere Bereiche scheitern an der Zeitordnung. H = κm bezeichnet die Steifigkeit des Materialkontakts, Λ das Gewicht des Feldanteils der Wirkung. Eine unabhängige Eichung beider Zeiteinheiten steht aus.

In N26 mit 10 und 25 bei Λ = 4H sind vor den Schaltkosten weniger als 0,135 Energieeinheiten Arbeit verfügbar. Eine vollständige Periode kostet bereits 0,25 Einheiten Schaltwärme zuzüglich Federwärme. Die vollständige Bilanz umfasst sämtliche Rotoren, die neuen Felder, den Vorrat und die Wärme.

Der ideal gelagerte Empfänger und die Kupplungsregel sind zusätzliche Modellannahmen. Der Schalter ist wiederverwendbar. Dem Empfänger bleibt eine endliche Kapazität. Eine vollständige Entleerung von Kanal 10 oder ein unbegrenzter Betrieb folgen daraus nicht.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Uebergabe mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Alle 439 entpackten Dateien stimmen mit dem Archiv überein, einschliesslich der 426 unveränderten Dateien aus #556. Die Rechnung kontrolliert 1 104 Periodenenden. Die zweite numerische Implementierung liefert 40 Endzustände mit 200 Intervallvergleichen.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Berechnete Intervalle](pruefung/daten/Perioden.json)
- [Übergabe und Zeitentwicklung](pruefung/uebergabe.py) · [Drehmomentintegration](pruefung/probe.py) · [Kontrollen](pruefung/kontrollen.py) · [Prüfprogramm](pruefung/verify.py)
- [Prüfprotokoll](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die beiden Archivteile zum Original zusammen und prüft SHA-256. Dieselbe Prüfung ist im Studienordner lokal möglich.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Uebergabe_Pruefpaket.zip.001 X6_Uebergabe_Pruefpaket.zip.002 > X6_Uebergabe_Pruefpaket.zip
echo "312d0ff97081c7d9a3913e6d27eda4ea142ae05bcf35e2c7918ee036fdfd847c  X6_Uebergabe_Pruefpaket.zip" | sha256sum -c -
~~~
