# CST-DUST · Randantwort an Ereignis 2

**Stationäre Randpräparationen auf N23 und ein Ausschluss auf N28 · Anschluss an PR #441**

Ein nachgiebiger Modellrand kann auf dem schweren N23-Zweig eine andere stationäre Feldkonfiguration tragen. Seine an diesem Zweig eingestellte Stromvorhersage verfehlt die leichte Referenz um mehr als **1,41510 rohe Stromeinheiten**. Bei festgehaltenen schweren Randuhren liefert die Gewichtsskalierung dagegen eine genaue Vorhersage für eine dritte Präparation. Auf 300 gemischten N28-Anbindungen bleibt ein Dichtehindernis bestehen, selbst wenn die Randuhr an Ereignis 2 frei ist. Die folgenden Aussagen beziehen sich auf die vorgegebenen Ordnungen, Gewichtsnormierung und Modellwirkung.

## 1. Ein festgelegter Transfervergleich

Sei $x=Y_2-Y_0$ die relative Randuhr. $G_2$ ist die Summe der ausgehenden abzüglich der eingehenden Ströme $J_{ij}=k_{ij}w_j(Y_j-Y_i)$ aus allen gekoppelten Ordnungspaaren. Insbesondere zählen auch Beiträge zwischen Randereignissen. Der Test ergänzt den zeitabhängigen Teil der archivierten quadratischen Staubwirkung um $S_{\mathrm{ext}}=\kappa(x-u)^2$. In der benutzten Stromkonvention lautet die freie Randgleichung

$$
G_2+\kappa(u-x)=0.
$$

Der getrennt definierte Modellanschluss hat Einheitskoeffizient und Lastgewicht $1/8$. Eine relative Auslenkung um eins ändert seinen Strom um $1/8$. Damit ist $\kappa=1/8$ festgelegt. Der Umgebungswert $u=x_{\mathrm{H}}-G_{2,\mathrm{H}}/\kappa$ wird einmal aus der schweren geklemmten Referenz bestimmt. Er liegt zwischen −4,0585446750 und −4,0585446749. Dies ist eine Kalibrierung im Modell. Ein physisch gemessenes Gesetz der Umgebung steht aus.

Für die leichte Referenz wurden Prüfregel und erwarteter Strom vor der Auswertung ihres Zielstroms separat gespeichert. Beide Feldarchive waren bereits öffentlich. Der Vergleich prüft die Übertragung innerhalb des Modells. Er ist kein verblindetes Experiment.

| Geklemmte N23-Präparation | Relative Uhr $x$, gerundet | Randstrom $G_2$, gerundet |
|:---|---:|---:|
| Schwere Referenz | 2,000000 | 0,7573180844 |
| Leichte Referenz, vorab aus dem schweren Anschluss vorhergesagt | 1,9990234375 | 0,7571960141 |
| Leichte Referenz, aus ihren eigenen Feldern berechnet | 1,9990234375 | 2,1723039565 |

Das rationale Intervall für Beobachtung minus Prognose ist in $[1{,}415107942413,1{,}415107942418]$ enthalten. Damit scheitert die Übertragung dieses Anschlusses bei dem vorgegebenen leichten Uhrwert. Auch bei unabhängiger Variation der freien inneren Uhren, von $Y_2$ und der positiven inneren Gewichte um jeweils bis zu $1/1024$ in ihren jeweiligen rohen Einheiten bleibt das Residuum der Randgleichung in der geprüften leichten Umgebung über 1,24950.

**Satz.** Keine gemeinsame nichtabnehmende skalare Kennlinie $G_2=f(x)$ bei identischer Umgebungseinstellung enthält beide geklemmten Referenzantworten. Denn $x_{\mathrm{L}}<x_{\mathrm{H}}$, während $G_{2,\mathrm{L}}>G_{2,\mathrm{H}}$ gilt. Die Sekantensteigung liegt am Nennpunkt zwischen −1448,946 und −1448,945. Beide Vorzeichen gelten auch auf dem archivierten Kopplungsrechteck. Ein Wechsel der Randgewichte als eigener Eingang der Kennlinie fällt ausserhalb dieser Aussage.

