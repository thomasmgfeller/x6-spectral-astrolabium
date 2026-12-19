# Was der Entwurf für X6-SCALE tatsächlich beweist

<div class="lead">

Die endlichen Ergebnisse von S1 bis S4 sind reproduzierbar. Der Entwurf ändert die Wirkung, die Eingabedaten und den Begriff der Zeit. Seine Verallgemeinerung zu einem dynamischen, kosmologischen und quantenmechanischen Modell ist in beiden Fassungen unvollständig. Mehrere Schlussfolgerungen lassen sich widerlegen.

</div>

<div class="finding">

**Entscheidung für das Forschungsprogramm**

Die korrigierte Symmetrieaussage und die endliche Rollenklassifikation können übernommen werden. Die neue Tanh-Kopplung scheitert als Ersatz für die zwei aktiven Leserlinks in der stationären Variante A. Der Ausschluss gilt für jede feste Breite $\sigma>0$. Die vorgeschlagenen S5- und S6-Aussagen bleiben Hypothesen oder müssen verworfen werden. P3 bleibt auf HOLD.

</div>

<nav aria-label="Kapitel">
<a href="#basis">01 · Originale</a> <a href="#ordnung">02 · Ordnung</a> <a href="#paar">03 · Paarregel</a> <a href="#wachstum">04 · Wachstum</a> <a href="#zusaetze">05 · Ergänzungen</a> <a href="#grenze">06 · Kontinuum</a> <a href="#quanten">07 · Quantenmass</a> <a href="#messung">08 · Messungen</a> <a href="#weg">09 · Weiterarbeit</a> <a href="#quellen">10 · Belege</a>
</nav>

## 01 · Welche Fassung geprüft wurde {#basis}

Geprüft wurden der eingereichte Grundtext, die zweite Fassung von Kapitel III und IV sowie alle vier Nachträge. Die Nummerierung der längeren Fassung hat Vorrang. Die erste Definition 6 entspricht dort Definition 9. Die Propositionen 3–5 entsprechen den Sätzen 4–6. Die Bezeichnungen S5 und S6 beziehen sich hier auf die eingereichten Vorschläge. Die herangezogenen Projektquellen reichen bis [S4, Beitrag 576](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/576).

| Projektstand | Im Original nachgewiesen | Abweichung des Entwurfs |
|:--|:--|:--|
| [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) | Stationäre Wirkung mit Zielgewichten, Zeitfeld, Stellern, Hilfsimpulsen und offenen Randreaktionen | Neue Linksumme aus zwei Impulsen und einer Zeitdifferenz |
| [S2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) | Zwei Auslesegesetze und eine intern gewählte Breite | Neue Funktion der beiden einzelnen Abstände zum Leser und eine unbelegte Sekundenangabe |
| [S3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/575) | Rollen, Linktypen und feste Orientierung als drei getrennte Aufgaben | Die Unterscheidung der letzten beiden Aufgaben fehlt an entscheidender Stelle |
| [S4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/576) | Stationäre Paarantwort in N25 und N26, Schranken für konstante Kopplungen | Ein Wachstumsgesetz und der Grenzübergang werden hinzugefügt |

### Rekonstruktion der Referenz

Im dimensionslosen A7-Sektor enthält die archivierte Wirkung von S1

$$
\begin{aligned}
\mathcal I_A={}&g_D B-\tfrac12\sum_j w_j F_j
-\tfrac{s}{2}[(t_3-19/6)^2+(t_7-7)^2]\\
&+(W-2048)t_3-\pi^\top(t_Z-\tau)
+\tfrac{1}{2K}\pi^\top (I+\mathbf1\mathbf1^\top)\pi,\\
F_j={}&19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2.
\end{aligned}
$$

Dabei sind $B$ die geometrische Intervallsumme, $Z=(15,17,20,22)$ die vier Orte mit Gewicht null und $s=2^{21}$. Erst nach der unabhängigen Variation wird $\pi=p$ gesetzt. Der Faktor $w_j$ gehört zum Ziel. Die Matrix enthält **alle vergleichbaren Paare** mit Grundwerten $b(k)=(1,-9,16,-8,0,\ldots)$ für $k$ offene Zwischenereignisse. An vier Links gilt $1-10^{-11}$, daneben gelten $c_{22,7}=-81/8$ und $c_{22,21}=20225/256$. Auch N26 verwendet die feste Archivgrösse $10^{-11}$.

Die neue Definition 8 der längeren Fassung ändert den Feldraum und streicht diese Struktur. Schon der vorgeschlagene Bereich $[1-\varepsilon,1]$ für aktive Links kann die beiden Sonderwerte nicht abbilden. Für inaktive Links fehlt im Entwurf ein Wert. Die frühere skalare Probe $\Phi$ und die neue ternäre Ladung $\phi$ haben verschiedene Definitionen.

**Ergebnis der Nachrechnung.** Die vollständigen Originalprüfungen S2 einschliesslich S1 und Autonomie 7 sowie S3 und S4 liefen erfolgreich. Unter anderem wurden 22 S1-Fälle, 1’210 Gradientenkomponenten, 976 abgeschlossene Teilmengen der beiden Ordnungen und acht duale Zertifikate geprüft. Diese Resultate sind projektinterne Reproduktionen. Sie bescheinigen weder eine externe Replikation noch einen maschinenformalisierten Beweis.

## 02 · Satz 1 und Proposition 1 {#ordnung}

### Der korrigierte Ausschluss

Definitionen 1–3 sind als Ordnungskonventionen brauchbar. In Definition 4 wird eine partielle Markierung durch $\bar\mu:E\to\Sigma\cup\{\bot\}$ mit eigenem Symbol für „unmarkiert“ ersetzt. Ihr Träger ist $\{x:\bar\mu(x)\ne\bot\}$. Alternativ muss jeder Isomorphismus die Definitionsmenge erhalten. Für eine gemeinsame Regel über verschiedene Ordnungen verlangt Axiom 1 Invarianz unter Isomorphismen der markierten abgeschlossenen Vergangenheiten mit ausgezeichnetem Ziel und ausgezeichnetem Eingang.

| Aus den Originalrelationen rekonstruiert | N25 | N26 |
|:--|--:|--:|
| Strikt vergleichbare Paare | 190 | 205 |
| Links | 40 | 45 |
| Geometrische Summe $B$ | 46 | −48 |
| Direkte Nachfolger von 17 und von 20 | 18, 22 | 18, 22 |

Die strikte Zukunft beider Quellen lautet in N25 $\{7,8,9,10,18,21,22,23,24\}$, in N26 kommt 25 hinzu. Die Beweiszeile mit der alleinigen Zukunft $\{18\}$ ist falsch. Für die Schlussfolgerung genügt sogar die kleinere Struktur

