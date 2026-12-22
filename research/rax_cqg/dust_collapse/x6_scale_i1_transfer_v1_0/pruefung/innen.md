# I1.7 · Gegenprobe B · Eine neue Relation im Innern

**Ergebnis.** Die Paarregel liefert in 50 der 116 Eingriffe genau eine Elternmenge für T. In 58 Fällen fehlt ein Angebot, in acht Fällen konkurrieren mehrere. Bei allen 67 angebotenen Abschlüssen schliessen die Gleichungen und die strikten Zulässigkeitsbedingungen gemeinsam eine stationäre Lösung aus. Das gilt in den ganzen sechs Parameterquadern. Somit lässt sich hier kein Fehler der beiden frühen Gewichtsprognosen messen.

Davon unabhängig verletzen die unveränderten I1.6-Felder in **jeder** der 116 neuen inneren Ordnungen eine vorgeschriebene Zeitgleichung. Sogar wenn die Zeitordnung eingehalten wird und die Meldungen einen eindeutigen Abschluss liefern, scheitert die Übertragung des vollständigen Feldsatzes.

## Zählung vor dem Endereignis

Der Prüfer liest die transitive Relation aus der über SHA-256 gebundenen Modelldatei und entfernt T. Die Kandidaten sind alle gerichteten Paare bislang unvergleichbarer Orte unter 4, 5, 6, 11, 12, 13, 14, 18, 21 und den gemeinsamen Kindern. Gezählt werden bezeichnete Ereignisse. Beispielsweise bleiben die Zusätze von 4 und 5 nach 18 einzeln sichtbar. Für $x\prec y$ kommen genau die bislang fehlenden Relationen aus

$$
(\operatorname{Past}(x)\cup\{x\})\times(\operatorname{Future}(y)\cup\{y\})
$$

hinzu. Der Prüfer kontrolliert Transitivität und Verschiedenheit der Ordnungen. Die unveränderten Funktionen [sende und angebote](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.py) erhalten die neuen Vorgeschichten und die Marke bei 2. Wegen der positiven Bedingungen bleibt jedes einmal vorhandene Angebot bestehen. Bei erlaubtem Aufschub von T ist jedes der am Schluss gezählten Angebote erreichbar. Für jedes Angebot wird geprüft, dass die genannten Ursprünge genau die maximalen Elemente ihrer vereinigten unteren Abschlüsse sind.

| Zweig | Angebote pro Eingriff | $t_x<t_y$ | $t_x=t_y$ | $t_x>t_y$ | Eingriffe |
| --- | ---: | ---: | ---: | ---: | ---: |
| N25 | 0 | 8 | 6 | 2 | 16 |
| N25 | 1 | 15 | 0 | 14 | 29 |
| N25 | 2 | 0 | 0 | 7 | 7 |
| N26 | 0 | 17 | 8 | 17 | 42 |
| N26 | 1 | 11 | 0 | 10 | 21 |
| N26 | 3 | 0 | 0 | 1 | 1 |

Die Vergleiche betreffen die eingefrorenen Zeiten. Für die neu entstehenden Relationen vor T genügt der Vergleich des eingesetzten Paares, weil die übrigen strikten Vergleiche der Ausgangsordnung bereits gelten. Alle angebotenen direkten Eltern liegen zeitlich vor der unveränderten Endzeit. Die Gewichte selbst bleiben durch die Feldübernahme unverändert. Die Schranken für die ursprünglichen Relationen und Gewichte folgen aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md). Damit bleiben 26 Eingriffe mit passender Zeitordnung und eindeutigem Angebot.

- In N25 erzeugt $18\prec11$ die zusätzliche Hauptmeldung von 11 mit der Gruppe 4, 5 und dem weiteren Elternteil 18. Neben $\{23\}$ ist $\{11\}$ möglich. Auch $18\prec13$ sowie $21\prec j$ für $j=4,5,6,11,13$ liefern zwei Angebote. Bei $18\prec j$ für $j=4,5,6$ meldet nur noch 13 ein erfolgreiches Angebot.
- In N26 macht $6\prec21$ die 6 zum indirekten Vorgänger der beiden Kinder. Deren Gruppe hat jetzt Grösse zwei. Als reine Meldung genügt 11. Die einzige Auswahl ist $\{11,23,24\}$.
- Bei $21\prec6$ in N26 teilen 13, 23 und 24 die Hauptmeldung mit Gruppe $\{4,5\}$ und weiterem Elternteil 6. Jedes Paar aus diesen drei Orten bildet mit 11 ein Angebot. Dagegen fehlt etwa bei $4\prec21$ die nötige reine Meldung der Gruppe $\{5,6\}$.

## Probe der eingefrorenen Felder

Für jedes Paar $i\prec j$ wird die Anzahl der strikt dazwischenliegenden Ereignisse neu gezählt. Der Schichtkern lautet $1,-9,16,-8,0$, ab vier Zwischenereignissen gilt null. Alle sechs Sonderkorrekturen bleiben bestehen. Der Prüfer verwendet die [Modellgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) mit den Quellen aus I1.6. Die offenen Zeilen an 8, 9, 10 und T werden ausgelassen.