## 2. Welche Änderung erklärt den Unterschied?

In einer anschliessenden Kreuzkontrolle wurden alle acht Randgewichte und alle acht Randuhren als zwei getrennte Eingabegruppen behandelt. Alle vier Kombinationen erhalten die gleiche Ordnung, die beiden nominellen Linkkopplungen und die vier Gerätekorrekturen. Für jede Zelle wurden die elf positiven Dichtezeilen und alle fünfzehn inneren Uhrzeilen gemeinsam gelöst. Alle vier lokalen Lösungen sind kausal zulässig.

| Ausgelesener Randstrom $G_2$ | Schwere Randuhren | Leichte Randuhren |
|:---|---:|---:|
| Schwere Randgewichte | 0,757318 | 0,707181 |
| Leichte Randgewichte | 2,176239 | 2,172304 |

Bei denselben schweren Randuhren ändert der Wechsel des Gewichtsdatensatzes den Strom um rund 1,419. Bei denselben leichten Randuhren beträgt die Änderung rund 1,465. Die vier späten Randgewichte unterscheiden sich deutlich zwischen den Datensätzen. Diese Kreuzkontrolle belegt eine Abhängigkeit vom **Gewichtsdatensatz** innerhalb der untersuchten Lösungen. Die unabhängige physische Masseneichung bleibt offen.

**Sieben relative Randuhren.** Als zweite nachträgliche Kontrolle wurden alle sieben relativen Randuhren $x_j=Y_j-Y_0$ mit ihren Strömen $G_j$ verwendet, für $j=1,2,3,7,8,9,10$. Ein gemeinsamer monotoner Operator, etwa der Gradient einer einzigen konvexen Umgebungsenergie in diesen Uhren bei identischen übrigen Umgebungsparametern, verlangt $\langle x_{\mathrm{L}}-x_{\mathrm{H}},G_{\mathrm{L}}-G_{\mathrm{H}}\rangle\ge0$. Der aus allen sieben Komponenten berechnete Wert liegt selbst auf dem archivierten Kopplungsrechteck zwischen **−0,001381823 und −0,001381821**. Eine gemeinsame monotone Kennlinie nur der sieben Uhren ist damit ebenfalls ausgeschlossen. Eine gewichtsabhängige Umgebung, andere Zustandsvariablen oder zusätzliche Randterme würden andere Hypothesen definieren.

**Neulösung mit freier Randuhr.** Auf dem schweren N23-Zweig liefert das kalibrierte Gesetz einen kausal zulässigen Zustand mit 27 stationären Gleichungen. Die Übereinstimmung bei der Kalibrierung ist konstruktionsbedingt. Wird anschliessend $u$ um $+1/8$ verschoben, erreicht $Y_2$ rund −3,000413066 und $G_2$ rund **0,74164145**. Alle 161 kausalen Zeitrelationen bleiben strikt, und die Fensterereignisse sind weiterhin 21 und 22. Die alten Innenfelder wurden mitbestimmt. So verschiebt sich etwa $Y_{18}$ von rund −0,320075 auf −0,291730.

Für die leichte Präparation am unverschobenen Anschluss ist eine lokale Nullstelle der 27 algebraischen Zeilen zertifiziert. Sie verletzt 21 vorgegebene Kausalrelationen, darunter $22\prec21$. Die kleinste Uhrlücke liegt bei rund −1,63823. Diese Nullstelle scheidet als Staubzustand aus. Ob es ausserhalb der geprüften Gebiete eine weitere kausal zulässige Lösung gibt, bleibt offen.

## 3. Eine Stromvorhersage aus der Gewichtsskala

Im Archiv sind die vier späten Randgewichtsintervalle der leichten Präparation genau das 1/16-Fache der schweren Intervalle. Das führte nach dem Kreuzvergleich zu einer eigenen Vorhersage. Der Folgeprüfvertrag fixiert einen dritten Faktor $s=1/4$, die schweren Randuhren und die vier frühen Randgewichte. Das vorhergesagte Intervall wurde vor der neuen Zielrechnung gespeichert.

