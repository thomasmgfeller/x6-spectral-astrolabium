# Ausführungsplan: dieselben Rangzeugen in kanonischer Faktordarstellung

Stand: 9. Dezember 2026, Europe/Zurich. Dieser Plan und sämtliche neuen
wissenschaftlichen Rechencodes werden vor dem ersten Faktoraufruf lokal
gehasht. Ein zweites Siegel bindet die fertige Faktordarstellung, unabhängige
Produktbelege, Codes und Eingaben vor der ersten neuen Intervallbewertung.
Dies ist interne Vorabfestlegung, keine externe oder blinde Präregistrierung.

## 1. Auftrag und unveränderliche Quellen

Dieser Lauf führt ausschliesslich den veröffentlichten Anschlussvertrag aus
PR #469 aus. Quellcommit: `199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`,
Tree: `78ba539598cfb00d87c0edd9098c2ce67dc3f4d7`.
Alle 252 Dateien von `native_sechsargument_abhaengigkeit_v0_1` werden unter
`quellen/vorstudie` bytegleich übernommen und durch `Quellen.json` gebunden.
Der Vertrag hat SHA-256
`1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81`.

Verbindliche Register:

- `Abhaengigkeitsregister.json`: `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938`.
- `Eingabenregister.json`: `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5`.
- `Zeugen_Intervallregister.json`: `0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952`.
- N25-Zeuge: `913daf17fa59293b2a7759697debbd933b466588b59b3cfc184abd00173d33fe`.
- N26-Zeuge: `e53eaaafe8ab467d3f36a385631f48d72b17063955639a81d5bbb3e520a912be`.

Die unveränderten Minorzeilen sind N25 `[14,15,16,18,12,13]` und N26
`[15,16,17,19,13,14]`; Spalten bleiben `(w7,w8,w9,w10,tau,W)`.
Die vorhandenen vollständigen Zeugen enthalten je 32 Terme und haben Grad
sechs. Ihre alten Termlisten und Hashkonventionen bleiben unverändert.
Kein neuer Minor, keine neue Box und keine neue stationäre Lösung wird gewählt.

## 2. Eindeutige kanonische Faktoren

Je Ordnung genau ein festgelegter Top-Level-Aufruf von `Poly.factor_list()`
in SymPy **1.14.0**, Grundkörper Q. Reihenfolge N25, dann N26. Python-Backend
(`SYMPY_GROUND_TYPES=python`), SymPy-Cache aus (`SYMPY_USE_CACHE=no`),
`PYTHONHASHSEED=0`. Vor jedem Aufruf wird der SymPy-Zufallszahlengenerator
mit dem festen Integer `2026120900 + N` gesetzt. Interne algebraische
Auswertungspunkte/rekursive Aufrufe des Faktorisierungsalgorithmus sind
Bestandteile dieses einen Aufrufs; sie sind keine neuen physikalischen
Archivparameterpunkte oder wissenschaftlichen Rangzeugen.

Die Variablenliste ist die lexikographisch nach Namen sortierte Vereinigung
der Variablen des jeweiligen Originalzeugen. Hier lautet sie für beide:
`[W,y10,y11,y12,y14,y4,y5,y6,y7,y8,y9]`. Keine natürliche Zahlensortierung.
Jeder neue Term hat die Form `{coefficient: rationaler String,
exponents: vollständiger Exponentenvektor}`. Die Termliste ist strikt
aufsteigend nach diesem vollständigen Vektor sortiert. Der lexikographische
Leitkoeffizient gehört zum maximalen Vektor.

Für jeden von SymPy gelieferten nichtkonstanten Faktor g werden protokolliert:
positives Nenner-kgV L, positiver Koeffizienten-ggT H von Lg und Vorzeichen s
seines lexikographischen Leitkoeffizienten. Der kanonische Faktor ist
`f=s*L*g/H`, damit `g=(s*H/L)*f`. Alle Koeffizienten von f sind ganzzahlig,
ihr positiver ggT ist eins und der Leitkoeffizient ist positiv.
Die Gesamtkonstante gamma ist die rohe rationale SymPy-Konstante mal
`product((s*H/L)^m)`. Kein Vorzeichen und keine Vielfachheit entfällt.

