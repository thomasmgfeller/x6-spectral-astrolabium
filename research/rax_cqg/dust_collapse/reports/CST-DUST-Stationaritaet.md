# CST-DUST · Stationäre Präparationen und ihre Vergröberung

**Mathematischer Rahmen und Prüfung des N28-Ausschlusses · 2. Dezember 2026**

Die stationären Staubfelder lassen sich als Lösungsmengen über endlichen präparierten Ordnungen beschreiben. Zwei N28-Beispiele bestimmen die Reichweite dieser Beschreibung. Die 1 200 Anbindungen einer gemischten Kette sind unter den veröffentlichten Bedingungen ausgeschlossen. Werden derselben schweren N23-Ausgangspräparation fünf unvergleichbare leere Empfänger hinzugefügt, erhält man dagegen eine stationäre N28-Fortsetzung der Staubfelder. Entscheidend sind die neue Ordnung, der Besetzungssektor und die Randpräparation.

## 1. Präparation und Lösungen

Eine Präparation $P$ enthält eine endliche Menge $X$ mit partieller Ordnung $\preceq$, die markierten Randereignisse, die freien Feldkomponenten, den Besetzungssektor, die Uhrfenster und die Parameter bzw. Parameterintervalle der Wirkung und des Geräts. Bei gegebener Präparation bezeichnen $s=(Y,w)$ die zu bestimmenden Uhr- und Gewichtsfelder. Frei variierende Modellparameter können als zusätzliche Komponenten geführt werden. Bei einer parametrischen Lösung ist anzugeben, ob sie für einzelne oder für alle Parameterwerte zertifiziert ist.

Die Indikatoren $C(x,y)=\mathbf 1_{x\prec y}$ und $L(x,y)=\mathbf 1_{x\lessdot y}$ der strikten Ordnung und der Überdeckungsrelation sind Elemente der rationalen Inzidenzalgebra. Die Faltung zweier ihrer Elemente summiert über $x\preceq z\preceq y$. Bei endlichem $X$ ist jedes Ordnungsintervall endlich. Die Felder leben in den hier untersuchten stationären Präparationen über $\mathbb R$. Rationale Intervallgrenzen und exakte Bruchrechnung zertifizieren Aussagen über diese reellen Felder. Die Rationalität eines Lösungszustands müsste separat bewiesen werden.

Sei $A(P)$ die Menge der Belegungen, welche Randdaten, Fenster, Besetzungsbedingungen und die geforderte strikte Uhrordnung erfüllen. Seien $U$ die freien Uhren, $V_+$ die frei variierten positiven Gewichte und $V_0$ diejenigen Nullgewichte, für die das gewählte Variationsproblem eine einseitige Bedingung verlangt. Mit der Vorzeichenkonvention des Empfängertests lautet eine passende Lösungsfaser

$$
S(P)=\bigl\{s\in A(P)\mid
G_i(s)=0\ (i\in U),\
D_j(s)=0\ (j\in V_+),\
D_j(s)\geq0\ (j\in V_0)
\bigr\}.
$$

An festgehaltenen Gewichten gehört nur die im jeweiligen Prüfvertrag vorgesehene Bedingung in diese Definition. So wird die Dichtezeile an der fest auf null gesetzten N23-Sonde 22 im betreffenden Sektor nicht variiert. An den neuen leeren N25-Empfängern ist ein strikt positiver einseitiger Dichtegradient nachgewiesen. Eine Gleichung $D_j=0$ an jedem Ereignis würde diese Lösung verwerfen. [Stationäre N23-Sonde, Abschnitte 2 und 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/Herleitung.md) · [Empfängererweiterung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/Herleitung.md)

## 2. Der bewiesene Ausschluss

Die hier betrachtete Familie geht von vier schweren N25-Ausgangsfällen mit je 300 Anbindungen aus. Die neuen Orte bilden hinter dem Empfänger $b$ die Kette $b\prec e\prec c\prec d$, mit $w_e=0$, $w_c,w_d>0$ und terminalem $d$. Die acht Randuhren und Randgewichte sowie die Kopplungen und Gerätekorrekturen liegen in ihren archivierten Bereichen. Für die alten inneren Uhren gilt der zusätzliche Spielraum $\pm1/1024$. PR #439 schloss 1 142 Anbindungen aus. PR #440 schloss die übrigen 58. [PR #439](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/439) · [Prüfvertrag und Herleitung von PR #440](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/Herleitung.md)

Für jeden dieser 58 Fälle $z$ ist ein ganzzahliger Vektor $\phi_z$ aus einem Register von neun Zeugen zugeordnet. Mit $J_{ij}=k_{ij}w_j(Y_j-Y_i)$ und $G_i$ als ausgehendem abzüglich eingehendem Strom gilt bei Fortsetzung von $\phi_z$ durch null am Rand

