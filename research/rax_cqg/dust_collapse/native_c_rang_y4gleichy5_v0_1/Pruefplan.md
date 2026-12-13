# Vollständiger C-Rang nach y4=y5: vor Ausführung gebundener Prüfplan

Datum: 9. Dezember 2026, Europe/Zurich. Dieser Plan enthält keine vorweggenommenen Rangwerte oder gewählten Zeugen.

## Auftrag und unveränderte Quellen

Dieser Lauf führt den bereits veröffentlichten Anschlussvertrag der Dichtestudie aus: `quellen/dichte/Anschlussvertrag.md`, SHA-256 `3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c`. Quelle: PR #472, main-Commit `93806d1969d8bcfeff94dd0a6914e65a9011805e` in `thomasmgfeller/x6-spectral-astrolabium`. Der vollständige Abschlussmanifest-Hash der Dichtestudie ist `7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3`.

Alle 423 Dateien der Vorgängerstudie werden unverändert unter `quellen/dichte/` übernommen. Fünf zusätzliche echte Ausführungs-/Publikationsbelege stehen unter `quellen/ausfuehrung/`. Das Gate `audit_quellen/quellen_pruefen.py` prüft die 428 Dateien, alle Vertragspins und die identischen 32 Bindungen zwischen Originalzustand, stationärer Existenz, M-Regularität und bewiesenem y4=y5. Es führt keine neue wissenschaftliche Rechnung aus. Die vorhandenen ursprünglichen Matrizen haben 32×6 und 34×6 Zellen, insgesamt 396, in der Spaltenfolge `(w7,w8,w9,w10,tau,W)`.

## Vorab festgelegte Rechnung

Es gilt der ursprüngliche vollständige Vertrag ohne Änderung: bereits differenziertes C verwenden, danach φ(y4)=y5 zellenweise; keine Neudifferentiation. Volle 46/48 Originalvariablen, Originallabels, Originalboxen, Heldaten und Terminalslots erhalten. Die stationäre Menge wird nicht allein durch y4=y5 beschrieben.

Je Implementierung werden N25 und danach N26 je einmal als erster symbolischer Familienlauf versucht. Der Startpunkt für die Laufzeitgrenze liegt vor der ersten neuen Originalpolynomkonstruktion. Je Familie gelten 240 Sekunden und höchstens 200000 Monome pro explizitem Polynom-Dictionary nach jedem Beitrag; eigene harte Zeitgeber und laufende Wächter. Der Gesamtprozessspeicher wird damit nicht begrenzt. Bei Fehler/Rest/Budgetbruch bleibt die Familie NOT_CERTIFIED; die andere vorab bestimmte Familie wird einmal versucht. Keine Ersatzpivotregel oder alternative Rechnung.

Die fraktionsfreie Elimination verwendet nur die erste nichtnull aktuelle aktive Zeile in jeder ursprünglichen Spalte. Keine Spaltentausche oder Faktorkürzungen. Alle U=p·Pik−Pij·Prk, exakten Quotienten, d·Quotienten, Nullreste, Pivots, Kandidaten und vollständigen Restnullblöcke werden erhalten. Alle Operationen sind formal im rationalen Polynomring; kein Hilfsnenner wird an einem Boxpunkt ausgewertet. Über den Bruchkörper liefert der vollständige Abschluss den globalen polynomialen Oberrang, auch an Punkten mit verschwindenden formalen Pivots.

Die in Auswahlfolge bestimmten Originalzeilen und Pivotspalten legen genau einen Zeugen pro Ordnung fest. Hauptrechnung: vollständige Leibniz-Expansion in lexikographischer Permutationsfolge. Unabhängige Rechnung: eigene Laplace-Expansion nach der ersten Zeile. Beide besitzen eigene rationale Polynom- und Intervallarithmetik, ohne gegenseitige Rechenimporte. Die vollständige gemeinsame Payload wird nach `Serialisierung.md` mit allen kanonischen Polynomtabellen koeffizientenweise verglichen. Die Hashreferenzen dienen allein verlustfreier Wiederverwendung gespeicherter Termlisten.