Rohe Faktoren und Normalisierungsschritte behalten ihre gelieferte Reihenfolge
mit **0-basiertem** `raw_factor_index`. Gleiche normalisierte Faktoren werden
zusammengefasst. Ihr Sortierschlüssel ist numerisch
`tuple((tuple(exponents), int(coefficient)) for term in terms)`.
Die aufsteigend sortierten unterschiedlichen Faktoren erhalten IDs f1,f2,...;
positive ganzzahlige Vielfachheiten bleiben gespeichert.

Das Register `Faktorisierungsregister.json` enthält gamma, rohe und kanonische
Faktoren, sämtliche Normalisierungen, alle Variablen, Quellzeugen-Hashes und
eine vollständige exakte Rückexpansion. `factor_list` liefert irreduzible
Faktoren gemäss seiner gepinnten Softwareimplementierung. Die getrennte
Produktprüfung beweist die Produktidentität, nicht für sich allein die
Irreduzibilität. Zusätzliche Faktorisierungen zur Auswahl günstiger Formen
werden nicht ausgeführt.

## 3. Festes Ressourcenbudget

Je Ordnung gelten 240 Sekunden für die Faktorisierung samt Normalisierung
und Haupt-Produktprüfung, mit POSIX-SIGALRM. Höchstens 200000 Monome dürfen
in einem expliziten Zwischenpolynom auftreten. Die vorab versiegelte
Ressourcenwache dokumentiert ihre konkrete konservative Messregel und
Abdeckung; reine Endergebniszählung ist ausdrücklich unzureichend.
Die endgültige operative Messregel überwacht die Grenzen der Python-Funktionen
in `sympy.polys`: call/return/exception, ausdrücklich **keine line-Ereignisse**.
Sie zählt konservativ die nichtnullen skalaren Blätter der aktuellen
Funktionsargumente/-lokalen Container und Rückgabewerte. An der obersten
`Poly.factor_list`-Rückkehr werden zusätzlich die aktiven Polynom-Elternframes
geprüft. Aliasse zählen je Auftreten. Eigene explizite Eingabe-, Normalisierungs-
und Produktcontainer werden zusätzlich mit `observe` geprüft. Andere
Polynom-Backends, zusätzliche Threads und zyklische Repräsentationen werden
abgelehnt. Die Blattzahl kann die Monomzahl überzählen.

Temporäre Spitzen innerhalb von Funktionskörpern, ausschliesslich auf dem
Python-Operandstack oder intern in C werden nicht global bewiesen. Daher
bleibt `formal_global_peak_proof=false`: das Budgetprotokoll ist ein
operativer Softwaremonitor und kein formaler Globalmaximalbeweis für sämtliche
Maschinenschritte. Diese Reichweite wird vor dem Lauf festgelegt und im
Ergebnis erhalten. Kein beobachteter Abbruch wird als stärkere vollständige
interne Verifikation ausgegeben. Engmaschigere Monitorprototypen wurden nur
an künstlichen Polynomen vor der ersten wissenschaftlichen Faktorisierung
untersucht und wegen ihres eigenen hohen Laufzeitaufwands verworfen. Keine
wissenschaftlichen Faktor-/Archivintervallergebnisse waren dabei vorhanden.
Zeitabbruch, Monomlimit oder fehlende vollständige Produktidentität führen
zu `NOT_CERTIFIED`, ohne Ersatzalgorithmus, numerischen Ersatz oder
Fortsetzung der betroffenen Intervallfälle.

## 4. Getrennter Produktbeleg und zweites Siegel

Die unabhängige Implementierung verwendet eigene Fraction-Polynome. Sie
liest keine fertigen Haupt-Produktzwischenstände als Rechnungseingabe und
importiert keinen Hauptrechnungscode. Sie prüft primitive Normierung,
Vorzeichen, Vielfachheiten, Sortierung und Gamma und multipliziert das
gesamte Produkt selbst. Jede Koeffizientenzelle wird gegen den alten Zeugen
verglichen. Sie führt keine eigene Faktorisierung durch.

