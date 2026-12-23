# I1.18 · Direktregel und vollständige Fortsetzung mit 18 offenen Enden

## 1. Was 2 tatsächlich erzeugt

Der [isolierte Rechner](start18.py) verwendet nur das [Schaltergesetz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schalter.py). Geben wir den vorbereiteten Ausgang nach 3 mit $j_2$ und den nach 15 mit $P_{15}$ an. Letzterer ist eine Schalterausgabe, keine Messung der stationären Reaktion bei 15. Die Ausgangsdifferenz ist vor dem weiteren Wachstum vorhanden.

$$
r=(j_2-P_{15})/2=s\,\delta_{\rm Schalter}.
$$

**Zusätzliche Hypothese.** Das gemeinsame Gewicht der drei Geschwister ist gleich dem Gewicht von 2. Der halbe Ausgangsunterschied wird mit Faktor eins auf den Unterschied der beiden Gewichtstypen übertragen. Die Uhr bei 3 startet beim Zentrum ihrer Rückstellbedingung. Das ergibt

$$
M=w_2=1/8,\qquad \Delta=r,\qquad t_3=19/6,
\qquad x=(M+r)/3,\qquad y=(M-2r)/3.
$$

Diese drei Gleichsetzungen sind neue Annahmen. Die bisherige Wirkung verlangt keine von ihnen. Auch eine physikalische Gleichsetzung der Einheiten von Reaktion und Gewicht wird hier nicht beansprucht. Die direkte Regel arbeitet mit den normierten Modellzahlen. Sie liest weder den späteren Abschluss noch frühere Lösungsgewichte. Die [Prüfung am bisherigen Modell](Grenzen.md) widerlegt ihre allgemeine Gültigkeit unter der Paarregel.

2 übermittelt an 3 den Auftrag für zwei P mit Gewicht $x$ und ein E mit Gewicht $y$. Im unbenannten Fall ist dies eine einzige ungeordnete Ausgabe. Bei adressierten Plätzen gilt die [koordinierte Zuteilung](Rolle.md). Erst zur Darstellung heisst E das Ereignis 6. Für $D=1941$, L, folgt bei beiden Vorzeichen

| Signal | Δ | Gewicht je P | Gewicht von E |
|---|---:|---:|---:|
| −1 | −0,0298695 | 0,031710166667 | 0,061579666667 |
| +1 | +0,0298695 | 0,051623166667 | 0,021753666667 |

Beispiel im entpackten Hauptordner mit Python 3.12

~~~sh
python3 -IBS start18.py L 1941 1
~~~

## 2. Welche stärkere Aussage die Erweiterung erlaubt

Für die drei Präparationsbereiche L, B, U, jedes der beiden Vorzeichen, $|a|\le 1{,}5\cdot10^{-9}$ und $|W-2049|\le 0{,}01$ gilt folgender Existenzsatz. Bei festem $t_3=19/6$ und $M=1/8$ lässt sich **jeder**

$$
-1/8 < \Delta < 1/16
$$

durch die unten angegebene feste Ordnung und positive Gewichte der Enden fortsetzen. Genau in diesem offenen Intervall sind $x,y$ beide positiv. An den beiden Grenzen verschwindet eines der Gewichte. Der Schalter trifft mit $0{,}02978<|r|<0{,}03027$ stets das Innere. Die Aussage betrifft die Aufteilungen mit zwei gleichen Gewichten. Sie gilt auch für $\Delta=0$ und für das entgegengesetzte Vorzeichen. Die übliche Bilanzwahl ist $W=2049$.

Die Rechnung verwendet die offene Variante A mit unverändertem innerem Stamm und den F- und J-Zeilen der [Vorstufe](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md). Die Zählung N25 bzw. N26 bezeichnet wie dort den ursprünglichen Stamm einschliesslich eines Endes. In diesem Versuch ersetzen 18 unvergleichbare maximale Ereignisse das eine Ende. Insgesamt sind es 42 bzw. 43 Ereignisse. Im Gegensatz zur festen Paarregel dürfen Enden ohne Hauptkind vorkommen. Die Enduhren sind frei, die Summe ihrer Gewichte bleibt $H=2^{-20}$. Es gibt keine neue Gleichung an einem offenen Ende.

