# CST-DUST · Endlicher Impulsspeicher und lokale Energiebilanz

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_impulsspeicher_v0_1/) · [Interaktiver Prüfstand](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_impulsspeicher_v0_1/X6_Impulsspeicher.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_impulsspeicher_v0_1/X6_Impulsspeicher_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#553](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/553) · P3 HOLD**

Der Empfänger nimmt die Impulse der [Vorstudie](../p3_gegenkraft_v0_1/README.md) an 8, 9 und 10 mit beweglichen Rotoren auf. Die mitgeführten Zeitwerte bleiben unverändert. Zwei gegenläufige Schwungräder liefern die Energie. Vor jedem Kontakt prüft der Empfänger, ob der Vorrat die Reserve, die Spannenergie und den positiven Anteil der Übertragungsarbeit deckt. Bei Überlast bleibt der Zustand erhalten.

## Was der Versuch zeigt

| Prüfung | Ergebnis |
|---|---|
| Acht Präparationen, sieben Feldregeln, 27 Lastfolgen | Alle 1 512 Dreierfolgen gelingen einmal mit 64 Modelleinheiten und einer Einheit Reserve |
| Stetige Lasten zwischen −10⁻⁶ und +10⁻⁶ | Spitzenbedarf einschliesslich vorangegangener Wärme unter 44,029 auf den geprüften Zweigen |
| Zwei vollständige Folgen ohne Entladung | Alle 3 136 Kombinationen der Lastbereiche erfordern mehr als 132,51 Einheiten Bewegungsenergie |
| Rückhub mit 1/16 Verlust der Federenergie | 2 305 bis 7 388 vollständige Zyklen zu sechs Kontakten bei identischer Wiederholung je Rasterfall mit 64 Einheiten |
| Numerische Gegenrechnung | 4 368 Kontakte mit je 27 Zeitpunkten, Bilanzabweichung unter 10⁻¹⁰ |

Die Schranken gelten bei den gewählten gleichen Trägheiten. Die Materialrotoren und ihr Gegenrotor tragen im Raster über 98,97 % der Endenergie. Ein Wechsel des Vorzeichens der Zeitlast genügt nicht zur Entladung. Der geprüfte Rückhub nutzt drei gezielt vorgegebene Gegenimpulse in umgekehrter Reihenfolge.

Die Studie behandelt die gesteuerte Speicherbank. Trägheiten und arbeitsfreie Steuerung sind Annahmen. Die autonome Erzeugung des Rückhubs, die Energiekosten der Felderzeugung und die gemeinsame Bestimmung von Masse, Eigenzeit und Arealradius bleiben offen.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Impulsspeicher mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die vollständige Prüfung umfasst die Vorstudien #553 bis #549. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> zusätzlich Bericht und Archiv.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Speicher](pruefung/kern/speicher.py) · [Lastbereiche](pruefung/kontinuum.py) · [Kinematik](pruefung/drehung.py) · [Gradbeweis](pruefung/gradprobe.py)
- [Bilanzen](pruefung/daten/Bilanzen.json) · [Raster](pruefung/daten/Raster.json) · [Rückhub](pruefung/daten/Wiederholung.json) · [Lastbereich](pruefung/daten/Lastbereich.json) · [Wortpaare](pruefung/daten/Wortpaare.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des Archivs <code>bf8e4db47b79254dca0f170b14f66e3fbf69a7b1c94d10d72e89311fd35ca4a2</code>
