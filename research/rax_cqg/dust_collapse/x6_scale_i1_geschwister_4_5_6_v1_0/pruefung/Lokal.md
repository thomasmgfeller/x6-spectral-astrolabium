# I1.17 · Wie weit trägt die Uhr des gemeinsamen Elternereignisses?

**Ergebnis.** Die vier Vorgänger der Geschwister bestimmen ihre gemeinsame Uhr und eine gewichtete Summe, die auch Ereignis 16 enthält. In einer eingeschränkten Klasse von Endanschlüssen kann man mit der bereits vorliegenden Uhr bei 3 alle drei Gewichte berechnen. Dafür braucht man die Modellgleichungen ausserhalb der gemeinsamen Vergangenheit. Die Rechnung klärt weder die Entstehung von $t_3$ noch die Rollenwahl der Geschwister.

## 1. Was die frühe Bilanz tatsächlich liefert

Schreibe $z=t_3$, $b=t_2=2+32/2^{21}$, $M=w_4+w_5+w_6$ und $f=t_4=t_5=t_6$. Für die Kopplungen $(-8,16,-9,1)$ von 0 bis 3 hebt sich der quadratische Term der Uhrgleichung auf. Es folgt

$$
f=\frac{35-9b^2+z^2}{2(16-9b+z)}.
$$

Auf dem vorgegebenen Stamm seien die späteren Enden für 0 neutral, also $c_{0\ell}=0$ an jedem Ende. Das gilt insbesondere, wenn jedes Ende ein Hauptkind in seiner Vergangenheit hat. Dann enthält das offene Intervall von 0 zum Ende mindestens vier Ereignisse. Die nicht verschwindenden Beiträge von 0 nach 1, 2, 3 sind $1/8,-9b/8,16z/8$. Nach 4, 5, 6 und 16 lautet die Kopplung jeweils $-8$. Alle übrigen Ziele haben Kopplung oder Gewicht null. Aus der geforderten Reaktion $J_0=j_0$ folgt

$$
fM+t_{16}w_{16}=C,\qquad C=\frac{(1-9b+16z)/8-j_0}{8}.
$$

Der [Rechner](lokal.py) bildet mit der Funktion **block** aus $j_0,z$ bereits $f,C$. Dies ist der Betrag, den alle vier Zielgewichte gemeinsam erfüllen müssen. Falls ein Ende doch zu 0 beiträgt, kommt rechts $\sum_\ell c_{0\ell}w_\ell t_\ell/8$ hinzu.

Eine frühe unabhängige Vorgabe von $t_{16}w_{16}$ würde die Summe $M$ bestimmen. Das Ereignis 16 ist mit den Geschwistern unvergleichbar. Sein gemessener Wert kann sie daher nicht auf einem kausalen Weg erreichen. Bei bekanntem $f,C$ ist die Übermittlung des passenden Produkts mathematisch gleichwertig mit der Übermittlung von $M$. Die Herkunft einer solchen Vorgabe bedarf einer eigenen Begründung.

Auch die übrigen drei Vorgängerzeilen sehen die Geschwister bei festen sonstigen Feldern nur über die Summe. Ihr gemeinsamer Beitrag zu den vier Reaktionen lautet

$$
M\,(-8f,\,16(f-1),\,-9(f-b),\,f-z).
$$

Die lineare Abbildung von den drei Gewichten auf diese Beiträge hat Rang eins. Selbst eine separat bekannte Summe lässt beide Teilungsrichtungen im Kern. Bei vorgegebener Symmetrie $w_4=w_5$ bleibt der Kontrast $w_6-w_4$ offen. Die Vollsysteme im [Zusatzvergleich aus I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) haben tatsächlich dieselben Werte $t_3,t_{16},w_{16}$ und damit dieselbe Summe, aber verschiedene Kontraste. Die Aussage über den Kern allein würde die Existenz solcher vollständigen Lösungen noch nicht beweisen.

## 2. Eine Klasse ohne Kenntnis des konkreten Anschlusses an 18

Wir legen den Stamm, die Zeitäste, die Zuordnung der Rollen und die [frühen Angaben von I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) zugrunde. Die zusätzliche Eingabe ist die bereits vorhandene Uhr $z$ des direkten Elternereignisses 3. Es wird vorausgesetzt, dass diese Daten eine zulässige stationäre Fortsetzung der folgenden Art besitzen. Alle Endgewichte sind positiv und ergeben zusammen $H=2^{-20}$.

- In N25 haben alle Enden den direkten Elternknoten 23.
- In N26 haben alle Enden die direkten Eltern 11, 13, 23, 24. Bei jedem Ende darf unabhängig zusätzlich 18 hinzukommen.

