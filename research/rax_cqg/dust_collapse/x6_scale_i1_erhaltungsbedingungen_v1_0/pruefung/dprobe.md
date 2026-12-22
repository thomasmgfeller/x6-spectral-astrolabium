# I1.9 · Was entscheidet ein einzelnes Feld in der Probe D?

**Bei exakter Stationarität genügt bereits das Gewicht an 16.** Auch das Gewicht an 19 genügt allein. **Bei einem erlaubten Rest von $7\cdot10^{-21}$ je vorgeschriebener Gleichung versagt jedes einzelne Gewicht und jede einzelne Uhr.** Für diese zweite Aussage genügt eine gemeinsame Präparation von N26. Sie gilt selbst dann, wenn der ausgewählte Wert exakt festgehalten wird.

## Fragestellung und Reichweite

Wir betrachten die sieben [Varianten D aus I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) mit zwei Enden $T,T'$, je einer halben Randlast und gleicher, mitbestimmter Endzeit. Der Stamm hat $N=25$ oder $26$ Ereignisse einschliesslich $T$. Bei festem $(N,m,D,a,W)$ fragen wir, ob $13\prec T'$ erzwungen ist. Die Referenz D1 kopiert die ursprüngliche Endverknüpfung. In N25 fehlt diese Relation, in N26 besteht sie. Die übrigen freien Felder dürfen sich jeweils neu einstellen.

Drei Grössen sind zu unterscheiden.

- Die **Feldabweichung** misst den Abstand eines ausgewählten Werts von der festen [Vorhersage I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py).
- Der **Rechenfehler** begrenzt den Abstand zwischen einem Näherungspolynom und der exakten stationären Lösung.
- Der **Gleichungsrest** misst die Abweichung von den vorgeschriebenen $F$- und $J$-Zeilen in deren ursprünglichen Einheiten.

Die [Prüfung](dprobe.py) verwendet für alle Entscheidungen rationale Schranken. Sie beruft sich bei der Klassifikation zulässiger stationärer Lösungen auf den [globalen Eindeutigkeits- und Ausschlussnachweis aus I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md). Die Ergebnisse beziehen sich auf D. Die Erweiterung um zwei unabhängige Endzeiten ist eine andere Aufgabe.

## Exakte Stationarität

Ohne Feldbindung lassen in N26 schon D1 und D2 bei gleicher Präparation verschiedene Entscheidungen zu. Auch die beiden alten Fehlerschranken $2{,}2\cdot10^{-9}$ und $5{,}3\cdot10^{-11}$ lassen diese beiden Varianten gleichzeitig zu. Mit der höheren Genauigkeit der bereits vorhandenen [Polynome vierten Grades](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/zertifikat.py) ergibt sich für beide Stämme eine Trennung.

| Einzeln kontrolliertes Feld | Fehler von D1 zur Prognose kleiner als | Abstand jeder zulässigen geänderten Variante grösser als | Ausreichende Feldtoleranz |
|---|---:|---:|---:|
| $w_{16}$ | $2{,}1\cdot10^{-23}$ | $5{,}19\cdot10^{-10}$ | $10^{-10}$ |
| $w_{19}$ | $4{,}6\cdot10^{-25}$ | $6{,}87\cdot10^{-12}$ | $10^{-12}$ |
| Jedes freie Gewicht | $5{,}8\cdot10^{-20}$ | $1{,}91\cdot10^{-18}$ | $10^{-18}$ |
| Uhr an 3 bis 7, 11 bis 14, 23 bis $T$ | $5{,}8\cdot10^{-20}$ | $2\cdot10^{-11}$ | $10^{-11}$ |
| Uhr an 8, 9 oder 10 | $10^{-12}$ | $1{,}09\cdot10^{-12}$ | $10^{-12}$ |

Die Toleranzen der letzten Spalte sind Beispiele für die Akzeptanz relativ zur festen I1.6-Ausgabe. Sie sind aus den beiden benachbarten Schranken abgeleitet. Die Gleichungen bleiben exakt. Eine separate Unsicherheit der Ablesung müsste zusätzlich berücksichtigt werden.