**Wie die Architektur entstand.** Eine lineare Suche unter zulässigen Elternmengen lieferte 17 unabhängige Spalten, die zusammen mit einem Hauptende eine gemeinsame positive Lösung zulassen. Auch die einfachen Vorschriften für die übrigen inneren Felder sind Konstruktionsentscheidungen. Diese Architektur wurde für den Existenzbeweis ausgewählt. Sie ist kein aus der Präparation abgeleitetes Naturgesetz. Der gelieferte Rechner verwendet in allen Fällen dieselben Spalten. Er sucht weder pro Eingabe neue Anschlüsse noch ändert er eine der Vorgaben zu $t_3,M,\Delta$. Eine Minimalzahl der Enden ist damit nicht nachgewiesen.

## 3. Konstruktion ohne rückwirkende Änderung

[wachstum18.py](wachstum18.py) benutzt aus der Referenz die Modellkonstanten, Stammeltern, Quellenvorschrift, den Schalter und rationale Intervallarithmetik. Es ruft keine stationäre Vergleichslösung auf. Die folgenden Schritte geben Formeln für die vollständige Fortsetzung. Alle Typenbezeichnungen werden bei einer Umbenennung mitgeführt.

1. Der Stamm bis 22 erhält die festen Eltern der Variante A mit der Rollenwahl für 11, 12, 13. Die $m=(3+s)/2$ Kinder ab 23 empfangen beide P, E und 21. Das Hauptende empfängt genau diese Kinder. Alle Enden tragen fest $h=H/18$.
2. Die Quelle 0 bereitet die erforderlichen Daten, insbesondere $D,a$, für 2 und die getrennten Quellen vor. 2 kennt zusätzlich $s,W$. Für die Konstruktion der weiteren Felder ist diese Übertragung vorausgesetzt. Für den Kontrast allein reichen die zwei Schalterausgaben. Alle neu hinzugefügten Enden haben 2 in ihrer Vergangenheit. Die Quellen ausserhalb des Zukunftsbereichs von 2 benötigen die Schalterentscheidung nicht.
3. Setze $t_7,t_8,t_9,t_{10}=7,8,9,10$ in dieser Reihenfolge. Für die vier Nullgewichte gelten die ursprünglichen Quellenzeiten. Alle F-Uhren entstehen in kausaler Reihenfolge durch die [Wurzelregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) auf denselben Ästen. Die festen Gewichte bei 0 bis 3 und 7 bleiben bestehen. Bei 8, 10, 11, 12, 13, 14, 16, 18, 19 und 21 setzen wir ebenfalls das vorgeschriebene Gewicht $w_7$ ein. Die Reaktion bei 7 ergibt $w_9=w_7(49-G_7)/18$, denn $w_8-18w_9+48w_{10}=w_7G_7$.
4. Die gemeinsamen Kinder haben dieselbe Uhr $u$ und denselben Eingangskoeffizienten $g=G_{23}$. Mit $v=t_{21}$ und $b=c_{21,T}=-9$ bzw. $16$ setzen wir

$$
w_c=\frac{G_{21}w_7-bh(u-v)}{m(u-v)+bg},\qquad
t_T=u+g w_c/h.
$$

Das folgt aus $g w_c=h(t_T-u)$ und $G_{21}w_7=m w_c(u-v)+bh(t_T-v)$. Kein anderes Ende empfängt 21 oder eines der Kinder. Die Nenner sind in den geprüften Intervallen von null getrennt.

## 4. Die 17 übrigen Enduhren

Die Elternmengen stehen in der folgenden Spaltenreihenfolge. Die Darstellung verwendet die Stammnamen. Eine Elternmenge erzeugt stets ihre gesamte abwärts abgeschlossene Vergangenheit.

