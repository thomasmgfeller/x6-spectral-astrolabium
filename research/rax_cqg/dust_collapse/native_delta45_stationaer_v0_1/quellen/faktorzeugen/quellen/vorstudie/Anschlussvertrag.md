# Anschlussvertrag: dieselben Rangzeugen in fester Faktordarstellung

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Der Sechsargument-Test ist ausgeführt: N25 und N26 haben generisch Rang sechs,
doch alle 32 expandierten Zeugenintervalle enthalten null. Der folgende Auftrag
ist ein neuer Test einer algebraisch identischen Darstellung derselben zwei
Zeugen. Seine Faktorisierung und Intervallauswertung wurden nicht ausgeführt.
Die heutige Bilanz bleibt unverändert archiviert.

## 1. Quellen und einzige wissenschaftliche Frage

Verbindlich sind die vollständigen Termlisten in `Abhaengigkeitsregister.json`,
SHA-256 `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938`.
Die einzelnen Zeugen haben SHA-256:

- N25: `913daf17fa59293b2a7759697debbd933b466588b59b3cfc184abd00173d33fe`.
- N26: `e53eaaafe8ab467d3f36a385631f48d72b17063955639a81d5bbb3e520a912be`.

Hashkonvention: JSON ensure_ascii=False, sort_keys=True, indent=2, genau ein
Schlussnewline, UTF-8. Die ursprünglichen Zeilenfolgen bleiben N25
[14,15,16,18,12,13], N26 [15,16,17,19,13,14]; Spalten sind unverändert
(w7,w8,w9,w10,tau,W). Kein Faktor oder Vorzeichen darf entfernt werden.

Das vollständige `Eingabenregister.json` hat SHA-256
`7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5`.
Die bisherigen Ergebnisse in `Zeugen_Intervallregister.json` haben SHA-256
`0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952`.

Die einzige Frage lautet: Liefert eine vorab festgelegte kanonische
Faktordarstellung für denselben Minor auf denselben archivierten Boxen einen
anderen zertifizierten Zeugenbefund? Engere oder nullfreie Intervalle werden
nicht vorausgesetzt. Die alten expandierten Intervalle bleiben separat.

## 2. Genau zwei exakte Faktorisierungen und Vorabversiegelung

Vor der Rechnung werden Ausführungsplan und Codeversionen lokal gehasht.
Je Ordnung erfolgt eine Faktorisierung über Q mit SymPy 1.14.0. Variablen
werden nach ihrem Namen lexikographisch geordnet. Führende Koeffizienten
verwenden lexikographische Monomordnung auf dem vollständigen Exponentenvektor.

Jeder irreduzible nichtkonstante Faktor wird zu einem primitiven ganzzahligen
Polynom normalisiert: Nenner mittels kleinstem gemeinsamem Vielfachen
beseitigen, positiven grössten gemeinsamen Teiler der Koeffizienten
herausziehen und den führenden Koeffizienten positiv wählen. Alle Faktoren
dieser Normalisierung gehen mit ihren Vielfachheiten in eine einzige rationale
Gesamtkonstante gamma≠0 ein. Gleiche Faktoren werden zusammengefasst.
Faktoren werden nach ihren kanonischen expandierten Koeffizientenlisten
sortiert; positive ganzzahlige Vielfachheiten und Normalisierungsschritte
werden vollständig gespeichert.

```text
D_N = gamma_N * product_k f_Nk^m_Nk
```

Eine unabhängige Implementierung prüft das vollständige Produkt durch exakte
Expansion gegen jede Koeffizientenzelle des alten Zeugen. Keine stationäre
Einsetzung und kein Streichen von Faktoren. Die Irreduzibilität fixiert die
Darstellungsregel; die exakte Produktidentität begründet die Einschliessung.