Das sind strukturelle Einschränkungen. Sie bestimmen in N26 weder die Zahl der Anschlüsse an 18 noch den daran beteiligten Anteil oder die Enduhren. Die Vorgänger von 18 liegen bereits unter einem der Hauptkinder. Die Hinzunahme von 18 verändert die Endspalte in N26 nur bei 18. Bei seinen Vorgängern sind die Kopplungen schon zuvor null, weil mindestens vier Zwischenereignisse vorliegen. Die Prüfung vergleicht dafür sämtliche Spalteneinträge. In N25 könnten sich auch die Koeffizienten bei 16, 17 und 20 ändern. Die Erweiterung auf 18 gilt deshalb nur für N26.

Alle Reaktionen ausser derjenigen bei 18 hängen von den Enden lediglich über $H$ und ihre gewichtete mittlere Uhr $T=\sum_\ell w_\ell t_\ell/H$ ab. Der Zusatzterm an 18 wäre $\sum_{\ell:\,18\prec\ell}w_\ell(t_\ell-t_{18})$. **Wir lassen die gesamte Reaktionszeile bei 18 weg.** Die Zeitgleichung für 18 bleibt erhalten.

## 3. Nur eine fallende Nullstelle ist zulässig

Bei gegebenem $z$ ergeben die Zeitgleichungen alle abhängigen Uhren auf den festgelegten Ästen. Schreibe $v=t_7$. Die Unbekannten sind die freien Gewichte, die Produkte $X_j=w_jt_j$ für $j=8,9,10$, ferner $v,T$. Zunächst lassen wir auch die Reaktionszeile 7 weg. Für jedes vorgegebene $v$ bleiben nun lineare Gleichungen. Zur numerischen Stabilisierung wird wie in [I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) die normierte Differenz der Zeilen 20 und 17 eingesetzt.

**Warum die Parametrisierung eindeutig ist.** Sei $A$ die quadratische Koeffizientenmatrix der I1.15-Reaktionsrechnung mit allen Zeilen ausser 7. Im Beweis dient die frühere Zeile 18 allein als Hilfszeile. Ihr rechter Wert wird nicht vorgegeben. Die [rationale Intervallrechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) mit rechter Seite $e_{18}$ schliesst $h=A^{-1}e_{18}$ ein. Dafür prüft sie eine Kontraktion mit komponentenweisen Radien und rationaler Näherung an die Inverse. Insbesondere ist $A$ invertierbar. Der Koeffiziententeil hängt vom Quellenparameter $D$, vom Anteil $a$, dem Zweig und $z$ ab. Die unterschiedlichen Sollreaktionen der Modi ändern nur die rechte Seite. Der weiteste D-Bereich umfasst die beiden anderen. Geprüft wird daher für beide Zweige auf

$$
1901\le D\le2050,\quad |a|\le1{,}5\cdot10^{-9},
\quad -32\le 2^{21}(z-19/6)\le34.
$$

Wird Zeile 18 gestrichen, so ist $h$ die Richtung der Geraden aller Lösungen. Für die Komponente der Uhr bei 7 gilt $500<h_v<550$. Die Vorgabe von $v$ bestimmt also genau einen Punkt dieser Geraden. Alle Gewichte und Produkte sind affin in $v$. Die verbleibende Gleichung lautet

$$
R_7(v)=\sum_{j=8}^{10}c_{7j}(X_j-vw_j)
-w_7\sum_{i\prec7}c_{i7}(v-t_i)-2^{21}(v-7)=0 .
$$

Das ist ein Polynom vom Grad höchstens zwei. Die Reaktion an 15 und $0<w_i<1$ für die positiven Gewichte liefern an jeder zulässigen Lösung die grobe Schranke

$$
0<v\le t_{15}+\frac{t_{16}-t_{15}+16(t_{21}-t_{15})}{8w_7}<2000.
$$

Hier wurden alle negativen Beiträge ausser dem von 7 weggelassen. Es gilt zudem $-9<\sum_{j=8}^{10}c_{7j}w_j<17$. Mithilfe von

$$
R_7'(v)=
\frac{\sum_{j=8}^{10}c_{7j}(h_{X_j}-v h_{w_j})}{h_v}
-\sum_{j=8}^{10}c_{7j}w_j-w_7\sum_{i\prec7}c_{i7}-2^{21}
$$

erhält der Prüfer die folgenden äusseren Schranken an zulässigen Lösungen.

| Stamm | $h_v$ | $R_7'(v)$ |
|---|---:|---:|
| N25 | 525,2089 bis 548,6669 | −2 200 273 bis −1 977 088 |
| N26 | 509,8277 bis 531,6143 | −2 196 192 bis −1 980 853 |

Ein quadratisches Polynom kann nur eine einfache Nullstelle mit negativer Ableitung haben. Auch der lineare Fall ist damit eindeutig. Es muss keine Schranke für physikalisch unzulässige Zwischenwerte vorausgesetzt werden.

