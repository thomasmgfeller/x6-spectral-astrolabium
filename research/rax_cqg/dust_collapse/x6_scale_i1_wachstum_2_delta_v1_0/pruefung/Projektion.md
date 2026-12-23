# I1.18 · Erst die Summe bestimmen, dann die Gewichte aufteilen

**Für die ursprüngliche Paarregel lassen sich $t_3$, die Summe $M$ und der Unterschied $\Delta$ vor der Geburt der drei Geschwister berechnen.** Bei der Suche nach $t_3$ treten weder $w_4,w_5,w_6$ noch ihre Differenzen als Unbekannte oder als Eingaben auf. Anschliessend bestimmt eine kurze Differenzformel beide Gewichtswerte.

Vorausgesetzt sind die vollständige Präparation $(j_0,j_1,j_2,s,D,a,W)$ bei 2 und die festen Modellgesetze. Dazu gehören der Stamm, die Kopplungen, die Zeitäste, die festen Gewichte und die ursprüngliche Paarregel. Der Rechner ermittelt die benötigten Werte späterer Ereignisse aus den Gleichungen. Er braucht keine später gemessene Uhr, keine Gewichtstabelle und keinen nachträglichen Abgleich. **Er verwendet die stationären Bedingungen des ganzen vorgegebenen Modells.** Die vier gemeinsamen Vorgänger allein liefern diese Bedingungen nicht. Insbesondere geht schon die Forderung $J_4+J_5+J_6=0$ über die vier frühen Reaktionszeilen hinaus.

## 1. Eine Spalte und eine Zeile für drei Geschwister

Setze $S=2^{21}$, $b=t_2=2+32/S$, $z=t_3$ und $Z=S(z-19/6)$. Wir wählen zunächst ein beliebiges $Z\in[-32,34]$. Die [Zeitgleichungen aus I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) liefern auf den vorgeschriebenen Ästen die abhängigen Uhren. Die drei Geschwister haben dieselben Eingangskoeffizienten $(-8,16,-9,1)$ und dieselbe Uhr

$$
f=t_4=t_5=t_6=\frac{35-9b^2+z^2}{2B},\qquad
B=16-9b+z>1{,}1665.
$$

Die untere Grenze folgt bereits bei $Z=-32$. Für $i=4,5,6$ gilt daher $G_i=\sum_{k\prec i} c_{ki}(f-t_k)=-B$. Schreibe

$$
M=w_4+w_5+w_6,\qquad A_i=\sum_{j\succ i}c_{ij}w_j(t_j-f),
\qquad J_i=A_i+B w_i.
$$

Die vorgeschriebenen Reaktionen $J_i$ dieser drei Stellen sind null. Da die drei Geschwister unvergleichbar sind, enthält kein $A_i$ eines ihrer Gewichte. Ausserhalb der drei Zeilen sehen nur 0 bis 3 diese Gewichte. Ihr gemeinsamer Beitrag ist

$$
M\,(-8f,\ 16(f-1),\ -9(f-b),\ f-z).
$$

Das gibt direkt die Spalte für $M$. Die neue Summenzeile ist

$$
A_4+A_5+A_6+B M=0.
$$

[projektion18.py](projektion18.py) trägt pro Vorgänger den gemeinsamen Faktor einmal in die Spalte für $M$ ein. Für die Summenzeile addiert es dagegen alle ausgehenden Beiträge. Jede betroffene Gegenzeile erhält weiter ihren eigenen Fluss. Die Reaktionszeile bei 7 bleibt zunächst offen.

## 2. Welche Gleichungen beim Zusammenfassen verloren gehen

Zur Begründung ergänze die beiden Differenzen $u=w_4-w_5$ und $v=w_4-w_6$. Die drei Koordinaten $(M,u,v)$ bestimmen die drei Ausgangswerte eindeutig, denn $3w_4=M+u+v$. Dieselbe invertierbare Abbildung auf den Zeilen ergibt neben der Summe die beiden Gleichungen

$$
Bu=A_5-A_4,\qquad Bv=A_6-A_4.
$$

