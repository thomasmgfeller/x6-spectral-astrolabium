Zur Nachrechnung das [vollständige Prüfarchiv](../X6_SCALE_I1_23_Pruefpaket.zip) mit allen Referenzen entpacken. Diese Einzeldateien dienen der Durchsicht.

# X6-SCALE I1.23 · Lokale Übergabe des Informationsträgers von Ereignis 1 zu Ereignis 2 ohne erneuten Zugriff auf Ereignis 0

25. Dezember 2026 · Offene Variante A · Interne Modellprüfung · **P3 HOLD**

**Der empfangene Zeiger genügt zum Kopieren der Richtung. Seine Energie zusammen mit dem Takt genügt im geprüften passiven Modell nicht für die bisherigen Randreaktionen.** Dafür fehlen 1/524288 Modelleinheiten. Eine zusätzliche, am Eingang 1 bereitgestellte Reserve liefert eine bedingte Lösung. Ein schon ab 0 zusätzlich mitgeführter ruhender Speicher verändert die Bilanz. Die autonome Herkunft dieser Energie bleibt offen.

[Interaktiver Versuch](../X6_SCALE_I1_23.html#rechner) · [Druckfassung](../X6_SCALE_I1_23.pdf) · [Herleitung und Gegenproben](Uebergabe.md) · [Laufprotokoll](Lauf.txt) · [Referenzlauf](Referenzlauf.txt)

## Nachrechnung

Den Inhalt des ZIP vollständig entpacken und im Ordner X6_SCALE_I1_23 mit Python 3.12 ohne Optimierung arbeiten. Für die wissenschaftlichen Prüfungen genügt die Standardbibliothek. Eigene Ausgaben ausserhalb dieses Verzeichnisses speichern.

~~~sh
python3 -IBS verify.py
python3 -IBS verify.py --kurz
python3 -IBS relais.py 4/5 3/5 1 65537/65536
~~~

Der [Prüfer](verify.py) kontrolliert die [SHA-256-Liste](SHA256SUMS) und vergleicht die Protokolle zeilenweise. Der erste Befehl rechnet die eingebetteten Vorgänger erneut durch und dauert mehrere Minuten. Der Kurzlauf lässt nur die Neuberechnung dieser Referenzen aus. Beim Einzelversuch erhält die [lokale Funktion](relais.py) beide Komponenten des bei 1 empfangenen Einheitszeigers, die dortige Taktlage und die seitdem verstrichene Zeit. Der letzte Parameter dient der Beobachtung. Er geht nicht in die Auslegung ein. Im Beispiel ist die zurückgewonnene Quellengrösse 3/4000000000.

[pruefung.py](pruefung.py) vergleicht beide vollständigen J₁-Zeilen, die Wirkungsdifferenz, ihre ersten Ableitungen, die Zeitkrümmung und die Vorladung. Das Programm prüft 4225 Bahnwerte, 135 Zeitfälle und 1206 Vergleiche mit dem Empfänger von I1.21. Die [numerische Implementierung](simulation.py) integriert sechs Koordinaten und sechs Geschwindigkeiten aus dem Potenzial. Ihre Ergebnisse werden anhand fester Schranken geprüft. Die numerischen Kontrollen ersetzen keinen analytischen Nachweis.

Mit Node.js lässt sich zusätzlich `python3 -IBS ansicht.py` ausführen. Der [Test](ansicht.py) vergleicht den eingebetteten JavaScript-Rechner mit rationaler Arithmetik für 201 Quellenlagen, je neun Verschiebungen zweier Uhren und zwei Speichervarianten. Die Tasten werden mit nachgebildeten Bedienelementen getestet.

## Geltungsbereich

Die Mechanik überträgt die Information über a. D bleibt ein separater exakter Parameter für die Vergleichsrechnung. Verwendet werden beide Zweige N25 und N26, Modus L, W = 2049, 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 · 10⁻⁹ mit den vorab festgelegten mittleren Hilfsuhrenpaaren. Der Takt läuft am Ende weiter. Ein leerer Zielzeiger, die feste Verbindung, der vorbereitete Energieeingang und sein Gewichtsgesetz sind zusätzliche Voraussetzungen. Die Erzeugung der Reserve, eine reale Messung und die Strecke 2 nach 3 bleiben offen.

Das Verzeichnis [ref](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3232d950d41bf4af602e2842868dac1e3245d49b/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/pruefung/README.md) enthält den unveränderten Inhalt des [Prüfpakets I1.22](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/3232d950d41bf4af602e2842868dac1e3245d49b/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/) aus [PR 625](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/625).

- ZIP I1.22 SHA-256 `87a1907e52bcc24469e283811be46fc06d3722bf117159453a4e40a57c4b720a`
- ref/SHA256SUMS SHA-256 `8f7cfcb55c1fc770bc998ecd9a789740027d546e43631adb1da16de599f20205`

[Lizenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3232d950d41bf4af602e2842868dac1e3245d49b/LICENSE) · [Hinweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3232d950d41bf4af602e2842868dac1e3245d49b/NOTICE)
