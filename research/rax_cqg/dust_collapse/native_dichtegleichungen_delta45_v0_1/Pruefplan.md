# Prüfplan: ursprüngliche Dichtegleichungen und δ45

Stand: 9. Dezember 2026, Europe/Zurich. Dieser Plan wird vor der ersten neuen wissenschaftlichen Konstruktion versiegelt. Interne Zeitstempel sind keine externe Präregistrierung.

## Auftrag und unveränderte Grundlage

Verbindlich ist der vollständig übernommene Vertrag `quellen/delta45/Anschlussvertrag.md`, SHA-256 `b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba`. Die Vorstudie wurde in PR #471 mit Mergecommit `bf51cabad93f304cd58778ef061b40206838c30c` auf main veröffentlicht. Ihre 369 Dateien bleiben unverändert; ihr Manifest hat SHA-256 `797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920`.

Die einzige neue Frage: Erzwingen die ursprünglichen Zeilen `density_w4` und `density_w5` die Gleichheit oder Ungleichheit y4=y5 auf denselben stationären Lösungen? Beide sind bereits vorhandene F-Zeilen von G=(F,Q_e/38−pbar); es werden keine Gleichungen ergänzt. Quelllabel, Koeffizienten, Normierungen, Modell, Wirkungsänderungen, gehaltene Daten, Nullgewichte und Originalslots bleiben unverändert. Eine physikalische Symmetrie oder w4=w5 wird nicht vorausgesetzt.

## Quellen- und Eingabegate

`audit_quellen/quellen_pruefen.py --check` prüft Quellenmitgliedschaft und Hashes, alle Vertragspins, die veröffentlichten Git-Blobs, die separat archivierten tatsächlichen Laufbelege der Vorstudie sowie die Ketten der 32 vollständigen final_state-Objekte. Existenz und M-Regularität werden als getrennte geerbte Zertifikate ausgewiesen. Es findet keine neue Nullstellensuche, Matrixinversion oder Polynomintervallbewertung statt. Der neue Offlineprüfer benötigt keine Netzwerkverbindung.

Die Fallfolge ist genau N25, N26; jeweils heavy, light; jeweils m=20,…,27. Für jede Ordnung werden G-Zeilen 0 und 1 gelesen und gegen beide Labelregister `density_w4`, `density_w5` geprüft. Jede Quellzeile muss genau neun Terme enthalten. Die vollständige lexikographisch geordnete aktive Variablenliste umfasst 46 beziehungsweise 48 Namen. Alle Exponentenvektoren haben diese volle Länge. Quell- und Ergebnisvariablen sind pbar-frei; keine künstlichen pbar-Intervalle werden ergänzt.

## Festgelegte Symbolik

D4 und D5 bezeichnen ausschliesslich diese Originalzeilen. Gespeichert werden die sechs vollständig expandierten Polynome D4, D5, Srho=D4+D5, Hrho=D4−D5, K und E. Verbindlich ist

    Hrho = K (y4−y5) + E,   E unabhängig von y4,
    E = Hrho|y4=y5.

Die Hauptrechnung verwendet ausschliesslich die im Vertrag definierte Monomregel. Die getrennte Fraction-Implementierung verwendet ihre eigene monische Langdivision. Sie importiert keinen Hauptrechenkern. Summe, Differenz, D4=(Srho+Hrho)/2, D5=(Srho−Hrho)/2, Produktidentität und Restsubstitution werden exakt in jeder Koeffizientenzelle geprüft. Alle sechs Polynome werden zwischen den Implementierungen vollständig verglichen.

Je Implementierung gibt es genau zwei wissenschaftliche Konstruktionen: N25 vor N26. Pro Ordnung gelten 240 Sekunden (monotone Kontrolle und Betriebssystemalarm) sowie höchstens 200000 Monome in jedem expliziten Polynom-Dictionary, geprüft nach jedem Beitrag. Dies ist keine Gesamtprozess-Speichergrenze. Eine verletzte Identität oder ein Ressourcenabbruch ergibt NOT_CERTIFIED ohne Ersatzalgorithmus. Durch variable Ausdrücke, insbesondere δ45, K, E oder den geerbten Quotienten A, wird nicht dividiert.

## Vier getrennte Siegel und tatsächliche Erstläufe

1. `Planversiegelung.json` bindet alle 369 Quellen, zusätzliche Herkunfts- und tatsächliche Ausführungsbelege, Plan, Quellengate, beide wissenschaftlichen Codes, synthetische Kontrollen, Vergleichs- und Schlussregeln, Prozessbeobachter, Laufumgebung und statische Vorabaudits. Vorher existiert kein neues Symbol- oder Intervallregister.
2. Nach den beiden tatsächlichen Symbol-Erstläufen bindet `Symbol_Erstversiegelung.json` beide getrennten Ergebnisregister und ihre realen Prozessbelege vor dem ersten Vollvergleich.
3. `Symbolversiegelung.json` bindet die geprüften Identitätsregister, ihren Vollvergleich und alle tatsächlichen Symbol-Prozessbelege vor der ersten neuen Boxbewertung.
4. `Intervall_Erstversiegelung.json` bindet beide getrennten Intervall-Erstregister samt tatsächlichen Prozessbelegen vor dem ersten Intervallvergleich.

