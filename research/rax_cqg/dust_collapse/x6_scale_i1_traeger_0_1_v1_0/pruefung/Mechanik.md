# I1.22 · Ein autonomer Richtungszeiger auf der ersten Verbindung

## 1. Behauptung und Vertrag

Ein Link in der Kausalordnung ist zunächst eine Nachbarschaft. Wir ergänzen ihn um eine **klassische Mechanik in der vorhandenen Uhrzeit**. Die Aussage ist ein Existenzbeispiel in einer erweiterten Modellklasse. Es gibt keine Ableitung aus der nackten Kausalordnung. Die Mechanik hat einen lokalen Zustand entlang des Links. Sie behauptet weder eine räumlich aufgelöste Fernwirkung noch einen experimentellen Kanal.

In [I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/README.md) ist die Präparation der Quelle als Eingabe an 0 erlaubt. Wir übernehmen den Bereich $|a|\le A=1{,}5\cdot10^{-9}$, Modus L und die beiden Stämme der offenen Variante A. Der neue Träger benötigt weder den Zweig noch D. Beide spielen erst bei der Prognose eine Rolle. Der Apparat wird vorab auf eine Zeiteinheit ausgelegt. Während der Bewegung verwendet er keine Kenntnis einer zukünftigen Uhr. Seine einzige Signaleingabe ist eine vorbereitete Lage $x_0=a/A$. Diese analoge Vorbereitung und das feste Mass für die Auslese sind Voraussetzungen.

Der [ursprüngliche Link](bestand22/Bestand.md) hat für $T=t_1-t_0$ und $w=w_1$ den Anteil $I_{01}=-wT^2/2$. Den konstanten Beitrag $-19w/2$ halten wir separat unverändert. Die Prüfpunkte sind $T=1$, $w=1/8$. Das entspricht dem vorab festgelegten Zeitabstand und Gewicht in beiden Zweigen. Für virtuelle Variationen lassen wir $T,w$ in einer offenen Umgebung zu. Alle Energien und Kräfte sind dimensionslose Grössen dieser Mechanik. Im X6-Modell ist $J_i$ eine Ableitung der Wirkung, keine unabhängig gemessene Energie.

## 2. Zustand und Bewegungsgesetz

Senderlage $x\in\mathbb R$, zweiachsiger Zeiger $y\in\mathbb R^2$ und Taktlage $z\in\mathbb R$ ergeben vier kanonische Paare. Der Takt läuft in derselben Parameterzeit wie die Mechanik. Seine Geschwindigkeit wird aus einer Bewegungsgleichung bestimmt. Wir wählen für alle Eingaben dieselbe Funktion

$$
 d(x)=\frac{(2x,1-x^2)}{1+x^2},\qquad
 |d|=1,\quad d\cdot d'=0,\quad |d'|\le2.
$$

Im zulässigen Bereich liegt die zweite Komponente auf oder über null. Das Signal wird aus der Endlage allein rekonstruiert durch $x=y_1/(1+y_2)$. Der Nullwert des Eingabesignals ist $x=0$. Er ergibt $y=(0,1)$, während der leere Zeiger $y=(0,0)$ hat.

Für das glatte Profil B verwenden wir unterhalb null den Wert 0, oberhalb eins den Wert 1 und dazwischen

$$
 B(r)=126r^5-420r^6+540r^7-315r^8+70r^9.
$$

Die ersten vier Ableitungen passen an beiden Grenzen zusammen. Setze $P=32/21$, $R=32/7$. Die Bewegung $f$ beginnt bei null und ist das Integral des folgenden Geschwindigkeitsprofils ab $-\infty$.

- Auf $[1/16,9/32]$ gilt $f'=P B(R(z-1/16))$.
- Auf $[9/32,23/32]$ gilt $f'=P$.
- Auf $[23/32,15/16]$ ist die erste Rampe an $1/2$ gespiegelt.
- Ausserhalb gilt $f'=0$.

Wegen $\int_0^1 B=1/2$ erreicht f genau 1. Mit $G=\int_0^1 B^2=38251/92378$ folgt

