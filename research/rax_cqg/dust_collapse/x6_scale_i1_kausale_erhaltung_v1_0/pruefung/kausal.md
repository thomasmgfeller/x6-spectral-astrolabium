# I1.10 · Was eine späte Wahl erhalten muss

## 1. Fragestellung

Wir unterscheiden zwei Fragen. Darf die Art einer erst später gewählten Teilung die früheren Werte verändern? Und wie entstehen diese Werte beim ersten Mal? Die erste Frage lässt sich im Modell beantworten, wenn man die zeitliche Reihenfolge der Wahl als Bedingung an das Wachstum formuliert. Die zweite bleibt ohne Vorgabe der Referenz offen.

Es gelten die [Gleichungen von I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) und die [Teilungsklasse von I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md). Fixiere den vollständigen Eingang $q=(m,D,a,s,W)$ in einem der sechs Quader. Der Schalter s ist bereits festgelegt. Die Modellzahlen N25 und N26 zählen die Ereignisse vor der Teilung. Zwei Versuchsarten werden verglichen.

- **E = 0.** Das Modell mit einem Ausgang verwendet die [Paarregel von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.md). Für die so bestimmte Ordnung gibt es genau eine zulässige stationäre Referenz. Ein Stern bezeichnet die exakten Werte.
- **E = 1.** Anstelle des einen Ausgangs entstehen zwei unvergleichbare maximale Ausgänge mit je halbem Gewicht. Ihre Vergangenheiten dürfen alle nach unten abgeschlossenen Mengen des Stamms sein. Beide Endzeiten sind bis auf die strikte Ordnung frei. Weder die alten Stammfelder noch die alten Eltern der Ausgänge werden in die Gleichungen dieser Versuchsart eingesetzt.

Die Stationarität gilt zunächst exakt und für jede zugelassene vollständige Realisierung. Für endliche Fehler gilt Abschnitt 6. Wir bezeichnen mit $G$ das Ereignis, dass beide neuen Ausgänge die ursprüngliche Vorgängermenge haben. Die endliche Ordnung macht dies gleichbedeutend mit der Übereinstimmung beider Mengen direkter Eltern mit der ursprünglichen.

## 2. Ein lokaler Test an jeweils einer Vergangenheit

Die beiden abgeschlossenen Vergangenheiten sind die Ketten

$$
P_3=(0,1,2,3),\qquad P_{19}=(0,1,2,15,16,19).
$$

Die Ereignisse 3 und 19 sind unvergleichbar. Beide Ketten enthalten den Anfang $C=(0,1,2)$. Für $b=2+32/2^{21}$ sind die anfänglichen Uhren $(0,1,b)$. Kopplungen in einer nach unten abgeschlossenen Menge sind dieselben wie im Gesamtmodell. Jedes zwischen zwei ihrer Elemente liegende Ereignis gehört wieder zur Menge.

Verwende den Staubterm der [Wirkung S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md). Ändere in einer **Rechenkopie** $t_1$ um $3u$ und $t_2$ um $4u$. Alle Gewichte, Kopplungen und anderen Zeiten bleiben für die Auswertung fest. Die Verschiebung ist eine virtuelle Variation. Sie ist weder eine Änderung des Eingangs im Lösungsverfahren noch eine Behauptung über tatsächlich verstellbare Uhren. Für $j=3,19$ summiere nach Abzug des gemeinsamen Anfangs

$$
 A_j(u)=-\frac12\sum_{k\in P_j\setminus C}w_k
 \left[19+\sum_{i\prec k}c_{ik}(t_k(u)-t_i(u))^2\right].
$$

Die geometrischen und äusseren Terme tragen bei diesen virtuellen Änderungen keine Differenz bei. Der Abzug von C ist eine Festlegung der Bezugsgrösse. Vor der Variation darf man die Zeitgleichungen $F_k=0$ nicht in die Wirkung einsetzen.

**Wie kommt das Verhältnis 3 zu 4 zustande?** Für eine allgemeine Richtung $(p,r)$ an den Orten 1 und 2 enthält die zweite Differenz der Spalte 16 den Faktor $16p^2-9r^2$. Er verschwindet für gleichgerichtete positive Änderungen genau bei $p:r=3:4$. Die kleinsten teilerfremden positiven ganzen Zahlen sind daher 3 und 4. Die Wahl benutzt die bereits vorliegenden Kopplungen. Die Grösse der Gewichte und die Verknüpfung der Ausgänge gehen nicht ein.