Die Implementierung **berechne** ersetzt die Zeile 18 direkt durch den Wert von $v$. Drei lineare Auswertungen bei $v=6,7,8$ bestimmen das Polynom exakt in reeller Arithmetik. Die fallende Nullstelle bestimmt anschliessend alle drei Gewichte. Es werden keine späteren Messungen, keine Nachschlagetabelle und keine Verbindungsdaten von 18 zu Enden benötigt. Die Rechnung benutzt aber die sonstigen stationären Gleichungen des Modellstamms. Ein Test auf beliebige fortsetzbare Eingaben ist damit nicht gegeben.

## 4. Tatsächliche Fortsetzungen und Empfindlichkeit

Im Stamm N26, Modus L, mit $D=1941$, $a=0$, $s=+1$, $W=2049$ haben beide Enden die gleiche Uhr. Nur Ende A hat zusätzlich 18 als Elternknoten. Setze $w_A=\lambda H$ und $w_B=(1-\lambda)H$. Im gesamten Bereich $0<\lambda\le0{,}01$ gibt es zulässige stationäre Lösungen. Bei $\lambda=0$ lassen wir A ganz weg. Das ergibt die reguläre Referenz, deren verbleibendes Ende sich wieder in zwei identische Enden mit positivem Gewicht aufteilen lässt.

Der Prüfer baut die 35 ursprünglichen Gleichungen aus der Ordnung auf. Gegenüber der Referenz ändert sich nur Zeile 18 um $\lambda H(T-t_{18})$. Setze $\lambda=(1+\eta)/200$, $|\eta|\le1$. Mit einer affinen Mitte in $\eta$ und rationalen Korrekturradien wie im [Rechteckbeweis von I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Freiheit.md) liegt die normierte Bildschranke unter 0,801 und die Kontraktionszahl unter 0,000031. Die Gewichte im Stamm erfüllen ihre Schranken. Die Differenzen der Kreuzprodukte für die erforderliche Zeitordnung übersteigen $1{,}15\cdot10^{-5}$. Die Vorzeichen der Zeitäste werden einzeln geprüft. Der stetige Lösungszweig liegt in $-3<2^{21}(z-19/6)<-2$.

Für die Änderung zwischen $\lambda=0$ und $\lambda=0{,}01$ in dieser Reihenfolge gelten strikte Grenzen.

| Grösse | Untergrenze der Änderung | Obergrenze der Änderung |
|---|---:|---:|
| $t_3$ | −8,481 · 10⁻¹⁰ | −8,480 · 10⁻¹⁰ |
| $w_4=w_5$ | 7,1889 · 10⁻⁵ | 7,1891 · 10⁻⁵ |
| $w_6$ | −0,000140969 | −0,000140967 |
| $M$ | 2,810 · 10⁻⁶ | 2,813 · 10⁻⁶ |

Schon auf diesen zwei Lösungen ist $|\Delta w_6|/|\Delta t_3|>166\,000$. Wer nur die Präparation kennt, kann sie nicht unterscheiden. Selbst bei einer Uhrmessung mit garantiertem Fehler bis $4{,}241\cdot10^{-10}$ können beide dieselbe Anzeige liefern. Der grössere absolute Fehler einer gemeinsamen Schätzung von $w_6$ übersteigt dann $0{,}0000704835$. Dies ist ein Modellvergleich, keine Messgenauigkeit eines Geräts.

## 5. Reproduktion und Einordnung

Im entpackten Prüfverzeichnis mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS lokal.py
~~~

In den 216 I1.15-Fällen überprüft das Programm die frühe Summenidentität und alle 648 Geschwistergewichte. Die Abweichungen von den numerischen Referenzkandidaten bleiben unter $10^{-85}$. In der zusätzlichen Familie werden bei 0,25, 0,5 und 1 Prozent Anteil für A jeweils die Mittelpunkte vollständiger Punktzertifikate verglichen. Die Unterschiede bleiben unter $10^{-55}$. Diese Zahlen sind interne Vergleiche mit endlichen Kandidaten. Der algebraische Nachweis der Eindeutigkeit und die Intervallprüfung der Existenz sind davon getrennt.

Die Zusatzfamilie zeigt, dass die exakte Uhr bei 3 in der eingeschränkten Klasse relevante Information trägt. Ihre Entstehung aus der frühen Präparation ist offen. Eine nachträglich aus den Enden bestimmte Uhr als Anfangsdatum einzusetzen, würde die gesuchte Autonomie voraussetzen. Für weiter gelockerte Endanschlüsse belegt bereits I1.16 mehrere Aufteilungen bei exakt gleichem $t_3$.
