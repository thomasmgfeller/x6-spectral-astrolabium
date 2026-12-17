# X6 · Endkraft und Randbewegung

**17. Dezember 2026 · CST-DUST · Anschluss an [#551](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/551) · P3 bleibt offen**

## Ergebnis

Eine einzige Kraftfunktion des Endfeldes U₁₀ reicht für die Impulsregel aus #551 nicht aus. Innerhalb jeder der acht Präparationen wird derselbe Endwert mit drei verschiedenen Einzelbelastungen erreicht. Die jeweils benötigten Kräfte sind verschieden. Das gilt auch für eine beliebig nichtlineare, eindeutige Funktion ohne Gedächtnis und für beide Vorzeichen der Auslenkung. Das Ergebnis ist auf die untersuchte Kette, die unveränderten inneren Gleichungen und den geprüften Bereich beschränkt.

Die alte Wirkung enthält die feste Quelle B = Hβ. Bleibt diese Quelle bei einer neuen Last unverändert und wird die Vergangenheit festgehalten, folgt die positive direkte Zeitantwort. Die Festlegung der Vergangenheit erfordert dabei zusätzliche Haltekräfte. Wird das ganze ursprüngliche System erneut ins Gleichgewicht gebracht, ändern sich frühere Einträge. Die vollständige kausale Rückwirkung und die gemeinsame Messung von Masse, Eigenzeit und Arealradius bleiben offen.

## Reproduktion

Das Archiv vollständig entpacken und im Ordner X6_Endkraft mit CPython 3.12 ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Die Standardbibliothek und ein beschreibbarer temporärer Ordner genügen. Der vollständige Lauf prüft zusätzlich die eingebetteten Untersuchungen #551, #550 und #549. Ohne `--with-base` wird die Integrität der Vorstudie geprüft und die aktuelle Rechnung vollständig wiederholt. `--hash-only` prüft das äussere Dateiverzeichnis und sämtliche SHA-256-Werte. Der Lauf benötigt kein Netzwerk. Eigene Protokolle ausserhalb des Paketordners ablegen.

## Leseschlüssel

- X6_Endkraft.html ist der eigenständige Offline-Bericht. Nachweis.md enthält Herleitung und Geltungsbereich. Prueflauf.txt dokumentiert die interne Nachrechnung.
- Plan.json beschreibt den Versuch. Methodenstand.sha256 hält den Rechenkern vor dem Vergleich fest. Vorvergleich.sha256 kennzeichnet die zwei Rechenergebnisse vor dem Abgleich mit #551. Die Prüfsummen dokumentieren Versionen, keine externe Zeitstempelung.
- kern/kraft.py berechnet die ungestörte Kette, die Sektoren der Kraftantwort und die Lösungen. Die Intervallarithmetik und die Geometrie stehen in kern/intervall.py und kern/vertrag.json. kontrast.py prüft die Schranken für die letzte Zelle.
- lauf.py startet den getrennten Kern, gesamt.py rechnet die volle stationäre Gegenprobe mit dem Löser von #549 und abgleich.py prüft Antworten und Haltekräfte.
- daten/Endantwort.json enthält pro Präparation die Null-Lösung und unter orte die Versuche an 8, 9 und 10. Quelle steht für feste Endkraft, Bilanz für festgehaltene Zeitbilanz des Vorgängers und Hub für gleiche Endauslenkung bei festgehaltener Bilanz.
- Band steht für das gesamte geschlossene Parameterintervall von −10⁻⁶ bis +10⁻⁶. Die Schlüssel − und + bezeichnen die beiden Endpunkte. Y enthält je Ort die Änderung von (t, w/S−1, U) geteilt durch den Parameter p. dB, dL und dT sind ebenfalls durch p geteilt. Für Hub gilt p = ΔU₁₀, sonst p = L. dT ist die Änderung der vorangehenden Zeitzeile vor Addition der Haltekraft. Bei p = 0 gilt der stetige Grenzwert.
- daten/Gesamt.json enthält 24 stationäre Zustände samt Zertifikaten, freien Variablen und Änderungen als Brüche. In diesem älteren Format sind werte.A und werte.B zwei Wegströme. Das B des neuen Versuchs ist die Endkraft aus dem getrennten Eingabefeld endkraft.
- daten/Abgleich.json enthält unnormierte Änderungen und die zum alten Gradienten zu addierenden Haltekräfte. Alle neuen Intervallgrenzen und Zertifikatszahlen in Endantwort und Abgleich sind Ganzzahlen in Einheiten von 10⁻⁷². Die Grössen sind dimensionslos. 25_2042 bedeutet N25 mit Vorlast W = 2042.
- vorstudie enthält die 314 Dateien des entpackten [Prüfpakets zu #551](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/91310f94cd5c7ad790acbd52c08e461434cc4055). Das ursprüngliche ZIP hat SHA-256 `6dd47557e3ae15c3577fe84cb34ef0c2d8be9fb32c7fc5418757b7b39da8817f`.