$$J^-[18]=\{0,1,2,15,16,17,18,20\}.$$

**Beweis.** In diesem Ideal haben 17 und 20 je die Vergangenheit $\{0\}$, denselben einzigen Nachfolger 18 und dieselbe leere Marke. Die Transposition vertauscht die ausgezeichneten Eingänge, fixiert den Leser und erhält alle übrigen Daten. Axiom 1 erzwingt $c_{17,18}=c_{20,18}$. Die verlangte Orientierung ist aus diesen Daten ausgeschlossen. Der Tausch erhält ausserdem die vollständigen archivierten Ordnungen. Die Aussage gilt für die reine markierte Ordnung. Mitgeführte ungleiche Impulse oder Uhren ändern diese Voraussetzung.

### Minimalität unter der S3-Aufgabenstellung

| Sollausgabe aus dem Archiv | Minimale Markierungen in $M_0$ | Zulässige Auswahlen |
|:--|:--|--:|
| Eigene S2-Rolle bei Geburt | $\{1,3\}$ | 8 von 32 |
| Linktyp am jeweiligen Ziel, Quellenpaar ungeordnet | $\{3\}$ | 16 von 32 |
| Feste orientierte A7-Werte | keine | 0 von 32 |

Ohne Marke an 1 sind die Geburtsideale von 1 und 17 isomorph. Ohne Marke an 3 gilt dies für 3 und 15. Beide Paare verlangen verschiedene Rollen. Für die Linkaufgabe bildet der Isomorphismus $3\mapsto15,\ 4\mapsto16$ bei festem $0,1,2$ die beiden ausgezeichneten Links aufeinander ab. Ihre Sollklassen sind verschieden. Die Aussage über Ereignisrollen benötigt die Kovarianz auch für Rollenfunktionen. Axiom 1 allein handelt von Kopplungen.

**Konstruktive Hinreichendheit.** Die zusätzliche Rechnung verwendet als Eingabe nur ein Markierungsbit und die Multimenge der bereits berechneten Elternsignaturen. Für einen Link wird das Paar aus Quell- und Zielsignatur verwendet. Bei erfolgreicher Klassifikation trägt jede identische Signatur in beiden Ordnungen dieselbe archivierte Sollausgabe. Damit existiert auf den vorliegenden Fällen eine invariante Regel. Der Code braucht keine vollständige Isomorphieinvariante zu sein, weil für die negativen Fälle die genannten Isomorphismen vorliegen. Alle 96 Urteile stimmen mit S3 überein. Die Markierungen trennen **Rollentypen**, keine individuellen Identitäten. Der alte S2-Decoder allein liefert nach blossem Löschen von Marken diese Minimalität nicht.

## 03 · Die neue Paarregel im entscheidenden Test {#paar}

### Direkter Vergleich zweier Kopplungen

Setze $a=t_{18}-t_{20}>0$, $x=t_{20}-t_{17}>0$, $u=e^{-2a/\sigma}$ und $v=e^{-2(a+x)/\sigma}$. Für die zwei aktiven Links folgt aus der Tanh-Regel exakt

$$
c_{17,18}-c_{20,18}
=-\varepsilon(N)\frac{u-v}{(1+u)(1+v)}.
$$

Das Vorzeichen und die führende Näherung in Proposition 2 stimmen. Da beide Tanh-Werte zwischen null und eins liegen, gilt aber

$$
-\tfrac12\varepsilon(N)<c_{17,18}-c_{20,18}<0.
$$

Im behaupteten Sättigungsbereich ist der Unterschied sogar exponentiell klein. Für $N\ge25$ ist $\varepsilon(N)\le10^{-11}$. Auch bei beliebigen endlichen Zeitargumenten einschliesslich des Indikators ist der Betrag stets kleiner als $\varepsilon(N)$. Die exakte A7-Differenz wird deshalb nie erreicht. Aus einer eindeutigen deterministischen, kovarianten Berechnung auf symmetrischen Ausgangsdaten folgt zudem $t_{17}=t_{20}$. Ein ungleiches Uhrenpaar muss als Zusatzdatum, durch eine Zweigwahl oder durch einen spezifizierten Zufallsmechanismus erklärt werden.

### Strenger Ausschluss bei vollständiger Paarvariation

<div class="finding">

**Eigener Prüfsatz.** Bleiben alle übrigen Terme der S1-Wirkung und die A7-Präparation erhalten, und werden nur die zwei aktiven Leserlinks durch Axiom 4 mit fester Breite ersetzt, so gibt es unter den nachstehenden Voraussetzungen für $\Delta p\ne0$ keine stationäre Lösung. Der Satz umfasst alle 22 archivierten Präparationen. Er entscheidet die abweichende Wirkung aus Definition 8 nicht.

</div>

**Voraussetzungen.** Es gelten die Gewichtsbedingungen von S1, $K\ge2^{21}$, $\tau_{17}=\tau_{20}$, $\pi=p$ nach exakter Impulsvariation, $t_{18}>\max(t_{17},t_{20})$, $0<\varepsilon(N)\le10^{-11}$ sowie feste $N,\sigma>0$. Beide Links bleiben bei der Variation aktiv. Mit $\Delta p=p_{20}-p_{17}$ gilt $x=\Delta p/K$. Bei festem Paarmittel und festgehaltenen übrigen Feldern setze

$$
D=t_{18}-\tfrac12(t_{17}+t_{20}),\quad y_\pm=D\pm x/2,\quad
g(y)=y^2[1+\tanh(y/\sigma)].
$$

Verglichen mit der gemeinsamen Grundzeile mit beiden Leserwerten eins ist der Zusatz in der Vorzeichenkonvention von S1

$$U(x)=\frac{\varepsilon(N)w_{18}}4[g(y_+)+g(y_-)].$$

Der S1-Grundwert $L=\sum_j b_{20,j}w_j$ ergibt sich durch Intervallzählung zu

$$L=16w_7-8w_8+w_{18}-9w_{21}+w_{22}+16w_{23}+b_*w_{24},$$

mit $b_*=-8$ für N25 und $16$ für N26. Dabei ist $w_{22}=0$. In N25 gilt $w_{24}=2^{-20}$ und $16w_7>8\cdot2^{-20}$. Da $0<w_8,w_{21}<1$, folgt für beide Ordnungen $L-w_{18}>-17$.

**Beweis.** Für die dimensionslosen Zeitresiduen $R_i=\partial\mathcal I/\partial t_i$ liefert die Differenz der beiden Quellzeilen

$$R_{20}-R_{17}=-(K+L)x+2U'(x).$$

