# X6 · Randimpuls und Antwort der Trägerkette

**17. Dezember 2026 · CST-DUST · Anschluss an [#550](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/550) · P3 HOLD**

## Was bestimmt ist

Die 19 Zeitwerte bis einschliesslich Ereignis 7 bestimmen im vorbereiteten stationären Zustand zusammen mit der bekannten Geometrie und dem Transportgesetz den gesamten Randimpuls. Mit den vorher geeichten Materialgrössen κ, H und A lässt sich die unbelastete Fortsetzung zu 8, 9 und 10 ohne vorgegebene Endkraft berechnen. Die resultierenden Intervalle sind bei allen 24 Zeitvergleichen mit den Referenzen verträglich. Der grösste eingeschlossene Betrag der Differenz beträgt weniger als 4,21 · 10⁻³⁴ in Modellzeit. Das ist eine numerische Überprüfung der stationären Vorbereitung.

## Was offen bleibt

Zwei Regeln reagieren auf eine neue Last mit entgegengesetztem Vorzeichen. Die erste erhält bei jedem Schritt die Zeitbilanz des jeweils letzten festen Ortes und lässt die benötigte Kraft am Ende offen. Die zweite hält die zuvor kalibrierte Endkraft fest. Die frühe Bilanz von 7 ist in der zweiten Regel keine zusätzliche Bedingung. Beide speichern ihre Entscheidungen unwiderruflich. Für die Änderung einer bereits feststehenden Vergangenheit liefern sie bei jeder späteren Last exakt null. Beide verwenden die vorab bekannte restliche Kette und setzen noch unbekannte Lasten im jeweiligen Rechenschritt auf null.

Damit ist die unbelastete Fortsetzung in diesen Präparationen gelungen. Die kausale Antwort auf einen neuen Eingriff ist durch diese Übereinstimmung allein nicht festgelegt. Alle 96 Einzelstörungen verletzen mindestens eine frühe Gleichung der vollständigen stationären Theorie. Die Untersuchung liefert weder eine autonome Erzeugung der Präparation noch eine Freigabe für die gemeinsame Messung von Masse, Eigenzeit und Arealradius.

## Nachrechnen

Das Archiv vollständig entpacken und in X6_Randimpuls mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Diese Variante prüft die aktuellen Rechnungen und wiederholt die Vorstudien #550 und #549. Der Standardlauf ohne `--with-base` prüft deren Integrität und rechnet die aktuelle Studie einschliesslich der acht Quellzertifikate nach. `--hash-only` prüft ausschliesslich das Manifest. Es sind ein beschreibbarer temporärer Ordner und kein Netzwerkzugriff erforderlich. Eigene Ausgaben ausserhalb des entpackten Ordners speichern.

## Dateien

- X6_Randimpuls.html ist der interaktive Offline-Bericht. Nachweis.md enthält Formeln, Annahmen und Prüfgrenzen. Prueflauf.txt dokumentiert einen Kontrolllauf.
- Plan.json verzeichnet die Lasten und Kontrollen. Methodenstand_vor_Kontrolle.sha256 und Methodenstand.sha256 halten die erste und die geprüfte Version des mathematischen Kerns fest. Der einzige Unterschied betrifft das Vorzeichen einer nachgelagerten Kontrollgleichung. Die Einordnung steht im Nachweis.
- aufbau.py erzeugt die neuen Vergleichsfälle und filtert die frühen Eingaben. kern/leser.py führt die Eingaben schrittweise zu. kern/rand.py berechnet Impuls, Zellantwort und Einschluss. kern/momente.py ist die getrennte lineare Rekonstruktion aus zusätzlichen frühen Kanälen. kern/intervall.py stammt unverändert aus #546.
- lauf.py vergleicht Eingaben und Ausgaben, prüft den kausalen Ablauf und öffnet die zugehörigen Referenzzeiten für den abschliessenden Vergleich. abgleich.py prüft die Quellzertifikate, Eindeutigkeitsgebiete und Ableitungen separat.
- daten/Eingaben.json enthält für jeden Fall die **getrennten** Nachrichten. Nur das Feld start wird beim Impulsverfahren als Vorbereitung gesendet. endkraft ist dem Vergleichsverfahren vorbehalten. kontrolle gehört ausschliesslich zur linearen Gegenrechnung. rundung enthält neue Präparationen mit reduzierter Auflösung.
- daten/Vorhersagen.json enthält beide Verfahren und die linearen Kontrollen. Pro Schritt ist x die Folge (t, w/S−1, U). reaktion enthält die zur lokalen Zeit- und Materialgleichung zu addierenden Kräfte. Einträge in zertifikat sind Radius, grosser Radius, Defektnormen und Korrekturschranke. vorher sichert alle vorangegangenen Ausgaben des Durchgangs.
- daten/Siegel.json enthält die SHA-256-Werte der Eingaben und Vorhersagen. daten/Vergleich.json enthält Referenzzeiten, Fehlergrenzen und Lastdifferenzen. daten/Zusatz.json enthält die vier neu berechneten vollständigen Gleichgewichte.
- Die Grössen sind dimensionslos. Die ganzzahligen Grenzen von Intervallen und die Einträge der numerischen Zertifikate haben Einheit 10⁻⁷². Die Eingriffsstärken und die Werte der ursprünglichen Referenzen sind als Bruchzeichenketten angegeben. 25_2042 steht für N25 bei W = 2042. Die Kennung 9− bezeichnet eine negative Einzelstörung an 9.
- vorstudie enthält alle 289 Dateien aus dem unveränderten Prüfarchiv von [#550](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/281a47598be79138ea96b9706da888284f1f6d43). SHA-256 des ursprünglichen Archivs ist `e5cce395f70ed70c34c598b9a1938a1eee3a925c62ebef33290f48bfe6c61a4a`.
