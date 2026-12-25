# I1.36 · Welchen Einfluss haben die Hilfsuhren auf die Gewichte?

Um ein Gewicht bei 16 exakt vorzugeben, muss die lokale Regel die zulässigen Versätze der beiden Hilfsuhren unterscheiden können. Dies gilt selbst bei bekannter Schalterstellung. Bei 19 ändert sich die Frage. Dort kann das bereits erzeugte Gewicht bei 16 als Information dienen.

## Was wird festgehalten?

Die Rechnung übernimmt Variante A, Modus L, mit den drei Enden von I1.20 und den Gewichtsspalten von I1.33. Wir vergleichen innerhalb jedes Stamms bei festem Schalter $s=-1$ (N25) oder $s=+1$ (N26). Ordnung, Kopplungen, Endeltern, Quellen, Randgewichte, Zeitäste und $W=2049$ bleiben gleich. Für jedes feste $D$ in $[1941,1942.75]$ und jedes feste $a$ mit $|a|\le1.5\cdot10^{-9}$ variiert nur ein Eingabeparameter

$$
\delta=10^{-14}(k_s+\eta),\qquad k_-=896,\quad k_+=505,\quad -1\le\eta\le1.
$$

Die Hilfsuhren zeigen $8-\delta$ und $8+\delta$. Ihre Summe bleibt exakt gleich. Die Hauptenduhr und die übrigen freien Felder ergeben sich aus der Rechnung. Die Bezeichnungen N25 und N26 meinen die Stämme vor den zwei Hilfsenden.

**Lokaler Eingang.** Wir gestatten sogar die bekannten Präparationsdaten $D,a,s,W$ sowie die feste Modellvorschrift. Hinzu kommen die Kopplungen, Uhren und Gewichte der strikten Vorgänger und gegebenenfalls die eigene Uhr. Der Versatz, eine Kodierung davon und nachträglich ausgehende Paarreaktionen sind ausgeschlossen. Die Hypothese verlangt einen einzigen deterministischen Wert für jeden solchen Eingang.

- Die strikte Vergangenheit von 16 besteht aus 0, 1, 2 und 15. Sämtliche dortigen Uhr- und Gewichtsfelder sind konstant. Insbesondere gilt $t_{15}=t_2+1$ und $w_{15}=0$.
- Bei 19 kommt genau 16 hinzu. Die Uhren bei 16 und 19 folgen nacheinander aus $19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2=0$. Die Eingänge des Polynoms hängen jeweils nur von bereits feststehenden Uhren und Kopplungen ab. Ein Polynom höchstens zweiten Grades hat höchstens eine Nullstelle mit strikt negativer Ableitung. Der Prüfer bestätigt diesen Ast für beide Ereignisse durchgehend. Damit sind die beiden Uhren exakt unabhängig von $\eta$.

Die Eingangsgleichheit ist somit für 16 bewiesen. Für 19 gilt sie nur bei einem Leser, der $w_{16}$ und davon abgeleitete Anzeigen nicht sieht.

## Beweis der Ableitungsschranken

Die vollständigen 35 bzw. 37 Zeilen aus I1.20 werden mit den normierten Parametern $p=((D-1941.875)/0.875,a/(1.5\cdot10^{-9}),\eta)$ über dem Einheitswürfel $[-1,1]^3$ neu aufgebaut. In der Darstellung $X=C(p)+v$ ist $C$ affin. Für die Gleichungen $G(X,p)=0$ hat die Iteration

$$
v=F(v,p)=v-RG(C(p)+v,p)
$$

in der Norm $\|v\|_r=\max_i |v_i|/r_i$ die Bildschranke $m<0.801$ und die Lipschitzschranke $q<0.00028$ auf $\|v\|_r\le1$. Der Test benutzt die Summen der absoluten Monomschranken und ihrer Ableitungen. Aus $\|I-RG_X\|_r<1$ folgt die Invertierbarkeit der quadratischen Matrizen $R$ und $G_X$. Der Fixpunkt löst damit die ursprünglichen Gleichungen und hängt differenzierbar von den Parametern ab. Die Prüfung der Ordnung, der Gewichte und der Wurzeläste sowie der Vergleich mit allen anderen zulässigen Lösungen im vereinbarten Bereich $-32\le 2^{21}(t_3-19/6)\le34$ werden wiederholt. Das Vergleichsargument von I1.20 liefert eine Schranke unter 0.70 in der dortigen Skalierung.

Sei $h_i$ die Summe der absoluten Monomschranken der partiellen Ableitung $F_{i,\eta}$ bei festem $v$ und $b=\max_i h_i/r_i$. Aus $v'=F_v v'+F_\eta$ folgt zuerst $\|v'\|_r\le b/(1-q)$. Erneutes Einsetzen in jeder Zeile liefert

