# Unabhängige Steuerungsprüfung

## Gegenstand und Status

Der skalare Kontrollversuch verwendet `A phi = j` mit Diagonale −1 und
4D-Schichtkoeffizienten `(1, −9, 16, −8)` auf den archivierten Ordnungen.
`audit_steuerung.py` konstruiert diesen Operator unabhängig aus den
Intervallkardinalitäten und prüft seine Inverse mit exakter ganzzahliger
Arithmetik. Es importiert keinen anderen Löser des neuen Versuchs.

Die Rechnung ist eine Quellenantwort auf festgehaltenen Ordnungen.
Die Staubwerte im Archiv werden ausschließlich zur Prüfung positiver
Materialmarken benutzt. Eine gemeinsame Staub-/Feld-/Geometriedynamik
wird damit nicht gelöst. P3 bleibt **HOLD**.

## 1. Kleines exaktes Ausschlusszertifikat für die gemeinsamen Zielwerte

Für jeden der Hintergründe N23, N25 und N26 unterscheiden sich die
retardierten Empfängerzeilen bei den Anheftungen an 11 bzw. 13 exakt um

\[
  a-b=-25e_6+e_{11}-e_{13}.
\]

Die beiden Anheftungen lassen den Operator und die Daten auf ihrer
gemeinsamen Vergangenheit unverändert. Bei identischen Quellen dort folgt
deshalb aus den beiden Empfängergleichungen

\[
  \phi_{r_{11}}-\phi_{r_{13}}
  =-25\phi_6+\phi_{11}-\phi_{13}-j_{r_{11}}+j_{r_{13}}.
\]

Der strenge Zielvertrag verlangt `phi6=phi11=phi13=1`, passive Empfänger
`j_r11=j_r13=0` und an beiden Empfängern den Zielwert 1. Die linke Seite
müsste null sein, die rechte Seite ist zwingend −25. Der Vertrag ist daher
**exakt unlösbar**. Weitere Feldstützungsbedingungen werden für diesen
Ausschluss nicht benötigt.

Dieses Zertifikat beschränkt sich nicht auf die bisherigen 18 Quellen.
Auch beliebig viele zusätzliche, identisch angesteuerte Quellen in der
gemeinsamen Vergangenheit ändern die Identität nicht. Eine Lösung muss
mindestens einen Bestandteil des Ziel- oder Dynamikvertrags ändern.
Ein nur an den jeweiligen Empfänger angepasster Quellenvektor erfüllt den
Vertrag eines gemeinsamen früheren Befehls nicht.

Der im Prüfvertrag ordinal vorgeschaltete Präfix mit festgehaltenen
Nullfeldern ändert diesen Beweis nicht; die angegebenen induzierten
Ordnungen bleiben erhalten. Der unabhängige Audit
beweist diese Struktur und zählt selbst keine 32 Präfixe auf; deren
ausgeführte Aufzählung gehört zum Hauptlauf.

Ein zusätzlicher unabhängiger Gauß-Jordan-Lauf bestätigt die Zielerreichbarkeit:

| Vertrag | Ergebnis mit den 18 alten Quellen |
| --- | --- |
| Jede der sechs Geometrien einzeln, alle sieben Ziele | lösbar; Rang 7 |
| Alle sechs Geometrien gemeinsam, alle sieben Ziele | unlösbar; Rang 7, augmentierter Rang 8 |
| Alle sechs gemeinsam, ausschließlich das Ziel `phi_v11=1` entfernt | lösbar; Rang 7, elf freie Quellenparameter |

Die letzte Zeile ist eine ausdrücklich geänderte Kontrollaufgabe. Sie
erzwingt dann `phi_v11=26` und erfüllt die übrigen sechs Ziele unverändert.
Der Audit speichert einen exakt überprüften gemeinsamen Quellenvektor.
Es wurden keine Vorzeichen- oder Amplitudenbegrenzungen der skalaren Quelle
verlangt; dieser algebraische Zeuge ist keine Aussage über physikalisch
realisierbare Stellleistungen und keine optimierte Quelle.

## 2. Spätere materielle Stellstellen erreichen die vorhandenen Empfänger nicht

| Hintergrund | Neue archivierte Materiestellen | Zusätzlicher skalarer Empfänger | Ergebnis |
| --- | --- | --- | --- |
| N23 | keine | 25 | keine späte Materiestelle vorhanden |
| N25 | 23, 24 | 27 | beide zum Empfänger unvergleichbar |
| N26 | 23, 24, 25 | 28 | alle zum Empfänger unvergleichbar |