$$
\sum_i\phi_{z,i}G_i=\sum_{i\prec j}(\phi_{z,i}-\phi_{z,j})J_{ij}.
$$

Für jede Belegung, die die im Beweis hergeleiteten notwendigen Bedingungen des Falls erfüllt, gilt $\langle\phi_z,G\rangle\ge C_{0,z}>0$. Folglich ist $\lVert G\rVert_\infty\ge C_{0,z}/\lVert\phi_z\rVert_1$. Die kleinste der 116 registrierten normierten Schranken aus Uhrzeilen- und Kantenrechnung ist rund **0,000248646139**. Die Schranke gilt in den rohen Modelleinheiten für die 58 Restfälle. Sie misst weder eine Randsteifigkeit noch eine Wahrscheinlichkeit.

Die Koeffizientenabschätzung verwendet rationale Einschliessungen, notwendige projizierte Ungleichungen und fünf nichtnegative Produktgrössen. Nach deren Einführung hat die gewichtete Bilanz eine lineare Spaltendarstellung. Ein Verweis auf das Farkas-Lemma für das ursprüngliche nichtlineare Problem würde den entscheidenden Beweisschritt auslassen. Eine Linearisierung an einem Punkt sichert keine äussere Relaxation über der gesamten Box. Schon $x^2-1=0$ besitzt zwei reelle Lösungen, obwohl seine Linearisierung bei $0$ unlösbar ist. [Zertifikatsregister](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/Ergebnisse.json) · [Zeugen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/n28_gemeinsame_uhrbilanz_v0_1/Uhrzeugen.json)

## 3. Ein expliziter Übergang und ein N28-Gegenfall

**Satz für die archivierten N23-Feldzweige.** Sei $s$ ein zertifizierter schwerer oder leichter stationärer N23-Zustand aus dem Empfängertest. Man füge $r$ paarweise unvergleichbare maximale Empfänger an. Jeder erhält genau die alte Vergangenheit $\{i:i\preceq21\}$, Gewicht null und dieselbe Uhr $Y'=(7Y_3+9Y_7)/16$. Mit den dort verwendeten Staubfeldregeln ist diese Erweiterung $E_r(s)$ für jedes endliche $r\ge1$ wieder stationär.

**Beweis.** Jeder neue Empfänger ist maximal. Daher ändert sich kein altes Ordnungsintervall und damit kein alter Schichtkoeffizient. Die Gerätekopplungen auf alten Paaren bleiben dieselben. Jeder neue Strom endet an einem Empfänger mit Gewicht null. Die alte Uhrbilanz und alle alten Dichtezeilen bleiben erhalten, jede neue Uhrbilanz verschwindet. Zwischen einem alten Ereignis und einem neuen Empfänger liegt kein anderer Empfänger. Somit sind Uhrabstände und Dichtekoeffizienten an jedem neuen Ort dieselben wie im archivierten Zwei-Empfänger-Test. Die Uhrordnung ist strikt auf vergleichbaren Paaren. Der einseitige Dichtegradient liegt im gesamten geprüften Parameterrechteck über 12,4125 auf dem schweren und über 11,1208 auf dem leichten Zweig. [Archivierter Zwei-Empfänger-Beweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/empfang.py)

Für $r=5$ entsteht eine stationäre N28-Staubfeldpräparation mit 211 strikten Relationen. Dieses Beispiel widerlegt die umfassende Behauptung einer leeren Lösungsmenge für *jede* zugelassene Erweiterung, sobald die im Projekt verwendeten Vakuumempfänger zugelassen sind. Für die Ausschlussfamilie aus Abschnitt 2 bleiben alle 1 200 Ausschlüsse bestehen. Die neuen Orte tragen keine Materie. Eine gravitative Ordnungsamplitude, eine Schnittmasse oder eine Schalenfläche folgen aus der Konstruktion nicht.

Auf dem Bild von $E_r$ ist das Vergessen $R_r$ der neuen Empfänger wohldefiniert und $R_r E_r=\mathrm{id}$. Bei zwei Empfängern liefern beide Reihenfolgen des Vergessens dieselben alten Felder und dieselbe N23-Ordnung. **Negativkontrolle:** Wird bei festgehaltenen alten Feldern einer dieser terminalen direkten Nachfolger positiv besetzt, erhält $G_{21}$ den Zusatz $\sum_t w_t(Y_t-Y_{21})>0$. Die gemeinsame Neuvariation alter Felder ist eine andere Existenzfrage.

