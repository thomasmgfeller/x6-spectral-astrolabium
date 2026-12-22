# I1.8 · Was der Kanal über 15 bereits verrät

**Bedingte Vorhersage.** Wenden beide Endereignisse die [Paarregel von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.md) unverändert an, dann erhält das zweite Endereignis die Verbindung von 13 genau bei positivem Schalter. Das Vorzeichen lässt sich schon aus den beiden bei 15 vorliegenden Beträgen lesen. Dafür braucht der Empfänger weder den Modus noch die Werte von $D,a,W$. Vier Nachkommastellen je Betrag reichen aus. Drei reichen im Allgemeinen nicht.

Die Auslese betrifft die [vorberechneten Signale von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md). Ob beide Ausgänge dieselbe Regel verwenden, lässt sich aus dem Vorzeichen allein nicht folgern. Für diese zweite Frage geben wir unten verschiedene kausale Gegenregeln an.

## 1. Ein Ausleser ohne zusätzliche Nachricht

Die ursprüngliche Regel berechnet an 2 die beiden Gewichtsprognosen $P_x,P_y$ und sendet

$$
 C_{16}=A P_x,\qquad C_{19}=(B+\ell)P_y
$$

an 15. Hier sind $A=-G_{16}$, $B=-G_{19}$ und $\ell=t_{19}-t_{16}$ die festen Faktoren der Vorwärtsregel. Das $B$ in der Formel bezeichnet einen Faktor und ist vom Namen des Modus B zu unterscheiden. Beide Beträge liegen an 15 vor, bevor 16 sein Gewicht setzt. Es ist daher möglich, die folgende Rechnung bereits bei 15 auszuführen. Der Kanal von 15 an 16 überträgt weiterhin nur die bisherigen beiden Beträge.

**Regel.** Bilde $R=19C_{19}-C_{16}$. Liegt $R$ über $0{,}2059$, ist $s=+1$. Liegt $R$ darunter, ist $s=-1$. Gleichheit tritt in den geprüften Bereichen auch nach Rundung auf vier Nachkommastellen nicht auf.

### Herleitung der Rechenkonstanten

Wir verwenden nur die ursprünglichen [Polynomkoeffizienten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/Felder.json), keine stationären Lösungen zu den zusätzlichen Endverknüpfungen. Die drei normierten Eingaben $u,v,z$ von I1.6 durchlaufen unabhängig $[-1,1]$. Der erste Parameter $u$ entspricht der normierten Grösse $D$. Für jede der sechs Kombinationen aus Modus und Schalter bezeichne $p_\alpha$ die Koeffizienten von $C_{16}$ und $q_\alpha$ die von $C_{19}$.

Der lineare Einfluss von $u$ lässt sich in einer Differenz weitgehend aufheben. Als einfache Rechenvorschrift wählen wir die grösste ganze Zahl, die in allen sechs Fällen den Quotienten $p_{100}/q_{100}$ nicht übersteigt. Alle Nenner sind ungleich null. Die Quotienten liegen zwischen $19{,}6200$ und $20{,}3284$, der kleinste unter 20. Das ergibt den Faktor 19. Diese Wahl ist eine Rechenhilfe. Aus seiner Übereinstimmung mit der Konstanten der Zeitgleichung folgt hier kein physikalischer Zusammenhang.

Wir ziehen die Polynome koeffizientenweise voneinander ab, damit die gemeinsame Abhängigkeit von $u,v,z$ erhalten bleibt. Mit $r_\alpha=19q_\alpha-p_\alpha$ und $H=\sum_{\alpha\ne0}|r_\alpha|$ gilt auf jedem abgeschlossenen Würfel

$$
 r_0-H\le R\le r_0+H.
$$

| Modus | Obere Schranke bei $s=-1$ | Untere Schranke bei $s=+1$ |
| --- | ---: | ---: |
| L | 0,204884 | 0,207211 |
| B | 0,204875 | 0,206985 |
| U | 0,204495 | 0,207340 |

