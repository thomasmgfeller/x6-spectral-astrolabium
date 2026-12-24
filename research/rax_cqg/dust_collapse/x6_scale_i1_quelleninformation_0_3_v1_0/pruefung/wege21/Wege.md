# I1.21 · Welche Nachricht kann Ereignis 3 erreichen?

**Der einzige Weg über direkte Links von 0 nach 3 ist $0\to1\to2\to3$.** Wenn 0 den Quellenanteil $a$ vorbereitet und jeder Empfänger die Meldung weiterreicht, kann sie beim Eingang von 2 vor der Wahl des Schalters vorliegen. Zur Geburt von 3 ist die Wahl bei 2 bereits gefallen. Hat erst eine der Quellen 17, 20 oder 22 die Information, führt von dort kein gerichteter Weg zu 2 oder 3.

Die Aussage gilt für die [Drei-Enden-Konstruktion von I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) in beiden Zweigen. Der [Prüfer](wege.py) entnimmt die vollständige Relation dem [Gleichungsgenerator](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/lokal.py), einschliesslich aller Paare mit verschwindender Kopplung. N25 und N26 benennen die ursprünglichen Stämme. Das bisherige Ende wird durch drei unvergleichbare Enden T, U und V ersetzt. T empfängt 23 in N25 bzw. 23 und 24 in N26. U empfängt 2 und 17, V empfängt 2 und 20.

## 1. Verfügbarkeit am Ort

Für die strikte Vergangenheit $P_j$ ergibt sich die Menge direkter Eltern durch Entfernen aller Vorgänger, die bereits unter einem anderen Vorgänger liegen. Damit gilt in beiden Ordnungen

| Ereignis | Direkte Eltern | Strikte Vergangenheit |
|---|---|---|
| 1, 17 und 20 | je 0 | je 0 |
| 2 | 1 | 0, 1 |
| 3 und 15 | je 2 | je 0, 1, 2 |
| 22 | 1, 17, 20 | 0, 1, 17, 20 |
| U | 2, 17 | 0, 1, 2, 17 |
| V | 2, 20 | 0, 1, 2, 20 |

Die eindeutigen Eltern von 3, 2 und 1 erzwingen den genannten Weg. Die Paare $(0,2),(1,3),(0,3)$ besitzen Kopplungen $-9,-9,16$ und enthalten jeweils Zwischenereignisse. Ein Modell mit Nachrichten auf allen vergleichbaren Paaren hätte damit weitere Übertragungsmöglichkeiten. Der Ausschluss für 17, 20 und 22 bleibt bestehen, weil jede dieser Stellen mit 2 und 3 unvergleichbar ist. Auch U und V sind mit 3 unvergleichbar. Die minimalen gemeinsamen Nachfolger von 3 und allen drei Quellen sind 7 und 23, in N26 zusätzlich 24.

Die Ordnung begründet die Möglichkeit einer Weitergabe unter einer zusätzlichen Übertragungsregel. Sie gibt weder eine Signallaufzeit noch ein Speichermedium vor. In einer Regel mit Kopien kann 0 dieselbe Meldung für jedes unmittelbar folgende Ereignis bereitstellen. Jeder Empfänger reicht sie beim nächsten Schritt weiter. Mehrere Kopien desselben Ursprungs werden als eine Meldung gelesen. Induktion über die Kettenlänge zeigt, dass alle Nachfolger von 0 dieselbe Meldung erhalten. Die Regel verwendet keine Kenntnis künftiger Adressen. Das ist wichtig, weil sich 1, 17 und 20 anhand ihrer unmarkierten Vergangenheit allein nicht unterscheiden lassen. Gleiches gilt für 3 und 15.

Die vorhandenen Beiträge $f_{ij}=c_{ij}w_j(t_j-t_i)$ liefern für diese Meldung keinen unabhängigen Nachweis. Vor der Wahl gilt $f_{0,1}=1/8$ und $f_{1,2}=(1+32/S)/8$ bei $S=2^{21}$. Beide Werte sind von $a$ unabhängig. Auch $f_{0,17}=f_{0,20}=0$ wegen der Nullgewichte. Der Beitrag $f_{2,3}$ erfordert bereits das gesuchte $t_3$, denn er ist gleich $(t_3-t_2)/8$. Eine frühe Bestimmung aus genau diesem Beitrag würde das Ergebnis voraussetzen.

## 2. Wo kann der Quellenanteil vorbereitet werden?

Mit $\epsilon=10^{-11}$ und $d=D/10^6$ gilt im übernommenen Modell identisch

$$
p_{17}=(a-\epsilon d)/2,\qquad p_{20}=(a+\epsilon d)/2,\qquad
p_{22}=-p_{17}-p_{20}=-a.
$$

22 kann die Summe bei vorliegenden Meldungen von 17 und 20 bilden. Der einzige gemeinsame strikte Vorgänger von 17, 20, 22 und 3 ist 0. Soll ein einzelnes Ereignis innerhalb dieser Ordnung den Anteil gemeinsam für die Empfänger vorbereiten, kommt dafür allein 0 infrage.

**Bedingter Ausschluss unabhängiger Wahl.** Halte D und den gemeinsamen Vorzustand fest. Hänge $p_{17}$ nur von einer lokalen Wahl $u$ und $p_{20}$ nur von einer lokalen Wahl $v$ ab. Sind alle Wahlpaare eines nichtleeren kartesischen Produkts zugelassen und gilt für jedes Paar $p_{20}(v)-p_{17}(u)=\epsilon d$, dann sind beide Impulse konstant. Fixiere zuerst $v$ und variiere $u$, danach umgekehrt. Damit ist auch $a$ konstant. Dieser Schluss berührt weder gemeinsam vorbereitete Daten noch Einschränkungen der Wahlpaare durch eine globale Randbedingung. Er zeigt insbesondere nicht, dass 0 den Anteil tatsächlich erzeugt.

