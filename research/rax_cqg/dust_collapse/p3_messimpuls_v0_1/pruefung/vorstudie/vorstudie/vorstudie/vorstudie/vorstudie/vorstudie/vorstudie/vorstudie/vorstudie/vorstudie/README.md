# X6 · Gegenkräfte am kausalen Schnitt

**17. Dezember 2026 · CST-DUST · Anschluss an [#552](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/552) · P3 bleibt offen**

## Was gelungen ist

Eine endliche Feder am Empfänger und ein vorwärts getragener Impuls nehmen die aus der früheren Wirkung berechneten Reaktionen auf. Der neue Schritt darf nur bereits gelieferte Werte lesen. Eine Reaktion mit der Adresse 16 entsteht beispielsweise bei 8. Weder der Zeitwert noch die passive Materialmarkierung bei 16 werden dabei geändert. Die Impulssumme ändert sich in jedem Schritt um die negative aktuelle Last.

Für die beiden Feldregeln aus #551 überdeckt die Rechnung alle 96 Reaktionsvektoren aus #552. Die lokale Aufnahme ist eine exakte Erweiterung im Modell. Die Felderzeugung ist eine eigene Frage. Eine rein eingehende Zelle balanciert ihre Last ebenfalls, erzeugt aber andere Feldwerte. Bei vorab bekannter Kette liefert ein vorbereiteter quadratischer Ausdruck im geprüften Raster eine sehr genaue Annäherung an die bisherigen Feldregeln.

Die Federkoordinaten und die Impulsträger sind ein neuer Modellvorschlag. Eine abgeschlossene Energieversorgung, ein autonomes Wachstum der gesamten Kette sowie die gemeinsame Auswertung von Masse, Eigenzeit und Arealradius sind offen.

## Nachrechnung

Nach dem vollständigen Entpacken im Ordner X6_Gegenkraft mit CPython 3.12 ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Die Standardbibliothek und ein beschreibbares temporäres Verzeichnis genügen. Es wird keine Netzwerkverbindung benötigt. Ohne `--with-base` wird die aktuelle Untersuchung wiederholt und die Integrität der Vorstudie geprüft. Mit dieser Option werden auch #552, #551, #550 und #549 nachgerechnet. `--hash-only` prüft nur die äussere SHA-256-Liste. Eigene Protokolle ausserhalb des Paketordners speichern.

## Orientierung im Paket

- X6_Gegenkraft.html enthält den interaktiven Bericht. Nachweis.md enthält Ableitung und Grenzen. Prueflauf.txt protokolliert die interne Reproduktion.
- Plan.json, Methodenstand.sha256 und Vorvergleich.sha256 dokumentieren Versuch, Kern und die fünf vor dem direkten Abgleich erzeugten Ergebnisdateien. Die Prüfsummen sind lokale Versionsnachweise. Die frühere Studie war bekannt.
- zelle/aufnahme.py implementiert den Empfang, die endlichen Kontakte und den Transport der Impulse. zelle/intervall.py und zelle/schritt.py sind die übernommenen Rechenbausteine. aufbau.py trennt Referenz, Vorbereitung und lokale Eingaben. lauf.py erzeugt die Versuche in getrennten Prozessen.
- direkt.py löst die Feder-Feld-Gleichungen simultan. kontrolle.py öffnet die Gegenkräfte aus #552 zum Vergleich. rang.py prüft die nötige Dimension und die Lastpaare mit Summe null. markentest.py prüft die Erhaltung der passiven Farbe mit den ursprünglichen Wegen.
- daten/Leitfall.json enthält alle Schnittzustände für N25 mit W = 2042. messung.F ist die aktuelle Aufnahme je Zeitkontakt einschliesslich des zusätzlichen Zeitanteils am direkten Vorgänger. U bezeichnet die Aufnahme am Materialeingang, T und V die neuen Impulse. s enthält die Federwege bei K = 2H. speicher.t und speicher.u enthalten die fortgetragenen Impulse.
- daten/Praefixe.json enthält die SHA-256-Werte aller Schrittantworten einschliesslich des Folgezustands. daten/Koeffizienten.json enthält die vorab aus dem Modell berechneten Polynomkoeffizienten für t und U. Die gemischten Terme stehen in der Reihenfolge (8,8), (8,9), (8,10), (9,9), (9,10), (10,10), beschränkt auf die bereits vorliegenden Lasten.
- daten/Einzellasten.json verzeichnet die Änderungen zum Nulllauf. daten/Pruefwerte.json und daten/Vergleich.json geben Schranken pro Fall und über die Fälle an. fehler_t und fehler_p sind nur bei den vier Näherungsverfahren definiert. Bei den übrigen Verfahren ist die Null ein Platzhalter für den entfallenden Vergleich. einzelfehler vergleicht die Zeitreaktionen am alten Schnitt mit #552, beim Eingang mit der festen Quelle. offen erfasst die grösste verbleibende Änderung eines nach dem Eingriff hinzugekommenen Zeitimpulses am Ende des Einzellastversuchs.
- daten/Direkt.json enthält die 624 Kontraktionszertifikate. daten/Rang.json enthält 16 Ableitungsmatrizen und 42 Versuche mit verschwindender Lastsumme.
- Die Schlüssel Quelle und Bilanz bezeichnen die zwei bisherigen Verfahren. Die Endziffer 1 bzw. 2 kennzeichnet den lokal ausgewerteten Polynomgrad. Eingang verwendet nur die laufend eintreffenden Terme. Ein Zeichen pro Ereignis kodiert die Last. So bedeutet +-0 zuerst +10⁻⁶ an 8, dann −10⁻⁶ an 9 und null an 10. Der Schlüssel + allein bezeichnet den Zwischenstand nach 8.
- Alle Grössen sind dimensionslos. Grenzen, Koeffizienten, Impulse und numerische Fehlerschranken in den neuen Datendateien sind ganzzahlig in Einheiten von 10⁻⁷² angegeben. Der übernommene rein eingehende Löser rechnet intern mit Schrittweite 10⁻⁶⁸. Eine Umrechnung erfolgt jeweils nach aussen.
- vorstudie enthält unverändert die 335 Dateien des entpackten [Prüfpakets #552](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/f8a969685af849320bab55fa3f9fc41e11f53cb2). SHA-256 des ursprünglichen ZIP-Archivs ist `6461ec15964ba457668016bbfa6fa568561b13e0d30528b11d9f2a49a7863cd1`.
