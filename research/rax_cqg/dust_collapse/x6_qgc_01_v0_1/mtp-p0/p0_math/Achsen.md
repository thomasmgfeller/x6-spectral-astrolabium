# MTP-P0 · Was vier geplante Wellenplatten leisten

**23. Dezember 2026 · Unabhängige analytische Kontrolle · Hardware NOT_RUN · P3 HOLD**

Für den schnellen Vergleich von Pluszustand und Mischung genügt die geplante Reihenfolge ohne Umbau. Für dieselbe Zweizustandsoperation auf jedem Eingang ist ein anderer Versuch vorzuziehen. Dazu wechselt HB von B hinter HA in A. Dort untersucht HB den Ausgang, während QA und HA unverändert bleiben. Die mechanische und optische Freigabe steht aus. Eine Polarisation auf einem räumlichen Weg dient in beiden Fällen als kodiertes Qubit. Der Aufbau demonstriert keinen Transfer zwischen räumlich getrennten Pfaden.

## Bezug und Konventionen

Geprüft gegen [X6-QGC-01](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5bc6a1335d9b22c2d19606819890bede1d07ed5a/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung) und den [Photonikentwurf](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5bc6a1335d9b22c2d19606819890bede1d07ed5a/experiments/photonic-two-qubit/optics). Relevante Dateien sind die Layoutangaben in **gaussian-layout-v0.1/ENTWURF.md** §§ 4–6 und **koordinaten.csv**, die **waveplate**-Konvention in **polarisation-filter-spektral-v0.1/analysis.py**, die vier Einträge ANA-Q-A bis ANA-H-B in **rfq-bom-v0.1/BOM_und_RFQ_Daten.json** und die Kanalzuordnung in **optikplan-v0.1/protocol_v0_1.json**. Diese vier 810-nm-Platten stehen in der Planung. Ihr Besitz und ihre Kennwerte am Gerät sind unbestätigt.

Die optischen Achsen beziehen sich in jedem Arm auf das jeweilige lokale Paar $u=\hat Z\times k$, $v=\hat Z$ mit der Ausbreitungsrichtung $k$. Horizontal und vertikal heissen H und V. Alle angegebenen Winkel sind ideale schnelle Achsen in diesem Rahmen. Eine Verstellung in Grad ist erst nach Bestimmung von Drehsinn, Nullpunkt, Achsenzuordnung und Retardanz eine Geräteanweisung. Für die Feldkonvention wählen wir

$$
R(q)=\begin{pmatrix}\cos q&-\sin q\\\sin q&\cos q\end{pmatrix},
\quad J_\delta(q)=R(q)\operatorname{diag}(1,e^{i\delta})R(-q),
\quad Q(q)=J_{\pi/2}(q),\quad W(h)=J_\pi(h).
$$

Dies stimmt bis auf eine globale Phase mit der Jones-Matrix im Projekt überein. $W$ bezeichnet hier eine Halbwellenplatte, $H$ ohne Ket die reelle Hadamard-Matrix. Die Phasenplatte ist $D_\phi=\operatorname{diag}(1,e^{i\phi})$, $F=D_{\pi/2}$. Die Spaltenvektoren werden von rechts nach links transformiert. Die zwei Ausgänge des jeweiligen Polarisationsstrahlteilers (PA, PB) sind nach Kalibrierung T als Plus und R als Minus. Im Arm A gilt $Z=|H\rangle\langle H|-|V\rangle\langle V|$. Nominal entsprechen die Detektorkanäle 0, 1, 2 und 3 der Reihenfolge A+, A−, B+, B−. Wir benutzen $p_0=(1+\langle Z\rangle)/2$. Diese Formel beschreibt ideale Ergebnisse, keine rohen Zählraten.

Der registrierte Wegversuch startet im Pluszustand und verwendet $U_\phi=H D_\phi$. Eine eigene zweite Messbasis gewinnt man logisch mit $H D_{-\pi/2}$ vor Z. Denn

$$
U_\phi^\dagger ZU_\phi=X\cos\phi-Y\sin\phi,\qquad
U_\phi^\dagger YU_\phi=-X\sin\phi-Y\cos\phi.
$$

Der pluspräparierte Ausgang hat den Blochvektor $(0,-\sin\phi,\cos\phi)$. Für $90^\circ$ liefert der Y-Test also $-1$. Die umgekehrte Phase ergibt $+1$. Vollständige Dephasierung in der Ausgangsbasis nach der Operation ergibt $0$.

## 1. Konditionierung durch den Partner

