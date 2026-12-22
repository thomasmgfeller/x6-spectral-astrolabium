# Fester Schnitt und laufende Bilanz

## 1. Was zur Geburt verfügbar ist

Ein Schritt fügt ein neues maximales Ereignis mit seiner schon vorhandenen strikten Vergangenheit hinzu. Eine bestehende Relation, ihr Intervall, ihre Kopplung und beide schon vergebenen Feldwerte ändern sich dabei nicht. Die Rollenzuordnung, die Sonderkopplungen, die Quellen und die Reaktionsvorgaben gehören zum Modell. Im [Basismodell](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) ist $f_{ij}=w_j c_{ij}(t_j-t_i)$ und $J_i$ gleich Ausgang minus Eingang. Der Wert $f_{ij}$ lässt sich bei Geburt von j mit dessen kausaler Vergangenheit berechnen. Bei i allein ist er im Allgemeinen noch unbestimmt.

Wir fixieren $U=\{0,1,2,3,15,16,19\}$, die Vereinigung der beiden Vergangenheiten einschliesslich 3 und 19. Für i in U heisse $s_i$ die vorgeschriebene Reaktion, unabhängig vom Schalterzeichen s. Bei 0 und 1 steht sie mit der Anfangspräparation fest. An 2 kommt das Vorzeichen hinzu. Bei 3 gilt $s_3=2^{21}(t_3-19/6)-(W-2048)$ mit dem schon bei 2 verfügbaren W. Bei 15, 16 und 19 ist $s_i=0$. Der Algorithmus ändert keine bereits gesetzte Uhr und kein Gewicht.

## 2. Exakte Regel für jeden Zwischenstand

An jedem i in U entsteht die Meldung $(t_i,s_i+\sum_{k\prec i} f_{ki})$. Am Ziel j wird einmalig für jedes $i\in U$ mit $i\prec j$ ein Beitrag $f_{ij}$ vermerkt. Ein späterer Empfänger vereinigt die Meldungen seiner Eltern. Meldungen desselben Ursprungs werden nur einmal gezählt. Das ist kausal ausführbar mit festgelegten Identitäten und einem Speicher für die übermittelten Daten. Kein altes Ereignis muss nachträglich von seinem Nachfolger erfahren. Die angenommene Übertragung und die Speicherkosten werden nicht als physikalisch hergeleitet ausgegeben.

Sei P ein schon entstandener, nach unten abgeschlossener Teil und $B=P\cap U$. Für eine Auswertung an einem einzelnen Ort ist P auf dessen Vergangenheit einschliesslich dieses Ortes zu beschränken. Eine Gesamtauswertung auf einem beliebigen Zwischenstand ist ein mathematischer Vergleich. Für $i\in B$ und für eine Funktion p definieren wir

$$
 r_i(P)=s_i+\sum_{k\prec i} f_{ki}-\sum_{j\in P,\ i\prec j} f_{ij},\qquad
 C_p(P)=\sum_{i\in B,\ j\in P\setminus U,\ i\prec j} p(t_i) f_{ij}.
$$

Der Rest $r_i$ ist ein signierter noch offener Betrag. Sein Betrag ist weder monoton noch eine verbleibende Energiemenge. Mit $A_j(p)=\sum_{i\prec j} c_{ij}(t_j-t_i)[p(t_j)-p(t_i)]$ gilt identisch

$$
 C_p(P)+\sum_{i\in B}p(t_i)r_i(P)
 =\sum_{j\in B}\big[p(t_j)s_j+w_j A_j(p)\big].
$$

**Lokaler Beweis.** Bei einem neuen Ziel ausserhalb U ist jeder neue Beitrag zur ersten Summe gleich der Abnahme in der zweiten. Bei einem neuen Ort in U liefert seine Meldung den Term $p(t_j)s_j$ sowie die gewichteten Eingänge. Die Belastungen bei den Vorgängern tragen dieselben Eingänge mit negativem Vorzeichen und dem jeweils früheren Zeitfaktor bei. Die Differenz ist genau $w_j A_j(p)$. Die leere Menge beginnt bei null. Unvergleichbare Ereignisse schreiben verschiedene, additiv kombinierbare Meldungen. Damit ist die Identität unabhängig von der Reihenfolge. Der Beweis funktioniert auch mit nichtstationären Feldern.

**Wann gilt Erhaltung?** Sobald $U\subseteq P$, ist die rechte Seite konstant. Bei fertiger stationärer Lösung verschwindet jeder Rest einzeln. Dann entspricht die bereits gebuchte Summe dem bisherigen [Schnittwert](../ref/Schnitt.md). Für einen beliebigen, noch wachsenden Abschnitt gibt es dagegen keine solche Konstanz der unbereinigten Werte. Schon beim Übergang von U ohne 19 zu U ändert sich das gewichtete Moment um $\beta w_{19}\ne0$, obwohl bei 19 beide Nullgleichungen gelten. Beim Hinzufügen von 3 ändert sich die einfache Summe um $s_3$. Diese beiden Änderungen sind auf den Referenzzweigen linear unabhängig. Auch bei festem U ist die blosse Teilsumme in P = U null und am Schluss im Allgemeinen ungleich null.

