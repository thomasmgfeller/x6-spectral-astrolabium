# X6-SCALE · Selbständige Synchronisierung an Adresse 18

Interne Modellprüfung v1.0 vom 21. Dezember 2026. Die Studie erweitert den [Auslaufkanal aus #588](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/91509d429654d2203aeef3c38235c1a2abd1bb28/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0). Die Zeigerphase ist ein reeller Lageversatz bei bekanntem Tempo. P3 bleibt auf HOLD.

## Ergebnis und Grenzen

- Bei genau vorbereitetem Flug überträgt eine räumliche Kopplung A* den Phasenfehler δ auf den Flug. Die spätere Lesezeit ist 3/4 − 4δ. Für |δ| ≤ 1/64 genügen die vier auslaufenden Lage-Impuls-Paare des Vorgängers. A verwendet zusätzlich den Geräteschalter als Referenz.
- Bei unabhängigen Lagefehlern in Zeiger und Flug speichert ein vorbereiteter freier Schieber die frühere Phase. Mit dem laufenden Schalter korrigiert C den Zeiger für |δ| ≤ 1/32 und |ε| ≤ 1/16. B behandelt formal jede endliche Phase bei gleichem Flugbereich und ohne einheitliche technische Weggrenze.
- Fünf auslaufende Paare sind im zweiten Fall notwendig und hinreichend, wenn die sechs unabhängigen Daten der Störspur erhalten bleiben und alle anderen Enddaten bei fester Zeit vorgegeben sind. Vorausgesetzt ist ein regulärer Hamilton-Fluss. Der Speicher ist nach der Übergabe belegt.
- Der Nettoenergiebedarf der Vorzone ist auf diesen Modellbahnen null. Die Trägerenergie wechselt bei der Übergabe von 5/2 auf 5/2 + W. Der Energieaufwand für Herstellung, reale Ablesung und Wiederaufbereitung ist offen. Ein Gangfehler des Zeigers ist in dieser Untersuchung ausgeschlossen.

## Lesen und ausprobieren

Der Bericht liegt als PDF, als HTML mit einem interaktiven Versuch in Abschnitt 5 sowie als Markdown und LaTeX vor. Die HTML-Datei läuft lokal mit JavaScript und MathML. Die Regler zeigen die analytischen Bahnen. Der Text bleibt bei deaktiviertem JavaScript lesbar. Links zu GitHub dienen als Herkunftsnachweise.

## Offline nachrechnen

Im entpackten Verzeichnis mit Python 3.12 und der Standardbibliothek ausführen. Das Skript verwendet temporäre Unterverzeichnisse und braucht keinen Netzwerkzugang.

```sh
python3 -IBS verify.py
```

Der Standardlauf prüft das Manifest, die Originaldatei aus #588 und die darin enthaltenen Vorgänger. Danach berechnet er die sieben neuen Dateien neu und vergleicht die Bytes. Die Option `--kurz` überspringt nur die verketteten Rechenläufe der Vorgänger. Mit `sha256sum -c SHA256SUMS` lassen sich die Dateien auch separat prüfen. Keine Python-Optimierung verwenden.

Das Original in `basis/X6_SCALE_Auslaufkanal_Pruefpaket.zip` hat die SHA-256-Prüfsumme `76084740a4ed19c5183a6329cfeb3c3a35bbd8666cb3df4a07d9c8e9284867bf`. Die Hilfsfunktionen für die erste Variation stammen aus dem darin enthaltenen Paket #587. Der numerische Hauptkontakt stammt aus #588.

## Zuordnung der Ergebnisse

| Datei in `daten/` | Inhalt | Berechnung |
|---|---|---|
| Flugreferenz.json | Räumliche Korrektur A*, Impulse, Energie, Gegenprobe | flugreferenz.py |
| Variation.json | Modelle A, B und C, erste Variation, Positivität und gezielte Fehler | variation.py |
| Bilanz.json | Rang, Energiegrenzen, bremsende Stossfolge und Gegenfälle | bilanz.py |
| Leser.csv | 1’188 Kombinationen der beiden Versätze und ihre Rekonstruktion | bilanz.py |
| Verlauf_C.csv | Je 65 Zeitpunkte für beide Randphasen bei pünktlichem Flug | rechnung.py |
| Durchgaenge.csv | Sieben Lastfälle je Konstruktion, insgesamt 28 Durchgänge | durchgang.py |
| Durchgaenge.json | Fehlergrenzen der numerischen Gegenrechnung und drei Gegenversuche | durchgang.py |

In den CSV-Dateien trennt ein Semikolon die Spalten. Die beiden exakten Tabellen verwenden ganze Zahlen und Brüche. Die numerischen Werte in Durchgaenge.csv sind gerundet. Die Intervallschranke für die vier Stösse stammt aus dem separat nachgerechneten Vorgänger und steht in Bilanz.json.

Die Begründung für kontinuierliche Bereiche steht im Forschungsbericht. Die exakten Einzelprüfungen und die numerische Integration ergänzen diese Begründung. Sie sind keine externe Replikation oder experimentelle Bestätigung.

Lizenz und Herkunft sind in LICENSE und NOTICE dokumentiert.