Im idealen Singulett $(|HV\rangle-|VH\rangle)/\sqrt2$ liefert die Zeile $(a,b)=\langle r|T_B$ des B-Analysators die unnormierte Zustandsamplitude $(b,-a)^T/\sqrt2$ in A. Im verlustfreien Modell hat jeder Partnerport Wahrscheinlichkeit $1/2$. Für $T_B=Q(q)$ und B− folgt der physische Blochvektor

$$
r_A=(\sin(2q)\cos(2q),\,\sin(2q),\,\cos^2(2q)).
$$

Der andere Port liefert $-r_A$. QB auf $+45^\circ$ mit B− präpariert bedingt $|+i\rangle=(|H\rangle+i|V\rangle)/\sqrt2=F|+\rangle$. Die Wahl $-45^\circ$ ergibt $|-i\rangle$. Eine HB auf $0^\circ$ zwischen QB und PB ändert die Portwahrscheinlichkeiten und bedingten Dichtematrizen nicht. Die Konditionierung ist eine Zuordnung von Koinzidenzen. Für eine aktiv vor dem Eintreffen des Signals ausgelöste Präparation müssten Verzögerung und Latenz gesondert belegt werden.

## 2. HB nach A versetzt · volle Operation unter fester Kodierung

**B** durchläuft QB auf $45^\circ$ und PB. B− ist der vorab gewählte Partner. **A** durchläuft QA auf $45^\circ$, HA auf $\phi/4$, dann die versetzte HB und PA. Die optische Grenze des Prüflings liegt zwischen HA und HB. Die Basiskodierung ist am Ein- und Ausgang dieselbe, $\rho_{\rm phys}=F\rho_{\rm log}F^\dagger$. Durch Ausmultiplizieren erhält man für jeden Winkel

$$
W(h)Q(45^\circ)=e^{-i(2h-\pi/4)} F H D_{4h-\pi/2},
\qquad
W(\phi/4)Q(45^\circ)=e^{i(\pi/4-\phi/2)} F U_\phi F^\dagger.
$$

Dabei werden die Winkel in den Exponenten im Bogenmass eingesetzt. Der globale Faktor hat hier keine Auswirkung. Die zweite Identität gilt auf dem gesamten zweidimensionalen Polarisationsraum. Die zusätzliche HB verändert ausschliesslich die Analysebasis. Die Zählwerte entsprechen dem logischen Z bzw. Y, weil

$$
W(0)^\dagger Z W(0)=Z,\qquad
W(-22{,}5^\circ)^\dagger ZW(-22{,}5^\circ)=-X=F Y F^\dagger.
$$

| Logische Phase | HA | HB für Z | HB für Y | $p_0$ bei Plus | $\langle Y\rangle$ bei Plus |
|---:|---:|---:|---:|---:|---:|
| 0° | 0° | 0° | −22,5° | 1 | 0 |
| 45° | 11,25° | 0° | −22,5° | $(2+\sqrt2)/4$ | $-1/\sqrt2$ |
| 90° | 22,5° | 0° | −22,5° | 1/2 | −1 |
| 135° | 33,75° | 0° | −22,5° | $(2-\sqrt2)/4$ | $-1/\sqrt2$ |
| 180° | 45° | 0° | −22,5° | 0 | 0 |

Z und Y benötigen verschiedene Teilstichproben. Der Basiswechsel darf die Prüfeinheit, Quelle und zugelassenen Zeitfenster nicht rückwirkend verändern. Die Lage der HB ist ein funktionaler Vorschlag. Eine Bauraumprüfung, Requalifikation der Abbildung auf die Fasern, gegenseitige Beeinflussung der Justagen und ein Rückkehrtest für CHSH sind offen.

## 3. Ohne Umsetzen der Platten · zwei deutlich verschiedene Aussagen

**A. Getrennter Zustandsversuch.** In B bleibt HB bei 0° hinter QB bei 45°, ausgewählt wird B−. In A erzeugt QA allein mit $q=45^\circ-\phi/2$ für den physischen Eingang $|+i\rangle$ den Blochvektor $(-\sin\phi,0,\cos\phi)$. Die fünf QA-Achsen sind $45^\circ,22{,}5^\circ,0^\circ,-22{,}5^\circ,-45^\circ$. HA bei 0° misst Z. HA bei **+22,5°** misst $+X$ als logisches Y. Das Pluszeichen gehört genau zu dieser Variante. Für den Ausgang ist hier $F^\dagger$ der Kodierungsrahmen. Für die angegebenen Plus- und Mischzustände stimmen die Z- und Y-Erwartungen. Ausgangsdephasierung zwischen QA und HA ist unterscheidbar.

