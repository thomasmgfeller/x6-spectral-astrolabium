# I1.7 · Direkte Feldprobe und Nachweis für die Zusatzprobe D

## 1. Versuch und Vergleichsgrössen

Die [Festlegung](Plan.md) bindet die frühe Prognose an die unveränderte [I1.6-Regel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/README.md). Der [Zusatzplan](Zusatzplan.md) ergänzt zwei unvergleichbare Ausgänge, die sich die bisherige Randlast und eine Uhr teilen. Ihre gemeinsame Zeit wird im stationären Modell mitbestimmt. Sie ist kein zusätzlicher früher Eingang. Im Folgenden bezeichnet $T'$ den im Zusatzplan und auf der Webseite mit U bezeichneten zweiten Ausgang. Der Modus U ist eine andere Grösse.

$N$ zählt die Ereignisse des alten Stamms einschliesslich $T=N-1$. $T'=N$ ist neu. Es gilt $s=2N-51$, auch wenn nun $N+1$ Ereignisse vorliegen. Die ursprünglichen Eltern von $T$ sind in N25 nur 23 und in N26 die Ereignisse 11, 13, 23 und 24. Die direkten Eltern von $T'$ sind genau die Mengen in [teilung.py](teilung.py), Funktion **eltern**. Für D5 ist 23 ein benannter Vertreter. Die anderen Rollen bleiben unberührt.

### Modell

Für jeden strikt vergleichbaren Ort $i\prec j$ mit $h$ Zwischenereignissen ist der Grundwert $c_{ij}=(1,-9,16,-8,0)_{\min(h,4)}$. Bei fehlender Relation gilt null. Die [sechs festen Korrekturen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) bleiben bestehen. Sie betreffen keinen der beiden Ausgänge. Mit $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$ lauten die Ausdrücke

$$
F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2,\qquad
J_i=\sum_{j\succ i}c_{ij}w_j(t_j-t_i)-w_iG_i.
$$

Es gelten die Ausgangsdaten der offenen Variante A aus [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/README.md) mit $S=2^{21},K=2S,\epsilon=10^{-11},d=D/10^6$. Die Zeiten an 0, 1, 2 sind $0,1,2+32/S$, die Gewichte an 0 bis 3 jeweils $1/8$. Das Gewicht bei 7 bleibt fest. Die vier Quellorte $Z=(15,17,20,22)$ haben Gewicht null, Zeiten $\tau_i+p_i/K$ und Sollreaktionen $p_i$ mit

$$
p=(0,(a-\epsilon d)/2,(a+\epsilon d)/2,-a).
$$

$F_j=0$ gilt an 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21 und allen gemeinsamen Kindern. Die ersten drei Reaktionen sind modusspezifisch wie in I1.6 vorgegeben. $J_3=S(t_3-19/6)-(W-2048)$ und $J_7=S(t_7-7)$. An 8, 9, 10 und den Endereignissen sind beide Zeilen offen. Die verbleibenden inneren Reaktionen verschwinden. Für alle $i\notin Z$ gilt $0<w_i<1$, und jede Relation verlangt strikte Zeitordnung. Im Ausgangsmodell hat $T$ das Gewicht $w_*=2^{-20}$.

### Reduktion im geteilten Fall

Mit $w_T=w_{T'}=w_*/2$ und $t_T=t_{T'}$ gilt identisch

