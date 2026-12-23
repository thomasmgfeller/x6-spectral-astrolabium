# X6-QGC-02 · Zwei versetzte Strahlen und ein gemeinsamer Ausgang

**Mathematische Prüfung · 23. Dezember 2026 · Einpaarsektor · Hardware NOT_RUN · P3 HOLD**

Ausgangspunkt ist der [veröffentlichte MTP-P0-Vertrag](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0). Massgeblich sind der Einzelfaserfall der README, die fünf Phasen in original/P0.json und die lokale Achsenkonvention aus p0_math/Achsen.md. Der Vorschlag hier ersetzt die Kette symmetrischer Koppler durch eine neue optische Abbildung. Die Zieloperation $U_\phi=H D_\phi$ im logischen Zweizustandsraum bleibt erhalten. $H$ ohne Zustandsklammer ist die reelle Hadamard-Matrix, $D_\phi=\operatorname{diag}(1,e^{i\phi})$.

## Wo sind die zwei Wege?

Im idealen Singulettfall mit den vier bisherigen Platten auf 0° gilt für FC_A+ bei B− ein Photon und bei B+ Vakuum. Die neue Präparation beginnt hinter dieser Faser. Die Polarisation ist dort neu zu prüfen. Ein qualifizierter linearer Polarisator liefert bei Durchlass den Eingang $|H\rangle$. Weitere Verluste und Vakuumanteile bleiben Teil der Bilanz.

Die Eingangs-Halbwellenplatte bei +22,5° erzeugt $|+\rangle$, bei −22,5° den Gegenphasenzustand $|-\rangle$. Der erste Strahlversetzer (BD1) verschiebt H um $d$ in Richtung $+y$ und lässt V gerade laufen. Damit sind die Eingangsmoden

$$
|0_L\rangle=|d,H\rangle,\qquad |1_L\rangle=|0,V\rangle .
$$

Die Ortsangabe in den Kets ist eine Querkoordinate. **Die Ziffer des logischen Wegs ist keine Koordinate.** Der logische Weg 0 ist der versetzte Strahl. Die beiden Wege sind räumlich getrennt, sofern sich ihre Ortsmoden tatsächlich unterscheiden und separat ansprechen lassen. Für den Pluszustand ist die reduzierte Ortsmatrix nach Ausblenden der Polarisation $I/2$. Die vollständige Kohärenz sitzt im gemeinsamen Raum aus Ort und Polarisation. Im Modell verlaufen die beiden Strahlen zwischen den Versetzern getrennt. Die Zwischenplatten ändern die Polarisation an jedem Ort kohärent. Ein frühzeitiges Auslesen der Polarisation kann die Weginformation verraten.

## Transformation und Vorzeichen

Wir verwenden Spaltenvektoren und lokale schnelle Achsen in der horizontal-vertikalen Basis. $R(\alpha)$ hat die erste Spalte $(\cos\alpha,\sin\alpha)^T$. Es gelten

$$
J_\delta(\alpha)=R(\alpha)D_\delta R(-\alpha),\quad
Q(\alpha)=J_{\pi/2}(\alpha),\quad
W(\alpha)=J_\pi(\alpha)=Z\cos 2\alpha+X\sin 2\alpha .
$$

Im Strahlverlauf folgen auf BD1 die **gemeinsamen** Platten $Q(45^\circ)$, $W(\theta)$ und $Q(-45^\circ)$, dann der gleichgerichtete BD2. Aus $Q(-45^\circ)=iXQ(45^\circ)$ folgt für $\theta=45^\circ+\phi/4$:

$$
T=Q(-45^\circ)W(\theta)Q(45^\circ)
=iX\big(\sin(2\theta)I+i\cos(2\theta)Z\big)
=i e^{-i\phi/2}X D_\phi .
$$

Der führende Faktor gilt für diese Jones-Konvention. Ein um 90° reduzierter Winkel $\theta$ liefert ein gemeinsames Minuszeichen. Die vierteilige Alternative $Q(45^\circ)$, $W(\theta)$, $Q(45^\circ)$, $W(45^\circ)$ liefert $T/i$. Eine **zusätzliche** Tauschplatte hinter der Dreierfolge wäre falsch.

| Sollphase $\phi$ | Achse $\theta$ | $p_0(Z)$ | $p_0(Y)$ | $p_0(X)$ |
|---:|---:|---:|---:|---:|
| 0° | 45° | 1 | 1/2 | 1/2 |
| 45° | 56,25° | $(2+\sqrt2)/4$ | $(2-\sqrt2)/4$ | 1/2 |
| 90° | 67,5° | 1/2 | 0 | 1/2 |
| 135° | 78,75° | $(2-\sqrt2)/4$ | $(2-\sqrt2)/4$ | 1/2 |
| 180° | 90° oder 0° | 0 | 1/2 | 1/2 |

