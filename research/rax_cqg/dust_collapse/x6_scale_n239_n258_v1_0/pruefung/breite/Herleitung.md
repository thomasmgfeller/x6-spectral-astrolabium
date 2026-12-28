# N239–244 · Wie viel Zeit hat der Abschluss?

[Programm](test.py) · [Protokoll](Lauf.txt) · [Doppelweg N216](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/variation/Herleitung.md) · [Abschlussgruppen N237](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/60955f803fcc42b5a6501bf2f79c3d84660fcb1c/research/rax_cqg/dust_collapse/x6_scale_n229_n238_v1_0/pruefung/bilanz/Herleitung.md)

**Ergebnis.** Die Schranke 144 gilt für genau einen gemeinsamen Seitenort in der untersuchten Familie. Mit mehreren vorbereiteten Seitenorten lässt sich ein gemeinsamer Schluss über beliebig viele Zwölferblöcke konstruieren. Bei endlicher Zeitgenauigkeit kommt es entscheidend darauf an, welche Uhren der Abschluss auslesen kann. Das sind statische Aussagen über vollständige, vorgegebene Angebote.

## N239 · Die ursprüngliche Rechnung

Alle nachfolgenden Zeiten sind relativ zu 13. Für eine freie Spalte j gilt mit A = 137/2, L = 4096·137/1062 und c = (1, −9, 16, −8, 0, …)

    Mⱼ = A + Σᵢ≺ⱼ c(nᵢⱼ) (tⱼ−tᵢ)²,     wⱼ = Mⱼ/L,     0 < Mⱼ < L.

n zählt alle strikt dazwischenliegenden Ereignisse. Die vier festen Anfangsgewichte bleiben 1/8. Für den Doppelweg liegen h bei t = 1/4 und die beiden k und ℓ je Paar bei v und λ. Im Programm heisst λ kurz w. Der q-Ort folgt auf beide ℓ, der r-Ort folgt auf q. Ihre Zeiten sind zunächst a = 1,7 und b = 1,8. Ein p folgt auf j ≥ 4 verschiedene e und erhält die eindeutige positive Wurzel uⱼ von

    uⱼ(A + j uⱼ²) = T,    T = 16 v K(v) − 16 t H ≈ 942,861001588336.

H und K sind die Spalten von h und k. Ihre Terme sowie die zwei Gleichungen für v, λ stehen in test.py. Wie in N216 wird zuerst die alte g-Zeit y durch rationale Halbierung eingeschlossen. Auf den einander gegenüberliegenden Seiten des bekannten Rechtecks wechseln 2F+G und G jeweils strikt das Vorzeichen. Stetigkeit und der mehrdimensionale Zwischenwertsatz liefern eine gemeinsame Wurzel. Man verwendet dieselbe Wurzel bei allen Breiten. So verschwinden die f- und g-Reaktionen. An jedem e ist die Änderung 16tH − 16vK + T = 0. Jeder Zweig gehört zu genau einem Paar und genau einem p. Von g bis q liegen bereits fünf Zwischenorte. Auch die e mit einem zusätzlichen Weg über p behalten ihre Nullreaktion, da beim Zählen des Intervalls bis s alle Zwischenorte berücksichtigt werden. Jeder Arm hat bis p mindestens vier Zwischenorte. Die 59 anderen Altwerte bleiben gegenüber der jeweils gleich breiten Ausgangsordnung erhalten.

Ein s mit allen p und r als direkten Eltern hat bei m Zweigen

    B(d;a,b) = (d−b)² − 9(d−a)² + 32(d−λ)² − 16(d−v)²
    Mₛ(d) = A + Σ über p (d−uⱼ)² + Σ über Paare B(d;a,b).

Es gibt 59 + 3m Altorte, 7m/2 Orte auf den Paarwegen, die p und ein s. Bei m = 18 und einem p sind es 178 einschliesslich des Kandidaten. Für d = 5,50 liegt sein Gewicht bei 1,013155519333. Die obere Gewichtsgrenze auf dem steigenden Ast wird bei d ≈ 5,483061174877 erreicht. Dort ist die strikte Zulässigkeit bereits verletzt.

## N240 · Andere Zeiten und unabhängige Fehler

Die 46 ungeordneten Grössenlisten ergeben sich durch Partition aller geraden m von 4 bis 18 in Teile ab vier. Die Teile dürfen ungerade sein. Geprüft ist je Liste ein gemeinsamer Schluss, unabhängig von der Paarwahl. In jeder Spalte dürfen alle q, r und s ihre Zeit einzeln um bis zu ε = 0,001 verfehlen. Die Seitenzeiten bleiben exakt. An den q und r werden die gesamten Intervalle geprüft. Mₛ wächst mit jedem a und fällt mit jedem b. Seine Ableitung nach d bleibt in diesen Testfenstern positiv. Die gleichzeitigen Extremfälle sind daher (d−ε, a−ε, b+ε) und (d+ε, a+ε, b−ε).

