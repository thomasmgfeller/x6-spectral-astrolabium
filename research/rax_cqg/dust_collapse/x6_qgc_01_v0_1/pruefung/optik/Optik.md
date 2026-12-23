# MTP-P0 · Was die beiden Ausgänge unterscheiden

**Modellprüfung ohne Messdaten.** P0 kann die kohärente Wegpräparation von einer diagonal gemischten Wegpräparation unterscheiden, wenn Präparation, Phasensteuerung und Analysator kalibriert sind. Die beiden Zählanteile lassen zugleich eine klassische Welle und einen vollständig dephasierenden Ausgang zu.

## 1. Der beobachtbare Teil des Zustands

Es gelten $D_\phi=\operatorname{diag}(1,e^{i\phi})$, $U_\phi=HD_\phi$ mit reellem Hadamard $H$ und $Z=|0\rangle\langle0|-|1\rangle\langle1|$. Für $\rho=(I+xX+yY+zZ)/2$ ergibt sich

$$
U_\phi^\dagger ZU_\phi=X\cos\phi-Y\sin\phi,\qquad
p_0-p_1=x\cos\phi-y\sin\phi.
$$

Für einen reinen Wegzustand mit nichtnegativen Gewichten $w_0,w_1$ positiver Summe und relativer Phase $\theta$ sind die Amplituden $\sqrt{w_0},e^{i\theta}\sqrt{w_1}$ durch $\sqrt{w_0+w_1}$ zu teilen. Damit gilt

$$
p_{0,1}=\tfrac12\left(1\pm \frac{2\sqrt{w_0w_1}}{w_0+w_1}\cos(\phi+\theta)\right).
$$

Wer bereits Feldamplituden angibt, setzt deren Betragsquadrate als Gewichte ein. Für $\theta=0$ ergeben 1 : 9 und 9 : 1 dieselbe Sichtbarkeit $3/5$. Die Formel setzt eine kohärente Präparation voraus. Bei einer beliebigen diagonalen Mischung gilt $p_0=p_1=1/2$.

- Die fünf Phasen $k\pi/4$ für $k=0,\dots,4$ messen zwei unabhängige Komponenten. Ein direkter Wegvergleich vor dem letzten Strahlteiler ergänzt $z$ und erhöht den Rang von 2 auf 3. Bei exakt $x^2+y^2=1$ erzwingt Positivität bereits $z=0$.
- Bei unbekanntem Kanal pro Phase liefern Pluszustand und $I/2$ zwei lineare Angaben über die zwölf reellen affinen Parameter $\mathbf v\mapsto T\mathbf v+\mathbf t$ eines spurerhaltenden Qubitkanals. Selbst ein einziger unbekannter Zusatzkanal nach allen idealen $U_\phi$ wird nur in drei Kombinationen beobachtet, nämlich $t_z,T_{zy},T_{zz}$. Die ideale Ausgangsrichtung ist $(0,-\sin\phi,\cos\phi)$. Dies sind lineare Ränge, keine Zählung zulässiger Kanäle am Rand des Zustandsraums.
- Eine Phasenumkehr durch $Z$ vor dem idealen Gerät ist exakt äquivalent zu einer Vertauschung durch $X$ danach, weil $U_\phi Z=XU_\phi$. Dieselbe zufällige Fehlerquote von 10 % ergibt jeweils den Kontrastfaktor 0,8. Eine gemeinsame Kurve lokalisiert die Fehlerquelle nicht.

## 2. Drei Kanäle, dieselben P0-Daten

Für Pluszustand und $I/2$ liefern alle drei Kanäle bei **jeder** Phase dieselben beiden Wahrscheinlichkeiten. Für den Pluszustand ist $p_0$ an den fünf Punkten gleich $1,(2+\sqrt2)/4,1/2,(2-\sqrt2)/4,0$. Für die Mischung ist $p_0=1/2$. Der dritte Kanal misst nach der Transformation die Wegnummer und gibt den gemessenen Wegzustand aus.

| Kanal mit $\rho'=U_\phi\rho U_\phi^\dagger$ | $p_0$ für Plus bei $\phi=\pi/2$ | zusätzlich $\langle Y\rangle$ | sechs Solltests im Mittel |
|---|---:|---:|---:|
| $\rho'$ | 1/2 | −1 | 1 |
| $U_{-\phi}\rho U_{-\phi}^\dagger$ | 1/2 | +1 | 1/3 |
| $(\rho'+Z\rho'Z)/2$ | 1/2 | 0 | 2/3 |

**Trennende Messung.** Vor die Ausgangsdetektoren bei $\phi=\pi/2$ einen unabhängig phasenkalibrierten Analysator $HD_{-\pi/2}$ setzen. Er misst $Y$ und trennt die drei Zeilen. Alternativ unterscheidet der Eingang $(|0\rangle+i|1\rangle)/\sqrt2$ bei normaler Z-Auslese das Phasenvorzeichen. Ausgangsdephasierung bleibt dann unsichtbar. Für alle Eingaben und alle Z-Auslesungen hat der dritte Kanal dieselbe Statistik wie der erste. Die Zusatzmessung trennt die drei Beispiele, garantiert aber keine vollständige Prozessrekonstruktion.