Die Tabelle ist nach aussen gerundet. Sei $a_-$ das Maximum der drei ungerundeten oberen Schranken und $a_+$ das Minimum der drei ungerundeten unteren Schranken. Der auf vier Nachkommastellen gerundete Mittelpunkt $(a_-+a_+)/2$ ergibt $0{,}2059$. Es gilt

$$
 \min\{0{,}2059-a_-,\ a_+-0{,}2059\}>0{,}001.
$$

Die beiden Rechenkonstanten sind damit vor allen Vergleichen aus der alten Tabelle bestimmbar. Es gibt keine Anpassung von Gewichten oder Kopplungen an eine neue Ordnung. Der Ausleser ist weder als einzige noch als optimale lineare Trennung ausgewiesen.

## 2. Welche Genauigkeit muss die Nachricht haben?

Verändert sich jeder Betrag um höchstens $0{,}00005$, so ändert sich $R$ um höchstens $(19+1)\cdot0{,}00005=0{,}001$. Die Auslese bleibt eindeutig. Dies umfasst die Rundung beider Eingänge auf vier Nachkommastellen zur jeweils nächsten Zahl. Für ganzzahlige gerundete Einheiten $n_i=\operatorname{round}(10^4 C_i)$ genügt der Vergleich von $19n_{19}-n_{16}$ mit 2059.

Für den Gegenbeleg genügen der Modus B, $a=0$ und $W=2049$.

| Schalter | $D$ | $C_{16}$ gerundet | $C_{19}$ gerundet | Beide mit drei Stellen |
| --- | ---: | ---: | ---: | --- |
| $-1$ | 1901 | 0,03966379159 | 0,01287041007 | (0,040 und 0,013) |
| $+1$ | 1957 | 0,04042269760 | 0,01304561151 | (0,040 und 0,013) |

Auch bei direkter Rundung der exakten Beträge auf null, eine oder zwei Nachkommastellen stimmen die jeweiligen Paare überein. Kein Empfänger dieser gerundeten Paare kann die Zweige in allen Fällen unterscheiden. Somit sind **vier Nachkommastellen minimal** für die einheitliche Rundung beider unveränderten Beträge ohne Nebenwissen. Diese Aussage betrifft weder andere Kodierungen noch die Genauigkeit der Gewichte selbst. Die Toleranzen für die Gewichte sind wesentlich enger. Im Modellversuch bleiben die für die Gewichte verwendeten Beträge ungerundet.

Ein einzelner der beiden alten Beträge genügt über den reellen Präparationsbereichen ebenfalls nicht. Für beide Schalter im Modus B bei $a=0$ und $W=2049$ liegen die Werte von $C_{16}$ bei $D=1901$ unter 0,045 und bei $D=2050$ darüber. Für $C_{19}$ gilt dieselbe Aussage mit 0,0132. Stetigkeit garantiert also getrennte Überlappungen für jeden der beiden Kanäle. Die dabei nötigen reellen $D$ dürfen verschieden sein. Für die dreistellige Kollision in der Tabelle genügen hingegen rationale Eingaben.

## 3. Welche Rolle wird am Ende verbunden?

Für die beiden Modellstämme mit ihrer vorgegebenen Rollenstruktur unterscheiden wir die Vorhersage einer Rolle von der Benennung eines künftigen Ereignisses. Die Nummer 13 wird nur beim Prüfen des Ergebnisses verwendet.

Bei der Geburt eines Ereignisses werden die maximalen Elemente seiner strikten Vergangenheit als direkte Eltern bestimmt. Eine Gruppe von mindestens zwei Eltern ist geeignet, falls ihre strikten Vorgängermengen als Mengen identisch sind und darin das markierte Schalterereignis liegt. Eine **Hauptmeldung** nennt eine solche Gruppe $G$ und genau einen weiteren direkten Elternteil. Eine **reine Meldung** entsteht bei $s=+1$, wenn die geeignete Gruppe $F$ sämtliche direkten Eltern umfasst.

