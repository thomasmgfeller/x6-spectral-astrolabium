# I1.33 · Welche Information kommt durch den Nullort 15?

**Die fertigen Lösungen verraten den Zweig bereits am Gewicht von 16.** Die Vorgängeruhren bis dorthin sind bei gleicher Frühpräparation auf beiden Zweigen exakt gleich. Aus der Gewichtsdifferenz allein folgt daher kein Schreib- oder Transportvorgang. Eine zusätzliche mechanische Achse kann ein Zeichen über 15 tragen. Bei gleicher Ausgangslage und unterschiedlichem Impuls ändert sie die Uhrreaktionen an den Enden.

## 1. Die Referenz und das Signal

Wir betrachten die offene Variante A, Modus L, mit $W=2049$, $1941\le D\le1942{,}75$ und $|a|\le1{,}5\cdot10^{-9}$. Das zu übertragende Zeichen ist die lokale Wahl $s=-1$ für N25 oder $s=+1$ für N26 bei 2. Es ist zugleich das geforderte Vorzeichen der Ableitung der Dichtezeile am Zeitast von 21. Ob diese Wahl selbst aus früheren Daten entsteht, wird hier nicht vorausgesetzt. Das Gewicht $w_{15}=0$ bezeichnet eine Eigenschaft des Staubterms. Wie ein zusätzlicher Träger reagiert, muss dessen Wirkung festlegen.

Der Test rekonstruiert den eindeutigen Pfad von 2 nach 21 aus den direkten, nicht transitiv vermittelten Paaren der beiden Ordnungen mit Hilfsenden. Er lautet in beiden Fällen

$$
2\longrightarrow15\longrightarrow16\longrightarrow19\longrightarrow21.
$$

Das Paar 2 nach 16 ist bereits eine Kopplung im Modell. Als direkte Nachrichtenverbindung würde es einen Zwischenort überspringen. Die Rolle von 15 als Vermittler kann man deswegen nur unter Angabe der erlaubten Übertragungswege beurteilen.

## 2. Was tatsächlich in der Wirkung steht

Der Paarterm und sein Beitrag zur Uhrreaktion am Ausgangsort lauten

$$
I_{ij}=-\frac12 c_{ij} w_j(t_j-t_i)^2,\qquad
H_{ij}=\partial_{t_i}I_{ij}=c_{ij} w_j(t_j-t_i).
$$

Am Ziel ist der Beitrag $-H_{ij}$. Für feste unabhängige Gewichte sind beide gemischten Uhrableitungen gleich $c_{ij}w_j$. Die Ableitung gibt die statische Empfindlichkeit auf eine Uhränderung an. Die Orientierung des Paars bestimmt das verwendete Gewicht, während die gemischte Ableitung selbst keine Ausbreitungsrichtung festlegt.

| Paar | $c_{ij}$ | Gemischte Uhrableitung |
|---|---:|---:|
| 2 → 15 | 1 | 0 |
| 15 → 16 | $1-10^{-11}$ | $(1-10^{-11}) w_{16}$ |
| 16 → 19 | 1 | $w_{19}$ |
| 19 → 21 | 1 | $w_{21}$ |
| 2 → 16 | −9 | $-9 w_{16}$ |

Der erste Link fällt als direkte Wechselwirkung der Uhren bei festem Nullgewicht vollständig aus. Die formale Variation nach $w_{15}$ bleibt möglich, aber dessen Wert ist fest vorgegeben. Die Eingangsspalte wird dadurch kein dynamischer Empfänger. Umgekehrt verschwindet die Kopplung aus 15 nach 16 gerade nicht. Bei 15 ist auch der vorgegebene Quellimpuls null. Seine volle Uhrgleichung fordert deshalb $\sum_{j\succ15} H_{15,j}=0$. Jede Änderung des Beitrags nach 16 muss durch andere Ausgangsbeiträge kompensiert werden. Die Gleichung benutzt die spätere Lösung. Sie gibt 15 keinen kausalen Zugang zu den künftigen Gewichten.

## 3. Wo ist das Zeichen in einer Lösung erkennbar?

Bei 2 stimmen Uhr $B=2+1/65536$ und Gewicht $1/8$ überein. Bei 15 gilt $t_{15}=B+1$. Für $j=16,19$ enthält die Dichtegleichung

