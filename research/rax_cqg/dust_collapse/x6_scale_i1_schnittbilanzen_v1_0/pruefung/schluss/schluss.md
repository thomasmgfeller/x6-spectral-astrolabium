# I1.13 · Wie beide Ausgänge ihre Uhr selbst setzen

**Ein Hauptkind kann die benötigte mittlere Endzeit aus seiner eigenen eingehenden Reaktion bestimmen.** Dazu braucht es weder die alte Enduhr noch eine Messung am anderen Ausgang. Im Referenzstamm kennt es sogar die genaue Grenze für die freie Aufteilung der Zeiten.

## Was schon vorhanden sein muss

Gegeben ist der innere Stamm der exakten Einzelreferenz bei festem Eingang. Die Berechnung der früheren Felder und die Wahl des Schalters sind vorausgesetzt. Anstelle des einzelnen Endes sind zwei unvergleichbare maximale Ausgänge mit je $w_*/2$ vorgesehen, $w_*=2^{-20}$. Beide empfangen unabhängig die Meldungen der [I1.6-Paarregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.md). Die Vorgabe zweier Empfänger und die Zustellung an beide gehören zum Verfahren.

In N25 genügt die Hauptmeldung von 23. In N26 verlangt die Paarregel die beiden Hauptmeldungen von 23 und 24 sowie die reinen Meldungen von 11 und 13. Die direkten Eltern sind jeweils die Absender. Die Regel erkennt die Rollen über gleiche Elternvergangenheiten und die Schaltermarke. Auf das Ausbleiben weiterer Nachrichten wird nirgends gewartet.

## Lokale Rechnung

Ein Hauptkind h hat die eigene Uhr $t_h$, das Gewicht $w_h$ und die geordnete Vergangenheit mit den früheren Uhren zur Verfügung. Es berechnet

$$
 G_h=\sum_{i\prec h}c_{ih}(t_h-t_i),\qquad
 b_h=w_hG_h,\qquad d_h=b_h/w_*.
$$

Die Koeffizienten zählen Zwischenereignisse in der Vergangenheit von h. Keine Sonderkopplung endet hier. Bereits die Anzahlen und Uhrensummen der vier beitragenden Schichten genügen. Die vier direkten Eltern allein enthalten im Allgemeinen nicht die ganze Summe.

Entscheidend ist eine strukturelle Zusicherung des Wachstumsplans. Im Stamm hat h **keinen weiteren Nachfolger**. In der geschlossenen Zeile $J_h=0$ fehlt damit nach seiner Geburt nur noch die Endreaktion. Das folgt aus der festgelegten Rolle, nicht aus einer Beobachtung, dass bisher kein Nachfolger erschien. Am einzelnen Ende gilt $c_{hT}=1$, also

$$
 w_*(T-t_h)=b_h.
$$

In der geteilten Ordnung ist h direkter Elternort beider Enden. Dieselbe Zeile erzwingt

$$
 \frac{t_A+t_B}{2}=t_h+d_h.
$$

Die Gleichung für T begründet die Regel. Bei ihrer Ausführung geht nur die Meldung $(t_h,b_h)$ ein. In N26 stimmen die Meldungen beider Hauptkinder überein. Denn die Einzelordnung ist unter ihrem Tausch invariant und ihre exakte zulässige Lösung eindeutig. Auch die beiden endlichen I1.6-Polynomsätze für 23 und 24 stimmen überein.

## Alle erlaubten Teilungen

Der [Prüfer](schluss.py) schliesst die exakten und die polynomiell gesetzten Werte über alle sechs Eingabequader ein. Es gilt $G_h>19$, $w_h>9\cdot10^{-8}$ sowie

| Stamm | Abstand $d_h$ | späteste Elternuhr |
|---|---:|---|
| N25 | $4{,}402<d_h<4{,}497$ | $t_{23}$ |
| N26 | $1{,}9476<d_h<2{,}001$ | $t_{23}=t_{24}$ |

Die beiden reinen Absender in N26 liegen jeweils mehr als $1{,}63$ vor dieser spätesten Uhr. Das ist eine für die ganze Familie geprüfte Schranke. Die Hauptkinder brauchen deshalb keine Nachricht von 11 oder 13 zur Berechnung der Zeitgrenze.

Jeder Empfänger j setzt aus seiner eigenen Angabe $\eta_j$ und der gemeinsamen Meldung

$$
 t_j=t_h+(1+\eta_j)d_h,\qquad -1<\eta_j<1,\qquad \eta_A+\eta_B=0.
$$

Damit ist die volle zulässige Spreizung $|(t_A-t_B)/2|<d_h$ erreicht. Gleichheit am Rand würde eine strikte Zeitordnung verletzen. Der Anteil am noch benötigten Beitrag bei h ist $(1+\eta_j)/2$. Die beiden Endgewichte bleiben dabei gleich.