## 3. Welche Information tatsächlich übertragen werden muss

Q verwendet $p=1$, K die Funktion $g(x)=(x-19/6)(x+19/6-\gamma)$ des [Schnittsatzes](../ref/Schnitt.md). Der Koeffizient $\gamma=-A_{16}(x^2)/19$ kann erst bei 16 lokal bestimmt werden. Deshalb erfasst [geburt.py](geburt.py) zunächst die Basis $1,x,x^2$. Erst am Ort mit der Meldung von 16 wird projiziert. Die frühe Auswertung setzt keine Verfügbarkeit der Zukunft bei 3 voraus.

Bei exakten F-Gleichungen in 16 und 19 gilt $A_{16}(g)=0$ und $\beta=A_{19}(g)\approx-38.011227476$. Damit genügen bei bekannten Anfangsreaktionen und W zwei getrennte Meldungen. 3 kann $s_3$ senden, 19 den Betrag $\beta w_{19}$. Die Anfangsuhren und die beiden eindeutig aus F bestimmten Uhren bei 16 und 19 sind aus der entsprechenden Vergangenheit zugänglich. Für die Zusammenführung gilt mit $C_0=\sum_{i=0}^2[g(t_i)s_i+A_i(g)/8]$

$$
 Q=s_0+s_1+s_2+s_3,\qquad
 K=C_0+g(t_3)s_3+A_3(g)/8+\beta w_{19}.
$$

Die direkte Funktion **frueh** prüft dies ohne spätere Felder und ohne das Gewicht 16. Die lokal bei 16 eindeutige Nullstelle wird für die Testauswertung 240-mal rational halbiert, bei 19 genügt eine lineare Gleichung. Die Identität ist für exakte Wurzeln bewiesen. Beim numerischen Vergleich der 180 Läufe mit der Summenformel ist Q gleich, die K-Differenz kleiner als $10^{-47}$.

Die minimalen gemeinsamen Nachfolger in den Doppelreferenzen sind 7 und 23, in N26 ausserdem 24. Erst dort können diese getrennten lokalen Meldungen zusammen vorliegen. Die direkt von aussen aufaddierten Beiträge sind später verfügbar. Für die Doppelreferenz liefert jeder der drei maximalen Orte 10, A und B einen eigenen Beitrag, und keiner kennt die beiden anderen. Die vollständige direkte Kontrolle benötigt eine externe Zusammenführung oder einen weiteren Empfänger, der alle drei erreicht. Die zeitigere Sollauswertung ist ohne diese direkte Kontrolle möglich.

## 4. Was die Rechnung ausschliesst

Legt man zwei Sollwerte im Voraus fest, erhält man aus den obigen Gleichungen zunächst $t_3$, dann $w_{19}$ eindeutig zurück. Ihre freie Vorgabe ist daher keine Erklärung, weshalb genau die Referenzwerte entstehen. Vor diesen beiden Entscheidungen haben die [drei fortsetzbaren Zustände](../grenzen/grenzen.md) identische lokale Eingaben und verschiedene Zielwerte. Eine Regel, die nur eine dieser Fortsetzungen zulässt, verlangt ein Auswahlgesetz. Die hier erprobte [Paarregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.md) ist eine solche Zusatzannahme für den Rand. Sie beseitigt die Kalibrierung der frühen Felder nicht.

Umgekehrt reicht die Gleichheit der beiden Projektionen allein nicht für vollständige Stationarität. Fünf linear unabhängige Störrichtungen der sieben Reaktionszeilen in U können bei festen Uhren unerkannt bleiben. Die [Rangprüfung](../rang/rang.md) verändert äussere Gewichte und prüft genau diese Fehlersituation. Sie widerspricht dem Schnittsatz für bereits stationäre Lösungen nicht.

## 5. Umfang der Prüfung

[probe.py](probe.py) verwendet die Felder der Rollen unter 23 aus I1.6 als Testeingabe. Der Prüfaufbau kennt die ganze Ordnung. Die Methoden für die lokalen Entscheidungen in [geburt.py](geburt.py) erhalten nur die benannten früheren Daten. Sie laden weder die Feldtabelle noch eine spätere Ordnung. Die vollständigen Felder des Prüflaufs dienen der unabhängigen Kontrolle der Gleichungen. Die sechs Familien umfassen je 27 Parameterkombinationen und drei Versätze am Kontrollpunkt. Die Versätze verändern die Gesamtwerte nicht.

Am Kontrollpunkt jeder Familie werden alle Ideale geprüft. N25 mit zwei Enden hat 506 Zwischenstände, davon 215 ab U. N26 besitzt 518, davon 227 ab U. Die Zahl der möglichen Reihenfolgen beträgt 11 713 528 128 bzw. 55 299 285 696. Die Rechnung zählt sie rekursiv nach letztem Ort. Sie führt nicht jede Reihenfolge einzeln aus. Die Induktion in Abschnitt 2 deckt sämtliche Reihenfolgen ab. [band.py](band.py) behandelt die neuen späten Feldoperationen zusätzlich auf allen sechs vollständigen Eingabequadern.