$$
19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2=0
$$

jeweils nur Uhren der schon genannten Kette einschliesslich 0 und 1. Die Kopplungen sind zweiggleich. Beide Male ist die Ableitung am ausgewählten Ast strikt negativ. Ein Polynom vom Grad höchstens zwei hat höchstens eine Nullstelle mit negativer Ableitung. Nacheinander folgt damit die **exakte Gleichheit** von $t_{16}$ und $t_{19}$ über die Zweige, unabhängig von einer numerischen Rundung. Ein lokaler Leser, der nur diese Uhren und die gemeinsamen früheren Felder erhält, kann die zwei Zeichen nicht unterscheiden. Der zweigabhängige Sollwert der Reaktion bei 2 wäre dagegen schon eine gesonderte Übermittlung des Zeichens.

Die Gewichte aus der vollständigen stationären Lösung zeigen ein anderes Verhalten. Der Prüfer reproduziert die Kontraktions- und Eindeutigkeitsrechnung von I1.20 auf den dort ausgewählten Ästen. Die beiden Hilfsuhren sind $8\mp\delta$. In Einheiten von $10^{-14}$ läuft $\delta$ über [895, 897] bzw. [504, 506]. Die unterschiedlichen Hilfsuhrbänder und Endbedingungen gehören zur jeweiligen Modellfamilie und sind keine gleich gehaltenen Versuchseingaben. Es ergeben sich folgende nach aussen gerundete **offene** Intervalle.

| Gewicht | N25 | N26 | Trennwert | Tolerierter absoluter Fehler |
|---|---|---|---:|---:|
| $w_{16}$ | (0,04729 bis 0,04886) | (0,03930 bis 0,04089) | 0,044 | 0,0031 |
| $w_{19}$ | (0,006631 bis 0,006671) | (0,006495 bis 0,006534) | 0,00658 | 0,000045 |

Die grössere Anzeige steht jeweils für N25. Diese Schwellen wurden zur Diagnose der bereits eingeschlossenen Lösungen gewählt. Ein dynamisch schon vorliegendes Gewicht an 19 könnte somit das Zeichen für seinen direkten Nachfolger 21 liefern. Woher 19 diesen Wert erhält, bleibt dabei offen. Bereits 16 kann sein Gewicht nicht allein aus den identischen früheren Uhren und Gewichten durch dieselbe deterministische Funktion erzeugen. Andere Daten wie ein physikalisch übertragener Schalterwert könnten diese Voraussetzung ändern.

Der Abstand der beiden möglichen Werte von $w_{16}$ ist grösser als $0{,}00640$. Aus $t_{16}-t_{15}>1$ und $t_{16}-t_2>2$ folgen die strikten unteren Grenzen

$$
|\Delta H_{15,16}|>0{,}00639,\qquad
|\Delta H_{2,16}|>0{,}1152.
$$

Hier vergleicht $\Delta$ die beiden stationären Lösungen. Insbesondere kann 2 nach 16 eine deutliche Änderung der Paarantwort zeigen, obwohl am Sender keine Änderung der Uhr auftritt. Beim Vergleich wird die Änderung von $w_{16}$ schon verwendet. Das liefert keine vorwärts gerichtete Übertragung und keinen Energiefluss.

## 4. Mechanische Gegenprobe mit einer eigenen Achse

Wir ergänzen versuchsweise eine durchgehende interne Koordinate $q$ auf dem gegebenen Pfad. Die Achse besitzt die konstante Trägheit $m>0$, unabhängig von den Staubgewichten. An jedem Übergang ist der Endwert der eingehenden Strecke zugleich der Anfangswert der nächsten. Für jede der vier Strecken mit Dauer $T_{ij}=t_j-t_i>0$ führen wir einen eigenen Impuls $p_{ij}$ ein und addieren

$$
I_{\rm A}=\sum_{(i,j)}\left[p_{ij}(q_j-q_i)-\frac{p_{ij}^2}{2m}T_{ij}\right].
$$

Die Impulsvariation gibt $q_j=q_i+p_{ij}T_{ij}/m$. Die Variation der inneren Koordinaten gleicht die vier Impulse an. Nach Elimination ist die Kinetik $m(q_j-q_i)^2/(2T_{ij})$ mit strikt positiver Hesse-Ableitung $m/T_{ij}$ nach der Differenz. Die innere Kraft der freien Achse verschwindet. Die Ortsfolge steht fest. Das Modell beschreibt ein mitgeführtes Register und enthält keine räumliche Transportmechanik oder automatische Adresswahl.