Die umgeformte Matrix ist eine Blockdreiecksmatrix. Der obere Block enthält das reduzierte System und rechts davon zwei Nullspalten. Im unteren rechten Block steht $B$ mal die zweidimensionale Einheitsmatrix. Daher hat jede reduzierte Lösung genau eine Fortsetzung zu einer Lösung der vollständigen linearen Gleichungen. Umgekehrt projiziert jede vollständige Lösung auf eine reduzierte. Diese Äquivalenz gilt bei **jedem** untersuchten $Z$, einschliesslich der Zwischenwerte während der Suche. Die physikalischen Gewichtsschranken sind erst an der abschliessenden Lösung zu prüfen.

## 3. Berechnung der Uhr und Summe

Enden mit derselben Kopplungsspalte werden durch das Gesamtgewicht $H=2^{-20}$ und die gewichtete mittlere Uhr $T$ vertreten. Denn für jeden Ursprung $i$ ist die Summe der Endbeiträge $c_{iT}H(T-t_i)$. Bei $s=-1$ hat jedes Ende nur 23 als direkten Vorgänger, bei $s=+1$ hat es 11, 13, 23 und 24. Eine individuelle Enduhr braucht der Rechner nicht.

Bei festem $Z$ löst die Funktion `reduziert` die linearen Gleichungen für $M$, die übrigen freien Gewichte, die Produkte $X_j=w_jt_j$ bei $j=8,9,10$ und die beiden Uhren $t_7,T$. Dabei ersetzt die normierte Differenz zu Zeile 17 die Zeile 20 wie in I1.15. Es verbleiben **18 Unbekannte in N25 und 19 in N26**. Die offene Zeile lautet

$$
R_7(Z)=\sum_{j=8}^{10}c_{7j}(X_j-w_jt_7)
-w_7\sum_{i\prec7}c_{i7}(t_7-t_i)-S(t_7-7).
$$

Sie benötigt weder $u$ noch $v$. Daher stimmen ihre Werte als Funktion von $Z$ mit der ursprünglichen Elimination identisch überein. Der [I1.15-Intervallbeweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) liefert die Invertierbarkeit des vollständigen linearen Systems und damit diejenige des reduzierten Systems. Er liefert auch $13\,000<R'_7(Z)<27\,500$ und $56\,000<R_7(0)<61\,000$. Es gibt genau eine Nullstelle in $[-32,34]$, und sie liegt in $(-5,-2)$.

In exakter Arithmetik konvergiert $Z_{k+1}=Z_k-R_7(Z_k)/20\,000$ ab $Z_0=0$. Die Abbildung bleibt im Startintervall und hat Lipschitzkonstante höchstens $3/8$. Damit bestimmt die Rechnung $z_*=19/6+Z_*/S$ und $M_*$ ohne Kenntnis eines der drei Einzelgewichte. Diese Aussage gilt auf den sechs Parameterbereichen von I1.15 mit den dort festgelegten Sollreaktionen. Der schnellere numerische Test verwendet Sekanten und zertifiziert die erreichten Lösungen separat.

## 4. Rückrechnung mit vier oder fünf Beiträgen

Die Plätze 4 und 5 haben dieselben ausgehenden Kopplungen. Deshalb gilt $A_4=A_5$ und $u=0$. Setze $x=w_4=w_5$, $y=w_6$ und $\Delta=x-y=v$. Mit $q_j=w_j(t_j-f)$ und $q_T=H(T-f)$ liefert die Differenz der ausgehenden Kopplungen von 6 und 4

$$
\boxed{B\Delta=-8q_7-q_{11}+10q_{12}+24q_{14}-8\,\mathbf 1_{\{s=+1\}}q_T.}
$$

Zum Beispiel ist $c_{6,12}-c_{4,12}=1-(-9)=10$. Bei 13 und den gemeinsamen Kindern verschwinden die Differenzen. Die Endkoeffizienten sind in N25 zweimal $-9$, in N26 dagegen $-8$ bei 6 und null bei 4. Auch in N25 bleiben die vier übrigen Beiträge über das gelöste System von der Modellregel abhängig. Der Prüfer kontrolliert die gesamte Differenzzeile und den Wert der Kurzformel gegen $A_6-A_4$.