Dies gilt für beide Anheftungen 11 und 13. Sämtliche neuen Materiestellen
haben in allen 32 zugehörigen archivierten Fortsetzungszuständen strikt
positive untere Schranken ihrer Gewichtsintervalle. Trotzdem gilt

\[
  (A^{-1})_{r,s}=0
\]

für jede dieser Stellen `s` und jeden vorhandenen zusätzlichen Empfänger
`r`. Der Audit prüft zehn unterschiedliche Geometrie-/Quellen-/Empfänger-
Einträge beziehungsweise 160 Einträge unter Mitführung aller Material-
Zustände exakt. Die Nullantwort folgt bereits aus der kausalen Unterstützung.

Eine größere Quellenamplitude an diesen Stellen hilft nicht. Soll eine
spätere materielle Quelle einen Empfänger steuern, benötigt man einen
Empfänger in ihrer kausalen Zukunft und einen entsprechend neu festgelegten
Versuchsvertrag.

Die beiden zusätzlich eingefügten skalaren Hilfsereignisse `n` und `n+1`
liegen vor dem Empfänger. Für sie enthält der Staubzustandsdatensatz jedoch
keine Materialgewichte oder Staubuhren. Ihr Status lautet
**fehlender Materialrecord**, nicht `w=0` und auch nicht materiell zugelassen.
Eine dort angesetzte Quelle wäre zunächst neue skalare Kontrollausrüstung.

Die 18 alten Quellenstellen haben demgegenüber in **allen 34 archivierten
Zuständen** strikt positive untere Schranken ihrer Materialgewichte.
Dies bestätigt ihren Materialmarker im vorhandenen Datensatz. Eine konkrete
Kopplung ihrer skalaren Quellenstärke an eine Staubwirkung folgt daraus nicht.

## 3. Alte Befehle dürfen keine versteckte Fortsetzungsinformation enthalten

Ein gemeinsamer früher Befehl darf von einem im Vorfeld verfügbaren Record
abhängen, muss aber auf identischer markierter Vergangenheit identisch sein.
Die spätere Anheftung 11/13 oder die Endtypbezeichnung N23/N25/N26 darf nicht
als Argument in die alten Quellenwerte eingehen.

Besonders zu beachten: Die numerischen Gewichte des stationären Archivs
sind keine gemeinsame retardiert fortgesetzte Materievergangenheit. Bei
jedem der 32 Fortsetzungszustände sind bereits die alten Gewichtsintervalle
an `4,5,6,16,18,19,21` von den entsprechenden N23-Intervallen derselben
Massenklasse disjunkt. Die positive/verschwindende Materialmarkierung auf
den alten Stellen bleibt dagegen gleich.

Deshalb darf dieser Kontrollversuch die gemeinsame positive Materialstütze
als Metadatum verwenden. Eine Steuerung, die stattdessen die fortsetzungs-
spezifischen alten Dichtewerte aus dem stationären Archiv übernimmt, hätte
andere frühere Präparationen oder versteckte spätere Information eingeführt.
Der Audit verwendet diese Werte für keine Quellenbefehle.

## 4. Separater Negativtest für eine künftige Wachstumsrückkopplung

Ausgehend von transitiver Perkolation mit `p=1/2` wird eine Geburt mit
`m` maximalen Vorgängern mit `z^m` gewichtet und bei jedem Elternposet
normiert. Diese Regel ist positiv, intrinsisch und vergangenheitsabhängig.
Trotzdem ergeben zwei natürliche Geburtsfolgen desselben Endposets
`a≺b` und isoliertes `c` bei `z=2` die ungleichen Gewichte

\[
 P(a,b,c)=2/21,\qquad P(a,c,b)=2/27.
\]

Die unveränderte Kontrolle `z=1` ergibt beidseits `1/8`. Damit prüft der
Audit ein konkretes Gegenbeispiel gegen die Annahme, positive kausale
Wirkungsgewichtung und Normierung garantierten schon diskrete allgemeine
Kovarianz. Die neue Quellenrechnung moduliert deshalb keine Geburtsgewichte.

Grundlage der Basismodell-Formel: Rideout und Sorkin,
*A Classical Sequential Growth Dynamics for Causal Sets*,
Phys. Rev. D 61 (2000) 024002,
[arXiv:gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062).
Das obige Gegenbeispiel ist eine eigenständige exakte Herleitung.

## Reproduktion

```bash
python audit_steuerung.py --write Steuerungspruefung.json
```

`PASS` bei der Audit-Ausführung bedeutet, dass die behaupteten Inversen,
Identitäten und negativen Kontrollen bestätigt wurden. Der strenge
gemeinsame Zielvertrag selbst hat den Status **FAIL_BY_EXACT_IDENTITY**.