**Skalierungssatz für diesen Zweig.** Sei $0<s\le1$. Man multipliziere die vier späten Randgewichte und alle inneren Gewichte einer schweren geklemmten Lösung mit $s$. Alle Uhren und frühen Randgewichte bleiben fest. Dies gibt eine stationäre Lösung bei den so skalierten späten Randgewichten. Sei $A$ der Beitrag zu $G_2$ von Paaren, deren Ziel zum frühen Kragen gehört. Auf dieser konstruierten Familie gilt genau

$$
G_2(s)=A+s\,[G_2(1)-A].
$$

**Beweis.** Kein inneres Ereignis hat eine Relation zu einem frühen Ziel. Deshalb wird jeder Stromterm einer freien inneren Uhrbilanz mit $s$ multipliziert. Die Dichtezeilen hängen allein von Uhren und Kopplungen ab. Jede strikt positive Besetzung bleibt strikt positiv, die Nullorte und die Uhrordnung bleiben erhalten. In der Randzeile von Ereignis 2 behalten genau die Beiträge mit frühem Ziel ihr Gewicht. Im vorliegenden Graphen sind dies die Paare $(0,2),(1,2),(2,3)$. Alle übrigen Terme skalieren mit $s$. Für die Archivuhren liegt $A$ bei 2,2708333333. Der Beweis betrifft geklemmte Randuhren und diesen Lösungszweig.

| Dritte Präparation mit einem Viertel der späten Gewichte | Randstrom $G_2$, nach aussen gerundet |
|:---|:---|
| Vorab aus der schweren Referenz und den drei frühen Paaren | [1,892454521091; 1,892454521094] |
| Erneute Lösung aller 26 Zeilen bei den neuen Randgewichten | [1,892454519119; 1,892454523066] |

Die gesamte eingeschlossene absolute Differenz liegt unter *0,000000002* rohen Stromeinheiten. Die neue Feldrechnung erhielt die skalierten **Randgewichte**. Die freien inneren Uhren und Gewichte hat sie aus dem Gleichungssystem bestimmt. Das bestätigt den mathematischen Skalierungstest. Wie die physische Umgebung selbst Strom austauscht und wie eine Modellgewichtsskala an eine Masse gebunden wird, ist weiterhin offen.

## 4. Der N28-Nachweis bei freiem $Y_2$

Der vorab gewählte Fall gehört zum vierten schweren N25-Ursprung mit $U=\{7,8,9,10,18\}$ und zum geschachtelten Idealtripel $(0,0,0)$. Die neue Kette hat einen leeren und danach zwei positiv besetzte Orte. Wir lassen die alten inneren Uhren um weitere $\pm1/1024$ um ihre **jeweils neu zertifizierte** N23-Box variieren. Die Beweiszeilen benötigen nur die alten Innenzeiten 15, 16, 17, 18 und 20 sowie die beiden alten Randuhren 0 und 1. Für $Y_2$ wird auf N28 keine Box vorgegeben.

Mit $e=1-10^{-11}$ gilt auf allen 300 geschachtelten Anbindungen dieses Ursprungs dieselbe notwendige Dichtegleichung

$$
9(Y_{16}-Y_2)^2=19-8(Y_{16}-Y_0)^2+16(Y_{16}-Y_1)^2+e(Y_{16}-Y_{15})^2 .
$$

Die Relation $2\prec16$ wählt die positive Wurzel für $Y_{16}-Y_2$. Die neu gerechnete schwere Präparation mit verschobenem Anschluss erzwingt so $-3{,}005826<Y_2<-2{,}994991$. In der zweiten Dichtezeile kommt die neue Seitenzeit $Y_a$ nur als $+(Y_{18}-Y_a)^2$ vor. Mit $d_i=Y_{18}-Y_i$ gilt

$$
D_{18}=19-8d_2^2+16d_{15}^2+e(d_{16}^2+d_{17}^2)+d_{20}^2+d_a^2 .
$$