**Beispiel mit korrekter Zeitordnung und unveränderter Elternwahl.** Bei $4\prec18$ ändert sich die Zeile $F_{18}$ um

$$
8(t_{18}-t_1)^2-16(t_{18}-t_2)^2-9(t_{18}-t_3)^2+(t_{18}-t_4)^2.
$$

In L bei $D=1941$, $a=0$, $W=2049$ ergibt das mit dem bisherigen Rest zusammen rund $-46{,}258018$ in N25 und $-46{,}258019$ in N26. Die Änderung mehrerer Schichtzahlen erklärt, weshalb die blosse Ergänzung des neuen Terms kein gültiger Test wäre.

Jeder Zweig hat 84 festgelegte Eingaben. In den unveränderten Kontrollen stimmen die beiden Prognosen mit dem Vorwärtslauf exakt überein. Die Gewichts- und Zeitbedingungen gelten, die Reste jeder vorgeschriebenen Zeile liegen unter $7\cdot10^{-21}$. Vor T werden $52\cdot84+64\cdot84=9\,744$ Fälle untersucht. Die F-Zeilen hängen vom Abschluss nicht ab. Mit T werden zusätzlich $43\cdot84+24\cdot84=5\,628$ vollständige Fälle einschliesslich der J-Zeilen geprüft.

| Zweig | Kleinster Wert von $\max_j \lvert F_j\rvert$ im Raster | Grösster Wert im Raster | Grösster Betrag eines J-Rests bei Angeboten |
| --- | ---: | ---: | ---: |
| N25 | 3,594032 | 362,499166 | 3,722901 |
| N26 | 3,594085 | 362,501197 | 1,872454 |

Die Tabellenwerte sind gerundet. Auf dem ganzen normierten Würfel begrenzt die Summe der Beträge der nichtkonstanten Koeffizienten jedes Zeitpolynoms die Abweichung von seinem konstanten Term. Der Prüfer setzt diese Intervalle in jede F-Zeile ein und berücksichtigt beim Quadrieren eine mögliche Null im Differenzintervall. Exakte Gleichheit gleichzeitiger Rollen folgt aus den Koeffizienten. Auf allen Quadern und in jeder geänderten Ordnung gilt somit

$$
3{,}594 < \max_j |F_j| < 362{,}502 .
$$

## Ausschluss beliebiger zulässiger stationärer Lösungen

Die folgende Rechnung verwendet **keine** Näherung der vorhergesagten Felder. Gesucht wäre eine beliebige Lösung der vorgeschriebenen Gleichungen mit streng geordneten Zeiten und den geforderten Gewichten. Bereits notwendige Bedingungen führen zum Widerspruch. Keiner der 58 Fälle ohne Angebot erhält hier eine nachträglich ausgewählte Endordnung.

### 1. Anfangsbereich

Schreibe $b=t_2=2+32/S$, $S=2^{21}$ und $z=t_3$. Aus der Ordnung folgt $z>b$. Für jede angebotene Ordnung behält mindestens ein Ort aus 4, 5, 6 die Gleichung

$$
35-9b^2+z^2-2(16-9b+z)x=0,\qquad x>z .
$$

Für $z\ge4$ ist die linke Seite schon bei $x=z$ negativ und fällt in x. Der Wert bei $x=z$ fällt auch in z. Für $b<z\le2{,}001$ wäre der konstante Term grösser als 2 und $2(16-9b+z)\cdot100<2$. Eine positive Lösung müsste also $x>100$ erfüllen. Dies ist in sämtlichen Fällen ausgeschlossen.

- Hat 11 die ursprüngliche Gleichung, beträgt bei $u=t_{11}$ bereits $19-8(u-b)^2+16(u-z)^2\ge19-16(z-b)^2>0$. Die zwei weiteren Quadrate sind nichtnegativ.
- Andernfalls genügt die unveränderte Gleichung bei 13, falls vorhanden. Für $u=t_{13}$ gilt $19=8(u-z)^2-\sum_{i=4}^6(u-t_i)^2>5(u-z)^2$, also $x<u<z+2$.
- Wo beide Zeilen geändert sind, ist mindestens eine der zwei Zeiten an 4 und 5 grösser als 100. Für $u=t_{11}$ dürfen die beiden Quadrate dieser Vorgänger zur unteren Abschätzung weggelassen werden. Die übrigen Kopplungen summieren sich auf mindestens 15 bei Betragssumme höchstens 81. Die entsprechenden Vorgängerzeiten liegen zwischen 0 und 6, geprüft durch Einschluss aller geordneten Wurzeln bei 16, 19, 18 und 21. Damit ist $F_{11}\ge19+15u^2-2\cdot81\cdot6u-81\cdot36>0$ für $u\ge100$.

Der Prüfer beginnt daher mit dem geschlossenen Intervall $[2{,}001,4]$.

### 2. Einschluss aller Wurzeln