**Organisation der Wahl.** Gleiche Uhren entstehen mit $\eta_j=0$ ohne Rollenunterscheidung. Für beliebige ungleiche Zeiten muss eine komplementäre Zustellung hinzukommen. Beispielsweise kann jedes Hauptkind nach 3 und 19 zwei Angaben $+z_h,-z_h$ mit $|z_h|<1$ ausgeben. Jeder Empfänger bekommt von jedem Hauptkind genau eine, der andere die jeweils entgegengesetzte. Jeder bildet den Mittelwert seiner Angaben. Dadurch sind beide Mittelwerte entgegengesetzt. Jedes zulässige Paar lässt sich durch übereinstimmende Aufteilung an allen Hauptkindern erreichen. Die Zustellung ist eine zusätzliche Kopplung. Die nackte deterministische Anwendung derselben Funktion auf identische Eingaben ergäbe gleiche Uhren. Unabhängige private Zufallszahlen bei gegebenen gemeinsamen Daten können eine nichttriviale komplementäre Wahl ebenfalls nicht garantieren, denn die bedingte Varianz ihrer Ausgabesumme wäre die Summe ihrer Varianzen.

## Warum alle Zeilen stimmen und wo der Schluss endet

Für jede geschlossene Stammzeile i sei $r_i=J_i^{\rm soll}-J_i^{\rm Stamm}$ die fehlende Reaktion nach Entfernen des Endes. Mit der gemeinsamen Endspalte $c_i$ ist der genaue Verträglichkeitstest

$$
 r_i=w_*c_i(t_h+d_h-t_i).
$$

Das umfasst auch $c_i=0$. Die Beiträge der beiden Enden addieren sich genau zur rechten Seite. Die F-Zeilen des Stamms ändern sich nicht, da kein neues Ende Vorgänger eines Stammortes ist. Auf dem gegebenen Referenzstamm gelten alle diese Identitäten, weil die Einzelreferenz sie erfüllt. Umgekehrt legt schon die Zeile h die Mitte fest. Werden zusätzlich andere Elternpaare zugelassen, begründet [I1.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.md) die Eindeutigkeit der Eltern für die festen inneren Felder. Bei Bindung allein von Uhr 3 und Gewicht 19 liefert [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) die Reduktion auf diesen Fall unter exakter Stationarität.

**Eine lokale Rechnung kann die Verträglichkeit beliebiger früherer Daten nicht bescheinigen.** Beispielsweise halbiere man im Referenzstamm allein $w_{12}$. Der Ort 12 liegt ausserhalb beider Endvergangenheiten. Alle dort sichtbaren Felder bleiben gleich. Die Zeile h fixiert die bisherige Mitte, aber $J_6$ ändert sich um $-w_{12}(t_{12}-t_6)/2\ne0$ wegen $c_{6,12}=1$. Diese Änderung lässt sich durch keine Spreizung bei derselben Elternwahl beheben. Für allgemeine Stämme könnten die Restdaten anderer Orte die Kenntnis weiterer, dem Empfänger unzugänglicher Nachfolger erfordern. Die frühere Kalibrierung des [I1.6-Vorwärtslaufs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) bleibt eine Voraussetzung.

## Endliche Ausführung

Mit `python3 -IBS schluss/schluss.py` im Hauptordner werden alle 452 bzw. 488 Stammideale auf das Vorliegen der Meldungen geprüft. Der Prüfer gibt der lokalen Rechnung ausschliesslich die Vergangenheit von h und seine Felder. Das alte Endpolynom dient erst dem Vergleich. Aus den ursprünglichen Polynomen vom Grad vier entsteht für die Mitte ein Ausdruck vom Grad höchstens acht. Seine Abweichung vom alten **Endpolynom** ist kleiner als $5{,}87\cdot10^{-24}$. Das ist keine Fehlerschranke gegenüber der exakten stationären Zeit.

Anschliessend werden beide Enden explizit eingesetzt. Die unabhängige vierte Polynomvariable ist der normierte Versatz mit entgegengesetztem Vorzeichen. Alle seine Koeffizienten fallen in den vorgeschriebenen Zeilen exakt weg. Die Summe der Absolutbeträge der übrigen Koeffizienten begrenzt den Rest auf dem ganzen normierten Würfel. Die Hauptzeilen $J_h$ verschwinden exakt. Für die übrige Kontrolle gilt $|R_J|<6{,}9\cdot10^{-21}$, $|F|<1{,}8\cdot10^{-27}$ und $|R_{20}-R_{17}|<5\cdot10^{-42}$. Für die exakten Feldhüllen wird die [zertifizierte Abweichung der ursprünglichen Felder](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) nach oben auf $6\cdot10^{-20}$ erweitert.
