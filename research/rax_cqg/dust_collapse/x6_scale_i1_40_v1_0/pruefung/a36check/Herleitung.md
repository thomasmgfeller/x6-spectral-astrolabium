# I1.36 · Numerische Gegenrechnung

Die zweite Rechnung liest die Rohpolynome von I1.19, den Schalter und die damaligen Startwerte. Hinzu kommt die Zeile $t_{e+1}-8+\delta=0$ aus I1.20. Sie verwendet weder die affine Näherung noch die Intervallresultate aus I1.36. Beide Verfahren teilen die Modellgleichungen. Diese interne Gegenrechnung ist keine externe Replikation.

## Rechenweg

Mit 85 Dezimalstellen wertet der Prüfer jedes Monom und seine partiellen Ableitungen aus. Für den Vektor der freien Variablen $x$, das System $G$ und die Jacobi-Matrix $J=G_x$ löst er wiederholt $J u=G$ mit Zeilenvertauschung und setzt $x\gets x-u$. Anschliessend löst er $Jv=-e_n$, da nur die letzte Zeile explizit von $\delta$ abhängt. Der geprüfte Anstieg lautet $\nabla w_j\cdot v$. Der symmetrische Differenzenquotient über das ganze Band stimmt an allen zehn Bandmitten relativ besser als $10^{-12}$ mit diesem Anstieg überein.

Je Zweig werden bei $(D,a)=(1941,0)$ und an allen vier Ecken des Rechtecks $D\in[1941,1942{,}75]$, $|a|\le1{,}5\cdot10^{-9}$ beide Bandenden und die Bandmitte geprüft. Die folgenden Zahlen sind gerundet. Die vollständige Ausgabe lässt sich mit `python3 -IBS a36check/test.py` im entpackten Paket erzeugen.

| Zweig und Gewicht bei 1941 und 0 | Unteres Bandende | Mitte | Oberes Bandende | Steigung in der Mitte |
|---|---:|---:|---:|---:|
| N25 · 16 | 0,048856667228 | 0,048857090811 | 0,048857514394 | 42 358 298,47 |
| N25 · 19 | 0,006670311506 | 0,006670321981 | 0,006670332455 | 1 047 465,93 |
| N26 · 16 | 0,040879522543 | 0,040879951223 | 0,040880379903 | 42 868 009,72 |
| N26 · 19 | 0,006533966584 | 0,006533977145 | 0,006533987706 | 1 056 095,16 |

## Was die Kontrolle zeigt

Nach der Rückrechnung $t_i=X_i/w_i$ für 8, 9 und 10 bildet der Prüfer die Dichten, Uhrreaktionen und Hilfsuhrbindungen erneut als Summen über die Paare. Bei allen 30 Lösungen bleiben die numerischen Residuen jeder der 35 bzw. 37 Gleichungen unter $10^{-60}$. Geprüft werden auch Zeitordnung, Wurzeläste, Positivität und Nullgewichte. Kleine Residuen allein begrenzen den Lösungsfehler ohne Konditionsschranke nicht. Für Aussagen über das ganze Parametergebiet gilt der rationale Nachweis aus I1.36.

Bei 16 ist das Band lokal unsichtbar, sofern der Versatz oder ein davon abhängiger Wert nicht mitgeteilt wird. Bei 19 hat sich dagegen das Gewicht bei 16 bereits geändert. Die zwei Endpunkte liefern also keinen Ausschluss für einen Leser mit Zugriff auf dieses Gewicht. Wie dieses frühere Gewicht realisiert wird, bleibt eine eigene Frage.