Der Test liefert keine vollständige Realisierung von $U_\phi$. Bei $\phi=90^\circ$ ergibt QB=HB=0° mit B− den H-Eingang. QA(0°) erhält H und liefert $p_0=1$ statt $1/2$. Allgemeiner lässt sich keine Wahl fester Ein- und Ausgangsrahmen finden, welche die ganze Einplattenfamilie zur geforderten Operation macht. Der Betrag $|\operatorname{tr}(V_1^\dagger V_2)|/2$ bleibt bei festen Rahmenwechseln gleich. Für Q-Platten ist er $\cos^2(q_1-q_2)$, für die Sollfamilie $|\cos((\phi_1-\phi_2)/2)|$. Null Überlappung zwischen 0° und 180° erzwingt um 90° gedrehte Q-Achsen. Die beiden Überlappungen zur 90°-Einstellung summieren sich dann zu 1. Die Sollfamilie verlangt $\sqrt2$.

**B. In die Einstellung eingerechnete Zielmessung.** QB(45°) und HB(22,5°) messen in B die X-Basis. B− gibt A den Pluszustand. QA(45°) mit HA auf $22{,}5^\circ+\phi/4$ liefert $F U_\phi$ bis auf eine globale Phase. Der Projektor Z ist korrekt. Erhöht man HA für die zweite Frage um 22,5°, entsteht für jede Eingabe die ideale Y-Verteilung. Dabei wechselt die zu prüfende Operation selbst. Eine nach HA liegende Dephasierung ist in beiden Einstellungen vollkommen unsichtbar. Diese Variante prüft effektive Eingangsprojektoren, während der getrennte Ausgangstest offenbleibt.

## 4. Mischung statt blosser Mittelung von Zielwerten

- **Nach Umsetzen von HB** liefert QB(0°) mit B− den H- und mit B+ den V-Eingang. Am selben B− sind beide H/V-Eingänge durch Drehen von QB allein unerreichbar, weil $z_A=\cos^2(2q)\ge0$ gilt.
- **Am selben B− in beiden Layouts** kann man vorab gleichgewichtet zwischen QB(+45°) und QB(−45°) wählen. Ohne Umbau bleibt HB dafür in B auf 0°. Die beiden Zustände $|\pm i\rangle$ liefern nach Vergessen der Wahl genau $I/2$ und dieselbe logische Mischung. Der Prüfling bleibt unverändert. Der nötige Drehbereich und die Ansteuerung von QB sind offen.
- **Ohne Umbau** ergeben QB(0°) und HB(0°) bzw. HB(45°) bei B− die H- und V-Zustände. Diese Variante benutzt die im Entwurf als motorisiert vorgesehene HB für die Wahl. Eine kontinuierliche Taktung pro Photon ist damit nicht vorausgesetzt.

Die Wahl muss vorab randomisiert, protokolliert und vom Prüfling abgeschirmt werden. Im idealen Modell genügen gleiche Wahrscheinlichkeiten. Bei realer Selektion zählen die Anteile **bedingt auf die zugelassenen Partnerereignisse vor der Signalauswertung**. Weichen die im Voraus bestimmten Raten gültiger Heralds pro Zeit in beiden Programmen ab, liefern gleiche Laufzeiten keine exakte Mischung. Bei Gewichten 60 % und 40 % beträgt die Restpolarisation 20 %. Getrennte, vorab festgelegte Quoten oder eine vorab spezifizierte gewichtete Analyse haben verschiedene Aussagekraft. Letztere erzeugt nur eine rechnerische Kombination. Rohzahlen, Übergänge und Ausfälle immer getrennt erhalten. Auch bei zufälligen realen Präparationen ist die Zustandsbeschreibung $I/2$ auf das Qubit nach Ausblenden der Programmkennung beschränkt. Ein über Zeit, Spektrum oder Steuerleitung erkennbares Programm kann eine Gegenprobe entwerten.

## 5. Gegenbeispiele und zusätzliche Prüfungen