BD2 verschiebt wiederum H um $d$. Die Alternative $|d,H\rangle$ wird zu $|d,V\rangle$, die Alternative $|0,V\rangle$ zu $e^{i\phi}|d,H\rangle$, bis auf einen gemeinsamen Faktor. Beide sehen bei identischen Versetzern je einen gewöhnlichen und einen aussergewöhnlichen Durchgang. Das kompensiert ihre reine Differenzphase im Idealmodell. Sind $h_j,v_j$ die tatsächlichen Durchgangsphasen von BD $j$, bleibt die Zusatzphase $(v_1+h_2)-(h_1+v_2)$ einschliesslich etwaiger Frequenzabhängigkeit. Ein alter Phasenwert der Kopplervariante ist hier nicht übertragbar.

Nach BD2 mischt $W(22{,}5^\circ)=H$ die beiden auf derselben Achse liegenden Polarisationen. Da $HX=ZH$, ist der physische Ausgang $Z U_\phi$ bis auf den globalen Faktor. Der feste Rahmen $Z$ gilt für alle Eingänge. Ein separater Analysator aus $Q(q)$, dann $W(h)$, dann Polarisationsstrahlteiler misst die folgenden Achsen. DET-0 entspricht dem kalibrierten Transmissionsport mit Eigenwert +1, DET-1 dem Reflexionsport mit −1.

| Logische Achse | Physische Achse | $q$ | $h$ |
|---|---|---:|---:|
| Z | Z | 0° | 0° |
| Y | −Y | −45° | 0° |
| X | −X | −45° | −22,5° |

Die Achsen benötigen getrennte Einstellungen nach der unveränderten Prüfeinheit. Bei 90° erhält man für Plus $\langle Y\rangle=-1$, folglich ist DET-0 im idealen Y-Versuch dunkel. Die Sollwerte sind keine Gerätebefehle. Die getrennte Kalibrierung von Portzuordnung, optischer Achse, Drehsinn und Phasenvorzeichen ist notwendig. Eine gemeinsame komplexe Konjugation der Platten ist in einer Kette mit reellem Eingang und reellen Detektorprojektoren unsichtbar.

## Fehler, Seitenlicht und Kohärenz

Schreibe die gemeinsame Plattenfolge als $T=\left(\begin{smallmatrix}a&b\\c&f\end{smallmatrix}\right)$. Die drei Orte hinter BD2 haben die Übertragungen

$$
K_0=f|V\rangle\langle V|,\qquad K_d=\begin{pmatrix}0&b\\c&0\end{pmatrix},\qquad
K_{2d}=a|H\rangle\langle H|.
$$

Für jede gemeinsame verlustfreie Unitäre gilt $|b|^2=|c|^2=q$. Bei H-Anteil $p$ verteilen sich die Wahrscheinlichkeiten auf $0,d,2d$ wie $(1-q)(1-p), q, (1-q)p$. Nur bei $q>0$ ist die konditionierte Auslese definiert. Ihre wirksame Phase ist $\arg(b/c)$ plus verbleibende Laufphasen. Bei unterschiedlichen Plattenwirkungen in den zwei Strahlen, Streuung oder Verlust ist die gleiche Übergangswahrscheinlichkeit gesondert nachzuweisen.

