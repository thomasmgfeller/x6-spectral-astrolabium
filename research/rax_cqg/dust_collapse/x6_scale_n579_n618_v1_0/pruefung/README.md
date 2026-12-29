# Reproduktion N579–N618

Im entpackten Ordner X6_SCALE_N579_N618 mit Python 3.12 und Standardbibliothek ausführen. Kein Netz, keine Stichprobe, kein Zufallsstartwert.

    python3 -IBS verify.py

Erwartet sind vier PASS und die Schlusszeile mit 280935, 36, 111 und P3 HOLD. Der Prüfer kontrolliert die Dateiliste, SHA-256, die 40 Abschnitte und berechnet vier JSON-Protokolle neu. Die Beweise in [Herleitung.md](Herleitung.md) sind separat zu beurteilen.

Grundlage ist [N578 auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/227c9e7b90d44f0b5ce362835e33c9247f88afbf/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/pruefung). kern.py mit historischem Kopf und gegenprobe.json sind bytegleich übernommen. Beide Vorläufer N538 und N578 lassen sich in ihren eigenen Prüfverzeichnissen mit demselben Befehl kontrollieren. Intervallgrenzen des Kerns runden nach aussen auf dem Raster 10⁻⁵². Kleine Restintervalle prüfen die Verträglichkeit mit den analytisch begründeten Nullstellen.

* paar.py zählt die ersten und zweiten Elternmengen und schliesst eine Lösung für die zwei neuen Uhren ein. changed nennt alle geänderten Orte in Nullzählung, Name, alte und neue Reaktion. Die übrigen bleiben unverändert.
* uhren.py berechnet die drei Anfangslagen und Intervallgrenzen. acceleration, load_change_scaled und contact_terms enthalten ganzzahlige Grenzen mit Divisor 10⁶. Die Anfangswerte sind Dezimalanzeigen.
* traeger.py nutzt Trial aus uhren.py. rest enthält die Ruheversätze der vorbereiteten Kraftverteilungen. samples gibt s, h, Schaltenergie und Schaltbeschleunigung aus. Die Tabelle dient der Kontrolle des analytischen Durchgangs.
* auswahl.py rechnet mit Brüchen und Intervallen. laws enthält die drei Vorschlagsgesetze und deren Wartezeiten, capacity die Anfangsreaktionen und Zuwächse.

Code unter Apache-2.0 gemäss LICENSE und NOTICE.