| d | Listen sicher zulässig | Gewichtsband bei einem p und 18 Zweigen |
|---|---:|---|
| 5,50 | 30/46 | [1,0110857852 … 1,0152259386] |
| 5,48 | 46/46 | [0,9955736055 … 0,9996890803] |
| 5,40 | 46/46 | [0,9346301275 … 0,9386468876] |

Für 5,50 liegen sämtliche 16 Listen bei 18 Zweigen vollständig oberhalb der Schranke. Das Verändern der Sollzeit ist eine andere Präparation.

## N241 · Ein p für alle

Wegen Mₚ = T/u folgt m = (Mₚ−A) Mₚ²/T². Die rechte Seite wächst für Mₚ > A. Aus der strikten oberen Gewichtsgrenze folgt

    m < (L−A)L²/T² ≈ 144,434930081404.

Eine vorgegebene Wahl erreicht alle 71 geraden Breiten 4 bis 144. Bis 16 ist u > 3,5 und d = 5,5 zulässig. Ab 18 ist u < 3,5 und wir setzen d = 4. Wegen 1 < B(4) < 2 ist dann 0 < Mₛ < A + 16 + 72·2 < L. Auch die stetige Alternative max(4, min(5,5, 2u−1,5)) wird intervallweise geprüft. Beide Regeln sind Versuchsvorgaben.

Die vollständige Rechnung mit transitiver Hülle zählt bei m = 144 insgesamt 997 Orte und 432 Zielnullen. Es gilt wₚ ≈ 0,999043 und wₛ ≈ 0,340587. Bei m = 146 verletzt bereits p die Schranke mit wₚ ≈ 1,003429. Das Verwerfen erfolgt vor der Geburt. Die Vollrechnung prüft die Reaktionen aller Orte, das Ausbleiben zusätzlicher Beiträge an den 59 Vergleichsorten, die Summenregel und die Übereinstimmung mit der reduzierten Spalte. Die exakte Begründung der Zielnullen steht in N239. Die Dezimalanzeigen sind gerundet.

## N242 · Eine lokale Regel mit offengelegtem Auswahlprinzip

Man gebe dem vorgeschlagenen s ausschliesslich seine Eltern und deren vollständige Vergangenheit mit Zeiten. Damit sind die letzte Elternzeit h₀ und die ganze quadratische Funktion Mₛ(d) bekannt. Im betrachteten Bereich steigt Mₛ nach h₀ strikt an. Bei allen 46 Listen ist schon die Ableitung der Paarklammer bei u₁₈ positiv und ihr zweiter Ableitungswert ist 16. Bei h₀ gilt Mₛ < L.

Sei U die spätere Lösung von Mₛ = L und D die grössere der beiden unteren Grenzen aus h₀ und der späteren Nullstelle von Mₛ, falls diese existiert. Das offene Zeitfenster ist (D,U). Als Zusatzprinzip fordern wir den grösstmöglichen Radius gegen beidseitige Ausführungsfehler. Der Abstand zur näheren Grenze ist min(d−D, U−d), eindeutig maximal bei (D+U)/2. Der Abstand ist ein Supremum für geschlossene Fehlerintervalle. Diese Mitte funktioniert in allen 46 Fällen bei exakten Meldungen und ±0,001 Fehler der Schlussuhr. Sie braucht weder eine Zielreaktion noch einen späteren Ort. Eine gemeinsame Verschiebung aller Uhren verschiebt die Wahl entsprechend. Die Namensreihenfolge spielt keine Rolle.

Das Kriterium der grössten Zeitreserve ist **gewählt**. Die Mitte folgt aus dem Kriterium. Keines der 46 Beispiele leitet das Kriterium aus der Wirkung ab. Der Test erkennt weder fehlende isolierte Angebote noch eine unvergleichbare Kopie. Das Auffinden der Kontakte und die Entstehung der p-Zeiten bleiben eigene Probleme.

## N243 · Unbeschränkte Breite mit einem Schluss bei exakten Zeiten

Wir wählen C ≥ 1 disjunkte p-Blöcke zu je zwölf e. Je Block können fünf Paare intern liegen. Die beiden übrigen Endpunkte dienen je einer Verbindung zum vorherigen und nächsten Block im Ring. Bei C = 2 gibt es zwei Verbindungen, bei C = 1 ein weiteres internes Paar. Damit entsteht genau eine Zusammenhangskomponente nach N234. Die Ringanordnung ist eine offen vorgegebene Kontaktstruktur. N242 verlangt deren Kenntnis vor der Erzeugung der Eltern nicht, setzt am Schluss aber ein vollständiges Angebot voraus.

Mit u = u₁₂ ≈ 3,840573476165 und denselben a, b für jedes Paar gilt

    F(d) = (d−u)² + 6 B(d;a,b),    Mₛ = A + C F(d).

