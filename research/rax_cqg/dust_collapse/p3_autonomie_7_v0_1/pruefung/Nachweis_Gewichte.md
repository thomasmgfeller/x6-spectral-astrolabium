# Autonomie 7 · Gewichte an 16 und 19 bei festen Anfangsreaktionen

## Ergebnis und zulässige Information

Die Aussagen gelten für Variante A mit offenem Ausgang, H, \(k=32\), in beiden Ordnungen jeweils für das zugehörige feste Tripel \(J_A=(J_0,J_1,J_2)\) aus Autonomie 5. In N25 ist dies \((-0{,}15303505,3{,}40154929,0{,}44458061)\), in N26 ist es \((-0{,}15129794,3{,}39691264,0{,}46230185)\). Verglichen werden Lösungen **innerhalb derselben Ordnung**. Es genügt daher sogar, die Ordnung als bekannt anzunehmen.

Die strikten Vorgängermengen sind in beiden Ordnungen
\[
P_{16}=\{0,1,2,15\},\qquad P_{19}=P_{16}\cup\{16\}.
\]
Ereignis 3 ist jeweils unvergleichbar mit 16 und 19. Die Plätze 17, 20 und 22 gehören ebenfalls zu keiner der beiden Vorgängermengen. Geprüft wird die Bestimmbarkeit aus der Ordnung im Vorgängerbereich, den dortigen Zeiten und Gewichten, den dortigen Reaktionen und den lokalen Kopplungen. Auch die eigene Zeit darf bekannt sein. Diese Klasse enthält am Eingang zu 19 ausdrücklich \(w_{16}\).

1. Wird das Stellwort W erst an 3 frei gewählt, kann keine deterministische Regel aus den Vorgängerdaten das Gewicht an 16 auf allen geprüften Lösungen liefern. Die Gegenpaare erlauben sogar die Kenntnis von \(K\) und sämtlichen Kanalimpulsen.
2. Für 19 hängt die Auswertung von den Vorgängerdaten bei 16 ab. Im untersuchten lokalen Bereich ist \(w_{16}\) streng monoton in W. Die zusätzlichen Paare halten deshalb \(w_{16}\) exakt fest.
3. Ein Paar je Ordnung hält neben \(J_A,w_{16}\) auch W und K fest und variiert die übrigen Impulse bei unverändertem \(p_{15}=0\) und unveränderter Summe. Ein zweites Paar hält K und die Impulsdifferenz fest. Ein drittes hält den vollständigen Impulsvektor fest und ändert W und K. In jedem Paar sind die Daten auf \(P_{19}\) identisch und die Gewichte an 19 verschieden. Sind sämtliche Impulse **und** K bereits am Ursprung unabhängig verfügbar, wird diese erweiterte Informationsklasse für 19 durch diese Paare nicht ausgeschlossen.

Die Vorgängerzeiten an den Plätzen 0, 1, 2 sind vorgegeben. In den acht Gegenpaaren folgt die Gleichheit an 15 aus \(t_{15}=\tau_{15}+(p_{15}+\sum p)/K=\tau_{15}\). In der offenen Parameterumgebung gilt für jedes feste p und K ebenfalls die Gleichheit bei Variation von W, auch wenn die gemeinsame Zeit bei 15 dann von der Sollzeit abweicht. In den relevanten Gleichungen \(F_{16}=F_{19}=0\) gehen nur diese Zeiten und bei 19 zusätzlich \(t_{16}\) ein. Bei 16 existiert genau eine zeitlich zulässige Wurzel, bei 19 ist die Gleichung linear. Die Gleichheit von \(t_{16},t_{19}\) folgt daher exakt. Für die Reaktionen an 15 und 16 gelten \(J_{15}=p_{15}=0\) und \(J_{16}=0\). Die Gewichte der Ereignisse 0, 1, 2, 15 sind \((1/8,1/8,1/8,0)\).

## Reelles W in einer offenen Familie

