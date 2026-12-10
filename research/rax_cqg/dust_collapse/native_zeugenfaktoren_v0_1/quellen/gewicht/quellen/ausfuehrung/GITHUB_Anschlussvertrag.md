# Anschlussvertrag: verbleibende Flussdifferenz nach y4=y5

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Dieser Vertrag ist nach Abschluss der vollständigen C-Rangstudie formuliert. Die hier definierten neuen Differenzpolynome, Einschränkungen, Divisionen und Intervallbewertungen wurden in der C-Rangstudie nicht ausgeführt. Vorbereitend wurden ausschliesslich die Originalnamen, Zeilenpositionen und Quellenhashes gelesen.

## 1. Aus dem abgeschlossenen Versuch folgende Frage

Die ursprüngliche vollständige C-Matrix hat nach der alleinigen Einschränkung y4=y5 über dem rationalen Funktionenkörper weiterhin Rang 6, sowohl für N25 als auch für N26. Damit erzwingt diese eine Relation keinen globalen polynomialen Gesamtrangabfall. Die jeweils vorab festgelegten 48-Term-Zeugen liefern in sämtlichen 32 unveränderten Archivboxen nullhaltige Intervalle. Der genaue stationäre Rang bleibt deshalb überall OPEN. Die Obergrenze 6 ist keine schärfere Schranke als die Zahl der Spalten.

Die nächste klar begrenzte Frage ist daher:

> Welche zusätzliche Information über w4−w5 liefern die beiden ursprünglichen Flussgleichungen, wenn die bereits bewiesene stationäre Relation y4=y5 eingesetzt wird?

Es wird weder w4=w5 vermutet als Voraussetzung eingesetzt noch ein weiteres Minor anhand günstiger Intervalle gewählt. Ein gewichteter Zusammenhang wird erst dann behauptet, wenn die nachstehenden exakten Identitäten und Schlussregeln ihn tragen.

## 2. Gebundene Quellen

Alle Pfade sind relativ zu diesem vollständigen C-Rangpaket.

