# CST-DUST: Frühe mathematische Randkovektoren

**Der vereinbarte Anschlussauftrag ist ausgeführt. Alle 16 N25/N26-Paare besitzen bei gemeinsamen gehaltenen Parametern verschiedene frühe Uhrkovektoren.** Jede der vier Komponentendifferenzen ist für jedes Paar uniform von null getrennt: 64 von 64 Vergleichen. Die vier frühen Gewichtskovektoren sind hingegen bei gleichen frühen Uhren exakt gleich.

Für die festgelegte Orientierung Δp=p(N26)−p(N25) lautet die Vorzeichenfolge durchgehend **(−,+,−,+)**. Der kleinste zertifizierte Komponentenabstand ist größer als die nach unten gerundete rationale Schranke **0.000000054604921204** in der Normierung p_y=∂Q/38. Er tritt bei light, m=27, Komponente y3 auf.

Damit ist für diese Archivfälle belegt: Gleiche frühe Koordinaten gewährleisten noch keine Gleichheit des um die mathematischen konjugierten Daten ergänzten frühen Randdatensatzes. Der Befund bleibt ein Resultat des vollständig stationären, frühen und späten Randwertproblems mit dem modifizierten Paarkern. **P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**

## 1. Ergebnis und Geltungsbereich

| Gegenstand | Ergebnis | Geltungsbereich |
| --- | --- | --- |
| Vollständige symbolische Randableitungen | 36 Komponenten, 18 je Ordnung | Ursprüngliche vollständige Wirkungen N25 und N26 |
| Uniforme ursprüngliche Vollzertifikate | 32 von 32 reproduziert | Unveränderte Zentren, Vorkonditionierer und gehaltene Parameterboxen |
| Fünf sichere Bildschnitte je Fall | 160 Schritte | 115 neu erlaubt, 45 historische Schritte exakt reproduziert |
| Randkovektoren auf den Lösungsboxen | 576 rationale Komponentenintervalle | 18 Komponenten in jedem der 32 Fälle |
| Frühe Uhrdifferenzen | 64 von 64 UNIFORMLY_SEPARATED | Vier Komponenten in jedem der 16 gepaarten Vergleiche |
| Frühe Gewichtsdifferenzen | Vier strukturelle EXACT_EQUAL-Identitäten | In allen 16 Paaren, insgesamt 64 benannte Komponentengleichheiten |
| Unabhängige Rechenwege | Exakte Übereinstimmung | Alle 576 Komponentenintervalle, 64 Differenzen und 160 Radius-Schritte |
| Physikalischer Randimpuls und Materietransfer | NOT_DERIVED | Keine Herleitung aus den mathematischen Kovektoren |

Die Aussage gilt für N25/N26, heavy/light und m=20,...,27 mit W=2^(−m). Für jedes gemeinsame gehaltene Parameter-Tupel in der jeweiligen ursprünglichen Box gibt es die schon zertifizierten vollständigen freien stationären Lösungen. Ihre Kovektordifferenzen liegen in den hier berechneten Intervallen. Es wird weder nur ein Mittelpunkt untersucht noch ein statistisches Konfidenzintervall angegeben: Die Schranken sind deterministische, nach außen einschließende rationale Beweise für die benannten Boxen.

Die acht Terminalgewichte sind diskret. Zwischenwerte, andere Boxen, W=0, andere Ordnungen und ein kontinuierlicher Grenzübergang sind durch diesen Lauf nicht zertifiziert. Die Begriffe heavy und light bezeichnen die übernommenen Archivfamilien; eine neue physikalische Masseneichung wird nicht eingeführt.

## 2. Quellen und verbindlicher Arbeitsplan