## 3. Alle zulässigen Geburtsfolgen

Eine Geburtsfolge ist hier eine lineare Erweiterung der Kausalordnung für unterscheidbare Ereignisse. Die Zahlen zählen Anordnungen. Sie setzen keine Wahrscheinlichkeitsverteilung voraus. Die Sortierung nach den Modelluhren ist stärker. In ganz I1.20 gilt $t_2<t_3<t_{17}<t_{20}<t_{22}$. Dies folgt aus den Grenzen für $Z=S(t_3-19/6)$ und den affinen Quelluhren $t_i=\tau_i+p_i/(2S)$. Der Prüfer kontrolliert die Eckwerte des Parameterrechtecks. Für unvergleichbare Ereignisse erzwingt die Kausalordnung allein diese Sortierung nicht.

| Stamm | Ereignisse | Strikte Paare | Links | Ideale | Übergänge | Vollständige Folgen |
|---|---:|---:|---:|---:|---:|---:|
| N25 | 27 | 198 | 44 | 1 402 | 5 343 | 807 683 506 104 |
| N26 | 28 | 213 | 49 | 1 546 | 5 919 | 4 930 101 576 576 |

Nur die drei Stellen 17, 20 und 22 zählen in der folgenden Tabelle als Quellen. 15 hat den festen Impuls null. Alle 20 relativen Reihenfolgen der fünf Stellen 2, 3, 17, 20, 22 mit 2 vor 3 und mit 17 und 20 vor 22 kommen vor.

| Vorher eingereihte Quellen | N25 vor 2 | N26 vor 2 | N25 vor 3 | N26 vor 3 |
|---|---:|---:|---:|---:|
| Keine | 445 608 222 840 | 2 700 896 457 600 | 265 280 185 968 | 1 587 310 659 360 |
| Eine | 271 130 781 504 | 1 659 416 749 056 | 311 604 161 760 | 1 888 494 636 672 |
| Zwei | 83 707 691 760 | 522 268 750 080 | 189 072 168 096 | 1 174 265 908 584 |
| Drei | 7 236 810 000 | 47 519 619 840 | 41 726 990 280 | 280 030 371 960 |

Für die Reihenfolge 17 vor 20 vor 22 unterscheidet man vier Positionen des Schalters. Fügt man die jeweilige Reihenfolge als reine Zählbedingung hinzu, ergeben sich folgende Werte. Die vertauschte Reihenfolge 20 vor 17 vor 22 liefert dieselben Zahlen. Ein Ideal kann als Zwischenstand in mehreren Reihenfolgen vorkommen. Die Ideale der Zeilen dürfen deshalb nicht addiert werden.

| Reihenfolge | Ideale N25 | Ideale N26 | Folgen N25 | Folgen N26 |
|---|---:|---:|---:|---:|
| 2, 17, 20, 22 | 1 267 | 1 411 | 222 804 111 420 | 1 350 448 228 800 |
| 17, 2, 20, 22 | 1 205 | 1 349 | 135 565 390 752 | 829 708 374 528 |
| 17, 20, 2, 22 | 1 079 | 1 223 | 41 853 845 880 | 261 134 375 040 |
| 17, 20, 22, 2 | 696 | 840 | 3 618 405 000 | 23 759 809 920 |

Die Vorwärtsrechnung startet im leeren Ideal. Sie fügt jedes mögliche Ereignis hinzu, sobald alle direkten Eltern enthalten sind. Für jeden Zwischenstand zählt sie die bis dahin entstandenen Teilfolgen der fünf ausgewählten Stellen. Bei gleichem Ideal und gleicher Teilfolge werden die Anzahlen addiert. Jede vollständige Folge hat genau einen letzten Schritt, daher ist die Zählung exakt. Zur Gegenprüfung entfernt der Rechner rückwärts jeweils ein maximales Ereignis aus der vollständigen Menge. Er verwendet dafür die ganze Ordnung und wiederholt die Rechnung mit jeder der acht Rangvorgaben. Der Vergleich erfolgt mit ganzen Zahlen.

## 4. Umbenennung und Grenzen

Jede Ordnungsautomorphie bewahrt die Anzahl strikter Vorgänger und Nachfolger sowie direkter Eltern und Kinder. Der Prüfer bildet daraus Klassen und testet alle verbleibenden Permutationen an sämtlichen Links. Der Tausch von 4 und 5 ist frei, in N26 auch der von 23 und 24. Der Tausch von 17 und 20 erfordert gleichzeitig den Tausch von U und V. Das sind alle Möglichkeiten, also vier Automorphismen in N25 und acht in N26. Jede fixiert 0, 1, 2 und 3 einzeln.

Die Kopplungen $c_{17,18}=1-\epsilon$ und $c_{20,18}=1$ schliessen den gemeinsamen Tausch von Quellen und Hilfsenden bei festgehaltenen Kopplungen aus. Damit bleiben zwei bzw. vier Automorphismen. Die Gleichheit der Anzahlen beider Quellreihenfolgen ist folglich eine Eigenschaft der ungewichteten Ordnung. Sie erlaubt kein beliebiges Vertauschen der beiden vorgegebenen Hilfsuhren innerhalb der stationären Gleichungen.

Im Paketverzeichnis mit Python 3 und Standardbibliothek ausführen.

~~~sh
python3 -IBS wege21/wege.py
~~~