Nur wenn beide Familien in beiden Implementierungen abgeschlossen sind und der Vollvergleich PASS ergibt, beginnt die Intervallphase. Genau 32 Zeugenbewertungen je Implementierung: N25/N26 × heavy/light × m20…27. Vollständig expandierte Monomsumme, aufsteigende vollständige Exponentenfolge, Produkte in ursprünglicher Namensfolge. Keine neue Bewertung von Pivots, Zellen, Quotienten, K/E/A/R oder dem alten Nullminor; keine Faktorzerlegung, Teilbox, Kontraktion, Wurzel oder Parameteränderung. Alle Potenz-/Produkt-/Term-/Summenintervalle werden gespeichert und zwischen beiden Implementierungen exakt verglichen.

## Schlussregeln

- Globaler Oberrang r plus nullfreies festes Zeugenintervall: Rang C=r am jeweiligen gebundenen stationären Fall. Unter derselben geerbten M-Regularität gilt auch Rang D_q u=r.
- Globaler Oberrang r plus nullhaltiges Zeugenintervall: Rang C≤r; der genaue stationäre Rang bleibt OPEN. Dies gilt auch für das Intervall [0,0], solange kein vollständiger Nullmatrixnachweis r=0 vorliegt.
- Bei r=0 ist der leere Zeuge die Konstante1; der vollständige Matrixnullnachweis zertifiziert Rang0.
- Siegel-, Quellen-, Rechen- oder Budgetverletzung: NOT_CERTIFIED. Keine nachträgliche Zeugenwahl anhand der Intervalle.

Eine eventuelle infinitesimale Kerndimension 6−r bezieht sich auf die sechs gewählten mathematischen q-Argumente an diesen Zuständen. Sie ist keine Zahl physikalischer/eichreduzierter Freiheitsgrade, kein bereits integrierter endlicher Quotient und kein Nachweis einer bestimmten einzeln redundanten Eingabe.

## Siegel, tatsächliche Prozesse und vollständige Reproduktion

1. Reine synthetische Kontrollen und lesender Quellenaudit; keine vorgezogene wissenschaftliche Matrixeinschränkung.
2. `Planversiegelung.json` bindet alle Quellen, neuen Codes, Plan, feste Serialisierung, Laufumgebung und Vorabaudits vor der ersten neuen Einschränkung.
3. Zwei getrennte beobachtete Symbol-Erstprozesse; exklusive Startmarken und exklusive Ergebnisdateien. `Symbol_Erstversiegelung.json` vor ihrem ersten Vergleich.
4. Vollständiger symbolischer Vergleich; `Symbolversiegelung.json` vor beiden Intervallprozessen. Alle Vorgängersiegel werden nochmals geprüft.
5. Zwei getrennte beobachtete Intervall-Erstprozesse; `Intervall_Erstversiegelung.json` vor der vollständigen Integration. Auch Vergleich und Integration haben tatsächliche Prozessbelege.
6. Ergebnisbericht und neuer, noch nicht ausgeführter Anschlussvertrag; Abschlussmanifest und deterministisches vollständiges ZIP.
7. Zwei tatsächlich beobachtete lesende Replays der exakten Endfassung, Original und frische Extraktion des endgültigen ZIP. Beide führen die zwölf definierten Stufen samt vollständiger geerbter Dichtestudie aus. Die wiederholten Berechnungen sind als Replays getrennt von den Erstläufen dokumentiert und führen keine neuen Fälle oder Auswahlverfahren ein. Mitgliedschaft, Bytes, mtime und Modi bleiben jeweils innerhalb jedes Laufs erhalten.

Die eigentlichen Abschlussbelege werden ausserhalb des getesteten Pakets geschrieben, damit kein selbstbezüglicher Ergebnis-/Manifestzyklus entsteht. Der unveränderte Bericht im Paket gibt seinen Erstellungszeitpunkt vor diesen finalen Replays offen an. Das separate Liefer-JSON enthält die tatsächlichen abschliessenden Prozessbelege. Interne Siegelzeiten sind keine externe Präregistrierung; zwei interne Implementierungen sind keine externe Replikation und kein Beweisassistent.

## Physikalische Grenze

w4=w5 wird weder angenommen noch geprüft. P3 bleibt HOLD; acht Pilotradien und 60 Checkpoints bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik sind NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED. Diese Studie definiert keine neue Wirkung oder Materiequelle.