Erstlaufdateien werden vor jeder Rechnung auf Nichtexistenz geprüft und niemals überschrieben. Die zwei Programme lesen jeweils ausschliesslich ihre eigene versiegelte Symbolausgabe. Jeder echte Erstlauf wird mit Befehl, Umgebung, UTC-Zeiten, Dauer, Exitcode, vollständigem stdout/stderr und Hashes beobachtet. Ergebnisreferenzen behaupten keine tatsächlich ausgeführten Replays.

## Genau 64 Bewertungen je Implementierung

Je Originalfall wird K und danach E genau einmal als expandierte Monomsumme bewertet. Eingabe ist ausschliesslich der ursprüngliche vollständige final_state mit seinem historischen source_final_state_sha256; Heldaten, Originalslots und die Nullgewichte w15,w17,w20,w22 bleiben erhalten. Monome folgen der aufsteigenden vollen Exponentenfolge, Variablenprodukte der gebundenen Namensfolge. Rationale gerade Potenzen nullhaltiger Intervalle besitzen Untergrenze null.

Ein Nullpolynom wird als leere Termliste gespeichert; seine Bewertung ist [0,0] mit leerer Monomspur und zählt als reguläre Bewertung. Sämtliche Potenz-, Produkt-, Monom- und Summenintervalle werden vollständig aufgezeichnet und zwischen den Programmen verglichen. Feld- und Endpunktvorkommen sind Rechenspurzähler, keine zusätzlichen wissenschaftlichen Fälle. K/E-Intervalle sind allgemeine Einschliessungen; exakte Ganzboxbilder werden nicht zusätzlich untersucht.

Es gibt keine neue gesonderte Bewertung von Srho, Hrho, δ45, A, R oder dem alten Minor. Alte A/R- und Faktorintervalle werden nur gelesen. Keine neuen Wurzeln, Parameterpunkte, Mittelpunkte, Teilboxen, Kontraktionen, Intervallschnitte, Ersatzzeilen oder alternativen Minoren sind vorgesehen. y4=y5 wird nicht in eine Zustandsbox eingesetzt. Keine zusätzliche Faktorisierung, Gröbnerbasis oder weitere Elimination.

## Unveränderliche Schlussregeln

Auf jeder ursprünglichen stationären Lösungsmenge gilt Kδ45+E=0.

| Voraussetzung | Schluss | Rangstatus |
| --- | --- | --- |
| K-Intervall nullfrei und E-Intervall genau [0,0] | δ45=0 und der feste Minor ist stationär null | OPEN |
| E-Intervall nullfrei, kein Zertifikatswiderspruch | δ45≠0 und fester Minor ungleich null | Rang C=6; unter geerbter M-Regularität Rang D_q u=6 |
| Keine dieser Voraussetzungen | UNDECIDED | OPEN |
| Quellen-/Siegel-/Budget-/Identitätsverletzung oder Existenzwiderspruch | NOT_CERTIFIED | Kein Zertifikat |

K identisch null oder K(B)=[0,0] zusammen mit nullfreiem E widerspricht geerbter Existenz. Delta-Null darf keinem geerbten nullfreien Delta oder nullfreien R widersprechen. Delta-Nichtnull darf keinem geerbten [0,0]-Delta oder geerbten nullfreien A zusammen mit R=[0,0] widersprechen. Die alten A/R-Register und deren Identität bleiben separat erhalten und werden nicht neu bewertet.

Bei einem Delta-Nullschluss folgt auf derselben stationären Menge logisch R=0 aus der alten Identität. Das ist weder ein Nullpolynom-Beweis für R noch eine neue Boxbewertung. Ein einzelner Nullminor beweist keinen vollständigen Rangabfall. Es folgt auch keine Gleichheit der Gewichte und keine physikalische Symmetrie. Geerbte Existenz, M-Regularität und generischer Rang bleiben voneinander getrennte Aussagen.

## Kodierung, Abschluss und Auslieferung

Neue Ergebnis-JSONs: UTF-8, ensure_ascii=False, sort_keys=True, indent=2, genau ein abschliessender Zeilenumbruch. Rationale Zahlen: gekürzte Fraction-Zeichenketten; nichtnegative vollständige Exponentenvektoren, keine Nullkoeffizienten, leere Listen für Nullpolynome. Zustands-Objekthashes: sort_keys=True, ensure_ascii=False, separators=(',',':'), UTF-8 ohne Zeilenumbruch.

Nach Ergebnissen und Audits entstehen der selbständige HTML-Bericht, die deterministische Prüfreferenz, das vollständige SHA-256-Manifest und ein reproduzierbares ZIP. Danach werden genau zwei tatsächliche lesende Gesamtreplays beobachtet, Original und frisch entpacktes finales ZIP. Beide wiederholen dieselbe Auswahl einschliesslich der unveränderten Vorstudien. Mitgliedschaft, Bytes, Änderungszeiten und Modi werden vorher/nachher verglichen. Die tatsächlichen Beobachterrecords werden ausserhalb des getesteten Pakets gespeichert, um Selbstreferenz zu vermeiden.

P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung NOT_PROVED.
