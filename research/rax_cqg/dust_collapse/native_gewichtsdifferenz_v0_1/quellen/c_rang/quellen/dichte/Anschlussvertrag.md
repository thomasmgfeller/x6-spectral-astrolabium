# Anschlussvertrag: vollständiger C-Rang unter dem bewiesenen y4=y5

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Die in diesem Vertrag definierte Matrixeinschränkung, Elimination,
Minorwahl und Intervallbewertung sind im jetzigen Paket nicht ausgeführt.
Vorbereitend wurden ausschliesslich Schema, Dimensionen, Labels und
Variablennamen der vorhandenen C-Zellen gelesen.

## 1. Frage und genau begrenzter Gegenstand

Für alle 32 Originalfälle wurde stationär y4=y5 bewiesen. Der bisherige
feste 6×6-Minor verschwindet deshalb; der Gesamtrang von C bleibt offen.
Die nächste Frage lautet:

> Welchen globalen polynomialen Oberrang besitzt die vollständige
> ursprüngliche C-Matrix nach Einsetzung der bereits bewiesenen Relation
> y4=y5, und erreicht sie diesen Rang an den 32 stationären Archivfällen?

Die vollständige ursprüngliche Matrix C_N=∂G_N/∂q liegt bereits im
Abhaengigkeitsregister vor: N25 hat 32×6 Zellen, N26 hat 34×6 Zellen.
Ihre gemeinsame feste Spaltenfolge ist q=(w7,w8,w9,w10,tau,W). Alle 396
Zellen werden einbezogen. Eine blosse weitere Nullminorprüfung genügt
für den geforderten Oberrangnachweis nicht.

## 2. Quellenbindung

Pfade sind relativ zum jetzigen Dichtegleichungspaket:

| Quelle | SHA-256 |
| --- | --- |
| `quellen/delta45/Anschlussvertrag.md` | `b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba` |
| `quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Abhaengigkeitsregister.json` | `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938` |
| `quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |
| `quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json` | `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881` |
| `Symbolregister.json` | `1fc5eda3c8dfee6013144a39d32491269957f2709538f98ff1b85e12083ead62` |
| `audit_unabhaengig/Symbolregister.json` | `b089013745ddeaf39f6ff10267653e71692c0d21934f8d852a01a511f3022438` |
| `Symbolvergleich.json` | `a8ae0aa7375a756f423bd769dcfda1d15491e29de14b0811a74b40997f49e5ef` |
| `Intervallregister.json` | `b069bf5941e54d23995e06af9452e54a4fe9a4cb89abd4983afd56b6321337ba` |
| `audit_unabhaengig/Intervallregister.json` | `c55d4f7440923292333e5ffa6ec814d28b8b5d53001537413078fc4604b33765` |
| `Integrationsregister.json` | `6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af` |
| `audit_quellen/Quellenaudit.json` | `29cea1fc914286ed4f840c3c4e4a6f40f5fec7407016b5eef0a41e64a6b477e7` |

Vor dem nächsten Lauf werden zusätzlich das endgültige vollständige
Manifest dieses Pakets, alle übernommenen Quellen und die tatsächlichen
Ausführungsbelege gebunden. Die bestehenden Originalzustandshashes,
stationäre Existenz, M-Regularität, Terminalslots und gehaltenen Daten
bleiben erhalten. Ein späterer Publikationshinweis ersetzt keine Quelle.

## 3. Ableitung zuerst, Einschränkung danach

Verwendet wird ausschliesslich das schon vor stationärer Einsetzung
gebildete C. Es wird kein verändertes G definiert und kein reduziertes
System neu differenziert. Setze den Polynomhomomorphismus

    φ(y4)=y5,   φ(v)=v für jeden anderen Originalvariablennamen,
    Ĉ_N = φ(C_N), zellenweise.

Die vollständige lexikographische aktive Quellfolge mit 46 bzw. 48
Variablen bleibt erhalten; nach der Einsetzung haben alle y4-Exponenten
den Wert null. Monome werden durch Übertragen des y4-Exponenten auf y5
und exakte Koeffizientenaddition gebildet. Sämtliche Original- und
eingeschränkten Zelltermfolgen werden gespeichert und getrennt geprüft.

Für jede ursprüngliche stationäre Lösung der 32 Fälle gilt bereits
y4=y5, also C_N(x)=Ĉ_N(x). Dies folgt zellenweise aus der bewiesenen
Relation. Es wird keine Boxkoordinate durch eine andere ersetzt,
keine Box geschnitten und keine zusätzliche Stationaritätsbedingung
angehängt. Die stationäre Menge kann weitere Relationen besitzen;
y4=y5 wird nicht als vollständige Beschreibung dieser Menge behandelt.

## 4. Deterministischer polynomialer Ranglauf

Der Koeffizientenring ist der rationale Polynomring in der gebundenen
Variablenfolge. Ein Polynom ist genau dann null, wenn seine kanonische
Termliste leer ist. Es gibt keine numerische Pivotentscheidung.

Für N25 und danach N26 wird genau ein fester fraktionsfreier
Eliminationslauf ausgeführt. Die Spalten werden in der Originalfolge
0,…,5 durchlaufen. Anfangs sind P=Ĉ, r=0 und d=1. Bei Spalte j wird
unter den aktuellen Zeilen i≥r die kleinste aktuelle Zeilenposition mit
nichtnull Polynom P_ij gewählt. Gibt es keine, wird genau diese Spalte
übersprungen. Andernfalls werden die Zeilen i und r getauscht; ihre
Originalzeilenlabels werden mitgeführt. Setze p=P_rj, ein geprüftes
nichtnull Polynom.

Für jede verbleibende Zeile i>r und jede spätere Spalte k>j wird aus
dem unveränderten Stufenstand der Zähler

    U_ik = p P_ik − P_ij P_rk

gebildet und die exakte Polynomdivision durch d vorgenommen. Der
gespeicherte neue Eintrag muss die Identität

    d Pneu_ik = U_ik

koeffizientenweise erfüllen; der Divisionsrest muss null sein. Die
monomiale Reihenfolge für diese Division ist die lexikographische
Reihenfolge der vollständigen Exponentenvektoren, führend jeweils das
grösste Monom. Alle Zahlkoeffizienten bleiben rationale Zahlen.
Anschliessend werden die Einträge unter dem Pivot in Spalte j null
gesetzt, d=p und r=r+1. Frühere Pivotspalten bleiben null unter ihren
Pivots. Es gibt keine Spaltentausche, willkürlichen Normalisierungen,
Faktorentfernungen oder alternative Pivotregeln.

Ein nichtnull Divisionsrest, ein unerwarteter Quellenbefund oder ein
Ressourcenabbruch ergibt NOT_CERTIFIED; danach wird kein Ersatzverfahren
ausgeführt. Der Algorithmus darf nicht stillschweigend durch eine
numerische Rangberechnung ersetzt werden.

Eine getrennte Implementierung rekonstruiert die Zell-Einschränkung
und denselben festen Eliminationslauf mit eigener rationaler
Polynomarithmetik. Alle Pivots, Zeilenbewegungen, Nullentscheidungen,
Zähler, Quotienten und Identitätszellen werden gespeichert und exakt
verglichen. Der globale Beweis umfasst den ganzen verbleibenden
Nullblock, nicht nur einzelne ausgewählte Zeilen.

## 5. Weshalb daraus ein globaler Oberrang folgt

Die Eliminationsdivision ist eine **formale exakte Polynomoperation**.
Es wird kein 1/d an einem Box- oder stationären Punkt ausgewertet.
Ein formal nichtnull Pivot kann an solchen Punkten trotzdem null sein.

Im Bruchkörper des Polynomrings sind die geprüften nichtnull Pivots
invertierbar. Die dokumentierten Zeilenoperationen erhalten dort den
Rang. r nichtnull Pivots und der vollständige verbleibende Nullblock
beweisen damit Rang(Ĉ) = r über diesem Bruchkörper. Dann verschwinden
alle (r+1)×(r+1)-Minoren als Polynome identisch: Sie sind im Bruchkörper
null, und der Polynomring ist injektiv darin eingebettet. Folglich
gilt Rang(Ĉ(x))≤r an **jedem** reellen Punkt, auch wenn dort ein formaler
Eliminationspivot verschwindet.

Dies ist der geforderte globale Oberrangnachweis. Insbesondere darf
Rang<6 nicht aus einem einzelnen verschwindenden Minor oder aus einer
unberechtigten punktweisen Division gefolgert werden. Bei r=6 ist der
Oberrang zugleich durch die sechs Spalten gegeben.

## 6. Genau ein fester Zeuge je Ordnung

Die r während der festen Elimination ausgewählten Originalzeilen
bilden I_N in ihrer Auswahlfolge; die r Pivotspalten bilden J_N in
ihrer ursprünglichen Spaltenfolge. Genau ein Zeuge wird gewählt:

    Z_N = det(Ĉ_N[I_N,J_N]).

Die Hauptrechnung expandiert diese höchstens 6×6-Determinante nach
der Leibnizformel, Permutationen lexikographisch. Eine getrennte
Laplace-Expansion prüft jede resultierende Koeffizientenzelle. Z_N muss
ein nichtnull Polynom sein. Andernfalls ist der behauptete Pivot-
Zeuge widersprüchlich und der Auftrag NOT_CERTIFIED. Bei r=0 wird die
leere Determinante ausdrücklich als konstantes Polynom 1 gespeichert;
der globale Nullmatrixnachweis liefert dann bereits Rang null.

Vor jeder Intervallbewertung werden komplette eingeschränkte Matrizen,
Eliminationsnachweise, r_N, I_N, J_N, Z_N und getrennte Gegenprüfungen
versiegelt. Es gibt je Ordnung nur diesen einen Zeugen. Eine Auswahl
nach günstigen Intervallendpunkten oder eine Rettungsauswahl ist nicht
vorgesehen.

## 7. Unveränderte Boxen und Schlussregeln

Die Fälle bleiben N25/N26 × heavy/light × m=20,…,27, in dieser Folge.
Der volle historische final_state, seine source_final_state_sha256-
Bindung, Heldaten, Originalslots und Nullgewichte bleiben erhalten.
Z_N wird je Fall genau einmal als vollständige expandierte Monomsumme
bewertet, in aufsteigender Exponentenfolge mit Variablenprodukten nach
gebundener Namensfolge. Alle rationalen Potenz-, Produkt-, Monom- und
Summenintervalle werden gespeichert und unabhängig exakt verglichen.

Es sind höchstens 32 neue Zeugenintervallbewertungen je Implementierung
vorgesehen. Keine gesonderte neue Bewertung von C-Zellen, Pivots,
Quotienten, K, E, A, R oder dem bisherigen Nullminor ist erlaubt. Die
symbolische Einschränkung erzeugt ein Polynom auf den Originalboxen;
sie definiert keine neue kontrahierte Box. Weitere Wurzeln, Parameter,
Mittelpunkte, Teilboxen, Intervallschnitte oder Faktorisierungen entfallen.

| Geprüfte Voraussetzung | Stationärer Schluss |
| --- | --- |
| Globaler Oberrang r und nullfreies Z_N-Intervall | Rang C=r; unter geerbter M-Regularität auch Rang D_q u=r |
| Globaler Oberrang r, aber nullhaltiges Z_N-Intervall | Nur Rang C≤r; exakter stationärer Rang bleibt OPEN |
| r=0 mit vollständigem Nullmatrixnachweis | Rang C=0, entsprechend Rang D_q u=0 unter M-Regularität |
| Fehlende Identität, Quellen-/Siegel-/Budgetverletzung oder Zertifikatswiderspruch | NOT_CERTIFIED |

Ein generisch nichtnull Z_N beweist ohne gültige Punkt-/Boxbedingung
keine stationäre untere Schranke. Der alte freie generische Rang sechs,
der neue generische eingeschränkte Rang r und der tatsächliche
stationäre Rang werden in getrennten Feldern ausgewiesen. Existenz,
M-Regularität und y4=y5 müssen in jedem Fall an dieselben historischen
Zustandshashes gebunden sein.

## 8. Budget, Siegel und unveränderte physikalische Grenze

Vor der ersten neuen symbolischen Einschränkung werden Plan, Quellliste,
alle Codes, feste Serialisierung und Umgebung versiegelt. Je
Implementierung sind genau zwei symbolische Familienläufe vorgesehen,
N25 vor N26, einschliesslich Einschränkung, festgelegter Elimination,
Zeuge und Identitätsprüfungen. Je Familie gelten 240 Sekunden und
200000 Monome in jedem expliziten Ergebnis-Dictionary; jede Addition,
Multiplikation und Divisionszwischenstufe wird nach Monombeiträgen
beobachtet. Es wird keine globale Prozessspeichergrenze behauptet.

Die beiden symbolischen Erstregister werden getrennt vor ihrem Vergleich
versiegelt, danach gemeinsam vor den Intervallen. Die Intervallregister
werden getrennt vor ihrem Vollvergleich versiegelt. Echte Erstlaufbelege
bleiben unveränderlich. Zum Abschluss sind zwei tatsächlich beobachtete
lesende Replays des finalen Pakets vorgesehen. Interne Zeitstempel sind
keine externe Präregistrierung.

Die Gewichtsgleichheit w4=w5 wird hier weder geprüft noch vorausgesetzt.
Es entstehen keine neue Wirkung, Randgleichung, Materiequelle oder
physikalische Anfangsregel. Ein mathematischer Rang ist keine Zählung
physikalischer oder eichreduzierter Freiheitsgrade.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25/N26-Bildüberlappung NOT_PROVED.**