$$
\left|\partial_\eta X_i-\partial_\eta C_i\right|
\le h_i+qr_i b/(1-q).
$$

Die Schranken verwenden rationale Arithmetik. Gleitkommazahlen dienen nur als Vorschläge für die zu überprüfenden Hilfsgrössen.

| Stamm | Gewicht | Untergrenze für ∂ηw | Obergrenze für ∂ηw |
|---|---|---:|---:|
| N25 | 16 | 4.235807 × 10⁻⁷ | 4.235830 × 10⁻⁷ |
| N25 | 19 | 1.047460 × 10⁻⁸ | 1.047466 × 10⁻⁸ |
| N26 | 16 | 4.286777 × 10⁻⁷ | 4.286802 × 10⁻⁷ |
| N26 | 19 | 1.056089 × 10⁻⁸ | 1.056096 × 10⁻⁸ |

Die Grenzen sind strikt. Für $\partial_\delta w$ sind die Tabellenwerte mit $10^{14}$ zu multiplizieren. Die grosse Ableitung bezieht sich auf ein entsprechend schmales Versatzband.

## Beispiel und Kontrolle auf Linearität

Bei $D=1941$, $a=0$ liegen die Endwerte in folgenden nach aussen gerundeten Intervallen.

| Stamm | Gewicht | η = −1 | η = +1 |
|---|---|---|---|
| N25 | 16 | (0.048856667227, 0.048856667228) | (0.048857514393, 0.048857514394) |
| N25 | 19 | (0.006670311506, 0.006670311507) | (0.006670332455, 0.006670332456) |
| N26 | 16 | (0.040879522543, 0.040879522544) | (0.040880379903, 0.040880379904) |
| N26 | 19 | (0.006533966584, 0.006533966585) | (0.006533987705, 0.006533987706) |

Zur Kontrolle berechnet der Prüfer beide Enden und die Mitte auf einem rationalen Gitter. Für jeden Näherungsvektor $u$ in der Box wird der Fehler durch $\|F(u,p)-u\|_r/(1-q)$ eingeschlossen. Die Ausgaben der Endwerte verwenden den Faktor $10^{20}$. Für die Sekanten von $w_{19}$ über $w_{16}$ benutzt der Prüfer vor dem Runden die vollen Fehlerschranken. Beide Nenner sind strikt positiv. Die linke Steigung minus die rechte liegt für N25 zwischen $-9.80\cdot10^{-13}$ und $-9.79\cdot10^{-13}$, für N26 zwischen $-1.049\cdot10^{-12}$ und $-1.048\cdot10^{-12}$. Damit scheitert in jedem Stamm bereits bei dieser Präparation eine exakte affine Zuordnung über das ganze Band. Die Abweichung ist sehr klein.

## Exakte Wahl und Näherung

Da beide Ableitungen positiv sind, beträgt der kleinste maximale Absolutfehler einer gemeinsamen Zahl über alle Versätze bei festem $D,a,s$ genau

$$
E_j=\tfrac12[w_j(1)-w_j(-1)]=\tfrac12\int_{-1}^1\partial_\eta w_j\,d\eta.
$$

Die Dreiecksungleichung erzwingt diese Untergrenze, der Mittelwert der Randwerte erreicht sie. Er ist eine theoretische Vergleichszahl, deren Berechnung die Modelllösung voraussetzt. Für $E_j$ gelten also dieselben Grenzen wie in der Ableitungstabelle. Damit scheitert auch die absolute Toleranz $10^{-11}$ ohne Zusatzinformation. Bei 19 bezieht sich dieser Fehler auf die eingeschränkte Leseregel ohne $w_{16}$.

Bei bekanntem $D,a,s$ identifiziert ein **exaktes** $w_{16}$ den Versatz durch strikte Monotonie und damit im Modell auch $w_{19}$. Dies begründet keine zweite unabhängige Informationslücke bei 19. Ein vorab fest vereinbarter oder mitgeteilter Versatz erlaubt die eindeutige globale Rechnung. Offen bleibt, wie die Information früh verfügbar wird. Die Ungleichheit stationärer Lösungen belegt keine rückwärts laufende Übertragung.

## Reproduktion

Im entpackten Prüfarchiv startet `python3 -IBS a36/test.py` die Einzelprüfung. [Grenzdaten](bounds.json) und [Prüfprogramm](test.py) gehören zusammen. Die Quellen sind [I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) und [I1.33](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/pruefung/a33/Herleitung.md). Der Ordner `ref/` enthält das Prüfarchiv von I1.35 einschliesslich der verwendeten Vorarbeiten.

Interne Modellprüfung. **P3 HOLD.**