| Umgebung der alten Innenzeiten | Zertifizierte Folgerung auf N28 |
|:---|:---|
| Schwere N23-Referenz mit fester Randuhr | $D_{18}>7{,}84353$ |
| Schwere N23-Präparation mit kalibriertem Anschluss | $D_{18}>7{,}84353$ |
| Schwere N23-Präparation nach Verschiebung von $u$ um $+1/8$ | $D_{18}>8{,}16621$ |

Stationarität verlangt $D_{18}=0$, weil Ort 18 positives frei variiertes Gewicht trägt. Eine notwendige Gleichung scheitert bereits für beliebiges $Y_a$. Damit ist eine Lösung des gesamten gekoppelten Systems auf diesen Gebieten ausgeschlossen. Die Gleichheit der beiden verwendeten Zeilen wurde durch Aufbau aller 300 Ordnungen geprüft. Die anderen 900 Anbindungen der früheren Untersuchung und grössere Änderungen der alten Innenfelder erfordern eigene Nachweise.

**Positivkontrolle.** Nach derselben Änderung der Umgebung lassen sich an die schwere N23-Lösung zwei oder fünf unvergleichbare terminale Nullorte nach 21 anfügen. Alle neuen Ströme verschwinden und alle alten Intervalle bleiben erhalten. Der einseitige Dichtegradient jedes neuen Empfängers bleibt über 11,95227. Der Randstrom bleibt bei rund 0,74164145, auch beim Vergessen der Empfänger. Diese Vergröberung betrifft die geprüfte Familie von Nullerweiterungen.

## 5. Nachweis, Reichweite und Reproduktion

Acht lokale Systeme wurden mit rationalen Intervallen geprüft. Die Rechenzentren wurden numerisch gesucht und sind im Paket festgehalten. Für feste zulässige Randdaten und einen rationalen Vorkonditionierer $A$ prüft der Wiederholungslauf auf jeder Lösungsbox, dass $z\mapsto z-AF(z)$ die Box in sich abbildet und in der gewichteten Maximumsnorm eine Kontraktion ist. Die grösste der acht nach oben gerundeten Bildnormen liegt unter 0,02232. Die Jacobi-Matrizen wurden am Prüfpunkt zusätzlich durch exakte zentrale Differenzen der unabhängig ausgewerteten Zeilen kontrolliert. Für die neu gelösten Systeme gelten nominelle Linkkopplungen. Die Kontrolle des monotonen Transfers umfasst zusätzlich das archivierte Rechteck von $\pm10^{-7}$ um beide nominellen Kopplungen.

Das Prüfpaket enthält beide vor ihrer jeweiligen Zielauswertung fixierten Prüfverträge, die gespeicherten Stromprognosen, die archivierten Quellen mit SHA-256-Prüfsummen und die rationalen Einzelresultate. Nach dem Entpacken reproduziert Python ab Version 3.10 den Vergleich ohne Zusatzbibliotheken:

```sh
python -B pruefen.py
```

Der vollständige Inhalt lässt sich mit `sha256sum -c SHA256SUMS` prüfen. Die optionale numerische Suche nach neuen Startzentren benötigt NumPy und SciPy. Die formale Grundlage, die ursprünglichen Feldzertifikate und die N28-Vorprüfung sind öffentlich zugänglich. [Rahmen aus PR #441](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/441) · [N23-Feldgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9b7de1485b33170f5f65e74d36bf25598e15fa10/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1) · [N28-Fallfamilie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/439) · [Uhrbilanzzertifikate](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/440)

Die geprüfte Skalierung betrifft eine proportionale Änderung aller vier späten Gewichte. Eine Änderung ihrer relativen Verteilung ist eine eigenständige Modellfrage. Für **P3 gilt HOLD**. Acht physische Pilotradien und 60 Prüfpunkte stehen auf **NOT_RUN**. Es fehlt weiterhin die unabhängige Bestimmung der Masse und der Fläche derselben mitbewegten Stauboberfläche zum physisch geeichten Zielstempel.
