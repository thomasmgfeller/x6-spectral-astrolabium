# I1.7 · Nachweise, Quellcode und Daten

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Transfer.pdf) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.html) · [Prüfpaket](../X6_SCALE_I1_Transfer_Pruefpaket.zip)

Für den Prüflauf das vollständige Archiv mit dem Referenzordner **ref** entpacken und dort **python3 -IBS verify.py** ausführen. Die Leseansicht hier verlinkt die früheren Nachweise auf GitHub. Die Prüfsummen in [SHA256SUMS](SHA256SUMS) gelten für die Dateien dieser Leseansicht.

| Frage | Nachweise |
| --- | --- |
| Was wurde eingefroren? | [Plan](Plan.md), [Prognosen](Prognosen.json), [Programm](prognose.py), [Prüfsummen](Festlegung.sha256) |
| A · Was folgt aus einem späten Kontakt? | [Beweis](eindeutig.md), [Kontaktmuster](kontakt.py), [Ausschluss](eindeutig.py) |
| B · Was ändert eine innere Relation? | [Analyse](innen.md), [Prüfung](innen.py) |
| C · Darf ein drittes Kind hinzukommen? | [Beweis](drittes.md), [Zeithüllen und Widerspruch](drittes.py) |
| D · Wie wirkt sich die zusätzliche Endverknüpfung aus? | [Zusatzplan](Zusatzplan.md), [Prüfsumme](Zusatzplan.sha256), [Herleitung](teilung.md), [Modell](teilung.py), [Eindeutigkeit](sekante_d.py) |
| Welche Lösungen sind zulässig? | [Schwellen](Grenzen.json), [Rechnung](grenze.py), [Vergleich](vergleich17.py), [Rasterdaten](Transfer.json) |
| Bleibt der alte Feldsatz erhalten? | [Direkte Prüfung für A und D](unveraendert.py) |
| Wie wird die Ansicht erstellt? | [Generator](interaktiv.py), [Anzeigetest](anzeige_test.py) |
| Wie lässt sich alles prüfen? | [Hauptprogramm](verify.py), [Teilprüfungen](pruefung.py), [Protokoll I1.7](Lauf.txt), [Protokoll I1.6](Referenzlauf.txt) |

In **Transfer.json** kennzeichnet N den Stamm, m den Modus, k den Rasterindex und j die Variante. **ok** steht für die Zulässigkeit der Lösung. **dx** und **dy** geben die Differenz aus stationärem Wert und eingefrorener Prognose in Einheiten von 10⁻⁹ an. Bei ausgeschlossenen Fällen fehlen diese Werte. Die Toleranzen in dieser Skalierung betragen 2,2 und 0,053. Die Entscheidungen beruhen auf rationalen Schranken vor der Rundung.