Hauptfaktorisierung und unabhängiger Produktbeleg erhalten eigene erste
Siegel mit UTC-Zeitstempeln. Vor der ersten Faktorintervallbewertung wird
`Faktorversiegelung.json` angelegt, Rolle
`FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION`,
`new_factor_interval_evaluations_at_seal=0`. Es bindet insbesondere den Plan,
beide Produktbelege, Erstversiegelungen, sämtliche wissenschaftlichen Codes,
das Quelleninventar, beide Originalzeugen, das vollständige Eingabenregister
und die alten expandierten Intervalle. Bis dahin wurden keine neuen
stationären Faktorintervalle berechnet oder betrachtet.

## 5. Genau 32 unveränderte Fälle

Reihenfolge: N25, N26; jeweils heavy, light; jeweils m=20,...,27.
Ausschliesslich das vollständig gebundene letzte `final_state` wird benutzt.
Der kompakte Originalzustandshash wird für jeden Fall erneut gegen
`source_final_state_sha256` geprüft. N25: tau=y[24], W=w[24]. N26:
tau=y[25], W=w[25]. y7 ist ein eigener Platz. Alle ursprünglichen gehaltenen
Intervalle und die Nullgewichte w15,w17,w20,w22 bleiben unverändert.
Es werden keine pbar-Intervalle erzeugt.

Jeder kanonische Faktor wird je Fall genau einmal durch seine expandierte,
aufsteigend lexikographische Monomsumme bewertet. Rationale Brüche,
Intervallprodukte und Intervallpotenzen sind exakt. Gerade Potenzen eines
nullhaltigen Intervalls erhalten Untergrenze null. Jede Faktorvielfachheit
wird erst nach dieser einen Faktorbewertung durch die entsprechende exakte
Intervallpotenz berücksichtigt. Das Produkt beginnt mit [gamma,gamma] und
multipliziert die potenzierten Faktorintervalle in der versiegelten Reihenfolge.
Sämtliche Monomintervalle, Faktorintervalle, Potenzen, Produktzwischenstände
und Endpunkte werden gespeichert. Ein neues Endintervall je Fall, höchstens 32.

Die unabhängige Intervallimplementierung nutzt eigene Operationen und
rechnet dieselben Fälle nach. Beide Ergebnisse werden vor ihrem vollständigen
Vergleich separat erstversiegelt. Alte expandierte Endintervalle werden
ausschliesslich aus dem veröffentlichten Register übernommen. Ein rein
beschreibender Vergleich von Breiten und Mengeninklusion verändert kein
Intervall: kein Schnitt, keine neue Gruppierung, keine Teilbox, kein neuer
Parameterpunkt, keine Wurzel und keine günstige Reihenfolgenwahl.

## 6. Wissenschaftlicher Status

- Nullfreies Produktintervall: `CERTIFIED_RANK_6` für denselben Minor auf der
  gesamten Box; mit übernommener M-Regularität an ihrer zertifizierten
  stationären Lösung gilt Rang(D_q u)=Rang(C)=6.
- Genau [0,0]: `FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX`; Gesamtrang `OPEN`.
- Sonstiges nullhaltiges Intervall: Zeuge `OPEN`, Gesamtrang `OPEN`.
- Fehlende Daten, verletzte Siegel, Ressourcenabbruch oder fehlende Identität:
  `NOT_CERTIFIED`. Keine Ersatzdaten oder günstigeren Minoren.

Es werden keine sechs physikalischen Freiheitsgrade, keine retardierte
Entwicklung und keine neue physikalische Anfangsregel behauptet. Alle
vorhandenen Regularitätsbelege bleiben in ihrem bisherigen Geltungsbereich.

## 7. Reproduktion und Auslieferung

Alle Prüfer sind standardmässig/mit --check lesend. Schreibmodi verweigern
das Überschreiben vorhandener Register oder versiegelter Pakete. Ein
vollständiger Replay enthält auch sämtliche unveränderten Vorstudien; ein
zweiter läuft aus einer frisch entpackten finalen ZIP. Beide prüfen die
vollständige Dateimenge, Bytes und Änderungszeiten. Wissenschaftliche
Faktorisierungen/Fälle zählen als zwei/32; unabhängige Reproduktionen und
Replays wiederholen dieselben festgelegten Rechnungen ohne neue Auswahl.
Deterministische interne Prüfreferenz und tatsächliche beobachtete
Ausführungsnachweise werden getrennt. Keine externe Replikation oder
Beweisassistenz wird behauptet.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-
Bildüberlappung NOT_PROVED.**
