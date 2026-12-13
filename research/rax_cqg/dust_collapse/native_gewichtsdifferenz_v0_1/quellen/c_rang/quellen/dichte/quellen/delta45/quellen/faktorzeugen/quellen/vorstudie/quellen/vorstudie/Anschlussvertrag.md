# Anschlussvertrag: die sechs weiterhin gehaltenen späten Argumente

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Die gemischte mathematische Randkarte ist im vorliegenden Paket symbolisch
ausgeführt. Sie ersetzt lokal vier späte Uhren durch vier frühe Uhrkovektoren.
Vier späte Gewichte und zwei Terminaldaten bleiben Eingaben. Der nächste
begrenzte Auftrag soll prüfen, wie diese sechs Argumente die Innenlösung und
die nun ausgegebenen späten Uhren tatsächlich beeinflussen. Dieser Auftrag
ist vorbereitet; seine Rangrechnung und Intervallauswertung sind nicht erfolgt.

## 1. Feste Datenaufteilung und Frage

Das bereits definierte System G_N=0 und die bisherigen Variablenordnungen
bleiben erhalten. Es gelten

```text
u_N = (z_N,l),                         dim(u_N)=32 oder 34,
a = (e,w0,w1,w2,w3,pbar0,pbar1,pbar2,pbar3),  dim(a)=12,
q = (w7,w8,w9,w10,tau,W),             dim(q)=6.
```

Hier ist q nur der Name dieser sechs Argumentplätze und kein früherer
Kontraktionsparameter. Mit M_N=∂G_N/∂u_N und C_N=∂G_N/∂q ist bei festem a

```text
∂u_N/∂q = −M_N⁻¹ C_N,
rank(∂u_N/∂q) = rank(C_N).
```

Die Invertierbarkeit von M_N folgt an den vorhandenen stationären Zuständen
aus dem jetzigen Nachweis. Die Frage lautet: Welcher Rang von C_N lässt sich
auf den unveränderten vorhandenen Archivfällen tatsächlich sichern?
Eine neue grosse Vollinverse ist dafür nicht erforderlich.

## 2. Festes symbolisches Budget

Genau zwei polynomielle Blöcke C_N werden aus den bereits gespeicherten
G_c-Blöcken entnommen: die letzten sechs Spalten in der unveränderten
Reihenfolge w7,w8,w9,w10,tau,W. Die direkte Ableitung der vollständigen
G_N-Polynome muss damit exakt übereinstimmen. Die Matrixgrössen sind 32×6
beziehungsweise 34×6.

Für jede Ordnung wird genau ein deterministischer exakter Ranglauf über dem
rationalen Funktionenkörper aller bestehenden Argumente ausgeführt. Die
Implementationskonvention wird vor der Auswertung gehasht: spaltenweise
von links nach rechts, innerhalb einer Spalte der erste verbleibende
Zeileneintrag, dessen Polynom nicht identisch null ist; exakte bruchfreie
Elimination ohne numerische Pivotwahl. Die ursprünglichen Zeilen-/Spalten-
Indexfolgen der Pivots und ein daraus folgender nichtverschwindender
r×r-Minor werden als Zeuge gespeichert. Sein Polynom wird direkt gegen
die entsprechende Unterdeterminante geprüft. Alle Nenner und Voraussetzungen
der symbolischen Rangargumentation werden dokumentiert.

Der generische Rang und sein festgelegter Zeuge werden versiegelt, bevor
irgendeine neue Intervallbewertung dieses Zeugen betrachtet wird.
Es gibt keine nachträgliche Suche nach einer günstigeren Zeilenmenge,
Spaltenmenge, Skala oder Familie.

## 3. Genau 32 lokale Zertifizierungsversuche

Ein generischer Rang im freien Polynomraum beweist keinen Rang auf einem
stationären Zweig. Ein ausgewählter Minor kann gerade auf F_N=0 verschwinden.
Deshalb darf die reine symbolische Rangrechnung nicht als Beweis einer
tatsächlichen stationären Abhängigkeit ausgegeben werden.

Der vorab fixierte Zeuge jeder Ordnung wird anschliessend genau einmal auf
der letzten bereits archivierten zertifizierten Zustandsbox jedes der
16 zugehörigen Archivfälle bewertet: heavy/light, m=20,...,27. Verbindlich
ist das Feld `final_state` im bisherigen Kovektor-Intervallregister:

`quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_intervalle/Intervallregister.json`

SHA-256: `98ef196904243e75241da02bb99cae7059c6f8e7be7858b8b96fe8b2e7b02b5e`.
Die Zustands-Hashes müssen mit den jeweils referenzierten
`source_final_state_sha256` im bisherigen Antwortregister übereinstimmen:

`quellen/vorstudie/quellen/vorstudie/audit_intervalle/Antwortregister.json`

SHA-256: `ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`.
Die ursprünglichen gehaltenen Parameterintervalle werden unverändert
übernommen. Die genaue Zuordnung der y-/w-Plätze zu z,l,e,c und zum
jeweiligen Terminalplatz ist vor der Auswertung zu protokollieren.
Weder weitere Bildkontraktionen noch Teilboxen oder neue Nullstellen sind erlaubt.

Die Bewertung nutzt den vollständig expandierten Zeugen als kanonisches
Polynom, exakte rationale Intervallpotenzen und eine feste lexikographische
Monomsumme. Es werden keine Abhängigkeiten durch Punktmitten ersetzt und
keine Einträge nach innen gerundet. Nennerfreimachen ist nur mit einem
nachweislich von null getrennten Nenner und dokumentiertem Faktor zulässig.

- Nullfreies Zeugenintervall: zertifizierte untere Rangschranke r auf dieser Box.
- Zusammen mit einem gültigen globalen symbolischen Rangmaximum r: exakter Rang r.
- Null enthaltendes Intervall: `OPEN`; weder Rangabfall noch Unabhängigkeit bewiesen.
- Fehlende benötigte Daten oder ungesicherter Nenner: `NOT_CERTIFIED`, keine Ersatzdaten.

Falls ein notwendiger Nenner oder das vollständige exakte Polynom im festen
endlichen Budget nicht bereitgestellt werden kann, bleibt der betreffende
Versuch offen. Es wird keine numerische Zufallsprobe als Ersatznachweis benutzt.

## 4. Bedeutung und Grenzen

Ein tatsächlich zertifizierter Rang sechs würde zeigen, dass die sechs
späten/terminalen Argumente bei festem frühen mathematischen Paket lokal
sechs unabhängige Richtungen in u_N erzeugen. Das wäre ein mathematischer
Nachweis verbleibender Randabhängigkeit, keine Zählung physikalischer
Freiheitsgrade. Ein geringerer Rang wäre ebenfalls nur im ausdrücklich
nachgewiesenen Bereich zu interpretieren.

Die Rechnung begründet keine Anfangsregel, die diese sechs Daten festlegt.
Eine gemeinsame N25-/N26-Kovektorbildmenge wird nicht gesucht oder behauptet.
Neue Präparationen, gemeinsame Wurzeln, verbreiterte Domänen, physikalische
Skalen und Änderungen des `archived_pairs`-Kerns gehören nicht zum Auftrag.
Die reine BD-Abgrenzung und die verschiedenen diskreten N26/light-Vorzeichen
bleiben unverändert; eine unbewiesene kontinuierliche Familie wird nicht eingeführt.

Die Haupt- und unabhängige Rechnung, ein lesender Prüfer, die vollständigen
Quellensiegel und zwei getrennte Replays sind erneut vorzusehen.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung NOT_PROVED.**