Die freien Gewichte liegen an 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19, 21, 23 und in N26 auch an 24. Die niedrigste nachgewiesene Trennung betrifft $w_{18}$. Die vorgeschriebenen Gewichte und Uhren erlauben bereits bei D1 und D2 keine Unterscheidung. Dasselbe gilt für die Uhren an 16, 18, 19 und 21. Ihre $F$-Zeilen hängen nur von vorgegebenen und untereinander bestimmten Zeiten ab. Die zulässigen Wurzeln bei 16 und 19 sind eindeutig. Bei 18 und 21 bestimmen $G_{18}<0$ und $sG_{21}>0$ den Zweig, wie im [Zeitnachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/drittes.md) hergeleitet.

### Nachweis für die vollständigen Parameterbereiche

In N25 stimmen D1, D2 und D5 überein. Als geänderte zulässige Variante bleibt nur D4 auf einem Teil von U. In N26 verbleiben neben D1 die Varianten D2, D3 und D4. In den teilweise zulässigen Fällen wird zur Abschätzung der ganze zugehörige Quader benutzt. Das vergrössert die Menge der geprüften Werte.

Für jede der zehn Kombinationen aus Stamm, Modus und geänderter Variante berechnet [teilung.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.py) eine Kontraktion $\Phi$ mit Radien $r_i$ und Konstante $q<0{,}06$. Der Prüfer schliesst das Näherungspolynom $p$ in die Box ein und verwendet in jeder Koordinate die Fehlerschranke

$$
 e_i=\frac{r_i}{1-q}\max_h\frac{\|\Phi_h(p)-p_h\|_1}{r_h}.
$$

Hier ist $\|\cdot\|_1$ die Summe der Koeffizientenbeträge auf dem normierten Einheitswürfel. Für die Differenz $A$ zum I1.6-Polynom genügt als untere Abstandsschranke $|A_0|-\sum_{\alpha\ne0}|A_\alpha|-e_i$. Zwei geänderte Varianten lassen sich bei gleicher Präparation direkt durch Subtraktion ihrer Polynome und Addition der Fehler vergleichen. Das prüft auch alle Gegenpaare D2/D4 und D3/D4 von N26. Die in der Tabelle aufgeführten Felder unterscheiden daher bei identischen Eingaben jedes Paar exakter zulässiger Lösungen mit entgegengesetzter Entscheidung.

An 8, 9 und 10 liegen die Koordinaten $X_i=w_i t_i$ vor. Der Prüfer vergleicht $X_i^{(a)} w_i^{(b)}-X_i^{(b)} w_i^{(a)}$ einschliesslich der Produktfehler. Die Division durch $0<w_i^{(a)}w_i^{(b)}<1$ vergrössert den absoluten Abstand der Uhren gegenüber dem Betrag dieses Zählers.

### Wie nahe kann die Gegenentscheidung kommen?

Die kleinsten Abstände $d_i$ einer exakten Gegenlösung zur festen I1.6-Prognose erfüllen

$$
5{,}1941121641431\cdot10^{-10}<d_{16}<5{,}1941121641437\cdot10^{-10},
$$

$$
6{,}8791819600108\cdot10^{-12}<d_{19}<6{,}8791819600119\cdot10^{-12}.
$$

Beide Intervalle stammen aus N26 D3 im Modus L. Die Differenzpolynome sind negativ. Ihre partiellen Ableitungen in den normierten Parametern $(u,v,z)$ haben überall die Vorzeichen $(-,+,-)$. Jeweils dominiert der konstante Ableitungskoeffizient die Summe der übrigen Beträge. Der kleinste Betrag des jeweiligen Polynoms liegt damit an der zulässigen Ecke $D=1938{,}81$, $a=1{,}5\cdot10^{-9}$, $W=2048{,}99$. Abzug des Rechenfehlers liefert die globale untere Schranke, Addition an dieser Ecke eine erreichbare obere Schranke. Der genaue Ort des Minimums der exakten Lösung bleibt dabei offen.

## Endlicher Gleichungsrest

Bei $N=26$, Modus U, $D=1941{,}002$, $a=0$, $W=2049$ unterscheiden sich D1 und D3 **nur in der Relation $13\prec T'$**. Für D1 genügt der unveränderte Vorwärtslauf mit geteilter Endlast. Für D3 erzeugt der Prüfer zu jedem einzeln gewählten Feld eine zulässige Belegung mit exakt demselben ausgewählten Wert. Die Belegungen dürfen sich mit dem gewählten Feld ändern. Es gibt damit auch keine erfolgreiche Auswahl eines einzelnen Felds in Abhängigkeit von der Präparation.