- Bei fehlerhafter Retardanz $\delta$ der mittleren Platte und korrekten Viertelwellenplatten ist $T_\delta=i(1+e^{i\delta})I/2+(1-e^{i\delta})T/2$. **Die Mittelausbeute $\sin^2(\delta/2)$ kann stark sinken, während die bedingte Kurve exakt stimmt.** Eine Winkelabweichung $\epsilon$ der idealen mittleren Platte verschiebt dagegen die Phase um $4\epsilon$ ohne Seitenlicht. Für die vierteilige Alternative mit fehlerhafter Tauschplatte $J_\delta(\theta_s)$ gilt $q=\sin^2(2\theta_s)\sin^2(\delta/2)$.
- Erfasst ein Detektor alle drei Orte ohne räumliche Auflösung als orthogonale Moden mit gleichem Wirkungsgrad, ergeben die Seitenanteile bei Plus zusammen einen gemischten Zusatz. Der Kontrast sinkt bei der fehlerhaften Tauschplatte auf $q$. Werden die Orte kohärent in eine einzige Faser eingekoppelt, muss die komplexe Kopplung berücksichtigt werden. Dann ist diese Summenregel unzulässig.
- Nach dem Zusammenführen dürfen keine unkontrollierten räumlichen, spektralen oder zeitlichen Restmerkmale die Alternativen markieren. Bei normierten Begleitmoden und $\gamma=\langle m_0|m_1\rangle$ gilt im balancierten Fall für Plus $\langle Z\rangle=\operatorname{Re}(\gamma e^{i\phi})$ und $\langle Y\rangle=-\operatorname{Im}(\gamma e^{i\phi})$. Die beabsichtigte H/V-Kodierung selbst darf nicht als Restmarkierung in $\gamma$ gezählt werden. Für Wegtransmissionen $t_0,t_1$ als Intensitäten multipliziert $2\sqrt{t_0t_1}/(t_0+t_1)$ beide Werte. Der logische X-Wert ist dann $(t_0-t_1)/(t_0+t_1)$.
- Vollständige Dephasierung vor der Hadamard-Mischung löscht bei Plus beide Oszillationen. Vollständige Dephasierung danach erhält die Z-Kurve und löscht Y sowie X. Eine zusätzliche kohärente Phase $+\pi/2$ nach dem Mischer hat auf Plus dieselben Z- und Y-Daten wie Ausgangsdephasierung, aber $\langle X\rangle=\sin\phi$. Ein einzelner flacher Kontrast identifiziert keine Fehlerursache.

## Was die Enddetektoren nicht beweisen

**Räumliche Kontrolle.** Im Idealfall ergibt die Mittelauslese genau dieselbe Matrix wie der Plattenzug ohne beide Versetzer. Auch ein perfekter vollständiger Polarisationstest bestätigt daher keine räumliche Trennung. Ein eigener Prüflauf muss die Positionen und das Übersprechen nach BD1 untersuchen. Bei einzeln durchgelassenem H-Weg $y=d$ bleibt für Plus am Mittelort ideal die Hälfte und logisch $X=+1$. Beim V-Weg $y=0$ bleibt die Hälfte und $X=-1$. In beiden Fällen sind Y und Z null. Seitenlicht, absolute Mittelausbeute und Leerklicks je Partner sind zusätzlich zu erfassen. Vier belegte Zählkanäle enthalten keine weiteren gleichzeitigen Ortsmonitore.

**Mischung.** Die vorab gleichwahrscheinliche Wahl der beiden Eingangs-HWP-Stellungen bei ±22,5° liefert aus reinem H die Mischung $I/2$, ohne die Testphase zu verändern. Für einen beliebigen Eingang vor der Platte gilt $(x,y,z)\mapsto(0,-y,0)$. Bei zirkularem Eingang liefern beide Einstellungen denselben reinen Gegenzustand. Eine lineare Eingangsprüfung und die Gleichgewichtung im zugelassenen Ensemble einschliesslich möglicher Verluste sind unverzichtbar. Die Wahl ist von den Ausgängen unabhängig durchzuführen.

**Prozesskontrolle.** Ein Kanal, der vor der Solloperation in X misst und den jeweiligen Eigenzustand neu präpariert, besteht alle Plus-, Minus- und Mischtests. Ein H- oder V-Eingang über die Eingangs-HWP bei 0° bzw. 45° trennt diesen Fall. Die Sollausgabe ergibt logisch $X=\pm1$, der Gegenkanal jeweils null. Das ist eine gezielte Gegenprobe. Für die vollständige Prozessrekonstruktion fehlen unter anderem unabhängige komplexe Eingänge. Auch die mittleren Intensitäten eines klassischen Wellenexperiments können die Kurven reproduzieren.

## Nachrechnung

**versetzer.py** nutzt Python 3 und die Standardbibliothek. Die Identitäten werden in $\mathbb Q(\zeta_{16})$ mit $\zeta_{16}^8=-1$ exakt verglichen. Der Prüfer verfolgt beide Basiszustände und alle drei Orte, prüft acht Phasen, die drei Messachsen, die Vierplattenfolge und die ideale inverse geometrische Alternative. Die Ausgabe zeigt die fünf registrierten Phasen. In **Versetzer.json** entspricht der ganzzahlige Winkelindex einer Einheit von 11,25 Grad. Die 48 gestörten Folgen und 128 Retardanzfälle sind deterministische Modellkontrollen, keine Messpunkte am Gerät.

~~~
python3 -IBS versetzer.py
python3 -IBS versetzer.py --json
~~~