## 4. Welche Übergänge bilden ein projektives System?

Als Objekte eignen sich Präparationen einschliesslich solcher mit leerer Faser. Als geometrische Pfeile kommen injektive Abbildungen in Betracht, die die Ordnung erhalten und reflektieren und die geforderten Markierungen respektieren. Konvexität des Bildes ist eine zusätzliche Einschränkung. Sie würde bereits den N25-Seitenanbau mit $0\prec a\prec9$ ausschliessen, weil 0 und 9 alt sind und $a$ neu ist. Für jede betrachtete Klasse muss der Transport der Randdaten und Kopplungen ausdrücklich festliegen. [N25-Seitenanbau](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/2a9752926f3ee721f83c917c082e804f1bfce2dd/research/rax_cqg/dust_collapse/n25_seitliche_anbindung_v0_1/Herleitung.md)

Zu $f:P_\alpha\to P_\beta$ kann zunächst eine Relation zwischen feinen und groben Lösungen angegeben werden. Eine totale Abbildung $R_f:S(P_\beta)\to S(P_\alpha)$ erfordert für jede feine Lösung ein eindeutig vorgeschriebenes zulässiges Bild. Das kann auch auf einer begrenzten Familie bewiesen werden, wie in Abschnitt 3. Auf einer Kategorie mit solchen Übergängen wird $S$ kontravariant, wenn $R_{\mathrm{id}}=\mathrm{id}$ und $R_{g\circ f}=R_f\circ R_g$ gelten. Die Surjektivität von $R_f$ wäre eine zusätzliche Aussage darüber, welche groben Zustände sich heben lassen.

Für ein fest gewähltes gerichtetes Diagramm kohärenter totaler Übergänge ist

$$
S_\infty=\{(s_\alpha)_\alpha\in\prod_\alpha S(P_\alpha)\mid
R_{\alpha\beta}(s_\beta)=s_\alpha\text{ für alle }\alpha\le\beta\}.
$$

