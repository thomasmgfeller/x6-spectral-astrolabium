# Reproduktion N539–N578

Im entpackten Ordner X6_SCALE_N539_N578 mit Python 3.12 und Standardbibliothek ausführen. Kein Netzwerk, keine Zufallszahlen.

    python3 -IBS verify.py

Der Prüfer prüft die Dateiliste, SHA-256 und die 40 Abschnittsnummern und erzeugt vier JSON-Protokolle erneut. Erwartet werden vier PASS und die Abschlusszeile mit 11043, 24, 512, 42 / 78 und P3 HOLD. Die analytischen Schlüsse in [Herleitung.md](Herleitung.md) sind zusätzlich nachzuvollziehen.

Unverändert aus [N538](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c85c10b086ba53cbdea9c85a68e423a7b9215cc5/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/pruefung) stammen kern.py (Intervallarithmetik mit Raster 10⁻⁵², historischer Kopf), bilanz.json (24 Kontrollen) und gegenprobe.json (rationale Nullstelleneinschlüsse). Die Existenzargumente stehen bei N514 und im Vorläuferkern. Der Prüfer von N538 wird im Vorläufer separat ausgeführt.

* p.py bestimmt X,Y erneut. p.json enthält Fallzahlen nach N543 und N545–546, Obergrenzen für c,b,a, Beispiele und die Randprobe N547. Nummerierung ab null.
* last.py benutzt die gerundeten Daten mit Fehlerschranke. last.json enthält Bruchintervalle für Summen, Arbeit und Sekanten. Die beiden Vorzeichen der Störung sind in Tausendsteln angegeben.
* wahl.py zählt alle Vorschläge. wahl.json enthält Häufigkeiten und die Gesetze low, reference und high mit exakten Wahrscheinlichkeiten.
* folge.py liest die Intervalle aus gegenprobe.json. folge.json nennt je Zeile in front die Zahl zusätzlicher Eltern, das freie r als Zusatz (wahr oder falsch), b und a. increments enthält die drei Spalten aus N573. series enthält Zykluslänge, letzte zulässige Anzahl und die beiden benachbarten Lastspitzen.

Code unter Apache-2.0 gemäss LICENSE und NOTICE.
