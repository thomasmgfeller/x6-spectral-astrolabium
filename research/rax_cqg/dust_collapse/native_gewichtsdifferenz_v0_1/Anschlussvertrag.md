# Anschlussvertrag: feste Faktoren der aktuellen 48-Term-Zeugen

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 10. Dezember 2026,
Europe/Zurich. Alle Pfade beziehen sich auf die Wurzel des
Gewichtsdifferenzpakets, auch wenn eine Arbeitskopie dieses Texts
unter `audit_theorie/` liegt.

Dieser Vertrag wird nach dem abgeschlossenen Fluss-/Gewichtstest
festgelegt. In diesem Test wurden keine der hier definierten neuen
Faktorzerlegungen, Rückexpansionen oder Faktorintervalle berechnet.
Vorbereitend wurden nur vorhandene Quellen, Zeugenreferenzen,
Variablennamen, Zeilenpositionen und Dateihashes gelesen.

## 1. Frage und Entscheidung für diesen Anschluss

Der abgeschlossene Gewichtstest beweist w4=w5 in allen 32
unveränderten stationären Archivfällen. Zusammen mit dem geerbten
y4=y5 liegen damit zwei stationäre Relationen vor. Der genaue
C-Rang bleibt in allen Fällen offen.

Die ursprünglichen C-Zellen enthalten weder w4 noch w5. Ein erneuter
Ranglauf, der lediglich zusätzlich w4=w5 einsetzt, würde daher keine
neue Matrix prüfen. Dieser Vertrag untersucht stattdessen:

> Welche Faktoren tragen die noch nullhaltigen Intervallbewertungen
> der beiden bereits festgelegten aktuellen 48-Term-Zeugen?

Es werden genau diese beiden Zeugen untersucht. Kein anderer Minor,
keine andere Zeilenfolge und keine günstigere Box werden gewählt.
Die neue Gewichtsgleichheit dient der dokumentierten Ausgangslage;
sie wird nicht als zusätzliche Veränderung von C oder der
Archivboxen ausgegeben.

## 2. Gebundene Quellen