$$
\boxed{x=(M+\Delta)/3,\qquad y=(M-2\Delta)/3.}
$$

Die [Rollenregel](Rolle.md) kann bei 2 die beiden Paaraufträge mit $x$ und den Einzelauftrag mit $y$ versehen. Die Berechnung der beiden Beträge braucht keine Auswahl einer benannten Stelle. Umbenennung vertauscht die Empfänger zusammen mit den von ihnen abhängigen Anschlüssen. Bei frei wählbarer Endregel entfällt die Grundlage für eine eindeutige Rechnung. Die [Fortsetzungen P und Q](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Paar.md) zeigen diese Grenze selbst bei gleicher Summe.

## 5. Sechs Beispiele und 216 rationale Zertifikate

Für $D=1941$, $a=0$, $W=2049$ sind alle Zahlen einzeln auf zwölf Nachkommastellen gerundet. Bei diesem $D$ stimmen die drei Sollreaktionen der Modi L und U für das jeweilige $s$ überein.

| Fall | $\Delta$ | $M$ | $x$ | $y$ | $t_3$ |
|---|---:|---:|---:|---:|---:|
| L25 | −0,061695580377 | 0,091407087352 | 0,009903835658 | 0,071599416035 | 3,166665323138 |
| L26 | 0,003068629182 | 0,099654413341 | 0,034241014174 | 0,031172384993 | 3,166665284525 |
| B25 | −0,025424458901 | 0,114935265490 | 0,029836935530 | 0,055261394430 | 3,166665299453 |
| B26 | 0,039575400863 | 0,123212372101 | 0,054262590988 | 0,014687190125 | 3,166665260694 |
| U25 | −0,061695580377 | 0,091407087352 | 0,009903835658 | 0,071599416035 | 3,166665323138 |
| U26 | 0,003068629182 | 0,099654413341 | 0,034241014174 | 0,031172384993 | 3,166665284525 |

Das Testgitter enthält je Modus beide Vorzeichen, für $D$ die beiden Grenzen, ihren Mittelwert und 1941, für $a$ die Werte $0,\pm1{,}5\cdot10^{-9}$ und für $W$ die Werte $2049$ und $2049\pm0{,}01$. Der vollständige Aufruf im entpackten Verzeichnis mit Python 3.12 und Standardbibliothek lautet

~~~sh
python3 -IBS projektion18.py
~~~

Die Kandidatensuche arbeitet mit 120 Dezimalstellen. In den 216 Fällen genügen nach den beiden Startauswertungen bei $Z=-32,34$ höchstens sieben Sekantenschritte. Die Rückrechnung der Gewichte erfolgt mit rationalen Zahlen. Danach prüft der [ursprüngliche Punktprüfer](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/punktbeweis.py) sämtliche 7 344 Gleichungen in den Originalkoordinaten mit mittlerem Ende, einschliesslich der einzelnen Reaktionen bei 4, 5, 6, 17 und 20.

Der maximale Rest ist kleiner als $9{,}06\cdot10^{-89}$. Im Würfel vom Radius $10^{-50}$ gilt für die korrigierende Abbildung aus [I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) die Kontraktionsschranke $q<9{,}18\cdot10^{-24}$. Ihr Schritt am Mittelpunkt hat die obere Schranke $\beta$. Geprüft werden $\beta+10^{-50}q<10^{-50}$ und $\beta/(1-q)<7{,}83\cdot10^{-65}$. Im ganzen Würfel bleiben die Gewichte zulässig, die Zeiten geordnet und die Vorzeichen der Zeitäste erhalten. Der letzte Fehlerwert gilt für jede ursprüngliche Koordinate. Für $\Delta$ genügt das Doppelte und für $M$ das Dreifache. Der Prüfer kontrolliert an beiden Grenzen dieser Fehlerspannen jeweils die Rundung der Tabelle.