Mit Schritt h definiere

$$
 R_3=A_3(h)-A_3(-h),\qquad
 R_{19}=A_{19}(h)+A_{19}(-h)-2A_{19}(0).
$$

Die beiden Funktionen sind quadratisch. Diese Differenzen haben keinen Fehler durch ausgelassene höhere Ordnungen. Bei 3 sind $w_3=1/8$ und $(c_{13},c_{23})=(-9,1)$. Daher

$$R_3=\frac{h}{4}\left(27-4b-23t_3\right).$$

An 15 ist das Gewicht null. Bei 16 fällt die zweite Differenz weg. An 19 sind die beiden Koeffizienten $(-8,16)$, also $-8\cdot 3^2+16\cdot4^2=184$. Folglich

$$R_{19}=-184h^2 w_{19}.$$

Diese zweite Gleichung gilt auch bei geänderten Uhren von 15, 16, 19 und bei beliebigem Gewicht an 16. Die Faktoren $23h/4$ und $184h^2$ sind für $h>0$ genau bei $h=1/32$ gleich. Mit $\lambda=23/128$ gilt daher bei unverändertem Eingang

$$
 \Delta R_3=-\lambda\,\Delta t_3,\qquad
 \Delta R_{19}=-\lambda\,\Delta w_{19}.
$$

[antwort.py](antwort.py) gewinnt die Kopplungen in beiden Stämmen zurück und prüft die Identitäten als Polynome in sechs freien Variablen. Der Test setzt keinen späteren Lösungswert ein. Er lässt sich nach dem Setzen der jeweiligen lokalen Felder berechnen. **Er erzeugt diese Felder nicht.** Bei bekanntem b ist die Umrechnung zwischen Antworten und Feldpaar bijektiv. Einfach beide Antworten festzuschreiben würde die ursprünglichen Bindungen nur umformulieren.

## 3. Kausale Ableitung aus einer Eigenschaft des Wachstums

**Zusätzliche Annahme.** Beide Versuchsarten lassen sich durch dasselbe vorbereitete Vorwärtsverfahren bis zur Aufzeichnung der zwei Antworten realisieren. Die Art E des Abschlusses ist erst danach frei einstellbar. Die frühen Aufzeichnungen werden im fertigen Verlauf unverändert wiedergegeben. Jede der beiden Einstellungen hat für jeden tatsächlich auftretenden frühen Zustand eine normierte Fortsetzung, bis auf Mengen der Wahrscheinlichkeit null. Keine spätere Auswahl darf die Häufigkeit der früheren Aufzeichnungen verschieben. Im deterministischen Fall bedeutet dies, dass bei keiner Einstellung bereits zulässige frühe Zustände nachträglich verworfen werden.

Es wird keine Signalverbindung zwischen 3 und 19 benötigt. Die Aufzeichnungen können getrennt erfolgen. E ist eine Intervention des Versuchsprotokolls. Wir behaupten nicht, dass die Modellordnung selbst einen zusätzlichen gemeinsamen Schaltort besitzt. Eine Entscheidung kann nicht allein anhand der Nummer eines Ereignisses als spät eingestuft werden.

Sei $\mu_q$ das Gesetz des gemeinsamen frühen Zustands x mit Aufzeichnung $R(x)$. Schreibe $K_e(x,dy)$ für die Verteilung der Fortsetzungen unter Wahl e. Dann gilt für jede messbare Menge B

$$
 \Pr_q(R\in B\mid\mathrm{do}(E=e))
 =\int 1_{R(x)\in B}\,\underbrace{\int K_e(x,dy)}_{1}\,d\mu_q(x)
 =\mu_q(R\in B).
$$

Das ist die Aussage über eine frei gewählte Einstellung. Bei bloss beobachteten, mit x korrelierten Enden muss die bedingte Verteilung nicht gleich sein. Werden unpassende Verläufe im Nachhinein verworfen, kann die innere Masse von x und e abhängen.