**Stärkerer Kanaltest.** Bei fester Phase die sechs Eigenzustände von $X,Y,Z$ einzeln präparieren. Für jeden Eingang $\rho_k$ zählt die Projektion auf $U_\phi\rho_kU_\phi^\dagger$ als Treffer. Das Gerät erhält nur den Zustand, keine klassische Kennung des Tests. Die Präparation und die Ausgangsmessung müssen vertrauenswürdig und unabhängig vom Prüfling sein. Für einen Kanal, der misst und einen neuen Zustand präpariert, schreibe die Messoperatoren als $a_m(I+\mathbf b_m\cdot\boldsymbol\sigma)$ und die ausgegebenen Blochvektoren als $\mathbf c_m$. Dann ist $\sum a_m=1$, $|\mathbf b_m|,|\mathbf c_m|\le1$ und $T=\sum a_m\mathbf c_m\mathbf b_m^T$. Mit der Sollrotation $R$ folgt durch Mittelung über die sechs Richtungen

$$
\bar p=\tfrac12+\tfrac16\operatorname{tr}(R^TT)
=\tfrac12+\tfrac16\sum_m a_m\,\mathbf b_m^TR^T\mathbf c_m\le\tfrac23.
$$

Eine belastbare Überschreitung schliesst diese Kanalklasse im vertrauenswürdigen Qubitmodell aus. Ein verfehlter Test kann auch auf eine falsche unitäre Phase zurückgehen, wie Zeile zwei zeigt.

## 3. Quelle, Herald und klassisches Gegenmodell

Im Singulett $(|HV\rangle-|VH\rangle)/\sqrt2$ hinterlässt ein polarisationsunabhängiger Herald im Idealfall $I/2$ in der Signalpolarisation. Eine Projektion des Partners auf Diagonal bzw. Antidiagonal präpariert den jeweils entgegengesetzten Zustand. Werden beide Ergebnisse zusammengefasst, verschwindet der Kontrast bei Übertragung der Polarisation auf den Weg. Ein zusätzlicher polarisationsunabhängiger Strahlteiler am **einzelnen Eingangsweg** kann hingegen den reinen Plus-Wegzustand erzeugen, falls die Polarisation in beiden Pfaden identisch bleibt. Unterscheidbare Begleitmoden multiplizieren die Wegkohärenz mit dem Überlapp ihrer Zustände.

Ein klassisches Feld mit denselben zwei komplexen Amplituden ergibt hinter derselben linearen Optik normierte Intensitäten $|E_j'|^2/\sum_l |E_l'|^2=p_j$. Auch die Y-Analyse ist als Wellenversuch möglich. Dieses Gegenmodell betrifft Intensitätsanteile. Unkalibrierte Schwellendetektoren setzen sie nicht automatisch in identische Klickanteile um.

**Getrennter Quellentest.** Das heraldete Signal in einem einzigen Eingangsmodus auf zwei Detektoren A und B teilen, zweiter Eingang leer. Pro zugelassenem Herald auch leere und doppelte Antworten erfassen. Im klassischen Modell mit einer gemeinsamen zufälligen Intensität $I$, bedingt unabhängigen Klicks und monotonen Antworten $f,g$ gilt

$$
p_{AB}-p_Ap_B=\tfrac12\mathbb E[(f(I)-f(I'))(g(I)-g(I'))]\ge0
$$

mit einer unabhängigen Kopie $I'$ unter derselben Herald-Bedingung. Eine belastbare Verletzung widerlegt dieses Modell. Sie setzt unter anderem voraus, dass die Elektronik Doppelklicks nicht unterdrückt, die Teilung stabil bleibt und kein Signalereignis über seine eigene Aufnahme entscheidet. Sie belegt weder einen perfekten Einphotonenzustand noch die korrekte Gatterwirkung. Ein Zweiphotonenpaar liefert bei Nutzung eines Photons als Herald ein verbleibendes Signalphoton und keinen dritten Detektionsarm für dasselbe Paar.

## 4. Zwei vorab festzulegende Beispielgrenzen

Die folgenden Zahlen illustrieren die Planung. Es liegen **keine beobachteten Treffer** vor. Beide Tests zusammen erhalten per Vereinigungsabschätzung höchstens 1 % Fehler erster Art. Vorausgesetzt sind unabhängige Versuche mit festem Stichprobenumfang und stabilen Bedingungen.

- **Kanal.** Bei 500 Versuchen je Eingang, zufällig gemischter Reihenfolge und festem Kanal reichen 2 090 von 3 000 Treffern für die einseitige Hoeffding-Grenze $\exp[-2(K-2000)^2/3000]\le0{,}005$ bei $K>2000$. Alle vorab zugelassenen Versuche zählen. Fehlende oder mehrdeutige Ausgänge sind Fehlschläge. Die Messungen müssen konsistent als Zielprojektoren bzw. als verlustbehaftete Versionen ohne zusätzliche falsche Treffer modelliert sein.
- **Quelle.** Bei 10 000 unabhängigen gleichartig verteilten Herald-Versuchen ist $\delta=0{,}017885$ grösser als $\sqrt{\log(600)/20000}$. Drei einseitige Grenzen liefern zusammen mit Fehlerwahrscheinlichkeit höchstens 0,005 eine Obergrenze $(\hat p_{AB}+\delta)/[(\hat p_A-\delta)(\hat p_B-\delta)]$ für das Klickverhältnis, wenn beide unteren Einzelgrenzen positiv sind. Im rein synthetischen Beispiel mit je 2 000 Einzelarmbelegungen inklusive 100 gemeinsamer Belegungen liegt diese Grenze unter 0,841.

## Reproduktion

[optik.py](optik.py) arbeitet mit rationalen Koeffizienten in $\mathbb Q(\sqrt2,i)$. [Optik.json](Optik.json) speichert reelle Werte als Paare $[a,b]$ für $a+b\sqrt2$. Die statistischen Beispielgrenzen werden getrennt mit Dezimalarithmetik geprüft. Im Ordner dieser Datei mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS optik.py
python3 -IBS optik.py --json
~~~