| Quelle | SHA-256 |
| --- | --- |
| `Symbolregister.json` | `7324c414ac8c7bf3c72d7912d3131b600d167536e10008dcb2e0462a498c42dd` |
| `audit_unabhaengig/Symbolregister.json` | `0596306c806e371aa564ae4976b6a1561075d5d7c9a3f4b51b5c1b2dddfb3eab` |
| `Symbolvergleich.json` | `d86da95f0000b46be04734365605c5c9d60ea3e42e4fa04441921e9c6bc6286e` |
| `Intervallregister.json` | `198fb34ce1374a885df129cc0b11ce5108e6f9e6c2efcebe3cea27f025d09943` |
| `audit_unabhaengig/Intervallregister.json` | `0229a7f957579818a421880c9de0f8454119d5f1bc50baaf43e5e0ba8b353ff9` |
| `Integrationsregister.json` | `9ba45b422832c604fb82f73408353ecfe87024983dd8cc386a19b57ddf46191d` |
| `audit_theorie/VORAB_AUDIT.json` | `aec35ca1b6d4c78bddf31ca0b1f6ad991b1a10a433d9c450fe9ec92672ea94b4` |
| `quellen/c_rang/Symbolregister.json` | `d01da7ddec269038688391fa3ee870457fbbaaf9d35b5edafbcadf1b54764c99` |
| `quellen/c_rang/audit_unabhaengig/Symbolregister.json` | `299f51bf33e6a907055c7f3de8c87f65fcd93f95ff3dcb494b9cc7de103d3976` |
| `quellen/c_rang/Symbolvergleich.json` | `49b53fb8090162a412bf4579e02dd3ace2f7127031b6c4d37db373eb392fd2c4` |
| `quellen/c_rang/Intervallregister.json` | `2f8e5124ecf5c3c0651acf54a1766af68fbc8a0688e62cc4954141f0ff66d47c` |
| `quellen/c_rang/Integrationsregister.json` | `69a4fef3228e48719d584ab3a4c487b6e14b6fd6c48d0e2e6e37209de74aba97` |
| `quellen/c_rang/SHA256SUMS` | `6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a` |
| `quellen/c_rang/quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |

Vor der nächsten Ausführung werden ausserdem das endgültige
Manifest des Gewichtsdifferenzpakets, alle übernommenen Quelldateien
und dessen tatsächliche Finalreplay-Belege gebunden. Geerbte
stationäre Existenz, M-Regularität, y4=y5 und w4=w5 müssen denselben
Originalzustandshashes zugeordnet bleiben. Historische Quellregister
und ihre damaligen Statusfelder bleiben unverändert.

## 3. Genau zwei festgelegte Polynomgegenstände

Quelle ist jeweils `quellen/c_rang/Symbolregister.json`. Pro Familie
wird ausschliesslich

    families.N25/N26.polynomial_table[
        families.N25/N26.witness.polynomial_ref
    ]

als vorhandener Zeuge D_N gelesen. Die entsprechende Quelle der
unabhängigen alten Implementierung muss denselben vollständigen
Familieninhalt und Zeugen besitzen. Die Polynomtabellenreferenzen
lauten:

| Ordnung | Polynomreferenz | Originalzeilen in Auswahlfolge | Originalspalten |
| --- | --- | --- | --- |
| N25 | `9433f4764ea2c8ae4957a116a5d6fb5764f494f3f3f1b88093f9dac5d8df2229` | 14,15,16,18,12,17 | 0,1,2,3,4,5 |
| N26 | `b2fd9bd52a723e4b40b65dffd4bdcd6d8a23dd5ee2b8dc7ca0bf88c941980280` | 15,16,17,19,13,18 | 0,1,2,3,4,5 |

Die Zeilenlabels sind in beiden Fällen in genau dieser Reihenfolge
`flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y13`.
Die Spaltenlabels bleiben `w7,w8,w9,w10,tau,W`. Indizes sind
nullbasiert. Der Zeuge ist das schon gespeicherte nichtnull
48-Term-Polynom der ursprünglich differenzierten und danach auf
y4=y5 eingeschränkten C-Matrix. Er wird nicht neu aus einer
Determinante abgeleitet. Die vollständigen 46/48 Exponentenpositionen
werden nicht gekürzt.

## 4. Feste rationale Faktorzerlegung und Rückprüfung

Je Ordnung wird genau ein Faktoraufruf über dem rationalen
Polynomring ausgeführt, N25 vor N26. Die Hauptrechnung verwendet
`sympy.polys.polytools.factor_list` mit expliziter Domäne QQ und
der vollständigen gebundenen Variablenfolge. Die tatsächlich
verwendete Python-/SymPy-Version und der aufrufende Code werden
vorher versiegelt. Es gibt keinen nachträglichen Algorithmuswechsel
oder alternative Faktorsuche bei einem unerwünschten Ergebnis.

Das Ergebnis wird in die Form

    D_N = γ_N ∏_(j=1)^k_N f_(N,j)^m_(N,j)

gebracht. γ_N ist rational und nichtnull; jeder Faktor ist ein
nichtkonstantes primitives Polynom mit ganzzahligen Koeffizienten.
Der Koeffizient des lexikographisch grössten vollständigen
Exponentenvektors wird positiv normiert. Ein dabei entnommenes
Vorzeichen und jeder rationale Inhalt werden mit der jeweiligen
Vielfachheit in γ_N aufgenommen. Identische normalisierte Faktoren
werden zusammengeführt. Die Vielfachheiten sind positive ganze
Zahlen.

Die normalisierten Faktoren werden lexikographisch nach ihrer
kanonischen Termliste sortiert: Terme nach vollständigem
Exponentenvektor, bei gleicher Exponentenfolge nach ganzzahligem
Koeffizienten. Die gesamte Faktorenliste, Normierungen und
Vielfachheiten werden vor irgendwelchen Intervallen gebunden.

Die Hauptrechnung expandiert diese Produktform exakt. Eine
getrennte Implementierung mit eigener rationaler
Polynommultiplikation expandiert dieselbe versiegelte Produktform
unabhängig und prüft jede Koeffizientenzelle gegen den ursprünglich
gespeicherten Zeugen. Sie kontrolliert zugleich primitive
Normierung, Vorzeichenregel, positive Vielfachheiten, feste
Sortierung und unveränderte Variablenfolge. Alle
Multiplikationszwischenprodukte werden dokumentiert.

Der wissenschaftliche Identitätsnachweis ist die vollständig
geprüfte Rückexpansion. Eine vom Faktorprogramm vorgeschlagene
Irreduzibilität wird ohne weiteren unabhängigen Nachweis nicht
als separates bewiesenes Theorem ausgegeben. Für die folgenden
Intervallschlüsse ist Irreduzibilität nicht erforderlich.

## 5. Alle Faktoren auf genau denselben 32 Boxen

Erst nach vollständigem beiderseitigem Identitäts-PASS werden
die Faktoren auf den unveränderten Originalboxen bewertet.
Reihenfolge: N25/N26, darin heavy/light, darin m20…27,
darin die zuvor gebundene Faktorenfolge. Sämtliche Faktoren
werden in jedem zugehörigen Fall bewertet; kein Faktor wird
aufgrund seines Aussehens oder eines ersten Ergebnisses ausgelassen.

Bei k25 beziehungsweise k26 Faktoren gibt es je Implementierung
genau 16(k25+k26) neue Faktorpolynom-Bewertungen. Jeder Faktor
wird als vollständige expandierte Monomsumme in der originalen
Exponenten- und Variablenfolge bewertet. Alle rationalen
Potenz-, Produkt-, Term- und Summenspuren werden gespeichert.

Aus den so erhaltenen Faktorenintervallen werden in genau
32 festgelegten Produktfolgen zusätzlich die
D_N-Einschliessungen gebildet: Start [γ_N,γ_N], danach
Faktoren in gebundener Reihenfolge mit ihrer jeweiligen
ganzzahligen Intervallpotenz. Gerade Potenzen nullhaltiger
Intervalle müssen die untere Grenze null berücksichtigen.
Alle Potenz- und Produktzwischenintervalle werden gespeichert
und zwischen den Implementierungen vollständig verglichen.

Der alte expandierte D_N-Intervallwert bleibt eine unveränderte
Quelle. Er wird weder neu berechnet noch mit dem neuen Intervall
geschnitten. Neue Faktorenintervalle sind zunächst nur
Einschliessungen. Exakte Ganzboxwertebereiche, simultane
Erreichbarkeit von Faktorgrenzen oder das Vorliegen einer
Nullstelle dürfen daraus ohne eigenen Beweis nicht behauptet
werden.

Keine neue Bewertung von C-Zellen, Eliminationspivots,
Gewichts-/Uhrgleichungsfaktoren, H/T/B/E/K oder anderen Minoren.
Keine neue stationäre Lösung, kein Mittelpunktversuch,
kein Parameterwechsel, keine Boxkontraktion und keine Teilbox.
Eine Null enthaltende Faktorenliste löst innerhalb dieses
Versuchs keinen weiteren Gleichungstest aus.

## 6. Vorab feste Schlussregeln

Quellen-, Identitäts-, Siegel- und Budgetfehler haben stets
Vorrang und ergeben NOT_CERTIFIED. Insbesondere ist ein
Nullfaktor oder γ_N=0 mit dem gebundenen nichtnull D_N
unvereinbar. Kein solcher Widerspruch darf als Rangdefekt
ausgewiesen werden.

| Bestätigter Befund im unveränderten Fall | Zulässiger Schluss |
| --- | --- |
| Neues Produktintervall nullfrei | Derselbe feste 6×6-Zeuge ist an allen stationären Lösungen der Box nichtnull; C-Rang 6. Unter derselben geerbten M-Regularität auch Rang(D_q u)=6. |
| Produktintervall enthält null ohne exakte Null | Fester Zeuge und genauer stationärer C-Rang bleiben OPEN. Die vollständig registrierten nullhaltigen Faktoren sind Diagnosen, keine bewiesenen Nullstellen. |
| Produktintervall exakt [0,0], bei gültiger Identität und Einschliessung | Dieser feste Zeuge verschwindet auf der Box und damit stationär. Der genaue C-Rang bleibt OPEN; andere Minoren sind nicht entschieden. |
| Quellen-/Identitäts-/Widerspruchs-/Budgetgate verletzt | NOT_CERTIFIED, erhaltene Teilbelege; kein Ersatzverfahren. |

Die Rangsechs-Folgerung benutzt nur die schon vorhandene
Matrixidentifikation, die sechs ursprünglichen Spalten und den
alten festen Minor. Es wird keine neue Rangelimination
ausgeführt. Ein verschwindender einzelner Minor beweist
weiterhin keinen Gesamtrangabfall. Es gibt keine aus dieser
Studie abgeleitete physikalische Eichquotienten- oder
Freiheitsgradzählung.

## 7. Budgets, Siegel und Abschluss

Vor dem ersten Faktoraufruf werden Plan, Quellen, neue Codes,
Umgebung, Normalisierung, Serialisierung und Ablauf versiegelt.
Jeder neue symbolische Familienprozess erhält ein hartes
240-Sekunden-Limit; N25 und N26 werden je einmal versucht,
auch wenn eine Familie scheitert. Bei einem Abbruch werden
Teilbelege erhalten, ohne Ersatzalgorithmus. Die Intervallphase
beginnt nur bei vollständigem beiderseitigem Symbol-PASS.

Für jede von den eigenen Routinen erzeugte explizite
Polynom-Termtabelle gilt nach jedem Beitrag die Grenze
200000 Monome, einschliesslich der Rückexpansion. Die
internen Arbeitstabellen des festgelegten externen
Faktorisierungsalgorithmus sind nicht vollständig durch
diesen Zähler beobachtbar; hierfür wird keine interne
Monom- oder globale Speichergrenze behauptet. Das harte
Zeitlimit bleibt wirksam. Diese Ressourcengrenzen und ihre
Reichweite werden im späteren Bericht ausdrücklich genannt.

Die vollständige Faktorquelle wird vor der unabhängigen
Rückprüfung versiegelt. Beide symbolischen Prüfregister
werden vor ihrem Vollvergleich getrennt gebunden; danach
folgt die gemeinsame Intervallfreigabe. Beide
Intervallregister werden vor dem Endvergleich getrennt
versiegelt. Tatsächliche exklusive Start- und Abschlussbelege
bleiben erhalten. Zwei abschliessende lesende Replays
der endgültigen Paketbytes, Original und frische ZIP-
Extraktion, werden separat tatsächlich beobachtet.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und
60 Checkpoints NOT_RUN. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25-/N26-Bildüberlappung NOT_PROVED.**