Eine leere Stufe erzwingt $S_\infty=\varnothing$ für dieses Diagramm. Bei einer endlichen Kette mit feinster Stufe bestimmt deren Zustand bereits die ganze kompatible Familie. Für ein gerichtetes System endlicher nichtleerer **Lösungsmengen** ist der Limes auch ohne surjektive Übergänge nichtleer. Die Endlichkeit von $X$ impliziert diese Voraussetzung nicht. Nichtleere kompakte Hausdorffsche Stufen mit stetigen Übergängen genügen ebenfalls, weil die Verträglichkeitsgleichungen im kompakten Produkt abgeschlossene Mengen mit der endlichen Durchschnittseigenschaft definieren. Die strikte Uhrordnung und offene Gewichtssektoren erfordern dabei eigene Kontrolle. Surjektivität genügt für eine abzählbare Kette nichtleerer Mengen, bei beliebigen gerichteten Indexmengen gibt es Gegenbeispiele. [Stacks Project, endliche Fasern](https://stacks.math.columbia.edu/tag/086J) · [Gegenbeispiel bei surjektiven Übergängen](https://stacks.math.columbia.edu/tag/0AKK)

Ein induktiver Limes der Ereignisträger beschreibt deren Zusammenfügung. Ein projektiver Limes der Lösungen beschreibt kompatible Feldfamilien. Ein Renormierungsfixpunkt setzt zusätzlich eine festgelegte Transformation mit einer Invarianzbedingung voraus. Für eine Lorentzsche Raumzeitapproximation braucht es geometrische Kriterien, etwa für Ordnung, Volumen und Skalierung. [Surya, *The causal set approach to quantum gravity*](https://doi.org/10.1007/s41114-019-0023-1)

## 5. Randgesetz, Stromtransport und Messwahrscheinlichkeit

$Y_2$ bezeichnet die Uhr am Randereignis 2. Ein mögliches Austauschgesetz für diese Uhr würde eine zusätzliche Randbedingung innerhalb einer Präparation definieren. Dafür müssen der relative Uhrmodus, eine Referenzuhr, der Austauschstrom zur Umgebung und die Kalibrierung feststehen. Eine Vorhersage an einer zurückgehaltenen zweiten Präparation prüft das Gesetz. Erst der Vergleich der Antworten auf zwei definiert verknüpften Stufen prüft die Vergröberung. Ein Span aus Einbettungen beschreibt die gemeinsame Struktur einer Regel. Er bestimmt weder die Abbildung der Feldlösungen noch ihre Gewichte.

Ein endlicher klassischer Übergangskern auf Lösungen erfüllt $K(s_\alpha\mid s_\beta)\ge0$ und summiert sich für jeden feinen Zustand über die groben Zustände zu eins. Dann ist $\mu_\alpha=K\mu_\beta$ eine Wahrscheinlichkeitsverteilung. Ein rechteckiger Kern auf Zustandspaaren ist eine Matrix zwischen zwei Räumen. In der Inzidenzalgebra des Produktposets hätte ein Argument die Form eines Intervalls zwischen *zwei* Produktpunkten. Ein positiver Übergangskern kann zudem keine allgemeine komplexe Phasenamplitude darstellen.

Auch ein massenerhaltender Kern kann die innere Strombilanz verletzen. Auf der Kette $a\to b\to c$ hat der Kantenstrom $(1,1)$ am Knoten $b$ Bilanz null. Die obere Dreiecksmatrix mit Spalten $(1,0)$ und $(1/2,1/2)$ hat positiven Träger auf den zulässigen geordneten Kantenpaaren und Spaltensummen eins. Sie liefert $(3/2,1/2)$. Der Betrag der Bilanz am mittleren Knoten ist jetzt eins. Ein hinreichender linearer Verträglichkeitstest lautet $\partial_\alpha P_1=P_0\partial_\beta$ mit getrennten Abbildungen auf Strömen und Knotenbilanzen und passend transportierten Randquellen. Die nichtlineare Stromformel und die Dichtebedingungen bleiben zusätzlich zu prüfen.

Für eine klassische Messverteilung braucht es ein positives normiertes Mass, messbare Beobachtungsabbildungen auf den **Zuständen** und projektiv konsistente Marginalen, also $(R_{\alpha\beta})_*\mu_\beta=\mu_\alpha$ für die festgelegten deterministischen Übergänge. Für die Messung am Limes muss auch $\pi_\infty$ als messbare Abbildung definiert sein. Ein normiertes Gleichzählmass existiert auf einer abzählbar unendlichen Faser nicht. Ist ein Grenzmass unter geeigneten Erweiterungsvoraussetzungen konstruiert, liefert sein Bildmass die Verteilung der gewählten Messgrösse. Eine quantenmechanische Wahrscheinlichkeit braucht zusätzlich eine Festlegung der Zustände und Messungen. Die Zustände $(|1\rangle\pm|2\rangle)/\sqrt2$ haben dieselben Basisgewichte. Der Projektor auf den Pluszustand unterscheidet sie mit Wahrscheinlichkeiten eins und null. Ein festes klassisches Bildmass dieser Basisgewichte kann diese Vorhersagen nicht liefern.

Im Historienansatz kann ein normiertes, biadditives, hermitesches, positiv semidefinites Dekohärenzfunktional $D$ angesetzt werden. Für eine endliche Partition mit $\operatorname{Re}D(A,B)=0$ zwischen verschiedenen Blöcken ergeben die Diagonalwerte $D(A,A)$ additive Wahrscheinlichkeiten auf der erzeugten Ereignisalgebra. Die Definition eines solchen Funktionals aus der Modellwirkung, seine Konsistenz unter Vergröberung und der Anschluss an die physische Messung sind eigenständige Aufgaben. [Sorkin, *Quantum Mechanics as Quantum Measure Theory*](https://arxiv.org/abs/gr-qc/9401003) · [Halliwell, *A Review of the Decoherent Histories Approach*](https://arxiv.org/abs/gr-qc/9407040)

### Prüfstand und Anschluss an P3

Für diese Methodenprüfung wurden die 58 Fallzuordnungen, die neun ganzzahligen Einsnormen sowie Nichtnegativität, Randuntergrenzen und Normierung beider registrierter Beweisformen mit exakten Brüchen nachgerechnet. Zusätzlich wurden die Ordnungen mit null bis fünf neuen Empfängern aus den archivierten N22-/N23-Relationen aufgebaut, die alten und neuen Intervallgrössen verglichen und die Dichtegrenzen aus den vier veröffentlichten Uhrboxen nachgerechnet. Die unabhängige Rechnung beginnt bei den publizierten Daten. Die ursprüngliche Zertifizierung der N23-Lösungen und die älteren Ausschlussläufe wurden hier als Vorresultate verwendet.

Für die nächste physikalische Prüfung eignet sich ein vorab kalibriertes Randgesetz mit gemeinsam neu gelösten Innenfeldern und einer vorab benannten Randstromvorhersage an der zweiten Präparation. Offen bleiben die Bindung an dieselbe äusserste mitbewegte Materie, ihre intrinsische Fläche zum physisch geeichten $T^*=5\sqrt5/6$ und die unabhängige positive Masseneichung. **P3 steht auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.** [Masseneichung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/434) · [Flächenprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/435)