$$
 Q=\int_0^1 (f')^2\,dz=P^2\,\frac7{16}(1+G)
    =\frac{1393376}{969969},\qquad
 m=\frac{w}{2Q}=\frac{969969}{2786752}w.
$$

Die Zeigermasse m ist ein fester Bruchteil von w, auch bei der virtuellen Gewichtsvariation. Die Wahl folgt unten aus der geforderten Wirkung. Sie hängt weder von einer Lösung der späteren Gleichungen noch vom übertragenen Wert ab.

## 3. Potenzial und Takt

Mit $e=y-f(z)d(x)$, $k=48$, $\chi(b)=1-B((64b-1)/3)$ und $\eta=B(32z-30)$ definieren wir

$$
\begin{aligned}
 U &=w/2-m(f')^2/2-mf''d\cdot e+mk^2|e|^2/2,\\
 V_{\rm innen} &=\chi(|e|^2)U,\qquad h=|y|^2-1,\\
 V_{\rm Ring} &=\chi(h^2)w(1+h^2)/2,\\
 V &=(1-\eta)V_{\rm innen}+\eta V_{\rm Ring}.
\end{aligned}
$$

Die Ausdrücke sind eine einzige zeitunabhängige Funktion von $x,y,z$. Insbesondere ist z keine von aussen eingespielte Schaltzeit. Vor dem Hub ist das Zentrum des Potenzials $y=0$, unabhängig von x. Nach dem Hub, ab $z=31/32$, ist das Potenzial von x und z unabhängig. Der Ring hat eine rückstellende radiale Kraft um $|y|=1$. In Winkelrichtung ist die Lage neutral. Der Ring sperrt keine Drift eines gestörten Drehimpulses.

Für die Wirkung der Verbindung und den Hamiltonian gelten

$$
\begin{aligned}
 I_{\rm M}&=\int_{t_0}^{t_1}\!\left[
   w(\dot x^2+\dot z^2)/2 - w\dot z +m|\dot y|^2/2-V\right]dt,\\
 H &=\frac{p_x^2+(p_z+w)^2}{2w}+\frac{|p_y|^2}{2m}+V.
\end{aligned}
$$

Der Term $-w\dot z$ ist bei zeitlich konstantem w eine Randwahl. Er entspricht $-w(z_1-z_0)$. Er setzt den mechanischen Endimpuls des frei auslaufenden Takts auf w, indem der kanonische Impuls $p_z=w(\dot z-1)$ am freien Ende null ist. Der Term gehört in die Wirkungs- und Gewichtsrechnung. Er verringert die Energie nicht. Eine andere Randwahl muss separat geprüft werden.

Die Legendre-Matrix in den Geschwindigkeiten ist positiv definit für jedes $w>0$. Durch Quadratergänzung erhält man

$$
 U\ \ge\ \frac w2-\frac m2\left((f')^2+(f'')^2/k^2\right)>0{,}0725\,w.
$$

Denn $0\le B'\le5/2$, $|B''|\le40$ und $(m/w)P^2[1+(5R/2k)^2]<0{,}855$. Beide abgeschnittenen Potenziale sind nichtnegativ, ebenso H. Es gibt ausserhalb des Trägers Zustände mit $V=0$. Der vorbereitete Zeiger befindet sich in einer lokalen Mulde mit erhöhter Energie, die energetisch mitgezählt wird.

**Globale Kraftgrenzen.** B ist viermal stetig differenzierbar, f fünfmal und V mindestens dreimal. Auf dem Träger des inneren Terms ist $|e|\le1/4$. Mit $|f'|<2$, $|f''|<18$, $|f'''|<1300$ erhält man $U/w<28$ und für seine drei Gradienten in der Reihenfolge x, y, z vor dem Abschneiden Beträge unter 405, 208, 430 in Einheiten w. Die Ableitung des Abschneiders nach e ist höchstens $80/3$. Sie wird bei x mit höchstens 2 und bei z mit höchstens P multipliziert. Auf dem Ring gilt $|h|\le1/4$, $|y|<9/8$. Dazu kommt beim Mischen $|\eta'|\le80$. Die [Rechnung](nachweis.py) ergibt für alle Zustände $|F_x|<2000w$, $\|F_y\|<1000w$, $|F_z|<4000w$. Die konstante positive Massenmatrix, die glatten beschränkten Kräfte und die dadurch ausgeschlossene Flucht in endlicher Zeit liefern eine eindeutige globale Anfangswertentwicklung.

## 4. Exakte Lösung und Energie

Wir starten bei $x=x_0$, $y=0$, $z=z_0$, $p_x=p_y=p_z=0$. Das bedeutet $\dot z=1$. Für $|z_0|\le1/64$ ist die Lösung

$$
 x(t)=x_0,\qquad z(t)=z_0+t-t_0,\qquad y(t)=f(z(t))d(x_0).
$$

Im inneren Bereich ist $\chi=1$. Setzt man die Bahn erst **nach** dem Ableiten ein, ergibt sich

$$
 F_x=m(f''+k^2 f)d'\cdot e,\quad
 F_z=m(f'''+k^2 f')d\cdot e,\quad
 F_y=m f''d-mk^2e.
$$

Bei $e=0$ verschwinden die ersten beiden Kräfte. Der Zeiger erhält genau die nötige Beschleunigung. Die beiden zeitabhängig erscheinenden Beiträge in der partiellen z-Ableitung löschen sich aus. Sobald die Mischung beginnt, sind die beiden Potenziale auf der Bahn gleich $w/2$, beide haben verschwindende Gradienten. Die Lösung erfüllt daher auch den Übergang und die Endbedingungen. Bei $w=1/8$ bleibt die tatsächlich ausgeübte Kraft unter 0,758. Ein vollständiger Test der Bahn ist [mit Brüchen](traeger.py) möglich.

| Anteil | Start | Während des Hubs | Nach der Ablösung |
|---|---:|---:|---:|
| Senderbewegung | 0 | 0 | 0 |
| Taktbewegung | $w/2$ | $w/2$ | $w/2$ |
| Zeigerbewegung | 0 | $m(f')^2/2$ | 0 |
| Potenzial | $w/2$ | $w/2-m(f')^2/2$ | $w/2$ |
| Gesamt | $w$ | $w$ | $w$ |

Die Zeigerleistung ist $m f'f''$, die Potenzialänderung ihr Negatives. Die grösste Bewegungsenergie des Zeigers ist $46189/914403$ bei $w=1/8$. Das Potenzial bleibt auf der Bahn über 0,0119872. Die vorgegebene Vorbereitung umfasst einen laufenden Takt mit Energie $1/16$ und eine geladene Mulde mit Energie $1/16$. Im idealen abgeschlossenen Lauf gibt es keine äussere Arbeit, keinen Wärmeabfluss und keine Schaltspitze. Das Gerät verlässt die Strecke mit der vollen Energie $1/8$. Wer es dort anhält, muss allein für das Abbremsen des Takts die Energie $1/16$ und den mechanischen Impuls $1/8$ aufnehmen. Ein Empfänger ist keine kostenlose Senke.

Das ist die vollständige Energiebilanz des angegebenen, vorbereiteten Linksystems einschliesslich des Auslaufs. Die Herstellung der Vorbereitung aus einem beliebigen Rohzustand, ein Wärmebad, räumliche Stützen, ferne Messgeräte und die Spanne 1→2 sind keine Freiheitsgrade dieser Wirkung. Für sie gibt es hier keine Kostenbehauptung.

## 5. Einsetzen in die ursprüngliche Variation

Bei $T\in[63/64,65/64]$ und dem erlaubten Taktversatz hat der vollständige Hub stattgefunden und die Ablösung ist beendet. Alle kanonischen Endimpulse sind null. Die erste Variation an einer Lösung enthält, zusätzlich zur expliziten Parameterableitung, nur die Randterme

$$
 p_f\cdot\delta q_f-p_i\cdot\delta q_i-H_f\delta t_1+H_i\delta t_0.
$$

Die Ortsvariationen sind Variationen der tatsächlichen Randwerte. Eine Änderung von $x_0$ hat keinen Anfangsimpuls als Gegenlast. Das liefert auch bei Mitvariation von a keine zusätzliche Quellenableitung auf der Sollbahn. Die Gewichtsabhängigkeit ist im Lagrangian durchgehend linear. Aus $mQ=w/2$ ergibt sich für die ganze Ruhezone

$$
 I_{\rm M}=-wT+mQ=w(1/2-T),\qquad
 I_{\rm M}-I_{01}=\tfrac w2(T-1)^2 .
$$

**Additiv.** Bei $I_{\rm X6}+I_{\rm M}$ entstehen die Zusatzreaktionen $(+w,-w)$ und bei $T=1$ zusätzlich $-1/2$ in der formalen Gewichtsableitung. Das Gerät kann keine unveränderte Gesamtrandbilanz beanspruchen. Siehe [allgemeine Grenze](grenze22/Grenze.md).

**Ersatz.** Bei $I_{\rm X6}-I_{01}+I_{\rm M}$ verschwinden die Differenz und alle ihre ersten Ableitungen am vorgeschriebenen $T=1$. Der Term $-19w/2$ bleibt unangetastet. Der vollständige Beitrag am Ziel 1 beträgt dann $-5/4$, seine formale Gewichtsableitung $-10$. Die beiden Zeitbeiträge der Strecke sind $+1/8,-1/8$. Diese Zahlen sind keine Nettoreaktionen der ganzen Ordnung. Alle übrigen Zeilen, einschliesslich der Hilfsimpulse und der offenen Enden, erhalten keinen Zusatz. Damit erweitert sich jede betrachtete alte Lösung um die angegebene mechanische Bahn. Das ist kein Eindeutigkeitsnachweis für alle gemischten Randwertlösungen des erweiterten Systems. Die Ersetzung ist ein neues physikalisches Postulat. Der alte signierte Beitrag war kein nachgewiesener Energievorrat.

**Belastungsprobe.** Die gemischte Uhrableitung fällt von w auf null. Für $T=1{,}01$ bleibt die Meldung korrekt. Zugleich sind die Reaktionsänderungen $-1/800$ bei 0 und $+1/800$ bei 1 und die Wirkungsdifferenz $1/160000$. Die Gewichtsableitung verschiebt sich um $1/20000$. Bei festem Taktstart und derselben autonomen Anfangswertbahn ist H konstant. Jeder zeitlich autonome Zusatz mit freiem Endpunkt und verschwindenden kanonischen Endimpulsen auf einem ganzen Ableseintervall hat dort $dI/dT=-H$, also eine affine Wirkung. Ein solcher Träger mit festem Start kann die quadratische Antwort für ein ganzes Intervall nicht liefern. Andere Endbedingungen oder Rückkopplungen liegen ausserhalb dieses Schlusses.

Der [lineare Tauschversuch](grenze22/Grenze.md) betrachtet teilweise eine festgehaltene Bahnform, das [diskrete Gatter](kopie22/Kopie.md) einen neu gelösten freien Endast. Deren Zeitvariationen sind getrennte Versuche.

## 6. Lesen, Stören und Rückstellen

Die Übertragung endet in einer frei ablesbaren Lage bei 1. Die Richtung ist das ausgegebene Messergebnis. Der unbekannte Wert wird als Zustand weitergegeben, ohne ihn bei 1 vorzugeben. Im ganzen Bereich liegt $y_2\ge0$ bei der Auslese. Sind die Fehler in den zwei **gemeldeten** Koordinaten betragsmässig höchstens $\delta<1$, so gilt für die auf $[-1,1]$ begrenzte Rückrechnung

$$
 |\widehat x-x|\le\frac{|e_1|+|x||e_2|}{1+y_2-|e_2|}
 \le\frac{2\delta}{1-\delta}.
$$

Die Fehler $e_1,e_2$ in dieser Zeile sind reine Auslesefehler. Für die [Prognose aus I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/Genauigkeit.md) ist bei exaktem Schalter und den dortigen festen mittleren Uhrenpaaren $M<5{,}105536\cdot10^{-6}$ eine Lipschitzgrenze der Polynome in x. Bei direkter Auswertung folgt ein Fehler in $A_3$ unter $10^{-18}+M\,2\delta/(1-\delta)$. Mit anschliessender Quantisierung auf $2^{19}$ Zellen kommt höchstens $M/2^{19}$ hinzu. Diese Abschätzung gilt auch beim Wechsel der Zellnummer.

| Auslese | hinreichende Koordinatentoleranz | Fehlergrenze für $A_3$ |
|---|---:|---:|
| Analoge Angabe | $9\cdot10^{-7}$ | $<9{,}20\cdot10^{-12}$ |
| Danach 19 Bit | $2{,}5\cdot10^{-8}$ | $<9{,}995\cdot10^{-12}$ |

Diese Zahlen sind **Anschlussbedingungen**. Der erste Link enthält weder die folgenden Übertragungen noch den Rechner bei 3. Das kontinuierliche Modell speichert eine reelle Zahl. Seine Eingabe kann eine höhere Genauigkeit als 19 Bit besitzen. Der separate [Kopiertest](kopie22/Kopie.md) verarbeitet dagegen bereits kodierte Wörter.

**Echte mechanische Störung.** In der Mitte des Hubs sei $x=0$, $z=1/2$, $y=(\epsilon,1/2)$. Bei gleicher Geschwindigkeit vergrössert sich die Energie um $mk^2\epsilon^2/2$. Die Senderkraft ist exakt $mk^2\epsilon$. Für $\epsilon=10^{-6}$ liegt sie zwischen 0,0001002 und 0,0001003. Diese Gegenprobe vergleicht zwei Zustände. Eine Störung, die den zweiten herstellt, muss die Differenzenergie liefern. Nach der Ablösung ist die Kopplung zum Sender exakt null. Für einen nachfolgenden Impuls b auf den ruhenden Zeiger steigt dessen Energie um $|b|^2/(2m)$. Das auslösende Gerät muss diesen Betrag und den Gegenimpuls bilanzieren. Ein unbekannter Messkontakt ist durch den Auslesefehler allein nicht abgegolten.

**Rückhub.** Als zweite, vorab gewählte Gerätevariante legt man das Potenzial für $1\le z\le2$ durch Spiegelung des ersten Abschnitts bei 1 fest. Eine anschliessende periodische Fortsetzung in z ist glatt an den Übergängen, da die Potenziale dort in z konstant sind. Der Takt läuft vorwärts. Durch das gespiegelte Profil läuft der Zeiger auf der Sollbahn in die Nullstellung zurück. Der Sender bleibt erhalten. Der Betrieb als Kreis mit Umfang 2 setzt voraus, dass die Taktlage modulo 2 gelesen wird. Der Randterm ist dann über den jeweiligen gehobenen Weg zu integrieren. Bei einer linearen Achse bleibt die fortgeschrittene Lage als Spur. Die Rückführung erfordert während des Rückhubs weiterhin Zugang zum lokalen Original. Sie ist eine getrennte Gerätekontrolle, keine erlaubte Rückkommunikation von 1 zu 0. Die Anzeige am Zeiger verschwindet bei der Rückführung. Der Eingangswert bleibt beim Sender erhalten.

Ein unbekannter alter Zeigerinhalt darf nicht stillschweigend vernichtet werden. Schon bei zwei verschiedenen lokalen Anfangszuständen verbietet die Umkehrbarkeit des Hamiltonflusses, dass alle lokalen Freiheitsgrade in demselben Endzustand ankommen. Die [diskrete Alternative](kopie22/Kopie.md) zeigt für alle Wörter ein lokales Rücksetzen mit bleibender Kopie und bilanziert die nötigen Schaltarbeiten gesondert.

## 7. Kausalität und Testumfang

Innerhalb der Strecke ist die Lösung durch den Anfangszustand vollständig vorwärts bestimmt. Der Apparat benötigt keine Adresse der späteren Quellen 17, 20 und 22 und keine Rückmeldung aus 2 oder 3. Die Auswahl einer ausgestatteten 01-Verbindung bleibt ein Modellpostulat. Die Präparation und die positiven Gewichte des ersten Paares werden vorausgesetzt. Bei einer Umbenennung werden die Rollen samt Präparation und Gewicht mitgeführt. Im unmarkierten Wachstum haben 1, 17 und 20 dieselbe unmittelbare Vergangenheit. Der Aufbau liefert keine automatische Entscheidung bei 0, welches dieser Kinder einen Träger erhält. Weitere Geräte für eine Verteilung an alle Kinder wären mit eigener Energie zu zählen.

Der [analytische Prüfer](nachweis.py) kontrolliert mit exakten Brüchen Profil, Potenzial, Kräfte, Variation, 1 105 Stützstellen, 27 zeitliche Randfälle und 4 824 Vergleiche mit I1.21. Die stetigen Aussagen folgen aus den Identitäten und Schranken oben. Die [zweite Implementierung](dynamik.py) wertet die vier Kräfte einschliesslich beider Übergänge aus und integriert die acht Zustandsgrössen mit klassischem Runge-Kutta-Verfahren vierter Ordnung. Sie kennt keine Sollbahn im Integrationsschritt. Der Sollwert dient nur der anschliessenden Kontrolle. Die 28 Vergleiche mit Differenzenquotienten, die Schrittverfeinerung und der absichtlich gestörte Start sind numerische Kontrollen ohne Intervallgarantie. Ein externer Replikationsversuch steht aus.
