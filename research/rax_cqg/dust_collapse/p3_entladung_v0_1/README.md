# CST-DUST · Freie Fortsetzung und Entladung an Ereignis 10

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_entladung_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_entladung_v0_1/X6_Entladung.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_entladung_v0_1/X6_Entladung_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#554](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/554) · P3 HOLD**

## Freier Folgekontakt

Der [Speicherversuch](../p3_impulsspeicher_v0_1/README.md) hinterliess einen negativen Materialimpuls bei 10. In den Ordnungen N25 und N26 ist 10 maximal. Für diese Untersuchung erhält ein neues Ereignis X genau einen direkten Vorgänger, den Ort 10. Ohne neue Endkraft und ohne neue Zeitlast bestimmen die Eingangsbedingungen die Zeit, das Gewicht und den Materialwert von X gemeinsam. Die Vergangenheit bleibt unverändert.

**Der Materialimpuls an 10 wird stärker negativ.** Bei gleichen Trägheiten liefern die Zeitrotoren mehr Energie zurück, als der Materialsektor und die Wärme aufnehmen. Der Vorrat wächst. Diese Vorzeichen gelten in allen 1 512 Rasterfällen und den 56 untersuchten stetigen Lastbereichen. Fortsetzungen mit weiteren direkten Vorgängern sind offen.

## Getrennte Kontrollmodelle

| Eingriff | Ergebnis |
|---|---|
| Angepasste Endkraft | X übernimmt einen betragsmässig grösseren negativen Impuls |
| Eine mechanische Kupplung nach X | 10 wird leer. Für keine der 3 136 Zweierkombinationen reichen 64 Einheiten |
| Gegenläufige Rotoren paarweise koppeln | Bei idealem Schalten genügen höchstens 18 Kopplungen bis zum Stillstand aller Impulsträger |

Der erweiterte Prüfstand erreicht je nach Rasterfall bei identischer Wiederholung 4 608 bis 14 754 vollständige Zyklen mit 64 Modelleinheiten, einer Einheit Reserve und 1/16 Verlust der Spannenergie. Ein Zyklus umfasst vier Kontakte und die paarweise Rückgewinnung. Die Schaltregel ist eine zusätzliche Annahme. Ihre Herleitung aus X6, die Schaltenergie und die Rückwirkung auf neu entstehende Felder bleiben offen.

## Reproduktion und Daten

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Entladung mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der vollständige Lauf umfasst die Vorstudien #554 bis #549. Im Studienordner kontrolliert <code>sha256sum -c SHA256SUMS</code> auch den Bericht und das ZIP-Archiv.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Zusatzversuche](pruefung/Zusatz.json) · [Neue Zelle](pruefung/nachfolger.py) · [Bereichsrechnung](pruefung/bereich.py) · [Kupplung](pruefung/kupplung.py)
- [Ordnungen](pruefung/daten/Ordnung.json) · [Grenzen](pruefung/daten/Grenzen.json) · [Lastbereiche](pruefung/daten/Lastbereiche.json) · [Rasterfälle](pruefung/daten/Folgeschritte.json) · [Paarvergleich](pruefung/daten/Paarvergleich.json)
- [Vorzeichenkontrolle](pruefung/kontrolle.py) · [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des Archivs <code>049282d291a5bd93f9ab74db556a724780219d2c52ff5fcf04f450a389dacc87</code>