**Folgerung.** Bei E = 0 zwingt die Eindeutigkeit der Referenz die Aufzeichnung auf den Punkt $R^*$. Daher ist sie bei E = 1 ebenfalls fast sicher $R^*$. Die beiden Identitäten aus Abschnitt 2 ergeben $t_3=t_3^*$ und $w_{19}=w_{19}^*$. [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) liefert G und die übrigen Stammfelder. Das Mittel der Endzeiten ist die alte Endzeit, ihre Differenz bleibt innerhalb der Ordnung frei.

Für diesen Schluss genügt schon die Gleichheit der beiden einzelnen Antwortverteilungen mit denen des Referenzversuchs, weil jede davon eine Punktmasse ist. Es braucht keine Unabhängigkeit der beiden Antworten voneinander. Eine Übereinstimmung lediglich der gewöhnlichen Mittelwerte genügt als allgemeines statistisches Argument nicht.

Die Normierung begründet die Gleichheit der Häufigkeiten. Sie liefert keine neuen Zahlen für die Einzelausgangsregel. Insbesondere ist die Unveränderlichkeit einer bereits aufgezeichneten Vergangenheit ein kausales Prinzip, keine Folgerung aus der Variation der Gesamtwirkung.

## 4. Umkehrung und exakte Fehlerwahrscheinlichkeit

Gelten in einer exakten Lösung beide ursprünglichen Elternmengen, verschmilzt man die zwei Ausgänge zu einem mit dem alten Gesamtgewicht und der arithmetisch gemittelten Zeit. Die strikte Ordnung bleibt erhalten. Die beiden Endspalten tragen genau den Beitrag des zusammengefassten Ausgangs, da die offenen Ausgänge keine eigene Zeitgleichung haben und jede eingehende Reaktion linear in der Endzeit ist. Alle übrigen Spalten bleiben unverändert. Eindeutigkeit im Einzelausgangsversuch ergibt damit $R=R^*$.

Zusammen mit I1.9 folgt für **jede** exakte stationäre Lösung in dieser Klasse, auch ohne die kausale Annahme,

$$G\quad\Longleftrightarrow\quad R=R^*.$$

Sei $\nu_q$ die Verteilung der beiden Antworten bei Teilung und setze $d_{\rm TV}(\nu,\rho)=\sup_B|\nu(B)-\rho(B)|$. Das Ereignis des Referenzpunkts realisiert das Supremum gegenüber einer Punktmasse. Also

$$
 \Pr_q(G^c)=1-\nu_q(\{R^*\})=d_{\rm TV}(\nu_q,\delta_{R^*}).
$$

Für die Abstände $d_3,d_{19}$ der einzelnen Antwortverteilungen von ihren jeweiligen Punktmassen gilt

$$\max(d_3,d_{19})\le\Pr_q(G^c)\le\min(1,d_3+d_{19}).$$

Die obere Summengrenze wird in N26 bei derselben Präparation erreicht. Mische die richtige Verdopplung mit den zwei [Einzelwertzeugen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md) für exakt gleiches $t_3$ bzw. exakt gleiches $w_{19}$. Bei jedem Zeugen muss der andere Wert abweichen, sonst würde I1.9 beide ursprünglichen Elternmengen erzwingen. Damit sind die Fehlerereignisse disjunkt. Eine Mischung mit [V0](zeugen.md) allein neben der Verdopplung erreicht die untere Grenze, denn dort ändern sich beide Antworten zugleich. Die 561 Mischungen im Programm prüfen die Wahrscheinlichkeitsrechnung am Gitter. Der Beweis benötigt kein Gitter.

Diese Aussage gilt für ein festes q, exakte Antworten und exakte Gleichungen. Sie ist keine gemessene Häufigkeit und kein universeller Satz über gerundete Beobachtungen. Übereinstimmung mit der Referenz beweist für sich genommen nicht, dass ein beobachteter Prozess kausal erzeugt wurde.

## 5. Die Einzelausgangsregel ist wesentlich

Wird auch die ursprüngliche Wahl des einzelnen Abschlusses freigegeben, sind bereits zwei durchgehend zulässige Kandidaten bekannt. In N26 sind es nach [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/README.md) die Grundform und die zusätzliche Verbindung von 11 und 13. [grund.py](grund.py) verwendet die rationalen Fixpunktboxen und die Differenzenabschätzung mit gemeinsamen Eingaben erneut. In allen drei Modi und auf den vollen Quadern ergibt sich für die Paarregel minus Grundform