$$
 c_{iT}w_T(t_T-t_i)+c_{iT'}w_{T'}(t_{T'}-t_i)
 =w_*\bar c_i(t_T-t_i),\qquad
 \bar c_i=(c_{iT}+c_{iT'})/2.
$$

Die [Konstruktion](teilung.py) berechnet die Spalten **vor** dieser Mittelung aus der vollständigen Ordnung mit beiden Ausgängen. Nur für die Zeitvergleiche dürfen die Vorgängermengen vereinigt werden. Die Mittelung ist umkehrbar, da die Gewichte fest und beide Zeiten gleich sind. Sie setzt weder getrennte Endzeiten noch eine Variationsgleichung an einem offenen Ende voraus. Bei identischen Spalten erhält man exakt das alte Gleichungssystem.

## 2. Unveränderte Felder in A und D

Die [direkte Prüfung](unveraendert.py) braucht keine neue stationäre Lösung. Für A erzeugt [kontakt.py](kontakt.py) die Muster in nicht fallender Reihenfolge der ersten Kontakte. Die Ziffer 11 im Muster steht für keinen Kontakt. Der erste Eintrag gilt für 21 und die übrigen für die austauschbaren gemeinsamen Kinder. Der transitive Abschluss, die Angebotsmenge und die Vorgeschichten von 16 und 19 werden überprüft. Nur Spalten von 7 bis 10 ändern sich. An 7 muss auch der eingehende Term von $J_7$ mit umgekehrtem Vorzeichen mitgeführt werden. Die Aussagen zur Existenz in A folgen getrennt aus [eindeutig.md](eindeutig.md).

In D ändern sich ausschliesslich die gemittelten Endbeiträge. In beiden Versuchen wird jede betroffene Reaktionsdifferenz $\Delta J_i$ als Polynom der drei normierten Eingaben dargestellt. Die Produkte verwenden die vollständigen Koeffizienten bis Grad acht. Bei den Ausgängen 8, 9, 10 ist $X_j=w_jt_j$ direkt verfügbar. Für $\Delta J_i=\sum_\alpha b_\alpha u^\alpha$ gilt auf dem Einheitswürfel

$$
 |J_i^{\rm neu}-J_i^{\rm soll}|
 \ge |b_0|-\sum_{\alpha\ne0}|b_\alpha|-7\cdot10^{-21}.
$$

Der letzte Summand berücksichtigt die [alte Restschranke](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md). Das Maximum dieser Untergrenzen über die vorgeschriebenen Zeilen übersteigt in A bei jedem echten Kontakt $0{,}1258$ und in D bei jeder geänderten Spalte $1{,}728\cdot10^{-5}$. Bei den identischen Kontrollen bleibt I1.6 unverändert.

## 3. Stationärer Kandidat und Zulässigkeit

[teilung.py](teilung.py) ergänzt die alten Gleichungen in den Reaktionszeilen um $w_*(\bar c_i-c_{iT})(t_T-t_i)$. Nach Einsetzen der festen Werte und der Koordinaten $X_j=w_jt_j$ für 8, 9 und 10 bleiben 33 bzw. 35 quadratische Gleichungen. Für $D\in[l,h]$ verwenden wir

$$
 u=(2D-l-h)/(h-l),\qquad v=a/(1{,}5\cdot10^{-9}),\qquad z=100(W-2049).
$$

Als Rechenzentrum dient ein affiner Ursprung aus der alten stationären Rechnung, verschoben um bis zu drei gerundete Korrekturen am Mittelpunkt. Der Ursprung hat nur einen konstanten und einen in $u$ linearen Term. Die Korrekturen betreffen nur den Vergleichslöser. Keine neue Zahl wird in die Vorhersage eingespeist.

Mit dem invertierbaren rationalen Vorfaktor $P$ aus der linearen Entwicklung erhält man für die Abweichungskoordinaten $b$ die Abbildung $\Phi(b)=b-PH(b)$. Die Funktionen **transform**, **propose** und **metriken** der Referenz prüfen Selbstabbildung und die Schranke $q<0{,}06$ in der gewichteten Maximumsnorm mit Radien $r_i$. Dies geschieht für alle 36 verschiedenen Kombinationen aus Stamm, Elternwahl und Modus. Der Fixpunkt ist daher auf der Box eindeutig. Der algebraische Kandidat darf unzulässig sein.

Für die Positivität werden $w_i$ und $1-w_i$ an den nicht verschwindenden Rollen geprüft. An den Ausgängen 8, 9, 10 verwenden wir für die Zeitordnung $X_j$ anstelle einer Division. Setze $(n_j,d_j)=(X_j,w_j)$ an diesen drei Orten, sonst $(t_j,1)$. Ein zulässiger Zustand verlangt $n_jd_i-n_id_j>0$ für alle Relationen. Ein strikt negativer oberer Wert auch nur einer notwendigen Bedingung schliesst den Kandidaten aus.

## 4. Weshalb keine andere zulässige Lösung fehlt

[sekante_d.py](sekante_d.py) übernimmt den [Sekantenbeweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/sekanten.md) mit der tatsächlichen gemittelten Endspalte. Die Herleitung der globalen Zeitgrenzen für diese Spalten steht in [drittes.md, Abschnitt 3](drittes.md). Insbesondere erfordert jede zulässige Lösung $G_{18}<0$ und $sG_{21}>0$. Die Funktion **stern** prüft die Zeitbedingungen des algebraischen Kandidaten unabhängig davon, welches Vorzeichen seine freien Gewichte haben.

Sei $\Delta$ die Differenz einer beliebigen zulässigen Lösung und des Kandidaten bei identischer Eingabe. Die inneren Zeitgleichungen liefern durch Differenzbildung exakt $\Delta t_i=\rho_i\Delta t_3+\mathbf 1_{i=7}\Delta t_7$ mit den in **times** eingeschlossenen Sekantenfaktoren. Für die Ausgangszeiten werden die Produktdifferenzen verwendet. Die Differenz des Flusses an einer inneren Kante lautet

$$
 \Delta f_{ij}=c_{ij}\big[(t_j^\star-t_i^\star)\Delta w_j+
 w_j(\Delta t_j-\Delta t_i)\big].
$$

Bei $j$ am Ausgang steht in der Klammer $\Delta X_j-t_i^\star\Delta w_j-w_j\Delta t_i$. Hier ist $w_j$ stets das Gewicht der zulässigen Lösung. Das erklärt, warum die Schranken $0<w_j<1$ für den algebraischen Kandidaten überflüssig sind. In Zeile 20 wird die Differenz $(J_{20}-J_{17})/\epsilon$ verwendet. Nur die Spalte 18 unterscheidet die beiden eingehenden Kopplungen um $\epsilon$.

So entsteht ein homogenes System $A\xi=0$ für $S\Delta t_3,S\Delta t_7$, die vier Ausgangsprodukte und die freien Gewichtsdifferenzen. Für jede der zwölf verschiedenen Zuordnungen und jedes der vier Intervalle der Kandidatenzeit bei 3 berechnet der Prüfer die rationale Inverse $Y$ einer Mittelpunktsmatrix. Die Koeffizienten von $I-YA$ werden betragsweise durch eine nichtnegative Matrix $H_0$ eingeschlossen. Für den positiven Vektor $r$ im Prüfer gilt in allen 48 Fällen

$$
 \max_i (H_0r)_i/r_i < 0{,}486.
$$

Aus $\xi=(I-YA)\xi$ folgt $\xi=0$. Jede zulässige Lösung stimmt folglich in allen verglichenen Koordinaten mit dem algebraischen Kandidaten überein. Stimmen die Gewichte und sind sie positiv, sind auch die Ausgangszeiten bestimmt. Bei einem unzulässigen Kandidaten gibt es keine weitere zulässige Lösung.

## 5. Fehlerschranken und Schwellen

Der Operator aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/polynom.py) liefert für die stationären Vergleichswerte ein Polynom $p$ vierten Grades. Die Norm $\|f\|_1$ ist die Summe der absoluten Koeffizienten. Die Produktungleichung überträgt die Kontraktion auf die Reihennorm. Für das vollständige Residuum, einschliesslich aller Produkte bis Grad acht, gilt

$$
 \eta=\frac{\max_i\|\Phi_i(p)-p_i\|_1/r_i}{1-q},\qquad
 \|b_i-p_i\|_1\le r_i\eta .
$$

Die unveränderten I1.6-Koeffizienten werden vom Vergleichspolynom mit zurückaddiertem Ursprung abgezogen. Erst danach verwenden wir die Summe der Beträge der nicht konstanten Terme und $r_i\eta$ als Radius um den konstanten Term. Dieses Vorgehen bewahrt die gemeinsame Abhängigkeit von den Eingaben. Die Tabelle speichert die Differenzen in Einheiten von $10^{-9}$ auf acht Nachkommastellen. Der absolute Fehler dieser Differenzangaben ist kleiner als $5{,}01\cdot10^{-18}$ in Gewichtseinheiten. Die Prognosespalten selbst sind gerundete Anzeigen. Die exakten Brüche stehen in [Prognosen.json](Prognosen.json).

In drei Fällen bleibt jeweils eine Bedingung offen. [grenze.py](grenze.py) differenziert den Fixpunkt mittels $(I-\partial_b\Phi)\partial_u b=\partial_u\Phi$ und schliesst die Ableitung der Bedingung nach $D$ ein. In N26 L D4 sinkt $X_9 w_8-X_8 w_9$ strikt. In N26 U D3 und N25 U D4 steigt $w_{10}$ strikt. Sämtliche anderen Bedingungen bleiben positiv. Bisektion mit rationalen Punkthüllen liefert die Intervalle **fest** bei $a=0,W=2049$ in [Grenzen.json](Grenzen.json). Gleichheit ist unzulässig.

Für **alle** wird $u$ fest eingesetzt und das restliche Polynom über $v,z$ durch die Koeffizientensumme eingeschlossen. Hinzu kommt der Fehler $\sum_i \sup|\partial_{b_i}f|\,r_i\eta$ für die jeweilige Bedingung $f$. Die Randtests und Monotonie schliessen Übergänge ausserhalb der angegebenen Hülle im geprüften Fenster aus. Die Hülle behauptet keinen Übergang für jedes Paar $a,W$.

## 6. Paar D2 und D4

In N26 ist die Mengendifferenz der Ordnungen genau die Relation $13\prec T'$. Für die Endspalte von $T'$ ist die Differenz an 4, 5, 6 jeweils $-24$ und an 13 gleich $+1$, sonst null. Die Mittelung halbiert diese Zahlen. [vergleich17.py](vergleich17.py) kontrolliert die Differenzen und vergleicht die untere Grenze von $\delta x_{\rm D4}$ mit der oberen von $\delta x_{\rm D2}$, jeweils bei gleichem Modus. Die Differenz übersteigt in L, B, U der Reihe nach $4{,}5069$, $4{,}6009$, $4{,}5301$ in Einheiten von $10^{-9}$. Für eine beliebige gemeinsame Schätzung $h$ gilt daher überall dort, wo beide Lösungen zulässig sind,

$$
 \max_{j\in\{2,4\}} |x_{\rm D j}-h|
 \ge \tfrac12 |x_{\rm D4}-x_{\rm D2}|
 >2{,}25\cdot10^{-9}>2{,}20\cdot10^{-9}.
$$

Das gilt auch für nichtpolynomiale Vorhersagen derselben frühen Daten. Die Zusatzprobe setzt die gemeinsame Uhr und Lastteilung ausdrücklich voraus. Eine Theorie, die den Abschluss bereits früher eindeutig festlegt, hat eine andere Menge zulässiger Fortsetzungen. Der Beweis behauptet weder Rückwärtskausalität noch eine Verletzung der ursprünglichen I1.6-Regel innerhalb ihres eigenen Erzeugungsbereichs.