Für den vollständigen, vorgegebenen Stamm liegen die folgenden Rollen vor.

- Die Hauptmeldungen kommen von 23 allein oder von 23 und 24. Sie haben $G=\{4,5,6\}$ und den weiteren Elternteil 21.
- Die einzigen Ursprünge mit reiner Gruppenstruktur und passender Schaltermarke sind 11 mit $F=\{4,5\}$ und 13 mit $F=\{4,5,6\}$. Nur bei $s=+1$ senden sie in der alten Regel die reinen Meldungen. Die gleichartigen Eltern bei 22 haben keine Schaltermarke in ihrer gemeinsamen Vergangenheit.
- Von beiden reinen Gruppen ist daher genau eine so gross wie die Gruppe der Hauptmeldungen. Wegen $F\subseteq G$ ist dies genau $F=G$. Ihr Ursprung ist 13. Um diese Rolle zu erkennen, genügt bei der Verknüpfung ein Vergleich bereits eingetroffener Meldungen.

Die [Paarregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.py) verlangt $m=(3+s)/2$ Hauptmeldungen mit übereinstimmenden Merkmalen. Bei einem Paar verlangt sie zusätzlich je eine reine Meldung jeder Grösse von 2 bis $|G|$. Die Meldungen müssen denselben markierten Vorbereich haben. Die Ursprünge der benötigten Meldungen sind die direkten Eltern des Endereignisses.

| Früher Schalter | Zahl der Hauptmeldungen | Benötigte reine Gruppen | Direkte Eltern jedes Ausgangs bei einheitlicher Regel |
| --- | ---: | --- | --- |
| $-1$ | 1 | keine | 23 |
| $+1$ | 2 | Zweier- und Dreiergruppe | 11, 13, 23, 24 |

Es folgt die bedingte Identität