Budget: zwei Faktorisierungen, jeweils höchstens 240 Sekunden und 200000
Monome in einem expliziten Zwischenpolynom. Ein Abbruch oder eine fehlende
Produktidentität bleibt `NOT_CERTIFIED`; kein Ersatzalgorithmus oder
numerischer Ersatzversuch. Die vollständigen Faktorisierungen, Produktbelege,
Codes und Eingaben werden vor jeder neuen Faktorbewertung versiegelt.
Dies ist interne Vorabfestlegung, keine externe oder blinde Präregistrierung.

## 3. Genau 32 Bewertungen auf unveränderten Zustandsboxen

Fallreihenfolge: N25, N26; jeweils heavy, light; jeweils m=20,...,27. Verwendet
wird ausschliesslich das gebundene `final_state`. Seine vollständigen Hashes
müssen erneut gegen die ursprünglichen `source_final_state_sha256` geprüft
werden. N25 nutzt tau=y[24], W=w[24]; N26 tau=y[25], W=w[25]. y7 bleibt ein
eigener Platz. Alle gehaltenen Intervalle und Nullgewichte bleiben erhalten;
es wird kein pbar-Intervall konstruiert.

Jeder Faktor wird pro Fall genau einmal als expandierte kanonische Monomsumme
bewertet: exakte rationale Intervallpotenzen und Produkte, aufsteigend
lexikographische Monomsumme. Gerade Potenzen nullhaltiger Intervalle haben
Untergrenze null. Vielfachheiten werden mit exakten Intervallpotenzen
berücksichtigt. Danach wird gamma mit den Faktorintervallen in der vorher
fixierten Reihenfolge multipliziert: genau ein neues Zeugenintervall je
Fall, insgesamt höchstens 32. Alle Faktorintervalle, Potenzen,
Produktzwischenstände und Endpunkte werden als rationale Brüche gespeichert.

Die Zahl der Faktorbewertungen wird durch die vorher versiegelten beiden
Faktorisierungen bestimmt. Keine nachträgliche Umgruppierung, Faktorisierung
einzelner Teilterme, günstige Reihenfolgenwahl oder Intervallschnittbildung
zur Verbesserung des Ergebnisses. Keine neuen Teilboxen, Kontraktionen,
Wurzeln, Parameterpunkte, Antwortblöcke, numerischen Skalen oder verbreiterten
einelementigen Parameterdomänen. Unabhängige Reproduktionen wiederholen
dieselben wissenschaftlichen Fälle und schaffen keine neue Auswahl.

## 4. Zeugenbefund und Gesamtrang strikt unterscheiden

- Produktintervall nullfrei: derselbe Minor ist auf der ganzen Box ungleich
  null. Mit oberer Ranggrenze sechs und übernommener M-Regularität folgt
  stationär Rang(D_q u)=Rang(C)=6.
- Produktintervall exakt [0,0]: der feste Minor verschwindet auf der ganzen
  Box. Zeugenstatus `FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX`; Gesamtrang
  weiterhin `OPEN`, da ein anderer Minor ungleich null sein könnte.
- Sonstiges nullhaltiges Intervall: `OPEN`; kein Rangabfall und keine
  bestimmte Ursache der Unentschiedenheit bewiesen.
- Fehlende Daten, verletzte Siegel, Ressourcenabbruch oder fehlende
  Produktidentität: `NOT_CERTIFIED`, keine Ersatzdaten.

Auch ein exakt verschwindender Zeuge erlaubt keinen Wechsel zu anderen
Zeilen, Spalten oder Minoren in diesem Auftrag. Ein solcher Schritt hätte
einen eigenen späteren wissenschaftlichen Vertrag. Es wird keine Behauptung
über sechs physikalische Freiheitsgrade, einen retardierten Transfer oder
die Unmöglichkeit einer künftigen physikalischen Anfangsregel abgeleitet.
Neue Randgleichungen wie Q_q=0 gehören nicht in diesen Anschluss.

Vorgesehen sind wieder vollständige Quellen, getrennte Haupt-/Gegenrechnung,
Theorieaudit, lesende Prüfer und zwei getrennte tatsächliche Replays.
Wissenschaftlicher Status und Ausführungsstatus bleiben getrennt.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung NOT_PROVED.**