1. **Umgekehrte Phase und falsche Y-Achse.** Nach dem Umbau passen $h\mapsto-h$ an HA und der gleichzeitige Wechsel von HB auf +22,5° exakt zu sämtlichen Plus-Z/Y-Sollwerten. Mit QB(+22,5°) und B− ergibt die 90°-Einstellung in Z dagegen $p_0=3/4$ für die Sollphase und $1/4$ für die Umkehr. QB(−22,5°) vertauscht diese Werte. Das ist ein Test ohne die Y-Analyse.
2. **Zwei Vertauschungen.** Eine vertauschte B-Portzuordnung wählt den antipodischen Eingang. Werden zugleich die beiden A-Zählkanäle vertauscht, stimmen im idealen Singulettmodell beide Vorzeichen wieder. Die vier Ports müssen getrennt durch bekannte lokale Eingänge, physische Leitungszuordnung und einzelne elektronische Testsignale bestätigt werden. Eine interne Phasenverschiebung um $\pi$ vor dem Sollgerät kann ebenfalls wie ein Ausgangstausch wirken, denn $U_\phi Z=XU_\phi$.
3. **Unsichtbare gemeinsame Konjugation.** Kehrt man bei beiden Viertelwellenplatten gemeinsam das Vorzeichen der Retardanz um, sind bis auf globale Phasen alle Amplituden komplex konjugiert. Mit reellem Singulett, reellen Halbwelleneffekten und Z-Detektion bleiben sämtliche Zählwerte gleich. Eine kalibrierte, unabhängige Referenz für die vorzeichenbehaftete relative Phase, gekoppelt an die festgelegte Ausbreitungs- und Achsenkonvention, ist für die absolute Zuordnung erforderlich. Ein Test derselben beiden unkalibrierten Platten gegeneinander genügt nicht.
4. **Verdeckte Kohärenz.** Eine zusätzliche physische Viertelphase $F$ nach HA vor der versetzten HB ergibt auf dem Plus-Scan dieselben Z- und Y-Daten wie vollständige Ausgangsdephasierung. Bei 90° beträgt die Reinheit dabei 1 gegenüber $1/2$. Der H-Eingang über QB(0°) und B− trennt die beiden Vorgänge. Der logische Y-Mittelwert ist +1 für die verdeckte Phase und 0 für Dephasierung. Eine unabhängige Messung des gesamten logischen X-Anteils erfordert im umgebauten Gerät zusätzlich eine physische Y-Analyse. Die Zusatztests ersetzen keine allgemeine Prozesstomografie.
5. **Räumliche Alternative.** Ein symmetrischer optischer Teiler kann in der Konvention $C=2^{-1/2}\left(\begin{smallmatrix}1&i\\i&1\end{smallmatrix}\right)=FHF$ auftreten. Zwei solche gleich orientierten Teiler ergeben bei Eingang 0 in $C D_\phi C$ am Port 0 den Anteil $(1-\cos\phi)/2$. Das ist die vertauschte Sollkurve. Eine Portumbenennung korrigiert die Z-Reihenfolge, legt aber die an der Y-Analyse ankommenden relativen Phasen nicht fest. Der reale Jones- und Pfadtransfer ist zu bestimmen.
6. **Kohärenz im Wegaufbau.** Eine reine H/V-Aufteilung an einem Polarisationsstrahlteiler kann orthogonale Restpolarisationen hinterlassen. Werden sie ignoriert, verschwindet der Wegkreuzterm. Allgemein multipliziert $\langle m_1|m_0\rangle$ den Kohärenzeintrag $\rho_{01}$ für normierte Begleitmoden $m_j$. Dieselbe Wegform, zeitliche, räumliche und spektrale Ununterscheidbarkeit sowie identische Restpolarisation sind im Übertragungsmodell zu prüfen. Ein einzelner, unabhängig von der Polarisation geteilter Eingangsweg ist eine andere Präparation.

## 6. Reproduktion und Aussagegrenzen

**p0_achsen.py** verwendet nur die Python-Standardbibliothek. Exakte Rechnungen über $\mathbb Q(\zeta_{16})$ reduzieren mit $\zeta_{16}^8=-1$. Der Prüfer berechnet alle acht Phasen in 45°-Schritten und zeigt die fünf registrierten Stellungen. Ausgabefelder mit Dezimalstellen beschriften die nominalen Winkel. Die Ergebnisprüfung benötigt keine numerische Toleranz und importiert keine Implementierung aus dem Projekt.

~~~
python3 -IBS p0_achsen.py
python3 -IBS p0_achsen.py --json
~~~

Der Nachweis gilt für idealisierte lineare Optik und den konditionierten Einpaarsektor. Die gleiche normierte Intensitätskurve ist mit klassischen Wellen möglich. Mehrpaare, Differenzen der Detektoreffizienzen, zeitlich selektive Verluste und Kalibrierunsicherheiten benötigen eigene Tests. In der Hardware sind die tatsächlichen bedingten Eingangszustände und die Analysatoren unabhängig zu prüfen. Die Rechnung liefert keine CHSH-Abnahme und keine optische oder mechanische Freigabe.