| Exakt festgehaltener I1.6-Wert | Grösster absoluter Zeilenrest des D3-Beispiels, aufgerundet |
|---|---:|
| $w_{16}$ | $2{,}90\cdot10^{-24}$ |
| $w_{19}$ | $1{,}57\cdot10^{-24}$ |
| $w_{18}$ | $1{,}40\cdot10^{-30}$ |
| $w_4$ und $w_5$ gemeinsam | $3{,}95\cdot10^{-21}$ |
| $w_6$ | $4{,}02\cdot10^{-21}$ |
| $t_3$ und alle übrigen Uhren ausser 7, 8, 9, 10 und den Enden | $6{,}47\cdot10^{-22}$ |
| $t_7$ | $9{,}35\cdot10^{-22}$ |
| Jedes der übrigen Felder einzeln | $4{,}02\cdot10^{-21}$ |

Die 22 Prüfungen decken die 52 Koordinaten des Stamms ab. Die vorgeschriebenen Werte stimmen immer überein. Die Endzeit ist gemeinsam, das ursprüngliche Endgewicht steht für die feste Gesamtlast. Beide tatsächlichen Endgewichte betragen $2^{-21}$.

### Konstruktion und unabhängige Kontrolle

Mit $R_i=J_i-J_i^{\rm soll}$ ersetzt der Prüfer beim Suchen eines Beispiels die beiden Zeilen 17 und 20 durch $R_{17}+R_{20}=0$ und die Forderung nach dem ausgewählten Feldwert. Für die offenen Uhren lautet diese Forderung $X_i=t_i^{\rm alt}w_i$. Gerundete Newton-Schritte liefern rationale Vorschläge. Der ausgewählte Wert wird exakt eingesetzt.

Die entscheidende Kontrolle berechnet anschliessend beide ursprünglichen Zeilen einzeln und sämtliche übrigen vorgeschriebenen Gleichungen direkt auf dem vollständigen Graphen mit beiden Enden. Sie prüft zusätzlich die Übereinstimmung mit der reduzierten Rechnung. Über alle 22 Beispiele gilt

$$
\max\{|R_{17}|,|R_{20}|\}<4{,}02\cdot10^{-21},\qquad
|R_{17}+R_{20}|<10^{-27}.
$$

Alle anderen Zeilenreste sind kleiner als $10^{-27}$. Jeder Zeitabstand auf einer Relation übersteigt $0{,}0929$. Alle positiven Gewichte liegen zwischen $9{,}4\cdot10^{-8}$ und $1/2$, die vier vorgeschriebenen Nullgewichte bleiben null. Die gegenläufigen Fehler sind wirksam, weil der Differenzkanal $(R_{20}-R_{17})/\epsilon$ mit $\epsilon=10^{-11}$ die Differenz stark vergrössert. Die Restgrenze je ursprünglicher Zeile kontrolliert diesen Kanal nur schwach.

### Bindung an den exakten D1-Wert

Auch der Austausch des festgehaltenen Polynomwerts gegen den exakten Wert von D1 lässt die Beispiele bestehen. Am gewählten Präparat begrenzt eine direkte Fixpunktiteration die nötigen Änderungen sämtlicher Zeiten auf $10^{-29}$, an 3 und 7 auf $10^{-37}$ und sämtlicher Gewichte auf $10^{-33}$. Für die Quotienten $t_i=X_i/w_i$ wird der Nenner nach unten abgeschätzt.

Bei höchstens 26 inzidenten Relationen, $|c_{ij}|<100$ und Zeitabständen unter 1000 ändern sich die $F$-Zeilen um weniger als $2\cdot10^{-22}$ und die $J$-Zeilen um weniger als $6\cdot10^{-26}$. Die zweite Schranke enthält die zusätzlichen Terme mit $S=2^{21}$ an 3 und 7. Positivität und Zeitordnung bleiben erhalten. Das ergibt erneut weniger als $4{,}02\cdot10^{-21}$ je Zeile. Diese Existenzbeispiele setzen keine globale Klassifikation aller Belegungen mit endlichem Rest voraus.

## Prüflauf

`python3 -IBS dprobe.py` prüft die rationalen Beispiele und die Trennung bei exakter Stationarität. Die Dezimalausgaben der Zeilenreste dienen der Anzeige. Die Schranken werden vor der Ausgabe mit Brüchen geprüft.
