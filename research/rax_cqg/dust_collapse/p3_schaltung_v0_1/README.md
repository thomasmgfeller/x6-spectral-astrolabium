# CST-DUST · Schaltenergie, Rückwirkung und mehrere direkte Vorgänger

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_schaltung_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_schaltung_v0_1/X6_Schaltung.html) · [Vollständiges Prüfarchiv](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_schaltung_v0_1/X6_Schaltung_Pruefpaket.zip) · [Nachrechnung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#555](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/555) · P3 HOLD**

## Ergebnis

Bei 10 als einzigem direktem Vorgänger von X bestätigt sich der [frühere Befund](../p3_entladung_v0_1/README.md) in allen 56 Lastbereichen. Weitere direkte Vorgänger verändern die zeitlichen Beiträge zur X6-Wirkung. In 108 von 220 zulässigen Bereichen mit mehreren Vorgängern sinkt der Impulsbetrag am Materialkanal 10 schon beim freien Folgekontakt. Vier zusätzliche Bereiche scheitern an der Zeitordnung.

Die ursprüngliche Wirkung liefert die Eingangsreaktionen. Für einen selbsttätigen Hub ergänzen wir eine lokale Kopplung an den geladenen Speicher sowie ein Verlustgesetz. Zeit, Gewicht und Materialwert des neuen Ortes werden für jede Schalterstellung gemeinsam bestimmt. H = κm ist die Steifigkeit des Materialkontakts. Λ gewichtet den Feldanteil der erweiterten Wirkung.

| Variante | Betrag an 10 sinkt | Vorrat steigt | Vollständige Entladung |
|---|---:|---:|---:|
| Freie Fortsetzung | 108 / 276 | 164 / 276 | 0 / 276 |
| Zusatzwirkung mit Λ = H | 276 / 276 | 276 / 276 | 0 / 276 |
| Zusatzwirkung mit Λ = 4H | 276 / 276 | 248 / 276 | 0 / 276 |

Bei Λ = H beträgt der Gewinn des Vorrats 4,985 bis 14,630 Modelleinheiten nach Abzug von Feldenergie, Schaltwärme und Federwärme. Die Kopplung bleibt gesetzt. Beim gespiegelten Rückweg im selben offenen Kontakt kehren die Impulse auf den Ausgangswert zurück. Der Vorrat verliert mehr als 0,125 und weniger als 0,126 Einheiten durch Wärme. Die dauerhafte Übergabe bei wiederverwendbarem Schalter bleibt offen.

Bei angenommener Gleichheit der mechanischen und der X6-Zeiteinheiten reichen 252 von 276 Zeitfenstern. Diese Beziehung ist noch unabhängig zu eichen. Den gemeinsamen Nachweis von Masse, Eigenzeit und Arealradius liefert diese Untersuchung noch nicht.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Schaltung mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die 426 Dateien stimmen mit dem Prüfarchiv überein. Die Nachrechnung umfasst die eingebetteten Vorstudien #555 bis #549. Der zweite Lösungsweg kontrolliert 22 680 Feldlösungen in 7 560 Rasterkombinationen einschliesslich der gesperrten Diagnosen.

- [Wirkung und Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Seitenzeiten](pruefung/seiten.py) · [Materialwege](pruefung/wege.py)
- [Feldgleichungen](pruefung/zelle.py) · [Hub und Bilanz](pruefung/lauf.py) · [Alle Intervalle](pruefung/daten/Bereiche.json) · [Zeitvergleich](pruefung/dauer.py)
- [Newton-Rechnung](pruefung/raster.py) · [Kontrollprogramm](pruefung/test.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die beiden Archivteile vor der Veröffentlichung zum Original zusammen und prüft SHA-256. Für eine lokale Kopie im Studienordner gelten dieselben Schritte.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Schaltung_Pruefpaket.zip.001 X6_Schaltung_Pruefpaket.zip.002 > X6_Schaltung_Pruefpaket.zip
echo "0ee88f7abe9f2e8a497ba8901c108072a4965a592c6dfdc96f70754fc51d88b9  X6_Schaltung_Pruefpaket.zip" | sha256sum -c -
~~~
