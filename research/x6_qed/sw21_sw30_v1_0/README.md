# X6-QED · SW21–SW30 · Ein zweiter Impuls bleibt unsichtbar

31. Dezember 2026 · **SW25 STOP für den Doppelabgriff in P. Experimentelle Vorbereitung HOLD.**

Die neue Rücklesung entdeckt die in SW19 übersehene Unterdrückung eines Pulses hinter ihrem Abzweig. Doch auch zwei intakte, getrennt getaktete Leser übersehen dasselbe Ereignis, wenn es in beide Erholungszeiten fällt. Ein einziger solcher Fall macht aus einem negativen SW16-Vergleich einen positiven. Das ist ein konstruiertes Gegenbeispiel. Wie oft der Fall auftritt, ist offen.

## SW30 · Abschluss

| Schritt | Status und Reichweite |
|---|---|
| [SW21](Pruefplan.md) | Vorabplan fixiert, Beobachtungsgrenze ist der belastete elektrische Anschluss |
| [SW22](SW22.md) | Gleichheit der Aufzeichnungen bei verschiedenen elektrischen Verläufen bewiesen. Unabhängige rationale Gegenrechnung |
| [SW23](SW23.md) | Vergleich mit und ohne Abgriff. Der Zeuge verändert die Spannung. Aktive Elektronik und Takte bleiben Modellannahmen |
| [SW24](SW24.md) | SW19- und SW09-Kontrollen reproduziert, [Doppel-START](SW24_Kritik.md) und falsch positiver Vollfall nachgewiesen |
| [SW25](SW25.md) | [STOP im eigenen Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/737da9c571f94d14cc0bd6cd8988a797b4372f19) |
| SW26 | NOT_RUN · keine Abschätzung verbleibender Fehlerraten |
| SW27 | NOT_RUN · keine neuen statistischen Grenzen |
| SW28 | NOT_RUN · keine neue FPGA-Schnittstelle oder Ressourcenfreigabe |
| SW29 | NOT_RUN · kein neuer Systemblindtest |
| SW30 | Abgeschlossen. Diesen Kandidaten für die experimentelle Vorbereitung zurückstellen |

**Folgerung.** Im digitalen Modell M bleibt SW15 gültig. Hier erhält M bereits eine unvollständige Belegung. Alle 36 000 IDs können vorhanden sein und alle gespeicherten Bytes übereinstimmen, obwohl eine Flanke fehlt. Die gedankliche Trennung von planmässigem START, Spannung am Anschluss, möglicher Lichtemission und gemessenem Ergebnis ist daher wesentlich. Die Arbeit enthält keine Labordaten, keine Aussage über kausale Nichtseparierbarkeit und keine Hardwarefreigabe. QEDR0001, SGNCv007, CHSH, C0 und X6-SCALE bleiben unverändert.

**Nächste Forschungsfrage.** Kann eine vor der Sperre liegende, getrennt gespeicherte Mehrfachanzeige jede zweite zulässige Schwellenquerung auf START- und Datenleitungen markieren, auch während beide Zeitstempelpfade gesperrt sind? Zu prüfen wären ihre eigene Totzeit, Rückwirkung und sichere Rückstellung. Ein engerer Pulsabstand darf nur mit unabhängig begründeter physischer Grenze ausgeschlossen werden.

## Reproduktion und Herkunft

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw21_sw30_v1_0/index.html#de) · [PDF](X6_QED_SW21_SW30.pdf) · [ZIP](X6_QED_SW21_SW30_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

Nach dem Entpacken im Studienordner mit Python 3.11 oder neuer und Standardbibliothek `python3 -IBS verify.py` ausführen. Die vier Programme erzeugen die JSON-Ergebnisse erneut. Der Prüfer vergleicht ferner beide SW16-Rechnungen. Die Prüfliste im ZIP deckt die Studie ab, reference.json die öffentlichen Abhängigkeiten. Die externe Prüfliste enthält zusätzlich das ZIP. Prüfsummen belegen keine Authentizität oder zeitliche Reihenfolge.

- [Basis und Quellen SW11–20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcbf1b3a84e872c948a0f63e3bb4db41107101a0/research/x6_qed/sw11_sw20_v1_0) mit SW13, SW15–19. Der Vollfall verwendet den unveränderten SW16-Code. Die Ausführung des alten Laufs 191 dient als SW24-Kontrolle.
- [SW01–10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dcbf1b3a84e872c948a0f63e3bb4db41107101a0/research/x6_qed/sw01_sw10_v1_0) für den SW09-Selektionsfall. SW05 bleibt auf die Klasse K im Idealmodell beschränkt.
- [Vorabfestlegung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/82aade295fae95fe699c67844dcf7f53762fa592) und [drei getrennte Rechnungen mit Integration](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/9b66186f80f76c25dda176f9c63a76181e247b7e). Bauteilwerte sind Entwurfsannahmen. Die Herleitung folgt direkt der angegebenen linearen Ersatzschaltung.