Ausgangspunkt ist [PR #464](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/464), Merge-Commit [ca2fb584f8d97ff360415f757d4aae9c004339b1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ca2fb584f8d97ff360415f757d4aae9c004339b1). Das vollständige vorherige Paket mit 69 Dateien liegt unverändert unter `quellen/vorstudie/`. Es wurde vor der neuen Untersuchung vollständig lesend reproduziert. [Quellenregister](Quellen.json), [Reproduktionsnachweis der Vorstudie](Quellen_Reproduktion.json) und [vorheriger Anschlussvertrag](quellen/Anschlussvertrag_vorher.md) halten die Herkunft fest.

Der [interne Prüfplan](Pruefplan.md) wurde nach der Quellensichtung und vor der neuen numerischen Ergebnisauswertung mit SHA-256 festgehalten. Er übernimmt das veröffentlichte Budget. Das ist keine externe oder blinde Präregistrierung. Die anfängliche Differenzrichtung N26 minus N25, sämtliche 32 Fälle, die fünf Schritte und die Statusregeln wurden nicht anhand der späteren Ergebnisse verändert.

Drei Rollen bearbeiten die vollständige Theorie, die Intervallrechnung und die unabhängige Gegenprüfung. Der numerische Hauptprüfer verwendet die gepinnten ursprünglichen Residuen und die ursprüngliche rationale Intervallklasse für die Zertifikatsreproduktion. Der unabhängige Prüfer lädt ausschließlich die ursprünglichen JSON-Daten und implementiert Intervallarithmetik, Residuen, Jacobians und Wirkungspolynome erneut. Die Theorie verwendet SymPy auf dem Rohsnapshot. Diese getrennten Implementierungen sind interne Kontrollen, keine Replikation durch eine externe Forschungsgruppe und keine Verifikation mit einem Beweisassistenten.

## 3. Vollständige Wirkung und 18 getrennte Randargumente

Die verwendete skalierte Wirkung lautet:

```text
Q(y,w) = −38 S(s y,w)
       = 19 Σ_j w_j + Σ_(i≺j) κ_ij w_j (y_j−y_i)²,
s² = 2/(19a),    s>0,    a>0.
```

Verwendet wird ausschließlich die archivierte Variante `archived_pairs`. Ihre sechs alten Änderungen gegenüber dem geometrischen BD-Kern bleiben benannte Modellannahmen. Die 32 reinen BD-Archivboxen der Vorstudie bleiben ausgeschlossen; ihre fehlenden Zertifikate werden nicht durch Zertifikate der anderen Wirkung ersetzt.

Der volle freie Innenvektor besitzt 28 Komponenten bei N25 und 30 bei N26. Neben ihm gibt es genau 18 hier untersuchte Randargumente:

| Rolle | Argumentplätze | Anzahl |
| --- | --- | ---: |
| Frühe Uhren | y0,y1,y2,y3 | 4 |
| Frühe Gewichte | w0,w1,w2,w3 | 4 |
| Späte Uhren | y7,y8,y9,y10 | 4 |
| Späte Gewichte | w7,w8,w9,w10 | 4 |
| Neues Terminal | τ,W | 2 |

Die Nullgewichte w15,w17,w20,w22 bleiben feste Stratumdaten. Die Uhren dieser Ereignisse gehören weiterhin zu den freien Innenvariablen und ihre Stationaritätsgleichungen bleiben vollständig erhalten. Die Argumente τ und y7 werden getrennt differenziert; ihr gemeinsamer Archivwert 2 ist keine Identifizierung dieser Argumentplätze.

Gehaltene Randreaktionen werden als Ableitungen ausgewiesen und nicht zusätzlich als freie Nullgleichungen auferlegt. Auch ein derzeit einelementiges gehaltenes Parameterintervall verbietet nicht die mathematische Ableitung der lokalen Wirkungsfunktion in der formalen Umgebung; es vergrößert dadurch aber nicht den zertifizierten Parameterbereich.

## 4. Hüllensatz und richtige Normierung

Sei z_star(b) die lokal durch den invertierbaren vollständigen freien Jacobian bestimmte stationäre Innenlösung und S_on(b)=S(z_star(b),b). Der mathematische Kovektor ist definiert als p_b=−d_b S_on. Auf dem stationären Zweig gilt der Hüllensatz:

```text
d_b Q(z_star(b),b)
  = ∂_b Q + Σ_z (∂_z Q) (∂_b z_star)
  = ∂_b Q.
```

Die innere Summe verschwindet wegen aller vollständigen freien Gleichungen. Ihre Beiträge werden nicht willkürlich weggelassen. Die bisherige reguläre Vollboxlösung liefert den lokalen Zweig; ein allgemeiner globaler Entwicklungsoperator folgt daraus nicht.

Bei festgehaltener positiver Skala ist die Normierung:

```text
p_y = (∂Q/∂y)/38,    p_w = (∂Q/∂w)/38,    p_T = p_y/s.
```

Für einen beliebigen Uhrplatz i ergibt die volle Wirkung:

```text
19 p_yi = w_i Σ_(h≺i) κ_hi (y_i−y_h)
           − Σ_(i≺j) κ_ij w_j (y_j−y_i),

38 p_wi = 19 + Σ_(h≺i) κ_hi (y_i−y_h)².
```

Die entsprechenden Terminalableitungen werden am tatsächlichen Terminalplatz ausgewertet. Die [symbolische Herleitung](audit_theorie/HERLEITUNG.md) und das [Theorieregister](audit_theorie/Theorieregister.json) enthalten sämtliche 36 Komponenten und ihre Normierungsidentitäten. Eine numerische Wahl von a oder s erfolgt nicht. Daher wird der numerische Abstand in p_y-Einheiten angegeben; in den nativen Uhrvariablen lautet dieselbe Schranke δ/s.

## 5. Vier frühe Gewichtskovektoren sind exakt gleich

Das frühe Set I={0,1,2,3} ist ein Anfangsideal. Jeder Vorgänger eines frühen Ereignisses gehört selbst zu I, und die beiden Erweiterungen besitzen dort dieselben Koeffizienten. Deshalb hängen die frühen Gewichtsableitungen ausschließlich von denselben frühen Uhren ab:

```text
38 p_w0 = 19,
38 p_w1 = 19 + (y1−y0)²,
38 p_w2 = 19 − 9(y2−y0)² + (y2−y1)²,
38 p_w3 = 19 + 16(y3−y0)² − 9(y3−y1)² + (y3−y2)².
```

Die Gleichheiten gelten als Polynomaussagen, bevor Werte oder Intervalle eingesetzt werden. Insbesondere ist p_w0=1/2. Das Subtrahieren zweier gleich aussehender Intervallboxen wäre kein Ersatz für diese Identitäten. Die mathematischen Gewichtskovektoren werden nicht als gemessene Massen oder Teilchenzahlen interpretiert.

## 6. Fünf sichere Bildschnitte und uniforme Wurzelerhaltung

Die Originalzentren z0 und rationalen Vorkonditionierer A bleiben unverändert. Die ursprünglichen vollständigen Parameterboxen P werden in Residuen und Jacobians mitgeführt. Die alten radiusgewichteten Kontraktions- und Selbstabbildungsschranken sind für alle 32 Fälle strikt kleiner als eins. Sie begründen für jedes p∈P genau eine ursprüngliche freie Nullstelle in der jeweiligen Vollbox.

Schreibe F für den ursprünglichen freien Residuenvektor und J für seinen vollständigen Jacobian. Für jede in der aktuellen Box X=z0+[-ρ,ρ] liegende Nullstelle gilt:

```text
|z_star−z0| ≤ |A F(z0,P)| + |I−A J(X,P)| ρ.
```

Die rechte Seite wird nach oben auf das Gitter 10^(−28) gerundet und komponentenweise mit dem bisherigen Radius geschnitten. Jeder Schritt erhält somit alle ursprünglichen Nullstellen für jedes gehaltene Parameter-Tupel. Gleichbleibende Radien bleiben erhalten; es wird kein neuer Mittelpunkt berechnet. Das vollständige [Intervallverfahren](audit_intervalle/INTERVALLE.md) beweist diese Einschließung und dokumentiert den Bezug zu den ursprünglichen Residuen.

Genau 23 Fälle erhalten die im Anschlussvertrag erlaubten fünf neuen Schritte. Bei neun Fällen werden ihre fünf vorhandenen historischen Schritte exakt reproduziert. Damit sind 115 neue und 45 historische Schritte dokumentiert. Die neun ursprünglichen engeren Boxen stimmen exakt mit ihrem Archivstand überein. Alle strikt positiven Ordnungsabstände und nicht zum Nullstratum gehörenden Gewichte bleiben erhalten. Es folgt keine sechste Iteration und keine adaptive Suche.

## 7. Paarvergleich mit gemeinsamem Parameter-Tupel

Verglichen werden ausschließlich N25 und N26 mit derselben Familie, demselben m, demselben gehaltenen alten Randkragen, denselben Terminalwerten und derselben positiven Skala. Gemeinsame Randparameter werden nicht unabhängig neu ausgewählt.

Die ausschließlich von den gemeinsamen gehaltenen Argumenten abhängigen Terme werden vor der Intervallsubtraktion exakt algebraisch gekürzt. Der verbleibende Ausdruck wird konservativ über das Produkt X25×X26×P eingeschlossen. Die wahren beiden Lösungen für dasselbe p sind in diesem Produkt enthalten. Eine zusätzliche stochastische Unabhängigkeitsannahme wird nicht verwendet.

Alle 64 resultierenden Differenzintervalle sind streng nullfrei. Für jedes der 16 Paare gilt uniform:

```text
Δp_y0 < 0,    Δp_y1 > 0,    Δp_y2 < 0,    Δp_y3 > 0,
Δp_w0 = Δp_w1 = Δp_w2 = Δp_w3 = 0,
Δp := p(N26) − p(N25).
```

Die folgende Tabelle nennt für jede Familie und jedes m eine nach unten gerundete rationale Untergrenze von min_i |Δp_yi| über die vier frühen Uhrkomponenten und den gesamten jeweiligen gehaltenen Parameterbereich. Alle Werte sind positive Zertifikatsschranken in p_y-Normierung, keine Mittelpunktschätzungen.

| m | W | Untergrenze heavy | Untergrenze light |
| ---: | --- | ---: | ---: |
| 20 | 2^(−20) | 0.000007158537464790 | 0.000006996828812910 |
| 21 | 2^(−21) | 0.000003579237862118 | 0.000003496422468746 |
| 22 | 2^(−22) | 0.000001789611287630 | 0.000001747778333418 |
| 23 | 2^(−23) | 0.000000894803713741 | 0.000000873781204578 |
| 24 | 2^(−24) | 0.000000447401374139 | 0.000000436863384095 |
| 25 | 2^(−25) | 0.000000223700566360 | 0.000000218424843768 |
| 26 | 2^(−26) | 0.000000111850252999 | 0.000000109210703386 |
| 27 | 2^(−27) | 0.000000055925118954 | 0.000000054604921204 |

Der schwächste Fall ist light, m=27, y3. Seine kleinste sichere Untergrenze beträgt mindestens **0.000000054604921204 > 0**. Sämtliche exakten Bruchendpunkte, 18 Komponenten je Fall und 64 gekürzten sowie ungekürzten Differenzen stehen im [Intervallregister](audit_intervalle/Intervallregister.json). Die endliche Tabelle begründet keinen Verlauf zwischen den acht geprüften Terminalgewichten.

## 8. Unabhängige Gegenprüfung und Fehlerkontrollen

Der zweite Intervallprüfer baut Residuen, Jacobians, Bildschnitte und Kovektoren aus den gepinnten Rohdaten mit einer getrennten rationalen Intervallimplementation erneut auf. Er importiert keine wissenschaftlichen Python-Implementationen der Vorstudie oder der anderen neuen Rollen. Seine Endpunkte stimmen bei allen 576 Komponenten und allen 64 gekürzten Differenzen exakt mit dem Hauptprüfer überein. Auch sämtliche 160 Listen von Eingangs-, Bild- und Ausgangsradien stimmen überein.

Zusätzlich stellt eine eigene rationale Polynomdarstellung die Übereinstimmung mit allen 36 symbolischen Randableitungen und den vier gekürzten Differenzpolynomen her. Die vier frühen Gewichtsgleichheiten und zwei vollständigen Uhrverschiebungsidentitäten werden nochmals exakt geprüft. 704 gehaltene Koordinatenidentitäten sichern die unveränderten Rand- und Stratumdaten.

Fünf konkrete Fehlerkontrollen erkennen einen fehlenden Faktor 1/38, ein umgekehrtes Kovektorvorzeichen, eine weggelassene Terminaluhr, eine um eine Gittereinheit veränderte Radiuskomponente und einen veränderten gemeinsamen Parameterendpunkt. Der Hauptprüfer kontrolliert außerdem 576 Ableitungen durch exakte zentrale Differenzen der vollständigen rationalen Wirkung an rationalen Testpunkten. Diese Punktkontrollen prüfen die Implementierung; die eigentlichen wissenschaftlichen Einschließungen verwenden stets die vollständigen Boxen.

Die [unabhängige Auditdarstellung](audit_unabhaengig/AUDIT.md), ihr [Register](audit_unabhaengig/Unabhaengiges_Register.json) und der [Integrationsnachweis](Integrationsregister.json) enthalten die getrennten Zählungen und Prüfsummen. Bei der Zusammenführung wurde eine Bezeichnung eines JSON-Inhaltshashes als Dateihash präzisiert: Die abschließenden Herkunftsfelder vergleichen die tatsächlichen Dateibytes. Wissenschaftliche Endpunkte und Resultate wurden dadurch nicht verändert.

## 9. Uhrverschiebung und vollständige Randbilanz

Die Wirkung enthält nur Uhrdifferenzen. Deshalb verschwindet die Summe aller Uhrableitungen identisch, bereits vor Stationarität. Mit F_y als Menge sämtlicher freier Uhrplätze folgt exakt:

```text
38 [Σ_(i∈I) p_yi + Σ_(i∈L) p_yi + p_τ]
  = −Σ_(j∈F_y) ∂Q/∂y_j.
```

Auf der vollständig stationären Lösung ist die rechte Seite null. Die Bilanz umfasst acht alte gehaltene Uhren und die getrennte Terminaluhr. Ein bloßes nullhaltiges Intervall der numerisch aufsummierten Randreaktionen wäre noch kein Identitätsbeweis. Hier liefert die vollständige Polynomidentität den Beweis; die 32 Intervallsummen dienen zusätzlich als Kompatibilitätskontrolle.

## 10. Was dieser Befund klärt

Die früheren Existenzsätze erlauben verschiedene vollständig freie Innenlösungen bei demselben gehaltenen Randkragen. Der jetzige Test zeigt, dass sich ihre frühen mathematischen Uhrreaktionen unterscheiden. Die Aussage „gleiche frühe Koordinaten“ reicht daher in diesen Fällen nicht für „gleiche frühe Koordinaten und gleiche konjugierte mathematische Daten“.

Das präzisiert die Frage nach einer vollständigen Anfangspräparation. Es beweist noch nicht, dass der so ergänzte Datensatz physikalisch vollständig, unabhängig oder beobachtbar ist. Der bisherige gehaltene Kragen enthält frühe und späte Daten; nur der frühe Teil ist ein Anfangsideal. Die Abhängigkeit einer stationären Randreaktion vom gewählten Anschluss wird nicht als physikalische Rückwärtswirkung oder als Kausalitätsverletzung interpretiert.

Die physikalische Begründung der sechs Änderungen des Paarkerns, der Randgeräte, einer Materialquelle, physikalischer Anfangsimpulse, eines physikalischen Skalarprodukts und des operativen P3-Vertrags bleibt offen. Es ist weder ein Kollapsversuch noch ein Nachweis einer Singularitätsauflösung ausgeführt worden.

## 11. Vollständige Reproduktion

Das Prüfpaket enthält alle 69 benötigten Vorstudiendateien unverändert sowie neue Herleitungen, Prüfer, Register, diesen Bericht und den nächsten Vertrag. Bei bereits installierten gepinnten Abhängigkeiten ist der Lauf vollständig offline ausführbar.

```sh
python3 -m pip install -r requirements.txt
python3 -B alles_pruefen.py
```

Der Standardaufruf ist lesend und verlangt aktive Assertions. Er prüft Quellen, vollständige Dateimitgliedschaft und Prüfsummen, reproduziert die Vorstudie sowie die drei neuen Rollen und vergleicht die integrierten Resultate und das HTML. Erzeugungsoptionen sind ausdrücklich benannt. Eine frisch entpackte ZIP-Kopie wird gesondert mit diesem gewöhnlichen Aufruf reproduziert; der abschließende Laufbeleg steht außerhalb des versiegelten Pakets im Auslieferungsnachweis.

Der eigenständige HTML-Bericht benötigt weder externe Schriftarten noch Skripte. Inhalt, vollständige Übernahme des Markdown-Texts, Tabellenstruktur, Anker und lokale Begleitlinks werden maschinell geprüft. Eine zusätzliche visuelle Browserprüfung wird nicht behauptet. [Validierung](Validierung.json) und [Laufumgebung](Laufumgebung.json) dokumentieren die genaue Prüfbilanz.

## 12. Nächster begrenzter Anschluss

Der neue [Anschlussvertrag](Anschlussvertrag.md) betrifft den vollständigen mathematischen Randantwortoperator und insbesondere den 4×10-Block der vier frühen Uhrreaktionen gegenüber späteren und terminalen Argumenten. Er fixiert dieselben 32 Fälle, eine endliche Inverseneinschließung und genau einen 4×4-Minor je Fall. Die formale Ableitung berücksichtigt Hüllensatz, Schur-Komplement, Uhrverschiebung und die exakt verschwindenden späten Ableitungen der frühen Gewichtskovektoren.

Dieser nächste Auftrag ist **NEXT_CONTRACT_NOT_RUN**. Er soll die Unabhängigkeit mathematischer Randdaten genauer klären; eine physikalische Anfangswerttheorie folgt auch aus einem Rangbefund nicht automatisch.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls und Materietransfer NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED; retardierte Dynamik NOT_DERIVED.**
