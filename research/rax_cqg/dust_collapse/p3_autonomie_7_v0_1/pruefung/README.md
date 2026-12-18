# X6 · Autonomie 7 · Gewichte an 16 und 19

18. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 bleibt HOLD

## Einstieg

X6_Autonomie_7_Gutachten.html lässt sich offline im Browser lesen. Im Bericht sind die Bandgrenzen der neun Vergleiche bei gleichem Gewicht an 16 aufklappbar. [Nachweis.md](Nachweis.md) enthält die vollständige Argumentation und verweist auf die Teilbeweise.

Die Hauptfrage betrifft Regeln aus den jeweiligen Vorgängerdaten. Die Gesamtreaktionen am Anfang sind dabei frei. Die vorliegenden stationären Gleichungen bestimmen die beiden Gewichte auch bei gleicher vollständiger Vorgabe nicht eindeutig. Wenn die Impulsdifferenz an 17 und 20 nicht vorab zugänglich ist, kann zudem kein deterministisches örtliches Auswahlverfahren mehr als eine der elf geprüften Präparationen bedienen. Die Verfügbarkeit weiterer Quellen würde die Frage ändern.

## Ausführen

Das äussere Archiv entpacken und im Ordner X6_Autonomie_7 mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Für die Einzelausgaben den Aufruf um --details ergänzen. Die Prüfsummen erfassen alle sichtbaren regulären Dateien ausser SHA256SUMS selbst. Eigene Laufprotokolle ausserhalb des Ordners speichern. Das Programm entpackt das innere Archiv in einen temporären Ordner, prüft die Daten und führt die Teilprüfungen ohne Netzwerkzugriff aus. Für individuelle Aufrufe gemäss den Teilbeweisen kann das enthaltene X6_Anfangsreaktionen_Pruefpaket.zip von Hand entpackt werden.

## Prüfschritte

| Dateien | Zweck |
|---|---|
| Plan.json | Interne Festlegung der elf Eingaben nach Entwicklungsrechnungen, keine externe Vorregistrierung |
| Zeugen.json, zeugen.py, zeugen_kontrolle.py, Zeugenbeweis.md | 22 Lösungen in beiden Ordnungen, zwei Verfahren mit verschiedenen Systemdarstellungen |
| Streifen.json, grenzen.py, streifen.py, zeiten.py | Rationale Trennzertifikate, unabhängige Spaltenrechnung und Zeiteinschluss |
| vergleich.py, Grenzen.csv, Bilanz.json | Identität der verfügbaren Eingaben, Trennung aller Bänder, exakter Tabellenvergleich |
| folgerung.py | Nachträgliche Schranke für ein kontinuierliches Intervall der Impulsdifferenz |
| kontrolle.py, Beweis.md | Gleichzeitig freie Gewichte um die älteren Anker bei konstanten globalen Vorgaben |
| koordinaten.py, Vorgaengerdaten.md | Erlaubte Vorgänger, Rang und Nullreaktion am abgeschnittenen Ende |
| w_verlauf.py, zusatzpaare.py, Nachweis_Gewichte.md | Erweiterte Eingaben bei festem Anfangstripel, Ableitungen und acht Gegenpaare |
| verify.py | Integrität, Ausführung und zwei Negativproben an veränderten Kopien |

## Skalen und Lesart

Alle Zahlen sind dimensionslos. Zeugen.json enthält pro Zeile die erste vorgegebene Gewichtskomponente x und d als rationale Texte. Die ersten n Einträge von center sind Zeiten, die folgenden n Gewichte, jeweils mit Nenner 10⁷². Festgehaltene Werte werden aus den Eingaben exakt rekonstruiert, auch wenn das Raster nur ihre Rundung darstellt. Die Zeiten t₉ und t₁₀ sind exakt die dort gespeicherten rationalen Zahlen.

In Streifen.json haben alle Zahlen ausser n und den W-Grenzen den Nenner 10¹⁸. t enthält Zeitboxen und untere Hilfswerte für die offenen Ausgänge. y ist der Vektor der Multiplikatoren. L ist nach unten gerundet. Die Vorzeichen von a, b und m sind Teil der geprüften Ungleichung.

In Grenzen.csv nennt die zweite Spalte d in Millionsteln. Alle weiteren Zahlen nach N und d haben den Nenner 10¹⁸. Die Grenzen betreffen W zwischen 2048 und 2049. Bei 19 gelten sie nur für das in der Zeile exakt angegebene w₁₆. Die letzten beiden Spalten runden die Zentren der Zeugen nach unten und oben. Die mathematische Existenzprüfung verwendet die ungekürzten Zahlen. Bilanz.json gibt die Schranken für beide W-Bereiche mit Nenner 10¹⁸ an.

## Optionale Neusuche

Die gespeicherten Kandidaten werden ohne externe Bibliotheken verifiziert. Die zusätzliche Neusuche braucht NumPy und SciPy, das von Hand entpackte innere Archiv und einen noch nicht belegten Ausgabepfad. Die Erkundung verwendet das bekannte H-Beispiel. An den Ausgängen werden für die Konstruktion Hilfswerte gewählt, die nicht in die Trennschranken eingehen. Bei der numerischen Initialisierung dürfen die winzigen Markenkorrekturen vernachlässigt werden. Der anschliessende rationale Test verwendet die exakten Parameter des Plans.

~~~sh
python3 -B suche.py X6_Anfangsreaktionen ../Vorschlag
python3 -IBS zeugen_kontrolle.py X6_Anfangsreaktionen ../Vorschlag/Zeugen.json
python3 -IBS folgerung.py X6_Anfangsreaktionen ../Vorschlag/Streifen.json
~~~

Im Testlauf der Erstellung wurden beide Dateien bytegenau reproduziert. Andere Optimiererversionen können andere Kandidaten liefern. Eine Suche ohne gültiges Zertifikat begründet keine mathematische Aussage.

## Herkunft

Der Stand [#570](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/570) verweist auf die Basis aus [#569](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/569). Das unveränderte Archiv von #569 hat SHA-256 299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515. Der vorherige Kontrollweg zeiten.py aus #570 ist im Paket enthalten. Die beiden unveränderten Dateien sind über die Prüfsummen identifizierbar. Lizenz und Quellenangaben stehen in LICENSE und NOTICE.