F ist nach u streng steigend, bei 3,85 negativ und bei 4 positiv. Seine eindeutige spätere Nullstelle d* ≈ 3,928425631192 ergibt **für jedes C** exakt Mₛ = A und wₛ = 1062/8192. Hier ist s ein direkter Abschluss über p und r. Das strikte kleinere Gewicht für einen zweiten Zeugen betrifft eine andere Elternliste. Das Beispiel mit C = 3 hat 297 Orte und 108 Zielnullen. Allgemein gibt es 60 + 79C Orte und 36C Zielnullen. Die normierte Reaktion des letzten Ortes ist −A C F′(d*)/2 ≈ −4141,40465419 C. Sie wächst im Betrag linear. Für den unbegrenzten Satz gilt die exakte Wurzel, keine gerundete Dezimalzeit. Der Grad des Abschlusses wächst mit C.

## N244 · Wie viel bringt das Auslesen der Uhren?

Gleiche Geometrie wie N243. Jeder q- und r-Ort kann unabhängig um höchstens ε = 0,001 abweichen. Die gewählte Sollzeit d hat zusätzlich ihren eigenen Ausführungsfehler bis ε. Weitere Uhren bleiben exakt. Gesucht ist die grösste Blockzahl, für die überhaupt eine robuste Sollzeit existiert. d darf von C abhängen. Die Regel wird vorab festgelegt. Die Schwellen sind keine Schranken für beliebige Graphen.

| Information am s | höchstes C | Zweige | Breite bei C | Breite bei C+1 |
|---|---:|---:|---:|---:|
| Nur Sollwerte und Zahl der Blöcke | 681 | 8172 | 0,002005075191 | 0,001995696859 |
| Alle tatsächlichen q- und r-Zeiten | 2181 | 26172 | 0,002000823367 | 0,001999906949 |
| Exakte q und r als Kontrolle | 2183 | 26196 | 0,002000573521 | 0,001999658057 |

**Prüfkriterium.** Das garantierte offene Zeitfenster muss breiter als 2ε sein. Bei Gleichheit könnte ein geschlossener Fehlerbereich die verbotene Grenze erreichen. Ohne Ablesen erhält man die späteste untere Grenze aus q−ε, r+ε und die früheste obere Grenze aus q+ε, r−ε. In der Tabelle bezeichnet die Breite die Differenz dieser Grenzen vor Abzug der Fehlerreserve der Schlussuhr. Alle Werte folgen aus rationaler Halbierung. Das Programm prüft auch das Vorzeichen der unteren Spalte beim Zeitpunkt U−2ε.

**Mit Ablesen.** Für beliebige realisierte Zeiten setzen wir F = (Mₛ−A)/C. Sein Leitkoeffizient ist 49. Die Scheitelzeit liegt für alle Mischungen zwischen 2,69 und 2,70, wie sich durch Mitteln der Einzelzeiten im linearen Term ergibt. Damit liegt sie später als jedes r und früher als u. Die kleinste mögliche Funktion rechts der letzten r-Zeit ergibt sich bei lauter q−ε und r+ε. Insbesondere hat diese Wahl das kleinste Scheitelminimum f, denn man kann die Funktionen am jeweiligen Scheitel der anderen Wahl vergleichen.

Für C = 2181 und 2182 liegt bei 3,85 selbst die grösste Spalte unter null, beide Grenzwurzeln liegen rechts von u. Die tatsächliche Fensterbreite ist auf diesem Ast

    [√((L−A)/C − f) − √(−A/C − f)] / 7.

Sie wächst mit f, was nach Erweitern mit der Summe der Wurzeln direkt folgt. Somit liefert die kleinste Funktion tatsächlich den ungünstigsten Fall. Die Regel von N242 passt sich an die bereits realisierten Zeiten an. Für exakte q und r entfällt die Extremwahl.

**Warum zwei Tests je Grenze reichen.** Für jede feste homogene Fehlerwahl ist Mₛ bei kleinerer Blockzahl eine konvexe Kombination aus A und der Spalte bei grösserer Blockzahl. Ein zulässiges Zeitintervall bleibt also bei Verkleinerung zulässig. Für gemischte Realisierungen gilt die obige Scheitelabschätzung für alle C, solange beide Wurzeln rechts von u liegen. Die ungünstigste Breite ist dann mindestens die Breite bei C = 2181, weil beim homogenen Extremfall das Intervall mit abnehmendem C wächst. Wird die untere Grenze durch u ersetzt, ist der Abstand bis U grösser als 3,85−u > 2ε. Die homogene ungünstigste Wahl ist bei jeder Blockzahl tatsächlich möglich. Deshalb belegen die Nachbarprüfungen sowohl die Garantie bis zur Schwelle als auch das Versagen oberhalb.

Für die grossen Blockzahlen genügen die exakten reduzierten Quadrate. Ein Aufbau aller Einzelorte dieser Grenzfälle wurde nicht ausgeführt. Der Vorteil des Ablesens setzt exakte Kenntnis der realisierten Werte voraus. Messkosten, Rechenzeit, Zustellfristen, die physische Entstehung der Kontaktlisten und deren Rückwirkung sind hier offen. Eine heterogene Kontrolle bei C = 2181 setzt je die Hälfte der Paare auf die zwei extremen Fehlerwahlen und prüft die gewählte Mitte auf beiden Seiten. Die Aussage betrifft zulässige Uhren und keine dynamische Stabilität.