| k | Eltern | k | Eltern | k | Eltern |
|---|---|---|---|---|---|
| 1 | 15 | 7 | 4, 5, 16 | 13 | 11, 13, 18, 19 |
| 2 | 3, 15, 20 | 8 | 2, 22 | 14 | 11, 13, 18, 19, 22 |
| 3 | 4, 5, 17, 20 | 9 | 6, 11 | 15 | 12, 17 |
| 4 | 4, 5, 15 | 10 | 11, 13, 17 | 16 | 12, 13, 15 |
| 5 | 4, 5, 6 | 11 | 11, 13, 17, 19 | 17 | 14, 15, 17 |
| 6 | 4, 5, 6, 20 | 12 | 4, 5, 18 | | |

Die noch zu erfüllenden Reaktionszeilen haben die Indizes $0,1,2,3,4,6,11,12,13,14,15,16,17,18,19,20,22$. Die Zeile 5 ist identisch mit 4. Die bereits gelösten Zeilen bei 7, 21 und den Kindern haben keine Kopplung zu diesen 17 Enden.

Sei $C_{ik}$ der Schichtkoeffizient von Zeile $i$ zu Ende $k$ und $J_i^0$ die Reaktion im Stamm einschliesslich des Hauptendes. Mit $u_k=h t_k$ folgt aus dem Reaktionsgesetz

$$
C u=b',\qquad b'_i=j_i^{\rm soll}-J_i^0+h t_i\sum_k C_{ik}.
$$

Die aus den Vergangenheiten erzeugte ganzzahlige Matrix ist für beide Vorzeichen gleich. Es gilt $\det C=-7\,478\,289\,408$. Der Prüfer bildet die rationale Inverse, bestätigt das Einheitsprodukt und verwendet $t_k=(C^{-1}b')_k/h$. Anstelle der drei einzelnen Beiträge zu den Vorgängern 0 bis 3 benutzt er im ersten Durchgang deren exakte Summe. Damit tritt der freie Kontrast nicht mehrfach in der Intervallrechnung auf. Der zweite Durchgang prüft die ursprünglichen Gleichungen einzeln.

**Kausalität und Preis der Konstruktion.** Die 17 Uhren sind durch die Formeln aus Präparationsdaten und einer vorgegebenen Gesamtarchitektur berechenbar. Man kann die Vorschrift bei 2 auswerten oder samt Präparationsdaten an jedes Ende übertragen. Es werden keine Messungen späterer oder unvergleichbarer Ereignisse eingelesen. Das Auswerten des ganzen Stammgesetzes ist dabei zusätzliche Modellkenntnis. Die Enduhren werden gezielt zur Erfüllung der Reaktionen konstruiert, die frühen Gewichte bleiben unverändert. Wer auch diese Freiheit ausschliesst, darf den Existenzsatz nicht als Lösung für den alten Abschluss verwenden.

## 5. Prüfung und Grenzen

Die Identitäten beweisen die stationären Gleichungen. Rationale Intervalle mit ganzzahlig eingeschlossenen Quadratwurzeln prüfen Vorzeichen, Zeitordnung und Gewichtsgrenzen. Die äussere Hülle für Δ enthält beide Randwerte, die strikte Positivität der beiden Typen folgt gesondert im offenen Intervall. Die Uhr des Hauptendes liegt zwischen 23 und 38. Die anderen Enduhren liegen zwischen 149 800 und 104 563 000. Die [unabhängige Schranke aus vier Zeilen](Grenzen.md) zeigt, warum die Wahl $t_3=19/6$ bereits sehr grosse Enduhren erzwingt. Sie beweist keine Notwendigkeit der extremsten hier verwendeten Zeiten.

Zusätzlich prüft der Rechner an 24 Punkten alle ursprünglichen Zeilen mit Restintervallen innerhalb $(-10^{-33},10^{-33})$. Die Ausgabe der isolierten Regel stimmt dort exakt mit den weiterverwendeten frühen Gewichten überein. Die Übereinstimmung ersetzt keine physikalische Replikation.

~~~sh
python3 -IBS wachstum18.py
~~~
