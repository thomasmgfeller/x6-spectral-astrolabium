# X6-SCALE N939–N948 · Offline nachrechnen

Das ganze Prüfpaket entpacken. Im Ordner X6_SCALE_N939_N948 mit Python ab 3.11 und aktivierten Assertions ausführen. Getestet mit CPython 3.12.16 unter Linux, Standardbibliothek, ohne Netzzugriff und Zufall.

    python3 -IBS verify.py

Standardmässig werden die 26 numerischen Ergebnisse der [Basis #697](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung) neu berechnet und mit den unveränderten Daten verglichen. Die Kopien der alten Rechenquellen und JSON-Daten sowie LICENSE und NOTICE sind an das damalige Verzeichnis der SHA-256-Werte N938.sha256 gebunden. Nur für den verkürzten Lauf mit geprüften Eingabedateien statt erneuter Integration dient die Option --kurz. Die alten Sonderversuche werden getrennt reproduziert. N940 schliesst ausschliesslich an N933 mit freier Bewegung an.

Beide Varianten berechnen die neue [Hauptrechnung](Ruecklauf.md), die [unabhängige Gegenrechnung](Probe.md), die [Bilanz](Senke.md) und den [Informationstest](Information.md) erneut. Es folgen Abgleich der Prüfsummen, der eingefrorenen Eingaben des Entscheids und der zehn Statuswerte. Eine erfolgreiche Reproduktion bestätigt auch das negative Ergebnis.

[Vorabkriterien](Pruefplan.md) · [N943](N943.md) · [Abschluss](Entscheidung.md) · [Laufdaten](lauf.json)

Alle Grössen gehören zum Modell. Keine Experimente, Hardwarekalibrierungen oder SI-Umrechnung.