| Quelle | SHA-256 |
| --- | --- |
| `Symbolregister.json` | `d01da7ddec269038688391fa3ee870457fbbaaf9d35b5edafbcadf1b54764c99` |
| `audit_unabhaengig/Symbolregister.json` | `299f51bf33e6a907055c7f3de8c87f65fcd93f95ff3dcb494b9cc7de103d3976` |
| `Symbolvergleich.json` | `49b53fb8090162a412bf4579e02dd3ace2f7127031b6c4d37db373eb392fd2c4` |
| `Intervallregister.json` | `2f8e5124ecf5c3c0651acf54a1766af68fbc8a0688e62cc4954141f0ff66d47c` |
| `audit_unabhaengig/Intervallregister.json` | `b541da7518515b2159acffe0e158d98b8d9cea4f8501d644f3e63bfbdf8b0a96` |
| `Integrationsregister.json` | `69a4fef3228e48719d584ab3a4c487b6e14b6fd6c48d0e2e6e37209de74aba97` |
| `quellen/dichte/Symbolregister.json` | `1fc5eda3c8dfee6013144a39d32491269957f2709538f98ff1b85e12083ead62` |
| `quellen/dichte/audit_unabhaengig/Symbolregister.json` | `b089013745ddeaf39f6ff10267653e71692c0d21934f8d852a01a511f3022438` |
| `quellen/dichte/Symbolvergleich.json` | `a8ae0aa7375a756f423bd769dcfda1d15491e29de14b0811a74b40997f49e5ef` |
| `quellen/dichte/Integrationsregister.json` | `6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af` |
| `quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |
| `quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json` | `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881` |

Vor der nächsten Ausführung werden zusätzlich das endgültige vollständige Manifest dieses Pakets, sämtliche übernommenen Quellen und die tatsächlichen Finalreplay-Belege gebunden. Die ursprünglichen `source_final_state_sha256`-Werte, Originalboxen, geerbte Existenz und M-Regularität, y4=y5-Zertifikate, gehaltenen Daten und Terminalslots bleiben unverändert. Ein späterer Publikationsvermerk ersetzt keine wissenschaftliche Quelle.

## 3. Genau zwei ursprüngliche Flusszeilen je Ordnung

Verwendet werden ausschliesslich die gespeicherten Originalpolynome aus `Gemischte_Karte_Register.json`, `families.N25/N26.polynomials.G`, mit ihren ursprünglichen Labels und Eintragsspalte 0:

| Ordnung | flow_y4: Zeile | flow_y5: Zeile |
| --- | ---: | ---: |
| N25 | 12 | 13 |
| N26 | 13 | 14 |

Die Indizes sind nullbasiert. Die Labels müssen vor jedem Lauf exakt passen. Es werden keine Gleichungen neu abgeleitet oder anders normiert. Die vollständigen alphabetisch sortierten Originalvariablenfolgen mit 46/48 Namen bleiben erhalten; insbesondere werden keine pbar-Koordinaten ergänzt.

Bilde genau einmal je Ordnung die ursprüngliche Differenz

    H_N = G_flow_y4 − G_flow_y5,
    T_N = φ(H_N),    φ(y4)=y5, φ(v)=v für alle anderen Namen.

Auf jeder derselben stationären Lösungen ist H_N=0; die bereits bewiesene Gleichheit liefert dort T_N=0. Das ist eine logische Verwendung bestehender stationärer Gleichungen, keine neue numerische Auswertung von H_N oder T_N. Die Substitution erfolgt als Exponententransport mit exakter Koeffizientenaddition, ohne Veränderung einer Originalbox.

## 4. Feste monische Division durch die Gewichtsdifferenz

Definiere δ_w=w4−w5. Teile T_N eindeutig als Polynom in w4 durch das monische lineare Polynom w4−w5:

    T_N = B_N δ_w + E_N,    E_N frei von w4.

Die Division erfolgt durch den festen Monombeitrag: Ein Term mit w4-Exponent e trägt die übliche endliche Summe der e Quotiententerme und den Restterm mit auf w5 übertragenem Exponenten bei. Alle übrigen Exponenten und rationalen Koeffizienten bleiben erhalten. Es wird kein variabler Ausdruck invertiert und keine Faktorsuche ausgeführt.

Gespeichert und unabhängig rekonstruiert werden beide ursprünglichen Flusszeilen, H_N, T_N, δ_w, B_N und E_N. Zu prüfen sind koeffizientenweise:

- die unveränderte Originaldifferenz H_N;
- der Exponententransport T_N=φ(H_N);
- T_N=B_N·δ_w+E_N;
- E_N=T_N bei w4=w5;
- das Fehlen von y4 in T_N/B_N/E_N und von w4 in E_N.

Genau zwei zusätzliche, vorab bestimmte symbolische Vergleiche sind erlaubt: B_N mit dem vorhandenen Dichtefaktor K_N und mit −K_N. K_N wird aus dem unveränderten alten Symbolregister übernommen und mit dessen unabhängiger Quelle abgeglichen. Ein Treffer wird als explizite algebraische Wiederverwendung dokumentiert; kein Treffer löst keine alternative Faktorsuche aus. Die Gewichtsaussage darf keinen Treffer voraussetzen.

## 5. Vor Intervallen versiegeln und fest bewerten

Haupt- und Gegenimplementierung verwenden eigene exakte rationale Polynomarithmetik. Beide vollständigen symbolischen Erstregister werden getrennt versiegelt, bevor sie vollständig verglichen werden. Danach werden alle Originalzeilen, H/T/B/E, die festen K-Vergleiche und sämtliche Identitätsnachweise vor Intervallen gemeinsam gebunden.

Es folgen genau 64 neue B/E-Bewertungen je Implementierung: beide Polynome in allen 32 Fällen, Reihenfolge N25/N26, darin heavy/light, darin m20…27. Auch ein exakt leeres E wird als eine Bewertung mit Ergebnis [0,0] und leerer Termliste aufgezeichnet. Alle Polynome werden als vollständige expandierte Monomsumme in aufsteigender vollständiger Exponentenfolge bewertet; innerhalb eines Terms gilt die gebundene Variablennamenfolge. Alle rationalen Potenz-, Produkt-, Term- und Summenintervalle werden gespeichert und unabhängig exakt verglichen.

Keine neue Intervallbewertung von H, T, δ_w, K, C-Zellen, Pivots oder irgendeinem alten/neuen Minor. Es gibt keine neue Nullstellensuche, keinen Mittelpunktversuch, keine neuen Parameter, keine Boxkontraktion, keinen Intervallschnitt und keine andere Zeugenwahl. Die vorhandenen K-Zertifikate dürfen bei bewiesener Identität B=±K zusätzlich logisch referenziert werden; das ersetzt oder verändert keine der vorab festgelegten 64 Bewertungen.

## 6. Vorab feste Schlussregeln je unverändertem Fall

Die Aussagen gelten an derselben geerbten stationären Lösung, nicht an jedem Punkt der rechteckigen Archivbox.

Quellen-, Identitäts- und Widerspruchsgates haben Vorrang vor allen Gleichheits- oder Ungleichheitsaussagen. Insbesondere widerspricht ein exakt verschwindendes B-Intervall zusammen mit nullfreiem E der vorausgesetzten stationären Existenz, auch wenn B als Polynom nicht identisch null ist.

| Voraussetzung nach allen Identitäts- und Quellenprüfungen | Schluss |
| --- | --- |
| E identisch null oder E-Intervall exakt [0,0], und B-Intervall nullfrei | w4=w5 stationär bewiesen |
| E-Intervall nullfrei, ohne widersprüchliche Identität | w4−w5 stationär ungleich null; dies folgt aus B·δ_w=−E ohne punktweise Division |
| B und E beide identisch null | T=0 ist für δ_w uninformativ; UNDECIDED |
| E-Intervall enthält null ohne exakte Null und kein voriger Schluss greift; oder B enthält null bei verschwindendem E | UNDECIDED |
| Quellen-/Siegel-/Budget-/Identitätsverletzung oder z.B. B identisch null bzw. B-Intervall exakt[0,0] bei nullfreiem E trotz geerbter stationärer Existenz | NOT_CERTIFIED |

Ein nullhaltiges B- oder E-Intervall beweist kein punktweises Verschwinden. Ein neues Gewichtsgleichheitszertifikat würde erst eine zusätzliche stationäre Relation liefern. Es ist noch kein neuer C-Rangnachweis und kein physikalischer Eichquotient.

## 7. Ressourcen und Ausführungsnachweise

Vor der ersten neuen Flussdifferenz werden Plan, vollständige Quellenliste, alle neuen Codes, feste Serialisierung und Umgebung versiegelt. Genau zwei symbolische Familienläufe je Implementierung, N25 vor N26, mit 240 Sekunden und höchstens 200000 Monomen je explizitem Ergebnis-Dictionary nach jedem Beitrag, einschliesslich Divisionszwischenstufen. Kein globaler Prozessspeichergrenzwert wird behauptet. Ein nicht bestandener Familienlauf wird als NOT_CERTIFIED mit Teilbelegen erhalten, ohne Ersatzverfahren; die andere vorab definierte Familie wird einmal versucht. Die Intervallphase beginnt nur nach beiderseitigem vollständigem symbolischem PASS.

Tatsächliche Erstläufe bleiben unverändert mit exklusiven Start- und Abschlussbelegen erhalten. Intervallregister werden vor dem Vollvergleich getrennt versiegelt. Zwei tatsächlich beobachtete lesende Replays der endgültigen Paketbytes sind vorgesehen. Die spätere Ausführungsdokumentation unterscheidet Erstläufe, interne Replays und gegebenenfalls externe Replikation. Interne Zeitstempel sind keine externe Präregistrierung.

## 8. Kein zusätzlicher C-Ranglauf in diesem Vertrag

Es wird in diesem Anschlussversuch keine weitere C-Matrix eingeschränkt, kein neuer Ranglauf durchgeführt, kein anderes Minor getestet und kein physikalischer Anfangszustand ergänzt. Erst wenn die Gewichtsaussage feststeht, kann ein weiterer Vertrag den vollständigen C-Rang unter genau den dann bewiesenen Relationen prüfen. Der vorliegende Test darf weder einen Rangabfall noch Rang 6 an den stationären Fällen vorwegnehmen.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Checkpoints NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung NOT_PROVED.**
