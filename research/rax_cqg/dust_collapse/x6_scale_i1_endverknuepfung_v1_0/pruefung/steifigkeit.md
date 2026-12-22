# Gegenprobe mit veränderter Quellensteifigkeit

**Ergebnis.** Die allgemeine offene Variante A erlaubt eine Quellensteifigkeit ab $S=2^{21}$. Im engeren Versuch I1.4 war sie durchgehend auf $2S$ festgelegt. Wir vergleichen nun $S \le K' \le 2S$. In allen sechs Familien gibt es je festen Daten genau eine zulässige stationäre Lösung. Beide erforderlichen Flusssummen ändern sich streng monoton mit der Steifigkeit.

Unverändert bleiben Modus, $D=10^6 d$ im jeweiligen Intervall, Zweig $s$, die drei Anfangsreaktionen, $|a|\le1{,}5\cdot10^{-9}$, $|W-2049|\le0{,}01$ sowie sämtliche übrigen Vorgaben einschliesslich $w_T=2^{-20}$. Die Quellen an 15, 17, 20 und 22 sind

$$
p=(0,(a-\epsilon d)/2,(a+\epsilon d)/2,-a),\qquad
t_i=\tau_i+p_i/K',\qquad J_i=p_i .
$$

Wegen $\sum p_i=p_{15}=0$ bleibt die Zeit an 15 konstant. Alle vorgegebenen Felder in der strikten Vergangenheit von 16, also an 0, 1, 2 und 15, stimmen für die verglichenen Lösungen überein. Die Quellen 17, 20 und 22 sind mit 16 und 19 unvergleichbar. Die beiden Zeiten $t_{16},t_{19}$ folgen aus den unveränderten Vorgängern und eindeutigen zeitlich zulässigen Wurzeln. Die Gewichte ändern sich. Insbesondere gehört das geänderte $w_{16}$ bereits zur Vergangenheit von 19.

Damit scheitert eine für alle diese Geräte gemeinsame Regel für das Paar am Eingang von 16, sofern sie die Steifigkeit weder kennt noch aus einem weiteren Signal erfährt. Die Apparate unterscheiden sich in genau einer Vorgabe. Bei vollständiger Kenntnis von $K'$ greift dieser Ausschluss nicht. Es gibt bei gleichem vollständigem Vertrag keine zwei verschiedenen Lösungen.

## Exakte Schranken

Setze $\beta=2S/K'-1$ und $x=w_{16}, y=w_{19}$. Für $0\le\beta\le1$ gelten bei festgehaltener Präparation

$$
1{,}76\cdot10^{-8}<x_\beta<3{,}50\cdot10^{-8},
\qquad
4{,}35\cdot10^{-10}<y_\beta<8{,}62\cdot10^{-10}.
$$

Die nach aussen gerichteten Summen am Schnitt nach 19 sind $R_{16}=G_{16}x-(t_{19}-t_{16})y$ und $R_{19}=G_{19}y$. Ihre Koeffizienten sind konstant in $\beta$. Aus den rational eingeschlossenen Zeitwurzeln folgen

$$
\partial_\beta R_{16}<-1{,}8\cdot10^{-8},\qquad
\partial_\beta R_{19}<-4{,}35\cdot10^{-10}.
$$

Beim Wechsel von $2S$ nach $S$ sinken beide Summen also mindestens um die genannten Beträge. Für jede einzelne unveränderte Schätzung beträgt der grösste absolute Fehler an den zwei Endpunkten bei der ersten Summe mehr als $9\cdot10^{-9}$ und bei der zweiten mehr als $2{,}175\cdot10^{-10}$. Die Endpunkte mit grösserem Fehler können verschieden sein.

## Prüfung mit der Standardbibliothek

```sh
python3 -IBS steifigkeit.py
```

Für das obere Intervallende $D_+$ und $A=1{,}5\cdot10^{-9}$ führt die Rechnung zwei unabhängige Hilfsparameter $u,v\in[-1,1]$ ein. In den Quellzeiten ersetzt sie $(D,a)$ durch $(D+D_+u,a+Av)$ bei Nenner $2S$. In den Sollreaktionen und allen sonstigen Vorgaben bleiben $D,a$ unverändert. Die physikalisch untersuchte Kurve der Modellparameter liegt bei $u=\beta D/D_+$ und $v=\beta a/A$. Die Hilfsbox erhält den quadratischen Gleichungsgrad.

Der Prüfer vergleicht bei $u=v=0$ sämtliche Gleichungen mit I1.4. Zwei neu berechnete Näherungen legen lediglich einen affinen Rechenursprung fest. Für die um diesen Ursprung verschobenen Gleichungen prüft er auf der gesamten Hilfsbox die Bildschranke $<0{,}801$ und die Kontraktionsschranke $<0{,}034$ mit rationalen Koeffizienten. Damit existiert der Fixpunkt. Da $T=I-PH$ und $\|I-PH'\|<1$, ist die quadratische Matrix $P$ invertierbar und am Fixpunkt gilt $H=0$. Die positiven Gewichte sind weiter als $9\cdot10^{-8}$ von null und eins entfernt, jede vorgeschriebene Zeitdifferenz übersteigt $0{,}032$.

Die Tangenten folgen aus $(I-T_z)z_\lambda=T_\lambda$ für $\lambda=u,v$ mit der rationalen Fehlereinschliessung aus [I1.4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0f910660ca92315a80f67fafd9fb1c1bf7c957b1/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/nachweis.py). Die Kettenregel gibt $z_\beta=(D/D_+)z_u+(a/A)z_v$. Der Rechenursprung hängt bei festem $D$ von keinem dieser Parameter ab.

Für globale Eindeutigkeit bei jeweils festen Daten verwendet die Prüfung den [Sekantenbeweis aus I1.3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0f910660ca92315a80f67fafd9fb1c1bf7c957b1/research/rax_cqg/dust_collapse/x6_scale_i1_gewichte_v1_0/pruefung/eindeutigkeit.md). Die Zeitboxen aus [modell.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0f910660ca92315a80f67fafd9fb1c1bf7c957b1/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/modell.py) berücksichtigen schon sämtliche $K'\ge S$ und $|p_i|\le10^{-7}$. In der Differenz zweier Lösungen bei gleichem $K'$ fallen die festen Quellterme weg. Wegen $t_{20}-t_{17}=\epsilon d/K'$ tritt die Steifigkeit in der Matrix ausschliesslich über $d/K'$ auf. Die Prüfung setzt dafür im Matrixteil den Nenner $S$ und das Hilfsintervall $S d/K'\in[0{,}00095,0{,}0021]$ ein. Jede der vier Zellen bleibt unter $0{,}385$ für N25 und unter $0{,}455$ für N26. Damit verschwindet jede Lösungsdifferenz. Diese Eindeutigkeit wird nur für die eigentlichen Modellparameter beansprucht.
