# Prüfplan und Anpassungen

Interne, explorative Studie vom 29.12.2026 ohne externe Präregistrierung. Ausgangspunkt [PR 675](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/675), Revision 5945133a3618594f5fc466a2c9f74e136b40190b. Das unveränderte Archiv N619–N658 mit SHA-256 8d0be9558906e04689ef45441cde122c72410cbe7876b44411faab10cb0e9192 wurde entpackt und geprüft. Alle vier Rechnungen und die Gegenprobe bestanden. Im Repository reproduzierbar mit

    python3 -m unittest discover -s tests/pages -p test_n619_package.py -v

## Kriterien

1. Identische lokale Daten bei N657 neu prüfen. Verlange zwei korrekte Antworten vor dem Vorschlag. Unterscheide Nutzdaten, Empfangsstatus, Abschluss und beliebige Verzögerung. Prüfe eine falsche Reihenfolge und veraltete Werte.
2. Übertragung bei r = 1,8 mit der Energiekonvention aus N641 prüfen. Fordere innere aktive Gewichte, geordnete Zeiten, unveränderte Zielreaktionen, Reaktionsbetrag höchstens 25 000, Impuls- und Arbeitsbilanz auch zwischen Endpunkten. Ein vorgegebenes Bit belegt nur eine bedingte Übertragung.
3. Teste alle Teilmengen benannter r-Enden vor einem Leser, inklusive Stopp. Kriterium ist eindeutige Rekonstruktion. Prüfe separat, ob die Messung aus der Vergangenheit folgt.
4. Verlange für selbsttragendes Wachstum eine eigene, umbenennungskovariante Auswahl, eine kausal abgeschlossene Bestätigung und eine erneute Aktivierung ohne Eingriff. Fehlt eine Voraussetzung, beende diesen Versuch und untersuche die genaue Grenze in einem ausgewiesenen Teilmodell.

## Anpassungen im Verlauf

Der variable Abstand D wurde für die Vorzeichen getrennt vom festen D = 0,1 der Bewegung geprüft. Weil eine feste freie Leseruhr beim zweiten BB ausscheidet, wurde ein vorbereitetes Gerät mit zwei alternativen Eingängen berechnet. Die beiden B-Zähler allein vermischen Zustände. Deshalb wurden weitere Messorte, Kurzformen und Fehlergrenzen geprüft. Mangels eines autonomen Rückwegs wurde die letzte Frage auf die notwendige Auswahlleistung eingegrenzt. Hierzu erhielten die Regeln versuchsweise mehr Daten als der Leser. Aus den Gegenbeispielen für zwei Runden entstand die vollständige Rückwärtsrechnung. Die Auswahl zählt keine Ausführungszeiten.

## Gegenrechnung zur Paarwahl

Die getrennt entwickelte [kontrolle.py](kontrolle.py) rekonstruiert keine Matrixfolge aus wahl.py. Für jede der sechs Permutationen p benutze sie den zentrierten Wert uₚ = Σ Mᵢₚ₍ᵢ₎ − m. Beide Tripel gleicher Parität summieren sich zu null. Für die beiden Paarungen p und q durch eine Zelle gilt 3Mᵢⱼ = m + uₚ + u_q. Tatsächlich zählt die Summe der zwei Paarungen die Zelle zweimal und den gegenüberliegenden 2×2-Block einmal. Dieser Block hat Summe m + Mᵢⱼ.

Alle Werte eines Tripels stimmen modulo drei überein. Bei Minimum −n sind die sortierten Tripel daher (−n,3k−n,2n−3k) mit 0 ≤ 2k ≤ n. Für Minima −a und −b muss m−a−b nichtnegativ und durch drei teilbar sein. Diese Bedingungen genügen nach der Zellformel. Unabhängige zyklische Verschiebungen beider Tripel entstehen durch Zeilen- und Spaltenzyklen. Gleichzeitige Umkehrung beider Orientierungen ist durch Spiegelung auf beiden Seiten möglich. Deshalb genügen ein sortiertes und ein in beiden Orientierungen geprüftes Tripel. Die 36 Umbenennungen entfernen Mehrfachzählungen. Eine weitere Paarung erhöht ihren eigenen Wert um zwei, senkt die beiden anderen gleicher Parität um eins und lässt das zweite Tripel unverändert. Die Kontrolle prüft sechs Zählwerte je Schicht und jeden angegebenen Zeugen. Beide Zählungen setzen dieselbe Entscheidungsdefinition voraus. Eine externe Replikation steht aus.
