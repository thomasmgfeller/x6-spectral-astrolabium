# X6 · Messimpuls und Reichweite der Modelluhr

**CST-DUST · 18. Dezember 2026 · P3 offen**

Bei der Winkelkopplung K = 1/128 und der Radkopplung η = 1/16384 halten alle 15 ursprünglichen Modellfälle die einmalige Eichung bis X₁₄ ein. Im anschliessenden Test erreichen sechs von zwölf weiteren Fällen dieses Ziel. Alle 27 bleiben einschliesslich der Rundungsintervalle mindestens bis X₁₂ im 2-%-Band. Die Zeiger bleiben in dieser Ausführung in allen Fällen bis zur Testgrenze X₁₇ vorwärts ablesbar.

## Offline nachrechnen

Der eigenständige Bericht X6_Messimpuls.html enthält eine interaktive Fallauswahl, den Geräteeinfluss und die Herleitung aus Nachweis.md. Im entpackten Ordner X6_Messimpuls mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der erste Aufruf prüft die SHA-256-Werte, der zweite zusätzlich die neuen Rechnungen, die Ablesung und den HTML-Bericht. Der dritte rechnet auch die archivierte Kette der Vorstudien neu. Für serielle Ausführung ist --jobs 1 möglich. Keine Netzverbindung erforderlich. Prueflauf.txt protokolliert den neuen Rechenkern. Die Optionen --generate einzelner Programme überschreiben Referenzwerte und werden von verify.py nie benutzt.

## Daten lesen

- Plan.json, Anschluss.json und Uebertragung.json halten die Reihenfolge der drei internen Festlegungen fest. Ihre Prüfsummen stehen in Vorgabe.sha256, Anschluss.sha256 und Uebertragung.sha256.
- kette.py berechnet das freie Feld in relativen Abständen. geraet.py bilanziert alle Messkontakte. gegenlauf.py führt die zweite mechanische Punktrechnung durch. leser.py enthält die Ablesung und die rechnerischen Hüllen ihrer Rundung. wiederlesen.py prüft die protokollierten Prognosen und die sieben unzulässigen Eingaben.
- messreihe.py erzeugt in daten je Ausgangsfall eine Datei Zeit_*.json und Signale_*.json. Die beiden Zahlen eines Geräteschlüssels sind die Nenner von K und η. Beispielsweise bedeutet 128_16384 die für den Übertragungstest verwendete Einstellung. Bei Dateinamen der Form 106_15-4 stehen die Angaben für κ = 106 und H/κ = 15/4.
- In den Zeitreihen ist die Reihenfolge 10, X1, X2 und so weiter. Direkt bezeichnet den Fehler aus den Modellzeiten. Anzeige enthält den ganzen Rundungsbereich mit dem einmalig am jeweiligen Gerät geeichten Gang. Alt und Altanzeige wiederholen beides mit dem zur ursprünglichen Gerätekonfiguration gehörenden Gang. Sperre bezeichnet einen mechanisch unzulässigen Impuls. Offen bezeichnet die erste Stelle ohne vollständige Lesegarantie. Abbruch in einer Signaldatei bezeichnet eine vom Leser abgelehnte Nulllastfolge.
- transfer.py erzeugt Transfer.json und Transfer_Signale.json für die zwölf neuen Präparationen, geordnet nach κ, H/κ und U₇. schranken.py erzeugt Schranken.json mit den Energiegrenzen für beliebige zulässige Winkelimpulse, der Kontrolle ohne Rad und dem Einzelwechsel bei X₇.
- Intervallpaare stehen in Einheiten von 10⁻²⁴. Fehler sind Bruchteile und werden für Prozent mit 100 multipliziert. Die ganzzahligen Messwerte und Ziele in den Signaldateien stehen für Einheiten von 10⁻¹¹. Indizes und Anzahlen sind unskaliert. Ab 10 wird jede Vergleichszeit erst nach der Schätzung verwendet.
- bericht.py erzeugt X6_Messimpuls.html aus Vorlage.html, Nachweis.md und den reproduzierten Ergebnistabellen.

## Herkunft

Die 599 Dateien in vorstudie entsprechen dem Archiv der [Vorstudie #562](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/562) auf [main, 5eed99d](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5eed99d65fb1c170b00d627e34b80db7dcaea884). SHA-256 von X6_Randzustand_Pruefpaket.zip ist 59e97c21a8a96c041b3349675ac37bfd1b07179533b5a2f52fdb97f1a0bbe524. Neue Inhalte unter Apache-2.0, siehe LICENSE und NOTICE.
