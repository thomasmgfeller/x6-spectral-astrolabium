# Autonomie 3 · Anfangsreaktionen und freier Eingriff

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/X6_Autonomie_Schritt_3.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/X6_Autonomie_Schritt_3_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Staubkollaps](../README.md)

## Kann man die sieben Startwerte vor der Rechnung setzen?

[Schritt 2](../p3_autonomie_randbilanz_v0_1/README.md) zeigte lokale Eindeutigkeit für geeignete bekannte Eingangswerte. Schritt 3 prüft eine konkrete Regel zur Erzeugung dieser Werte und getrennt davon einen Eingriff bei Ereignis 3.

| Prüfung | Ergebnis und Reichweite |
|---|---|
| Anfangsregel | Die Reaktionen der ersten drei Ereignisse untereinander können in keiner der 456 Gitterzeilen auf N25 oder N26 als vollständige Reaktionen übernommen werden. Das ergibt 912 ausgeschlossene Kombinationen. |
| Erweiterte Impulsprüfung | Bei den nominellen Sollzeiten, den geprüften Ordnungen und k-Werten, 0 ≤ W ≤ 4096, K ≥ 2²¹, w_T = 2⁻²⁰ und vier Impulsbeträgen bis 10⁻⁷ muss mindestens eine Reaktion um mehr als 0,288 Modelleinheiten abweichen. Diese Bedingung allein garantiert keine Lösung. |
| Wahl des Stellworts W bei 3 | Für die 1’070 bekannten Familien ist W bereits festgelegt, wenn die sieben Eingänge, Zeiten und Gewichte bei 15 bis 22 sowie die übrigen Modellvorgaben gleich bleiben. Die Referenzen haben jeweils ihre eigenen Eingänge. |

Die Wahl der beiden Impulsstärken war explorativ. Die ergänzende Bilanz wurde nach dem ersten Test gesucht. Der Nachweis trennt die erste Schranke von der nachträglichen Prüfung. Die Rechnung schliesst die untersuchte Startregel aus. Andere autonome Quellen bleiben offen. Es handelt sich um eine interne Modellprüfung.

## Reproduktion

Im Studienordner des ausgecheckten Repositorys mit CPython 3.12 oder 3.13 ohne zusätzliche Pakete ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py
python3 -B verify.py --full
```

Der Schnelltest überprüft die drei Prüfsummen und vergleicht Bericht und Nachweis mit dem Archiv. Der Standardlauf erzeugt die 456 Startzeilen erneut, prüft acht Zertifikate mit einer zweiten Kantenauswertung, kontrolliert die stetigen Referenzfamilien und vergleicht fünf Ergebnisdateien byteweise. Der Volltest vergleicht zusätzlich sechs übernommene Dateien direkt mit dem verschachtelten Originalarchiv von [Schritt 2](../p3_autonomie_randbilanz_v0_1/README.md). Die Rechnung läuft offline mit bis zu vier lokalen Prozessen.

Für die eigenständige Reproduktion genügt das entpackte ZIP. Im darin enthaltenen Ordner `X6_Autonomie_Schritt_3` startet `python3 -B verify.py` die komplette Modellrechnung. Optional prüft `node test_anzeige.cjs` die Auswahl aller 456 Gitterzeilen und beider Zeitwurzeln in einem vereinfachten Dokumentmodell. Das Archiv enthält auch die genauen Intervallgrenzen, den Prüfplan, die Zusatzprüfung und die Lizenzhinweise.