Die Impulszeiten an 15, 17, 20 und 22 werden jeweils durch $\tau_i\pm10^{-15}$ umfasst. Das folgt aus $|a|\le1{,}5\cdot10^{-9}$, $D\le2050$ und der Division durch $2S$. Die Rechnung schliesst damit alle Modi und beide Zweige ein. Die Zeilen werden nach Grösse der strikten Vergangenheit bearbeitet. Weder 7 noch ein offener Ausgang ist Vorgänger einer vorgeschriebenen F-Zeile.

Mit $C=10^{11}$, $M=10^{34}$, $v_i=Cc_{ij}$ und $u_i=Mt_i$ lautet die jeweilige Zeitgleichung

$$
 A u_j^2 - 2B u_j + D_0 = 0,\qquad
 A=\sum_i v_i,\quad B=\sum_i v_i u_i,\quad D_0=19CM^2+\sum_i v_i u_i^2 .
$$

Alle Intervallgrenzen in den skalierten Koordinaten sind ganze Zahlen. Die Zeiten selbst sind beliebig reell. Für $A=0$ werden alle Eckquotienten $D_0/(2B)$ nach aussen gerundet. Enthält der Nenner null, wird das z-Intervall geteilt. Für $A\ne0$ werden beide Vorzeichen in $(B\pm\sqrt{B^2-AD_0})/A$ verfolgt. Ein durchgehend negativer Radikand verwirft den Ast. Sonst wird seine Untergrenze bei null abgeschnitten und die Wurzel mit ganzzahliger Quadratwurzel nach unten und oben eingeschlossen. Nur wenn das obere Ende einer Wurzel höchstens die grösste untere Grenze ihrer Vorgänger erreicht, scheidet sie durch Zeitordnung aus.

### 3. Zusätzliche notwendige Schranken

Bei $c_{3T}=0$ sind alle Zeiten mit nichtverschwindender Kopplung an 3 eingeschlossen. Die Betragssumme aller ein- und ausgehenden Flüsse ist höchstens

$$
B_3=\sum_{i\prec3}|c_{i3}|(\overline t_3-\underline t_i)
 +\sum_{3\prec j}|c_{3j}|(\overline t_j-\underline t_3),
$$

da alle Gewichte höchstens eins sind. Summiert wird nur über nichtverschwindende Kopplungen. Aus $J_3=S(z-19/6)-(W-2048)$ folgt $S|z-19/6|\le B_3+2$. Ein Teilintervall, dessen Abstand von $19/6$ diese Schranke verletzt, scheidet aus. Bei $c_{3T}\ne0$ entfällt dieser Schritt.

Nur für $18\prec14$ wird zusätzlich $t_7<8$ erzwungen, und auch das nur auf Ästen mit bereits gesichertem $t_{23}\le100$. Schreibe $I_i=\sum_{h\prec i}|c_{hi}|$. Für $H_j\ge w_jt_j/t_7$ genügt bis einschliesslich 7 jeweils der Wert eins. Da 23 allein nach T mit Koeffizient eins ausfliesst, liefert $J_{23}=0$ mit $t_7>1$ die Schranke $H_T=100(1+I_{23})$. In den drei Paaren $(i,j)=(11,8),(12,9),(14,10)$ liefert $J_i=0$ der Reihe nach

$$
 H_j=1+\frac{I_i+\sum_{i\prec k,\ k\ne j}|c_{ik}|H_k}{|c_{ij}|}.
$$

Hier ist $t_i<t_7$, und jedes andere benötigte $H_k$ liegt bereits vor. Für die eingehenden Flüsse genügt $I_it_7$. Für die ausgehenden gilt $w_k(t_k-t_i)\le w_kt_k$. Damit folgt

$$
 S|t_7-7|=|J_7|\le t_7\left(I_7+\sum_{7\prec k}|c_{7k}|H_k\right)< St_7/8 .
$$

Die letzte Ungleichung wird rational geprüft. Das ergibt $t_{14}<t_7<8$. Keine Ausgangszeit wird vorab beschränkt.

### 4. Vollständigkeit

Bleibt auch nur ein möglicher Wurzelast übrig, halbiert der Prüfer das z-Intervall und wiederholt die Rechnung auf beiden geschlossenen Teilen. Ein ungelöster Ast an der Tiefengrenze bricht die Prüfung als Fehler ab. Über alle 43 Abschlüsse in N25 genügen 292 Endintervalle, über alle 24 in N26 weitere 161. Kein Ast bleibt übrig. Der Ausschluss beruht auf den Modellgleichungen, der vorgegebenen Endregel und den angegebenen strikten Ungleichungen. Er sagt nichts über eine frei ersetzte Endregel aus.

## Nachrechnung

[innen.py](innen.py) im entpackten Paket mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS innen.py
~~~

Die Ausgabe meldet alle mehrfachen und vom ursprünglichen Ziel abweichenden Angebote sowie die Häufigkeiten und Restgrenzen. Alle Entscheidungen erfolgen mit Ganzzahlen oder rationalen Zahlen. Dezimale Gleitkommazahlen dienen nur der Anzeige.