Setze \(s=2^{21}\), \(\epsilon=10^{-11}\), \(p^*=(0,-10^{-14},10^{-14},0)\) in der Reihenfolge 15, 17, 20, 22. Im folgenden Parameterbereich behalten beide lokalen Lösungen jeweils ihr eigenes festes \(J_A\).
\[
|W-2048|\le 0{,}1,\qquad s\le K\le10s/9,\qquad
\|p-p^*\|_\infty\le10^{-21}.
\]
Entlang jeder W-Linie bei festen p und K gilt im Inneren und einseitig an den Grenzen
\[
3{,}04\cdot10^{-6}<\partial_W w_{16}<3{,}09\cdot10^{-6},\qquad
7{,}56\cdot10^{-8}<\partial_W w_{19}<7{,}64\cdot10^{-8}.
\]
Damit sind beide Gewichte streng steigend. Insbesondere kann \(w_{16}\) in dieser lokalen Familie als Parameter für \(w_{19}\) dienen, sofern p, K, \(J_A\) und die Familie feststehen. Diese mathematische Umkehrbarkeit begründet keine frühe Erzeugung von \(w_{16}\).

### Herleitung der Ableitungsgrenzen

`w_verlauf.py` führt die Kontraktionskontrolle aus Autonomie 6 erneut aus. Die Zeile 20 wird bei beibehaltener Zeile 17 durch deren skalierte Differenz ersetzt,
\[
w_{18}(t_{18}-t_{17})-\alpha\sum_j c_{20,j}w_j-d=0,
\qquad d=(p_{20}-p_{17})/\epsilon,\quad \alpha=d/K.
\]
Als unabhängige Parameter der Einschliessung dienen W, d, \(\alpha\), die drei übrigen Impulse sowie die vier Marken. Mit \(h=1/10\) und \(P=10^{-21}\) genügen die Radien \(r_d=2P/\epsilon\), \(r_\alpha=(r_d+h/500)/s\) und \(r_{t_i}=(5P+h|p_i^*|)/s\) für die Marken.

Sei \(T(x,u)=x-BR(x,u)\) die Fixpunktabbildung für die freien Koordinaten x, die Parameter u und die rationale Testmatrix B. Die Ableitungen am Ankerzentrum folgen durch exakte zentrale Differenzen der quadratischen Polynome. Die Radien der freien Koordinaten werden als doppelte Summe aus dem Betrag des jeweiligen Eintrags von \(BR\) am Zentrum und den absoluten linearen Parameterbeiträgen auf \(10^{-35}\) nach oben gerundet. Für jede Zeile i beschränkt
\[
q_i=\frac{1}{r_i}\left(\sum_{j\in x}|\partial_jT_i|r_j+
\sum_{j,k\in x\cup u}|\partial_{jk}T_i|r_jr_k\right)
\]
die gewichtete Ableitungsnorm im Quader. Die zweite Ableitung ist konstant. Der Prüfer bestätigt \(q=\max q_i<0{,}364\) in N25 und \(q<0{,}373\) in N26. Somit ist die Abbildung kontrahierend und wegen \(1/2+q<1\) eine Selbstabbildung. Die Ordnungsabstände bleiben über 0,09 und die positiven Gewichte haben zu beiden Grenzen mehr als \(9\cdot10^{-8}\) Abstand.

Aus der Regularität von \(I-T_x\) folgt die lokale Differenzierbarkeit. Die Eindeutigkeit im Quader verbindet die lokalen Fortsetzungen. Da W nur additiv in der Stellergleichung an 3 auftritt, ist \(b=T_W\) konstant. Für \(v=\partial_W x\) gelten
\[
v=b+T_xv,\qquad
\|v\|_r\le\frac{\|b\|_r}{1-q},\qquad
|v_i-b_i|\le q_i r_i\frac{\|b\|_r}{1-q},
\qquad \|v\|_r=\max_i|v_i|/r_i.
\]
Eingesetzt für die beiden Gewichtskoordinaten ergeben sich die genannten rationalen Grenzen.

## Acht Gegenpaare

`zusatzpaare.py` verwendet die ursprünglichen Zeilen einschliesslich der beiden getrennten Reaktionen an 17 und 20. Jedes der folgenden vier Paare wird für jede Ordnung einzeln eingeschlossen. In allen Fällen ist der Impulsvektor
\[
p=(0,u-\epsilon d/2,u+\epsilon d/2,-2u).
\]
Die erste Zeile lässt \(w_{16}\) frei. In den drei übrigen Zeilen wird \(w_{16}\) exakt auf den rationalen Mittelpunkt der jeweiligen archivierten Lösung mit Nenner \(10^{72}\) gesetzt. Statt dieses einen Unbekannten wird die benannte Hilfsvariable mitgelöst. Keine innere Gleichung wird gestrichen.

