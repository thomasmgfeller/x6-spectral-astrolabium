# Anschlussvertrag: δ45 auf derselben stationären Lösungsmenge

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Dieser Vertrag beschreibt ausschliesslich einen nächsten Auftrag. Die hier
definierten Zeilenkombinationen, Restidentitäten und ihre Intervallbewertungen
sind im vorliegenden Faktorzeugen-Paket nicht ausgeführt. Dessen zwei
Faktorisierungen und 32 Zeugenbewertungen sind abgeschlossen und bleiben
unverändert archiviert.

## 1. Ausgangsbefund, feste Quellen und einzige Frage

Für dieselben Originalminoren ist exakt bewiesen:

\[
D_N=\gamma_N(y_{12}-y_9)(y_{11}-y_8)(y_6-y_7)
                 (y_4-y_5)(y_{10}-y_{14})W,
\qquad
\gamma_{25}=-331776,\quad\gamma_{26}=-1048576.
\]

Alle 32 neuen Produktintervalle enthalten null und sind nicht genau [0,0].
Die sechs linearen Faktoren haben paarweise disjunkte Koordinatensupports;
deshalb sind die neuen Intervalle der exakte Wertebereich auf der jeweiligen
vollständigen Rechteckbox. In jedem Fall ist einzig y4−y5 nullhaltig, während
die übrigen fünf Faktoren auf der ganzen Box nullfrei sind. Somit gilt dort
punktweise D_N=0 genau dann, wenn δ45:=y4−y5=0.

Eine neue algebraisch identische Darstellung desselben Minors auf derselben
ganzen Box kann keinen nullfreien Bereich liefern. Offen bleibt, welchen
Teil dieses Bereichs die bereits zertifizierten stationären Lösungen
tatsächlich annehmen. Die einzige neue Frage lautet daher:

> Erzwingen zwei vorab festgelegte ursprüngliche stationäre Gleichungen
> δ45=0 oder δ45≠0 an den bereits zertifizierten Lösungen derselben 32 Fälle?

Verbindlich sind folgende vorhandene Dateien, jeweils relativ zu diesem
Faktorzeugen-Paket:

| Quelle | SHA-256 |
| --- | --- |
| `quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json` | `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881` |
| `quellen/vorstudie/Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |
| `quellen/vorstudie/Abhaengigkeitsregister.json` | `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938` |
| `Faktorisierungsregister.json` | `de1c6d06d315f4da40a1c7ac035cd530096261c31ed0a604d2fb6257356e491a` |
| `audit_unabhaengig/Produktregister.json` | `a277ed0391c74af1008c361623bf9fa5cc7238847b7fa9e2a2b1576ed5d9b5be` |
| `Faktor_Intervallregister.json` | `c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6` |
| `audit_theorie/Theorieregister.json` | `70442b8ef05e26c289b97673ccfd3c86dc91bd2e7ea051d4e8b452199c433866` |

Das vollständige Paketmanifest, alle übernommenen Quellhashes und die
Hashkonventionen der ursprünglichen Register werden vor dem nächsten Lauf
gebunden. Das Originalmodell, seine sechs deklarierten Kerneländerungen,
gehaltenen Daten, Nullgewichte, Slotabbildungen und Residuenreihenfolgen
bleiben erhalten. Ein neues Veröffentlichungskennzeichen darf nur die
Herkunft dokumentieren und keine der hier gepinnten Inhalte ersetzen.

## 2. Feste Gleichungswahl ohne vorausgesetzte Modellsymmetrie

Aus dem unveränderten ursprünglichen G werden genau die beiden Zeilen mit
den Labels `flow_y4` und `flow_y5` gelesen. Sie gehören zum ursprünglichen
F-Block in G=(F,Q_e/38−pbar), F=LQ_z. Ihre vorhandenen rationalen
Koeffizienten, Vorzeichen und Normierungen bleiben unverändert.

| Ordnung | G-Zeilenindex für flow_y4 | G-Zeilenindex für flow_y5 |
| --- | ---: | ---: |
| N25 | 12 | 13 |
| N26 | 13 | 14 |

Die Indizes sind nullbasiert und zusätzlich gegen die Quelllabels zu prüfen.
Bezeichne diese beiden Polynome mit F4 und F5; die Ziffer bezeichnet hier
das Quelllabel, keine neue Residuenreihenfolge. Festgelegt sind allein

\[
S_N:=F4_N+F5_N,\qquad H_N:=F4_N-F5_N.
\]

Dies sind die symmetrische und antisymmetrische Kombination dieser beiden
Gleichungszeilen. Eine Austausch-Symmetrie des gesamten Modells oder seiner
Randdaten wird dabei nicht vorausgesetzt. Es wird weder y4=y5 eingesetzt
noch eine neue Gleichung an das Modell angehängt. Für eine stationäre
Lösung gilt bereits S_N=H_N=0. Umgekehrt sind die zwei ursprünglichen
Gleichungen durch F4_N=(S_N+H_N)/2 und F5_N=(S_N−H_N)/2 genau erhalten.

Beide Quellzeilen und alle abgeleiteten Polynome müssen frei von pbar sein.
Ein abweichender Quellbefund beendet diesen Anschluss als `NOT_CERTIFIED`;
es werden keine pbar-Intervalle ergänzt. Die Variablennamen werden in ihrer
vollständigen aktiven Quellmenge lexikographisch geordnet, und jede
gespeicherte Monomliste verwendet vollständige Exponentenvektoren.

## 3. Genau eine vorbestimmte Restidentität je Ordnung

Für N25 und danach N26 wird H_N im Variablenplatz y4 durch das monische
Polynom δ45=y4−y5 dividiert, über dem Polynomring mit allen übrigen
unveränderten Quellvariablen und rationalen Koeffizienten. Eindeutig entstehen

\[
\boxed{H_N=A_N\,\delta_{45}+R_N},\qquad
R_N\text{ unabhängig von }y_4,\qquad
R_N=H_N\big|_{y_4=y_5}.
\]

Die letzte Substitution definiert ausschliesslich den algebraischen Rest.
Sie behauptet keine Identität δ45=0 auf der stationären Lösungsmenge und
ändert keine der Zustandsboxen.

Für die Hauptkonstruktion ist die expandierte Monomregel vorab festgelegt.
Ein Term c·m·y4^e von H_N, dessen m kein y4 enthält, trägt c·m·y5^e zu R_N
bei. Für e>0 trägt er

\[
c\,m\sum_{k=0}^{e-1} y_4^{e-1-k}y_5^k
\]

zu A_N bei; bei e=0 ist sein Beitrag zu A_N null. Gleiche Monome werden
mit exakten rationalen Koeffizienten addiert. Es gibt keine Suche unter
alternativen Divisionen, Gleichungszeilen, Variablenfolgen oder Darstellungen.
S_N bleibt ein dokumentierter algebraischer Herkunftsbeleg und wird nicht
zusätzlich auf Boxen bewertet.

Eine unabhängige Implementierung prüft jede Koeffizientenzelle von
S_N=F4_N+F5_N, H_N=F4_N−F5_N, den beiden Rückidentitäten für F4_N/F5_N und
H_N=A_N·(y4−y5)+R_N. Sie prüft ausserdem die y4-Freiheit von R_N und die
symbolische Restsubstitution. Vollständige Quell-, S-, H-, A- und
R-Termlisten werden gespeichert; ein verschwindender Rest darf nicht durch
Weglassen der Identitätsprüfung behauptet werden.

Eine Division durch δ45, A_N, einen Quellkoeffizienten mit Variablenabhängigkeit
oder einen anderen möglicherweise verschwindenden Ausdruck ist verboten.
Die monische Polynomdivision erzeugt ausschliesslich rationale
Zahlkoeffizienten. Es erfolgen keine weitere Faktorisierung, keine
Gröbnerbasis, keine Elimination anderer Variablen, keine neue Minorenwahl und
keine variable Normierung.

Vor der ersten symbolischen Konstruktion sind Plan, Quellliste, Codes,
kanonische Serialisierung und Softwareumgebung zu versiegeln. Das Budget
beträgt zwei symbolische Konstruktionen, höchstens 240 Sekunden je Ordnung
und höchstens 200000 Monome in einem expliziten Zwischenpolynom. Die
vorgesehene sparse rationale Arithmetik zählt jeden erzeugten
Ergebnis-Dictionary-Zwischenstand nach jedem Monombeitrag. Ein Abbruch oder
eine verletzte Identität ergibt `NOT_CERTIFIED`, ohne Ersatzalgorithmus.
Die vollständigen Identitäten und ihre getrennten Gegenprüfungen werden
vor jeder neuen Boxbewertung erneut versiegelt.

## 4. Feste Bewertung auf genau denselben 32 Boxen

Erst der neue Auftrag darf A_N und R_N bewerten. Die Fallfolge bleibt N25,
N26; jeweils heavy, light; jeweils m=20,...,27. Verwendet wird ausschliesslich
das bereits archivierte vollständige `final_state`, gebunden durch den
jeweiligen ursprünglichen `source_final_state_sha256`.

Je Fall wird A_N und danach R_N genau einmal als vollständige expandierte
Monomsumme bewertet: exakte rationale Intervallpotenzen, Variablenprodukte
in der vorab gebundenen Reihenfolge und aufsteigende lexikographische
Monomsumme. Eine gerade Potenz eines nullhaltigen Intervalls erhält
Untergrenze null. Ein identisch nulles Polynom erhält [0,0]; auch dieser
Fall wird als einer der beiden vorgesehenen Datensätze geführt.

Damit entstehen höchstens 64 neue Polynomintervallbewertungen der
Hauptimplementierung und dieselben höchstens 64 Bewertungen der getrennten
Gegenimplementierung. Eine gesonderte Bewertung von S_N, H_N, δ45, dem
Zeugen oder einem umgruppierten Teilprodukt ist nicht vorgesehen. Das
bereits versiegelte δ45-Intervall und die fünf anderen Faktorintervalle
werden nur unverändert gelesen. Alle Monom-, Summen- und Endintervalle
werden mit exakten rationalen Endpunkten gespeichert und vollständig
verglichen.

Die beiden Implementierungen dürfen keine neuen Teilboxen,
Kontraktionsschritte, stationären Wurzeln, Parameterpunkte, numerischen
Skalen, Mittelpunkte, Intervallschnitte oder veränderten Nullgewichte
verwenden. Insbesondere wird die Gleichheit y4=y5 nicht vorweg in eine
Box eingesetzt und keine Gleichung zur nachträglichen Verengung eines
Zustandsintervalls benutzt. Ein formales δ45-Ergebnis ist ein logischer
Schluss auf der bestehenden stationären Lösungsmenge.

## 5. Vorab festgelegte Schlussregeln

Sei Σ_c die Menge der zum unveränderten Archivfall c gehörenden stationären
Lösungen innerhalb seiner vollständigen Box B_c. Gemeint sind die
ursprünglichen Lösungen mit ihren gehaltenen Daten; eine Erweiterung oder
Neudefinition der stationären Gleichungen ist ausgeschlossen. Auf Σ_c gilt
H_N=0 und damit

\[
A_N(x)\,\delta_{45}(x)+R_N(x)=0.
\]

| Geprüfte Voraussetzung | Gültiger Schluss auf Σ_c | Rangstatus |
| --- | --- | --- |
| A_N(B_c) nullfrei und R_N(B_c) genau [0,0] | δ45=0 und damit dieser feste Minor gleich null | `OPEN` |
| R_N(B_c) nullfrei, ohne Widerspruch zur übernommenen Stationarität | δ45≠0 und damit derselbe feste Minor ungleich null | Rang(C)=6; bei übernommener M-Regularität auch Rang(D_q u)=6 |
| Keine dieser Bedingungen erfüllt | Keine Entscheidung über δ45 aus diesem Test | `OPEN` |
| Quell-/Siegelverletzung, Ressourcenabbruch, fehlende Identität oder Widerspruch zur übernommenen Zertifikatslage | Kein zertifizierter wissenschaftlicher Schluss | `NOT_CERTIFIED` |

Die zweite Regel benötigt keine Division durch A_N: Wenn δ45 an einer
stationären Lösung null wäre, müsste dort R_N null sein, im Widerspruch zum
nullfreien Restintervall. Ein A_N-Intervall, das null enthält, genügt für
sich weder zum Beweis A_N=0 noch zum Beweis δ45=0. H_N=A_N=R_N=0 als
Polynomidentität wäre eine informationslose Differenzgleichung für δ45.

Erzwingen die neuen Identitäten und Intervalle wider Erwarten den Ausschluss
aller nach den übernommenen Quellen vorhandenen stationären Lösungen, ist
das ein Integrations- oder Zertifikatswiderspruch. Insbesondere dürfen
A_N≡0 und ein nullfreies R_N(B_c) bei übernommener Existenz nicht als
physikalischer Befund oder als Rangzertifikat ausgegeben werden.

Der Nullschluss betrifft gegebenenfalls die stationäre Lösungsmenge, nicht
den ganzen Rechteckbereich. Auch δ45=0 auf Σ_c beweist keinen
Gesamtrangabfall: Ein anderer 6×6-Minor könnte weiterhin ungleich null sein.
Dieser Vertrag autorisiert weder dessen Auswahl noch eine vollständige
Rangabfallrechnung. Die bisherige generische Rangsechs-Aussage bleibt als
eigener Befund erhalten.

## 6. Nachweise und unveränderte physikalische Grenze

Vorgesehen sind vollständige Quellen, getrennte Haupt- und Gegenarithmetik,
ein gesonderter Theorieaudit, unveränderliche Erstlaufbelege und zwei
tatsächliche lesende Replays des abgeschlossenen neuen Pakets. Replays
wiederholen dieselben vorgeschriebenen Identitäten und Fälle; sie schaffen
keine wissenschaftliche Neuauswahl. Wissenschaftlicher Befund und
Ausführungsstatus werden getrennt ausgewiesen.

Der Auftrag liefert gegebenenfalls eine mathematische Aussage über δ45
an bereits zertifizierten stationären Lösungen. Er ändert weder die Wirkung
noch die physikalische Anfangspräparation und zählt keine physikalischen
oder eichreduzierten Freiheitsgrade. Neue Randgleichungen Q_q=0,
Materiequellen oder Dynamikregeln gehören nicht dazu.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung NOT_PROVED.**