Die eingehenden Terme verschwinden wegen der Quellgewichte null. Die gemeinsamen ausgehenden Terme ergeben $-Lx$, die Impulse $-\Delta p$, die Kettenregel liefert $2U'$. Für $z=y/\sigma>0$ ist

$$g''(y)=2(1+\tanh z)+4z\,\mathrm{sech}^2 z-2z^2\tanh z\,\mathrm{sech}^2 z\le6,$$

denn $\cosh^2z\ge1+z^2\ge2z$. Der Mittelwertsatz für $g'$ zwischen $y_-$ und $y_+$ liefert bei $x\ne0$

$$\frac{2U'(x)}x=\frac{\varepsilon(N)w_{18}}4g''(\eta)\le\tfrac32\varepsilon(N)w_{18}.$$

Daher ist $K+L-2U'(x)/x>K-17>0$. Beide Residuen können nicht zugleich verschwinden. Für die kleinste archivierte Impulsdifferenz $1{,}901\cdot10^{-14}$ und alle grösseren Beträge folgt sogar

$$
\max(|R_{17}|,|R_{20}|)>
\frac{|\Delta p|}{2}(1-17/2^{21})>9{,}5049\cdot10^{-15}.
$$

**Reichweite.** Eine absolute Prüftoleranz von $10^{-12}$ könnte den Widerspruch übersehen. Die Schranke setzt die exakt erfüllte Impulsvariation voraus. Der Nachweis verwendet die vollständige Ableitung der zeitabhängigen Kopplung. Die in S4 dokumentierten Grenzen von 98,54 % und 99,09 % betreffen konstante Paarwerte beim grössten geprüften $d$ und wurden hier nicht auf die Zeitregel übertragen.

**Was offen bleibt.** Die symmetrische S4-Zusatzwirkung $U=\varepsilon w_{18}\max(y_+^2,y_-^2)/2$ hat bei $x=0$ einen Knick und wählt die frühere Uhr. Die endliche S2-Regel hängt direkt von der kleinen Differenz $x$ ab. Beide entgehen dem soeben bewiesenen Ausschluss. Die physikalische Herkunft und Auflösung der ungleichen Quelluhren bleiben offen.

## 04 · Wachstum, Staubladung und Variation {#wachstum}

### Definition 5 und Axiome 2–4

Das Objekt $(E,\prec,t,p,\phi)$ ist ein Fünftupel. Bei fortbestehender Markierung muss auch $\mu$ geführt werden. Archivnamen sind keine Geburtsindizes. Beispielsweise verlangen $20\prec18\prec7$ eine andere Reihenfolge der Geburten. Bei Wachstum durch Hinzufügen maximaler Elemente bleibt die alte Ordnung unverändert. Die unmittelbaren Eltern eines neuen Punkts müssen eine Antikette bilden. Ihre abwärts abgeschlossene Hülle bestimmt die strikte Vergangenheit. Die Familie lokal endlicher Ordnungen in Definition 1 ist grösser als die Klasse, die sich so aus endlichen Anfängen in abzählbar vielen Schritten erzeugen lässt.

Die Grösse $S_{\mathrm{lokal}}$ ist nicht festgelegt. Der Entwurf legt ausserdem weder die neuen $t_n,p_n$ noch die Auswahl bei mehreren Lösungen fest. Ein wechselseitig abhängiges System von Bedingungen benötigt einen Existenz- und Auswahlbeweis. Die Stationarität einer Summe und die Stationarität jedes Summanden sind verschiedene Forderungen.

Axiom 4 hängt von der Gesamtgrösse $N$ ab. Ein zusätzliches unvergleichbares Ereignis verändert bei unveränderter Leservergangenheit den Wert einer aktiven Kopplung mit positivem Zeitabstand. Damit widerspricht die Regel der behaupteten Vergangenheitseigenschaft, wenn $N$ die spätere Endgrösse desselben Wachstums ist. Als vorab festgehaltener Parameter einer Modellfamilie ist $N$ möglich. Eine laufende Geburtsnummer wäre bei umsortierbaren Geburten ebenfalls begründungspflichtig.

### Die tatsächlich definierte Variation

Halte die Ordnung, $N$, die Aktivitätsklassen und die diskreten Felder fest. In einem Bereich konstanter Vorzeichen und für aktive Links setze $s=t_j-t_i$, $F(s)=s c(s)$, $z=s/\sigma$. Für den ersten Summanden von Definition 8 folgt

$$
F'(s)=1-\frac{\varepsilon(N)}2[1+\tanh z+z\,\mathrm{sech}^2 z].
$$

Obwohl $c(0)=1$ einen Sprung gegenüber dem Grenzwert $1-\varepsilon/2$ hat, besitzt $F$ dort die Ableitung $1-\varepsilon/2$. An Veränderungen der Vorzeichen ist die Gesamtwirkung im Allgemeinen nicht differenzierbar. Mit $i\to j$ für einen Link und $F_{ij}=F(t_j-t_i)$ gilt für den aktiven Anteil

$$
\begin{aligned}
\partial_{t_v} S_{\mathrm{Link}}&=p_v\left(\sum_{i\to v}p_i F'_{iv}-\sum_{v\to j}p_jF'_{vj}\right),\\
\partial_{p_v} S_{\mathrm{Link}}&=\sum_{i\to v}p_i F_{iv}+\sum_{v\to j}p_jF_{vj}.
\end{aligned}
$$

Weil $|z|\mathrm{sech}^2z\le1/2$, gilt $F'\ge1-5\varepsilon/4>0$ im geprüften Bereich. Falls der einzelne aktive Linkterm das gesuchte lokale Funktional sein soll, verschwindet $p_i p_n F'$ bei zwei von null verschiedenen Impulsen nie. Bei $p_n=0$ verschwindet die Ableitung für jeden solchen Kandidaten. Zwei vergleichbare Kandidaten können aber nicht beide Link-Eltern sein. Die Variation der Gesamtsumme enthält dagegen ausgehende, also spätere Beiträge. Aus keiner dieser Rechnungen folgt das geforderte Wachstumsgesetz.

### Axiom 3 und Definition 8

Bei vorgegebenen Uhren sind alle Beiträge von Eltern mit $\phi_i\ne0$ aktiv. Beiträge mit $\phi_i=0$ können für die Vorzeichenregel ausgelassen werden. So lässt sich diese Regel ohne Zirkelschluss auswerten. Der Wirkungsterm $p_i p_j(t_j-t_i)c_{ij}$ benötigt trotzdem eine Definition auch für inaktive Links.

**Keine Erhaltung.** Ohne vorgegebene Quellen startet jedes minimale Ereignis mit null. Induktion ergibt auf endlichen Ordnungen $\phi\equiv0$. Mit einer Quelle $+1$ und zwei direkten Kindern kopiert die Regel bei positiven Gewichten zweimal $+1$. Die Ladungssumme auf dem späteren Schnitt ist dann zwei statt eins. Ein Erhaltungssatz bräuchte etwa Linkströme und eine Bilanz der Zu- und Abflüsse einschliesslich Quellen.

**Fehler des Multiplikators.** Schreibe $s_j=\mathrm{sgn}(\sum_{i\to j}c_{ij}\phi_i)$. Dann ist $\phi_j(\phi_j-s_j)\in\{0,1,2\}$. Ein minimales Element eines nichtleeren Ladungsträgers hat $s_j=0$ und trägt eins bei. Erzwingt man durch Variation des einen Multiplikators die Summe über alle Ereignisse zu null, bleibt daher nur $\phi\equiv0$. Nimmt man Randquellen aus, verschwindet der einzelne Summand fälschlich auch für $s_j=1,\phi_j=0$.

**Korrektur.** Für die vorgegebenen Randorte $B_0$ ist

$$\sum_{j\notin B_0}(\phi_j-s_j)^2=0$$

äquivalent zur lokalen Vorzeichenregel abseits des Randes. In einer Quantensumme kann man dazu direkt den zulässigen Historienraum einschränken. Ein fester endlicher Multiplikator im Phasenfaktor erzwingt die Gleichung nicht. Auch diese Korrektur liefert noch keine Ladungserhaltung.

## 05 · Die vier späteren Ergänzungen {#zusaetze}

### 5a und 5b · Kettenlänge und Valenz

**Gegenbeispiel für das Fenster.** Bei Zählung der Schritte hat jeder Link Kettenlänge eins, denn ein dritter Punkt auf der Kette wäre ein Zwischenereignis. Damit ist $\Delta\tau_{\mathrm{int}}=\ell$ auf jedem Link in Einheiten $c=1$. In Sekunden wäre eine Längeneinheit durch $c$ zu teilen. In der vorgeschlagenen Definition gilt exakt

$$
\mathcal L^-_{\tau_c}(y)=
\begin{cases}
\varnothing & \tau_c<\ell,\\
\mathcal L^-(y)&\tau_c\ge\ell.
\end{cases}
$$

Das Fenster behält alle oder keine Eltern. Eine Antikette beliebig vieler Quellen direkt unter einem gemeinsamen Ziel ist lokal endlich. In Definition 1 sind sogar abzählbar unendlich viele solche Quellen erlaubt. Bei endlicher Sukzession ist jede einzelne Elternmenge ohnehin endlich, doch die Valenz ist über alle Grössen unbeschränkt. Bereits in den Originalen haben sämtliche 85 Links denselben Kettenabstand.

**Weitere Folge.** Ohne Zusatzfluktuation würde 5a beide aktiven Leserlinks identisch gewichten. Eine Fluktuation braucht ein gemeinsames Gesetz, Kovarianz und eine Herkunft. Wenn die Kopplung nur von der Ordnung abhängt, entfällt ausserdem ihre Zeitableitung. Wird die Zeitdifferenz auch im Linkterm ersetzt, entfällt dort die gesamte Zeitvariation. Die Varianten sind getrennt zu rechnen.

Die maximale Kettenlänge ist ein paarweiser Ordnungsabstand. Sie ist weder der Myrheim–Meyer-Ordnungsanteil noch allgemein die Differenz eines einzigen Uhrpotentials. Zwei gesättigte Wege von $a$ nach $d$ mit zwei bzw. drei Links würden bei einheitlicher Uhrdifferenz je Link zugleich $2\ell$ und $3\ell$ verlangen. Unabhängigkeit von Ereignisnamen beweist keine Lorentz-Invarianz einer Dynamik. Für die unbegrenzte Minkowski-Sprinkling-Situation gelten zudem echte Einschränkungen für die kovariante Auswahl endlich vieler Nachbarn [5].

### 2a · Ein beweisbarer Ersatz für die Stabilitätsbehauptung

Eine Spinglasphase ist durch die gerichtete Vorzeichenregel nicht definiert. Es fehlen ein Ensemble, eine präzise Ordnungsgrösse und ein Grenzregime. Die einzelne Eingangsvalenz ist auch kein Mittelwert. Die behauptete Äquivalenz mit einer Schwelle $k^{-1/2}$ ist unbelegt.

**Lokaler Robustheitssatz.** Sind $m$ positive und $q$ negative Eltern fest und dürfen ihre Gewichte unabhängig im Intervall $[1-\varepsilon,1]$ variieren, so hat die gewichtete Summe die exakte Spannweite

$$[(1-\varepsilon)m-q,\ m-(1-\varepsilon)q].$$

Beide Endpunkte folgen durch gegensinnige Extremwahl. Für $m\ne q$ bleibt das strikte Mehrheitsvorzeichen für alle zulässigen Gewichte genau dann erhalten, wenn

$$|m-q|>\varepsilon\max(m,q).$$

Für die eingeschränkte Zeitregel ist dies hinreichend. Für $m=q>0$ können bei frei variierenden Gewichten schon beliebig kleine Abweichungen beide Vorzeichen erzeugen.

**Gegenprobe ohne Gleichstand.** Wähle $N=10^{24}$, $k=N-1$, $m=N/2$, $q=m-1$ und $\alpha=1/2$. Dann ist $\varepsilon=5\cdot10^{-23}$ und $\varepsilon\sqrt k<5\cdot10^{-11}$. Die positiven Quellen erhalten den dimensionslosen Zeitabstand $\ln3$, die negativen $\tfrac12\ln(3/2)$. Der Tanh-Faktor $(1+\tanh z)/2$ beträgt damit $0{,}9$ bzw. $0{,}6$. Aus der ungewichteten Summe $+1$ wird $1-\varepsilon(0{,}3m+0{,}6)<-6$. Der umgekehrte Tausch ergibt eine positive Summe. Das widerlegt die allgemeine lokale Stabilitätsdeutung der Schwelle. Über eine thermodynamische Phase entscheidet die Probe nicht.

### 10 · Kovariante Observablen

Die Invarianzforderung ist sinnvoll. Die zulässigen Isomorphismen müssen sämtliche jeweils physisch relevanten Daten transportieren, einschliesslich Uhren, Impulsen, Präparation, Messapparat und örtlichen Basiswechseln. Ein ausgezeichneter Leser ist durch ein strukturelles Prädikat oder einen physisch markierten Detektor zu spezifizieren. Eine mögliche namensfreie Grösse ist der Betrag der Kopplungsdifferenz des ungeordneten Quellenpaars am eindeutig identifizierten Leser. Bei mehreren Treffern braucht es eine Auswahl- oder Mittelungsregel. Bedingte Erwartungen setzen zusätzlich ein Messgesetz voraus. Dies betrifft alle drei vorgeschlagenen Experimente.

## 06 · Dimension, Skalierung und Kontinuumsgrenze {#grenze}

### Definition 6 und Axiom 5

Für eine induzierte endliche Teilordnung muss $n_N(x,y)=|I_E(x,y)\cap E_N|$ verwendet werden, sofern $E_N$ nicht schon ordnungskonvex ist. Bei $a\prec b\prec c$ wird $(a,c)$ im Teilmodell $\{a,c\}$ zum Link. Das volle Intervall enthält weiterhin $b$. Zur Vermeidung einer Doppelbezeichnung sei $N_{\mathrm{ref}}=25$ der Referenzwert und $N_0(E_N)$ die Linkzahl.

**Normierung.** Im flachen vierdimensionalen Alexandrow-Intervall mit homogener Poisson-Streuung gilt bei $\bar N=\rho V$ [1]

$$
\frac{\mathbb E R}{\bar N^2}=\frac1{20},\qquad
\frac{\mathbb E[R\mid N=n]}{\binom n2}=\frac1{10}\quad(n\ge2).
$$

Denn bedingt auf $n$ liegen $n$ unabhängige, gleichverteilte Punkte vor. Aus $\mathbb E[\binom N2]=\bar N^2/2$ folgt der Faktor zwei. Der Gammaquotient im Entwurf ist richtig ausgerechnet, aber auf den falschen Nenner bezogen. In gekrümmten Gebieten können zusätzlich Krümmung und Gebietsform eingehen.

**Gegenbeispiel zur Hinreichendheit.** Für $r=1/20$ oder $1/10$ wähle $p=(1-\sqrt{1-2r})/2$. Verbinde jeden Punkt einer unteren Antikette mit jedem Punkt einer oberen Antikette. Die beiden Grössen seien $\lfloor pn\rfloor$ und $n-\lfloor pn\rfloor$. Dann nähert sich der Ordnungsanteil $2p(1-p)=r$. Es gibt keine Dreierkette. Im flachen vierdimensionalen Diamanten ist der erwartete Anteil an Dreierketten nach [1, Gl. 8–9] dagegen $1/350$. Allgemein besitzt ein offenes Lorentz-Gebiet mit regulärem Volumenmass drei offene, streng chronologisch aufeinanderfolgende Teilgebiete positiven Volumens. Die Zweischichtenfolge kann daher keine solche Zufallsordnung approximieren, sobald Konvergenz auch Dreierordnungen erfassen soll. Ein Konvergenzbegriff muss angegeben werden.

### Satz 2 und Definition 7

**Bedingte Skalierung.** Bei festem $V$ und einer festen Vergleichslänge $L_*$ liefert die zusätzliche Annahme $\varepsilon\propto(\ell/L_*)^2$ mit $\ell=(V/\bar N)^{1/d}$ die Werte $\alpha=2/d$, also 1 und 1/2 in zwei bzw. vier Dimensionen. Aus dem geometrischen Vorfaktor allein folgt diese Kopplungsannahme nicht. Bei festem $\rho$ und wachsendem Volumen ändert sich $\ell$ überhaupt nicht. Ein Poisson-Mittel $\bar N$ ist keine Identität für die zufällige Realisierung $N$.

Die Intervallkombination $B=N-N_0+9N_1-16N_2+8N_3$ stimmt. Verwendet man wie im Entwurf $\ell_P^2=\hbar G/c^3$, braucht die angestrebte Einstein-Hilbert-Konvention [2–4]

$$\frac{S_{\mathrm{BDG}}}{\hbar}=\frac4{\sqrt6}\frac{\ell^2}{8\pi\ell_P^2}B.$$

S1 absorbiert das $8\pi$ in die dortige Definition der quadrierten Planck-Länge. Bei gleichzeitiger Übernahme des S1-Vorfaktors und der anderen Längendefinition ist die Wirkung um den Faktor $8\pi$ zu gross.

### Satz 3 · Weshalb der Beweis nicht trägt

**1. Potenz und Rand.** Das zu prüfende geometrische Objekt ist $(4/\sqrt6)\ell^2\mathbb E B$, nicht $\hbar\mathbb E B/\ell^2$. Bei Koordinaten in Längeneinheiten hat $\int R\,dV_4$ die Dimension Länge zum Quadrat. In den untersuchten Beispielen tritt neben $\tfrac12\int R\,dV_4$ der Beitrag der Schnittfläche der Nullränder auf. Die allgemeine Aussage wird in [2] als Vermutung formuliert. Schon im flachen 4D-Diamanten der Zeitdauer $T$ ergibt die Rechnung [3, Gl. 66–67]

$$\lim_{\ell\to0}\tfrac4{\sqrt6}\ell^2\mathbb E B=\pi(cT)^2>0,\qquad R=0.$$

Die Mittelwertentwicklung enthält sogar $\mathbb E B=3\sqrt{\pi\bar N}-3\ln\bar N+O(1)$. Dieses Beispiel prüft die behauptete Randvernachlässigung nach der Korrektur von Axiom 5. Der flache Diamant erfüllt das falsch normierte Axiom im Entwurf nicht. Die Randdaten oder eine definierte Subtraktion müssen explizit in den Satz.

**2. Staubterm.** Im Beweis verschwindet ohne Begründung ein Faktor $p_j$. Für ein skalares $p_i$ fehlt die Abbildung auf den Viererimpuls. Auch die Einheiten von $p_i p_j\Delta t$ müssen eine Wirkung ergeben. Aus dem Verschwinden eines einzelnen Kopplungsfehlers folgt keine Konvergenz der Summe. Es fehlen die Skalierung der Felder, ein Dichtemass, die normierte Vierergeschwindigkeit und die Herleitung der Kontinuitätsgleichung.

**Belastungstest der unnormierten Linksumme.** Wähle im flachen Diamanten feste Längeneinheiten, $c_{\mathrm{Licht}}=1$, $t=x^0$, $p_i=1$, $\phi_i=1$ mit gesetzten Minimalquellen und $\lambda_\phi=0$. Im Innern können für eine Menge von Ausgangspunkten positiven Volumens die Zeitabstände $s\in[a,b]$ mit $0<a<b$ und die Raumabstände $r\in[s-\rho^{-1/2},s]$ gewählt werden. Diese dünne Schale hat Vierervolumen von Ordnung $\rho^{-1/2}$, während jedes Zwischenintervall Volumen $\pi(s^2-r^2)^2/24=O(\rho^{-1})$ hat. Die Poisson-Wahrscheinlichkeit für ein leeres Intervall ist daher gleichmässig von unten positiv beschränkt. Die Paarintensität beträgt $\rho^2$ und jeder solche Link trägt mindestens $a/2$ bei. Somit wächst die erwartete Summe mindestens wie eine positive Konstante mal $\rho^{3/2}$. Die Rechnung zeigt das fehlende Summenargument. Sie setzt keine Lösung des unbestimmten Axioms 2 voraus.

**3. Variation.** Auf einer festgehaltenen endlichen Ordnung mit fester Skala hat $B$ keine explizite Metrikvariable. Für einen Wechsel der Ordnung ist die exakte Differenz $\Delta B=\Delta N-\Delta N_0+9\Delta N_1-16\Delta N_2+8\Delta N_3$. Für eine Variation der Metrik müsste man zuerst ein metrisch parametrisiertes Ensemble samt Gebiet und Rand definieren. Im endlichen differenzierbaren Fall gilt bereits

$$\delta\mathbb E_g S=\sum_C P_g(C)\,\delta S_g(C)+\sum_C S_g(C)\,\delta P_g(C).$$

Die zweite Summe geht im Entwurf verloren. Konvergenz der Mittelwerte erlaubt kein automatisches Vertauschen von Variation und Grenzwert. Die Funktion $f_n(x)=\sin(nx)/n$ konvergiert gleichmässig gegen null, während $f_n'(0)=1$ bleibt. Auch ein stationärer Phasenbeitrag in einer Quantensumme ist keine Gleichung für den Poisson-Erwartungswert. Die semiklassischen Einstein-Gleichungen folgen nicht.

## 07 · Quantensumme und Spinortransport {#quanten}

### Axiom 6 · Die algebraische Teilaussage gilt

Für einen endlichen wohldefinierten Historienraum und reelle Wirkungen setze

$$z(A)=\sum_{h\in A}e^{iS(h)/\hbar},\qquad D(A,B)=z(A)\overline{z(B)},\qquad \mu_Q(A)=D(A,A).$$

Das im Entwurf zweistellig genannte Objekt ist ein noch unnormiertes Dekohärenzfunktional. Seine Matrix ist ein äusseres Produkt, hermitesch und positiv semidefinit mit Rang höchstens eins. Für disjunkte $A,B,C$ folgt durch Ausmultiplizieren

$$
\begin{aligned}
I_3={}&\mu_Q(A\cup B\cup C)-\mu_Q(A\cup B)-\mu_Q(A\cup C)\\
&-\mu_Q(B\cup C)+\mu_Q(A)+\mu_Q(B)+\mu_Q(C)=0.
\end{aligned}
$$

Normierung durch $|z(\Omega)|^2$ setzt $z(\Omega)\ne0$ voraus. Die Phasen $1,-1$ zeigen den möglichen Ausfall. Zwei gleichphasige Historien haben nach Normierung einzeln Mass $1/4$, gemeinsam eins. Eine gewöhnliche Wahrscheinlichkeitsrechnung folgt daraus nicht. Bei exakt verschwindenden Kreuztermen können im Rang-eins-Ansatz keine zwei getrennten Ergebnisse beide positives Mass tragen [6].

Für freie reelle Felder werden ein Integrationsmass oder eine eindeutige Feldzuweisung, Konvergenz, die Zählung äquivalenter Wachstumsfolgen und ein Messmodell benötigt. Sollen verschiedene $N$ ein und denselben Prozess beschreiben, ist Konsistenz unter Zurücknehmen der letzten Geburt zu zeigen. Das klassische Sprinkling-Mittel muss davon getrennt werden.

### Definition 9 · Die homogene Gleichung lässt nur null zu

In jeder linearen Erweiterung einer endlichen Ordnung ist der Linkkern $K_\Psi$ streng blockdreieckig. Somit gilt $K_\Psi^N=0$. Aus $\Psi=K_\Psi\Psi$ folgt $\Psi=0$, sofern die Gleichung auch an minimalen Ereignissen gilt. Äquivalent startet die Rekursion mit der leeren Summe. Vorgegebene Anfangsspinoren oder eine Quelle $b$ liefern stattdessen

$$\Psi=(I-K_\Psi)^{-1}b=\sum_{r=0}^{N-1}K_\Psi^r b.$$

Die Summenregel ist eine Ausbreitungsrekursion. Ein invertierbarer Paralleltransport benötigt zusätzliche Struktur. Bei einem lichtartigen Richtungsvektor ist $(\gamma\cdot\ell)^2=0$, sodass dieser Faktor nicht invertierbar ist. Lokale Rahmen, Richtungen, Generatoren $\Theta_{ij}$, die Spinordarstellung und die Dimension der Matrixfaktoren fehlen. Der Linkkern müsste unter Basiswechseln wie $K'_{j\leftarrow i}=G_j K_{j\leftarrow i}G_i^{-1}$ transformieren. Ein invarianter Kopplungsskalar allein kann dies nicht leisten. Für $c_{ij}=1$ wäre der vorgeschlagene Exponentialfaktor immer die Identität, auch wenn ein unabhängiger Basiswechsel an den Enden einen anderen Transport verlangt.

## 08 · Was sich über die drei Messvorschläge sagen lässt {#messung}

### Axiom 7 und Satz 4 · Kosmologie

Für Poisson-Zählung sind $\bar N=\rho V$ und $\Delta N=\sqrt{\bar N}$ korrekt. Die Gleichung $\Lambda=\xi/\sqrt N$ ist eine zusätzliche Hypothese für $N>0$. Der Fall $N=0$ benötigt eine Festlegung. Bei einer dimensionslosen kosmologischen Konstante ist $\Lambda_{\mathrm{phys}}=\Lambda/\ell_P^2$. Eine blosse obere Varianzschranke für $\xi$ garantiert keine typische von null getrennte Grösse. Für zentriertes $\xi$ mit Varianz eins bei festem $n$ folgt der quadratische Mittelwert $\sqrt{\mathbb E[\Lambda^2\mid n]}=n^{-1/2}$. Das Vorzeichen und der heutige realisierte Wert bleiben offen.

| Annahme | Ereigniszahl bzw. Mittel | Inverse Wurzel |
|:--|--:|--:|
| Gesetzter Beispielwert | $10^{240}$ | $10^{-120}$ |
| Vierervolumen $(c/H_0)^4$ mit den unten genannten Parametern | $5{,}20\cdot10^{243}$ | $1{,}387\cdot10^{-122}$ |

Die zweite Zeile verwendet beispielhaft $H_0=67{,}4$ km/s/Mpc aus dem Planck-Basismodell [8] und $\ell_P=1{,}616255\cdot10^{-35}$ m [9]. Der Ausdruck ist eine gewählte Vierervolumenskala. Eine Integration über einen physikalisch definierten kosmischen Vergangenheitsbereich könnte anders ausfallen. Der Zahlenvergleich ist keine Messung.

**Bedingt richtige Identität.** Für ein separat erhaltenes, glattes effektives Fluid mit $\rho_\Lambda\ne0$ und glatten positiven $N(a)$ folgt auf einem Intervall ohne Nulldurchgang

$$
w=-1-\frac13\frac{d\ln|\rho_\Lambda|}{d\ln a}
=-1-\frac13\frac{d\ln|\xi|}{d\ln a}
+\frac16\frac{d\ln N}{d\ln a}.
$$

Ein zusätzlicher Term der Ordnung $\varepsilon$ ist daraus nicht ableitbar. Der Betrag im Logarithmus erlaubt die lokale Differentiation auch bei negativer Dichte. Eine Ersetzung der Dichte selbst durch ihren Betrag ändert das Modell. Für einen echten variablen Term $\Lambda g_{\mu\nu}$ mit separat erhaltener übriger Materie fordert die Bianchi-Identität in der allgemeinen Relativitätstheorie $\partial_\nu\Lambda=0$. Es braucht eine zusätzliche Bilanz oder geänderte Feldgleichungen [7].

**Zwei Gegenproben zum Drift.** Im geglätteten Fall $N=N_*a^q$ mit $q>0$ und einem zeitlich konstanten Zufallszeichen $\xi=\pm1$ gleicher Wahrscheinlichkeit gelten die Momentbedingungen der ersten Fassung. Trotzdem ist $w=-1+q/6$ konstant und $w_a=0$. In der zweiten Fassung kann man einen Poissonprozess $N(a)=\Pi(N_*a^q)$ mit einem unabhängigen normierten Wienerprozess $\xi(n)=W(n)/\sqrt n$ kombinieren. Die Varianz von $\xi(n)$ beträgt eins. Bedingt auf $N(1)>0$ ist die Zählung um den festen Zeitpunkt $a=1$ fast sicher lokal konstant. Dann gibt die lokale Ableitung $w=-1$, $w_a=0$. An Sprüngen fehlt die klassische Ableitung. Ein kontinuierlich parametrisierter Wienerprozess ist fast sicher nirgends klassisch differenzierbar. Eine Glättung muss eigens definiert und auf ihre Folgen geprüft werden.

Die DESI-DR2-Analyse findet unter bestimmten Modell- und Datenkombinationen eine Präferenz für $w_0>-1, w_a<0$ [10]. Der Entwurf liefert weder eine gemeinsame Vorhersageverteilung noch eine Anpassung an diese Daten. Die Aussage, der beobachtete Bereich werde reproduziert, entfällt.

### Satz 5 · Gravitationswellen

Für $\alpha=1/2$ stimmt die Rechnung $\varepsilon(10^{30})=5\cdot10^{-26}$. Daraus folgt keine Schranke für eine Geschwindigkeit.

* Definition 7 zählt Links ohne $c_{ij}$-Gewichtung. Satz 5 führt eine neue Gewichtung ein. Auf einem unmarkierten Vakuum bestimmt Axiom 4 nicht einmal die inaktiven Links.
* Eine skalare Intervallsumme liefert ohne weitere Konstruktion keinen linearisierten Tensoroperator, keinen Fourier-Modus und keine Schranke $0\le\kappa\le1$. Auch der Restterm braucht eine uniforme Abschätzung.
* Eine Poisson-Zahl hat keine deterministische Untergrenze der vorgeschlagenen Form. Selbst die angesetzte Skala $(\lambda/\ell_{\mathrm{eff}})^4$ erreicht bei $\lambda=300$ km erst für $\ell_{\mathrm{eff}}\lesssim9{,}49$ mm mindestens $10^{30}$.
* Phasen-, Gruppen- und Signallaufgeschwindigkeit sind zu unterscheiden. Für die zugestandene Beispielrelation $\omega=ck\sqrt{1-\varepsilon(k)}$ mit $N\propto k^{-4}$ gilt $\varepsilon\propto k^2$. Dann folgt

$$
\frac{v_g}c=\frac{1-2\varepsilon}{\sqrt{1-\varepsilon}}
=1-\tfrac32\varepsilon+O(\varepsilon^2).
$$

Damit überträgt sich selbst eine angenommene Phasenschranke nicht auf die Gruppengeschwindigkeit. Die Laufzeitanalyse GW170817/GRB 170817A ergibt unter Annahmen über die Emission ungefähr $[-3\cdot10^{-15},7\cdot10^{-16}]$ für die relative Geschwindigkeitsdifferenz [11]. Sie liefert keine allgemeine Grenze für die Phasendispersion dieses Modells.

### Satz 6 · Quanten-Uhren-Interferometer

Die schwache statische Feldnäherung $\Delta\tau\simeq g\Delta h T/c^2$ setzt unter anderem vergleichbare Bewegungsbeiträge voraus. Bei festgehaltener Eigenzeitdifferenz, variabler äusserer Phase $\Phi$, normierten inneren Zuständen und zwei kohärenten Amplituden im Betragsverhältnis $r\ge0$ gilt

$$
\begin{aligned}
I(\Phi)&\propto1+r^2+2r\,\mathrm{Re}\left(e^{i\Phi}\langle\chi_1|\chi_2\rangle\right),\\
V&=\frac{2r}{1+r^2}|\langle\chi_1|\chi_2\rangle|.
\end{aligned}
$$

Bei identischen inneren Zuständen und $r=1-\delta$ ergibt sich exakt

$$1-V=\frac{\delta^2}{2-2\delta+\delta^2}
=\tfrac12\delta^2+O(\delta^3).$$

Der lineare Term verschwindet. Für $\delta=10^{-11}$ beträgt der reine Amplitudenverlust rund $5\cdot10^{-23}$. Das ist ein Rechenbeispiel unter vorgegebenem Amplitudenverhältnis. Die Abbildung von Linkkoeffizienten auf Laboramplituden fehlt.

**Erste Fassung.** Die Phase verschiebt bei einem Scan die Lage der Maxima. Die behauptete zusätzliche $\sin^2$-Abhängigkeit folgt nicht. Auch das Einsetzen von $1-c_2=\varepsilon_{\mathrm{eff}}\tanh(\Delta\tau/\sigma)$ in das eigene Zwischenergebnis würde einen quadratischen Faktor und $\tanh^2$ ergeben.

**Zweite Fassung.** Das angesetzte Amplitudenverhältnis wird im Verlauf des Beweises durch eine neue Dämpfungsfunktion ersetzt. In $P=(1+r\cos\Phi)/2$ ist $r$ bereits der Kontrast. Die Herleitung setzt ihre Schlussfolgerung voraus. Die Kopplung bei exakt gleicher Zeit lässt zudem den Indikator aus Axiom 4 vermissen.

**Direkte Gegenprobe.** Bei einer gleichgewichtet präparierten Zweiniveau-Uhr mit freier innerer Entwicklung hat der Überlapp den Betrag $|\cos(\omega_a\Delta\tau/2)|$ [12]. Für $\omega_a\Delta\tau=\pi$ verschwindet er. Beide vorgeschlagenen Formeln liefern hier eins bis zur angegebenen Ordnung. Die Identität $V_{\mathrm{QM}}=1$ gilt nicht allgemein für eine mitlaufende Uhr.

**Einheitenfehler.** In S2 ist $1{,}901\cdot10^{-14}$ die kleinste positive Impulsdifferenz. Die daraus gewählte Breite lautet

$$h_*=\frac{1{,}901\cdot10^{-14}}{2^{22}}
=4{,}532337188720703125\cdot10^{-21}$$

in Modellzeit. Sie ergibt im Längenmass von S1 $T_* h_*$ und in Sekunden $T_*h_*/c$. Eine experimentelle Eichung des im Entwurf verwendeten $\sigma$ fehlt.

## 09 · Was als Nächstes wissenschaftlich trägt {#weg}

1. **Referenz bewahren.** S1–S4 mit ihren Originaldefinitionen und dem korrigierten Symmetriebeweis führen. Den neuen Ausschluss der einzeln sättigenden Zeitregel als bedingten mathematischen Zusatz kennzeichnen.
2. **Die Herkunft des Unterschieds prüfen.** In N25 und N26 zuerst festlegen, welche Zusatzdaten an 17 und 20 schon vor der Auslese existieren. Unter Tausch müssen die Daten mitwandern. Bei gleicher deterministischer Vorbereitung muss jede behauptete gerichtete Antwort erklären, wodurch sich die Quellen unterscheiden.
3. **Unterscheidbaren Test nutzen.** S2 hat bereits einen Trennfall bei halber kleinster Impulsdifferenz, also $d=0{,}0009505$. Die scharfe Wahl ist dort unter den S2-Bedingungen ausgeschlossen, die endliche Breite lässt eine Lösung zu. Eine nächste Prüfung muss die Präparation und die Breite unabhängig vom später beobachteten Ergebnis bestimmen. Ein weiteres Anpassen an die 22 bekannten Fälle würde diese Frage offenlassen.
4. **Erst anschliessend skalieren.** Getrennte Folgen für Verfeinerung und Volumenwachstum definieren. Feldnormierung, Randbeitrag, Schwankungen und mehrere Kettenstatistiken prüfen. Für jede Messbehauptung werden ein physikalischer Detektor, ein Vorhersagegesetz und ein Vergleich mit einer Referenz benötigt.

Die vorgelegte Arbeit ist als Forschungsentwurf auswertbar. Eine Veröffentlichung unter dem Titel eines vollständigen bewiesenen Systems S1–S6 wäre in diesem Stand fachlich nicht vertretbar.

## 10 · Nachweise und Reproduzierbarkeit {#quellen}

**Projektstand.** Die Begutachtung verwendet die Originalprüfarchive S1–S4 vom 18. und 19. Dezember 2026. Sechs Schlüsseldateien wurden über ihre Git-Objektkennungen mit dem [Stand nach Zusammenführung von S4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/10bfbc2b408421bafc8ce65fbf148ce514eff1ae) verglichen. Das waren die zwei Berichtstexte S1 und S2, die S3-Daten und Sollklassen sowie die S4-Beschreibung und der HTML-Bericht.

**Prüfumfang.** Fünf getrennte fachliche Begutachtungen behandelten Originalordnung, Sukzession, geometrische Wirkung, Quantentheorie und Phänomenologie. Der zusätzliche Paarbeweis wurde ein zweites Mal auf Vorzeichen, Ableitungsfaktoren und Gewichtsschranken geprüft. Das beiliegende Paket enthält die unabhängige Kontrollrechnung, die unveränderten Eingabearchive, die Protokolle der Originalprogramme und ein SHA-256-Verzeichnis. Die eigenen Berechnungen verwenden die archivierten Rollen als Sollvorgabe. Endliche Beispiele und Stichproben illustrieren den Bericht. Sie ersetzen die analytischen Beweise nicht. Es wurden keine Labor- oder Beobachtungsdaten neu erhoben und keine kosmologischen Parameter angepasst.

### Fachquellen

1. Roy, Sinha und Surya, [The Discrete Geometry of a Small Causal Diamond](https://arxiv.org/pdf/1212.0631), Gl. 8–12 und 53. Kettenzahlen und Ordnungsanteil.
2. Dowker, [Boundary contributions in the causal set action](https://arxiv.org/pdf/2007.13206), Gl. 1.1–1.2 und Abschnitt 5. Normierung, Rand und Gültigkeitsbereich.
3. Buck, Dowker, Jubb und Surya, [Boundary Terms for Causal Sets](https://arxiv.org/pdf/1502.05388), Gl. 66–67. Flacher vierdimensionaler Diamant.
4. Machet und Wang, [On the continuum limit of Benincasa-Dowker-Glaser causal set action](https://arxiv.org/pdf/2007.13192), Abschnitte 1 und 3. Kleine gekrümmte Diamanten.
5. Bombelli, Henson und Sorkin, [Discreteness without symmetry breaking](https://arxiv.org/abs/gr-qc/0605006). Grenzen der Nachbarauswahl in einer Minkowski-Streuung.
6. Dowker, Johnston und Surya, [On extending the Quantum Measure](https://arxiv.org/pdf/1007.2725), Abschnitt 2. Dekohärenzfunktional und Quantenmass.
7. Ahmed, Dodelson, Greene und Sorkin, [Everpresent Λ](https://arxiv.org/pdf/astro-ph/0209274), Abschnitt IV. Energieerhaltung bei fluktuierendem kosmologischem Term.
8. Planck Collaboration, [Planck 2018 results VI](https://arxiv.org/abs/1807.06209). Referenzwert des Hubble-Parameters im Basismodell.
9. NIST, [CODATA-Konstanten](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). Planck-Länge.
10. DESI Collaboration, [DESI DR2 Results II](https://arxiv.org/abs/2503.14738). Modellabhängige Beschränkungen der dunklen Energie.
11. LIGO und Partner, [GW170817 und GRB 170817A](https://dcc.ligo.org/LIGO-P1700308/public). Ankunftszeiten und Geschwindigkeitsgrenzen.
12. Zych, Costa, Pikovski und Brukner, [Quantum interferometric visibility as a witness of general relativistic proper time](https://arxiv.org/pdf/1105.4531), Gl. 4–5 und 13. Überlapp innerer Zustände und Sichtbarkeit.