$$
 1{,}83\cdot10^{-10}<\Delta t_3<1{,}88\cdot10^{-10},\qquad
 3{,}5\cdot10^{-11}<\Delta w_{19}<3{,}8\cdot10^{-11}.
$$

Die Ausgabe des Prüfers benutzt nach aussen gerundete Einheiten. Beide Einzelordnungen können ihre eigenen Ausgänge durch zwei identische Kopien mit halbem Gewicht ersetzen. Bei jeder Wahl bleiben dabei alle früheren Felder erhalten. Die zwei Referenzmodelle sind jedoch verschieden. Die Annahme der späten Teilung allein wählt keines von ihnen aus. Dies ist ein Existenzvergleich bei festem q mit unterschiedlich vorausgesetzter Einzelregel. Er behauptet keine gemeinsame lokale Implementierung der beiden Kalibrierungen.

## 6. Endliche Genauigkeit und Vorwärtsversuch

Mit Dach für den unveränderten I1.6-Polynomwert ergeben sich aus der [Referenzprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/vorlauf.py) und der exakten Umrechnung folgende hinreichende Gesamtgrenzen.

| Antwort | Abstand zur Polynomantwort höchstens | Fehler des Polynomfeldes kleiner als | Abstand des Feldes zur exakten Lösung kleiner als |
|---|---:|---:|---:|
| $R_3$ | $1{,}7\cdot10^{-23}$ | $1{,}71\cdot10^{-24}$ | $10^{-22}$ |
| $R_{19}$ | $1{,}79\cdot10^{-18}$ | $4{,}6\cdot10^{-25}$ | $10^{-17}$ |

Je Zeile wird die Antwortgrenze durch $\lambda$ geteilt und der Fehler des Polynomfeldes addiert. Bei gerundeten Einzelwerten von A sind einschliesslich aller Mess- und Rundungsfehler diese Gesamtgrenzen einzuhalten. Der Rundungstest in [antwort.py](antwort.py) vergleicht eine gerundete Seite mit einer exakten Polynomseite. Werden beide gerundet, müssen beide Beiträge mitgerechnet werden.

Dazu bleiben **alle** weiteren Voraussetzungen der [verstärkten Prüfung I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) nötig für die hier verwendete Garantie. Insbesondere dürfen die einzelnen Reste höchstens $7\cdot10^{-21}$ und die Differenz der Reaktionsreste bei 17 und 20 höchstens $7\cdot10^{-32}$ betragen. Die gemeinsamen Kinder benötigen Gewicht mindestens $10^{-20}$. Die neuen Antwortgrenzen ersetzen keine dieser Zusatzprüfungen. Die [Gegenbeispiele bei endlichem Rest](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/paarrest.md) gelten selbst bei exakt erhaltenen Antworten.

[versuch.py](versuch.py) erzeugt zuerst für alle 168 Eingaben aus I1.7 die Felder der beiden frühen Ketten und ihre getrennten Antworten. Die Position von 3 wird gegenüber der Kette 15, 16, 19 auf alle vier möglichen Weisen gewählt. Die Datei mit den alten Prognosen dient ausschliesslich der Kontrolle. Danach vergleicht das Programm mit dem ursprünglichen Vorwärtslauf und berechnet jeden Abschluss in drei Varianten. Ein einzelner Ausgang, zwei Kopien und zwei Endzeiten mit Verschiebungen um $-1/128$ und $+1/128$ ergeben dieselben Residuen. Die Prüfung umfasst $84\cdot3\cdot(33+35)=17\,136$ vorgeschriebene Gleichungen. Dies ist ein konstruktiver Verträglichkeitstest. Der Ausschluss anderer Elternpaare folgt aus dem Satz über den gesamten Bereich und I1.9.

Die frühe Berechnung setzt weiterhin die im Gesamtmodell gewonnenen Koeffizienten von I1.6 voraus. Die [Uhrbilanz](uhr.md), die [Flussanalyse](fluss.md) und die [exakten Gegenbeispiele](zeugen.md) zeigen getrennt, welche Angaben lokal fehlen.