| Modus | Vorgaben im Paar | Mitgelöste Grösse | Sichere Untergrenze für \(\lvert\Delta w_{19}\rvert\) |
|---|---|---|---:|
| I | \(W=2048,2049\), \(K=s\), \(p=p^*\) | \(w_{16}\) | \(7{,}57\cdot10^{-8}\) |
| u | \(W=2048\pm 1/20\), \(K=s\), \(d=1/500\) | u | \(2{,}4\cdot10^{-9}\) |
| d | \(W=2048\), \(K=s\), \(u=\pm10^{-9}\) | d | \(4\cdot10^{-10}\) |
| W | \(K=s,2s\), \(p=p^*\) | W | \(2{,}7\cdot10^{-12}\) |

Im Modus I ist zusätzlich \(w_{16}(2049)-w_{16}(2048)>3{,}049\cdot10^{-6}\). Die beiden Lösungen wurden separat eingeschlossen. Es wird keine Fortsetzbarkeit über das gesamte Zwischenintervall behauptet. In einer explorativen Gegenrichtung bei W = 2047 verletzten die erreichten Zentren die Zeitordnung. Weitere Lösungen bei diesem Stellwort sind dadurch nicht ausgeschlossen.

Die übrigen Modi belegen jeweils die Existenz zweier vollständiger Lösungen mit den genannten Gleichheiten. Die als Unbekannte mitgelösten Eingaben werden auf diese Weise nicht vorab präpariert. Insbesondere ist ein Unterschied in den Kanalimpulsen keine identische Gesamtpräparation, auch wenn er ausserhalb des betrachteten Eingabebereichs liegt.

### Einschluss

Newton-Schritte liefern Vorschläge für die Zentren. Die Schlussprüfung verwendet rationale Zahlen. Die Impulse, die Stellwerte und die Marken hängen bei festem K höchstens affin von der Hilfsvariablen ab. Die Zeilen sind weiter höchstens quadratisch. Jede eingesetzte Zeit hängt von höchstens einer freien Koordinate mit einem Betrag des Koeffizienten bis 1 ab. Daher gelten für die absoluten Hesse-Zeilensummen weiterhin die Grenzen \(8|c|\) je Quadratterm und \(4|c|\) je Flussterm. Der Prüfer berechnet den Jacobi-Operator durch exakte zentrale Differenzen.

Für \(r=10^{-31}\), Zentrumsvektor z, rationale Testmatrix B und Hesse-Schranken \(H_\ell\) gilt in allen 16 Systemen
\[
e=\|B R(z)\|_\infty<2\cdot10^{-67},
\quad q=\max_i\left[\sum_j|(I-BR'(z))_{ij}|+r\sum_\ell |B_{i\ell}|H_\ell\right]
<2{,}5\cdot10^{-8},\quad e+q r<r.
\]
Die Kontraktion liefert eine eindeutige Lösung im jeweiligen Würfel für das jeweilige Gleichungssystem. Bei freier Hilfsvariable ist damit die lokale Eindeutigkeit des ergänzten Systems gemeint. Alle Ordnungsabstände bleiben über 0,09. Die Nichtnullgewichte haben zu 0 und 1 jeweils mehr als \(9\cdot10^{-8}\) Abstand. Die Untergrenzen der Gewichtsänderungen ziehen die beiden Einschlussradien ab.

## Reproduktion und Reichweite

Beide Programme erwarten den Pfad zum unveränderten Ordner mit `anker.py`, `modell.py`, `intervalle.py`, `Anker.json` und `Modell.json` aus der Prüfung der Anfangsreaktionen. Sie benötigen Python ohne Optimierung und nur die Standardbibliothek.

```sh
python3 -IBS w_verlauf.py X6_Anfangsreaktionen
python3 -IBS zusatzpaare.py X6_Anfangsreaktionen
```

Die Untersuchungen betreffen die Familie der zulässigen stationären Lösungen. Eine Regel, die eine zusätzliche Auswahl unter den Lösungen vornimmt oder weitere präparierte Freiheitsgrade einführt, wäre gesondert zu prüfen. Die Rechnung begründet keine physikalische Rückwirkung aus der Zukunft und keinen allgemeinen Ausschluss kausaler Dynamik.