Mit $q_2=0$ und $p=s m\nu$, $\nu>0$, ergibt sich bei Ankunft $q_{21}=s\nu(t_{21}-t_2)$. Der Anfangszustand braucht keine Kenntnis der späteren Dauer. Der Empfänger kann bereits den ankommenden Impuls vor der Wahl seiner eigenen Zeitwurzel auslesen, sofern er diesen Zustand am Eingang vorfindet. Eine Auswertung erst anhand der realisierten Uhr bei 21 würde die Wahl zeitlich voraussetzen. Die geprüften Dauern liegen zwischen 3,227 und 3,228. Für die beobachtbare Endlage genügt daher ein Fehler kleiner als $3{,}227\nu$ zur Trennung.

Die Energie der Achse ist auf allen vier Strecken $E=p^2/(2m)=m\nu^2/2$. Sie wird bei 2 vorbereitet und kommt bei 21 unvermindert an. Dort verbleibt sie im Träger oder muss beim Anhalten zusammen mit dem Impuls aufgenommen werden. Bei einer Vorbereitung aus Ruhe muss der Geber mindestens diese Energie bereitstellen und den Gegenimpuls aufnehmen. Die Energiekosten einer zusätzlichen Vorrichtung zur Vorbereitung oder Auslese sind in dieser freien Wirkung nicht enthalten.

Die Variation erfolgt vor dem Einsetzen der Bahn, unter Festhalten der jeweiligen übrigen unabhängigen Koordinaten. In der Reihenfolge 2, 15, 16, 19, 21 liefert die Achse

$$
I_{\rm A}\big|_{\rm Bahn}=E(t_{21}-t_2),\quad
\Delta J=(E,0,0,0,-E),\quad
\partial_q I_{\rm A}=(-p,0,0,0,p).
$$

Die Gewichtsableitungen bleiben null. Frei variierte Endlagen ohne Impulsquelle oder Randbedingungen erzwingen $p=0$. Ein Nichtnullsignal bei gemeinsamer Anfangslage erfordert also Impulse an den Rändern und verschiebt die alten Uhrreaktionen. Dass die Verschiebungen für beide Vorzeichen gleich sind, macht sie nicht zu null. Ein Vergleich nur zwischen den Zweigen würde diese Rückwirkung übersehen.

**Gegenkontrolle.** Die Präparation $q_2=s$, $p=0$ erhält das Zeichen als konstante Lage, bei verschwindendem Wirkungswert und verschwindenden ersten Ableitungen der Zusatzachse. Die anfänglichen Lagen sind jetzt schon verschieden. Auch diese Lösung setzt ein eigenes Register sowie die durchgehende Zuordnung über 15 voraus. Das Schreiben, die Rückstellung und eine dynamische Ankopplung an die Wurzelwahl bei 21 fehlen. Eine allgemeine positive Mindestenergie pro Bit folgt aus dieser freien Mechanik nicht.

## Nachrechnung

Im entpackten Archiv führt `python3 -IBS a33/test.py` die neue Prüfung aus. Sie kontrolliert beide Gleichungssysteme, die Linkpfade, je fünf Paarableitungen, vier Gewichtsintervalle und die mechanischen Identitäten für drei Massen mit insgesamt 36 Einzelfällen. Die allgemeinen Formeln folgen aus der symbolischen Variation. Als Quellen dienen die im [I1.31-Archiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0) unter `ref/` enthaltenen I1.27-Dateien, insbesondere `bestand22/bestand.py`, `lokal19/lokal.py` und `lokal20/fest.py` in ihren jeweiligen Unterverzeichnissen. Die Parametrisierung und die Boxprüfung sind aus I1.20 für die vorliegenden Observablen angepasst. Die graphische Vorprüfung steht in [I1.30](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_30_v1_0/pruefung/a30/Herleitung.md).

Die Übertragung im Zusatzmodell ist bedingt. Ein autonomer Informationskanal mit frei entstehender Zweigwahl und unveränderten X6-Reaktionen ist nicht nachgewiesen. **P3 HOLD.**