$$
 \mathbf 1_{\{13\text{ direkter Elternteil von }T'\}}
 =\frac{1+s}{2}
 =\mathbf 1_{\{19C_{19}-C_{16}>0{,}2059\}}.
$$

Das ist eine frühe Vorhersage der Beteiligung im vorgegebenen Stamm. Die Endereignisse selbst erhalten ihre Eltern über die lokale Melderegel. Sie müssen kein Ergebnis von 15 an 13 weiterleiten. 13 kann in einer Geburtsreihenfolge schon vor 16 entstanden sein oder erst danach. Eine frühe Auslese sagt weder die Geburtsreihenfolge noch die Identität in einer willkürlichen Nummerierung voraus.

## 4. Weshalb Reihenfolge und Umbenennung das Ergebnis nicht ändern

Jede Meldung beruht auf einer bereits abgeschlossenen strikten Vergangenheit. Die Ursprünge der möglichen Meldungen sind paarweise unvergleichbar. Die Vereinigung der unteren Abschlüsse einer Auswahl enthält genau die ausgewählten Ursprünge unter diesen Kandidaten. Somit ist jeder Teilstand realisierbar. Für jede feste Anforderung entsteht genau dann ein Angebot, wenn alle benötigten Ursprünge vorliegen. Das Angebot bleibt nach weiteren Geburten unverändert. Es ist keine Prüfung nötig, ob später noch etwas eintreffen könnte.

Der Prüfer untersucht alle Teilmengen der möglichen Meldungen. Es gibt für den Stamm N25 zwei Teilstände bei den alten Meldungen und acht bei zusätzlicher Freigabe beider reinen Meldungen. Für N26 sind es in beiden Fällen sechzehn. Bei jeder erfolgreichen Auswahl prüft er den unteren Abschluss und die direkten Eltern. Die beiden Ausgänge können sogar verschiedene Teilstände sehen. Bei gleicher Regel und kopierbaren Meldungen ist jede erfolgreiche Auswahl dieselbe. Eine gemeinsame Modelluhr ist keine Vorgabe über die Reihenfolge der Rechenschritte.

Eine Umbenennung, die die Schaltermarke mitführt, erhält die Gleichheit von Vorgängermengen, Maximalität, Gruppengrössen, Inklusion und den Ursprung der Meldungen. Jeder Schritt führt deshalb unter beliebiger Umbenennung zum umbenannten Ergebnis. Zusätzlich werden pro Stamm 100 verschiedene Umbenennungen mit fester Testfolge nachgerechnet.

## 5. Welche Annahme die Auswahl trägt

In der [Zusatzprobe D](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/Zusatzplan.md) bleibt das erste Endereignis $T$ an die volle Paarregel gebunden. Für $T'$ ist die Auswahl zunächst offen. Im Stamm N26 ergeben feste Anforderungen an die reinen Meldungen vier verschiedene graphisch kausale Regeln bei denselben frühen Signalen.

| Feste Anforderung für $T'$ zusätzlich zu 23, 24 | Direkte Eltern von $T'$ | Beteiligung von 13 | Fall in I1.7 |
| --- | --- | --- | --- |
| Beide Grössen | 11, 13, 23, 24 | ja | D1 |
| Keine | 23, 24 | nein | D2 |
| Nur Grösse 2 | 11, 23, 24 | nein | D3 |
| Nur Grösse 3 | 13, 23, 24 | ja | D4 |

In N25 senden die beiden reinen Ursprünge nach der ursprünglichen Vorschrift keine Meldung. Wird eine solche Meldung dennoch verlangt, entsteht kein Angebot. D3 und D4 dieses Stamms lassen sich durch eine offen geänderte Sendevorschrift realisieren, die reine Gruppen auch bei negativem Schalter meldet. Dann genügt die feste Anforderung der Grösse 2 oder 3 neben der einen Hauptmeldung. Der Prüfer zeigt die Möglichkeiten getrennt. Die Frage der stationären Zulässigkeit beantwortet erst die [Zusatzrechnung I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md).

Für zwei Ausgänge mit identischer deterministischer Regel und denselben wiederverwendbaren Meldungen folgt in diesen Stämmen D1. Die Summe ihrer Beiträge bei gleicher Uhr und halbiertem Gewicht ist dann algebraisch genau der bisherige Endbeitrag. Diese Fortsetzung ist die Identitätskontrolle von I1.7. Sie erzeugt keine neue Art der Elternwahl.

Sollen die Ausgänge verschiedene Anforderungen stellen, kann ein festes Gesetz zwei verschiedene Elternmengen als ungeordnetes Paar ausgeben. Dazu braucht es keine unabhängig einstellbare Eingabe pro Lauf. Das Gesetz muss jedoch die beiden verschiedenen Aufgaben festlegen. Die Gleichheit von Uhr und Gewicht liefert diese Aufgaben nicht. Selbst Umbenennungskovarianz allein schliesst ein solches ungeordnetes Paar nicht aus. Bei zwei vorab bezeichneten, ansonsten gleich behandelten Ausgängen wäre eine Zuweisung verschiedener Aufgaben eine zusätzliche Unterscheidung der Rollen.

Bleibt im selben Modell die Wahl zwischen D2 und D4 bei identischen Anfangsdaten frei, muss eine korrekte frühe Meldung mindestens zwei Zustände unterscheiden. Ein Bit kennzeichnet die beiden Varianten. Die vorhandene Schaltermarke ist in beiden Fällen gleich. Ihre Auslese aus den alten Beträgen liefert damit keine Information über eine zusätzlich freie Wahl. Eine physikalische Herleitung einer solchen Wahl oder der eingesetzten I1.6-Kalibrierung bleibt offen.

## Nachrechnung

Im entpackten Ordner mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS bindung.py
~~~

[Der Prüfer](bindung.py) bindet Programme und Koeffizienten der I1.6-Regel sowie die Modellordnung an ihre SHA-256-Werte. Er prüft die rationalen Hüllen, die Rundungsgrenzen, die Gegenbeispiele, die tatsächlichen Kanäle bei 168 Eingaben und die strukturellen Aussagen. Es werden keine neuen Koeffizienten für die Gewichte berechnet.
