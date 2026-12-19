# Autonome Übernahme in endlicher Zeit

Die folgende Zusatzmechanik leistet einen einmaligen Übergang. Sie benötigt einen vorbereiteten Energievorrat und eine bewegte Schaltkoordinate. Beide sind für alle zugelassenen Eingänge gleich. Der Lastparameter wird beim Eintritt gewählt und bleibt während des Übergangs konstant. Die Konstruktion bestimmt seine Wahl nicht.

## Voraussetzungen und Vorzeichen

Sei $F(t)=F_z(t)$ mit einer zulässigen einfachen Zielwurzel $F=0$, $\partial_{t_z}F\ne0$. Die alten Uhren und die Zielwurzel bleiben während des mechanischen Laufs konstant. Zur Prüfung der Reaktionen werden **alle** Uhren vor Einsetzen der Wurzel unabhängig variiert. Für $0<\eta<1$ sei $n=n(t,\eta)$ ein glattes Einheitsvektorfeld im Bereich der zugelassenen Eingänge. Die Dimension ist beliebig und fest. Ein auf $F=0$ allein vorgegebener Vektor genügt für die partiellen Ableitungen nicht.

Wir benutzen $A=-2\Delta I$ als dimensionsloses Potential des Zusatzgeräts. Diese Zuordnung ist eine Modellannahme. Die zusätzliche mechanische Laufvariable $\tau$ hat keine hieraus ableitbare Umrechnung in eine X6-Uhr. Ein Punkt bezeichnet $d/d\tau$, ein Strich $d/ds$ für die Schaltkoordinate $s$. Wähle $\kappa,R,M_s>0$, $m=\kappa/64$ und

$$
H=\left(R-\frac{\eta F}{\kappa R}\right)n,\qquad
A=wF+\kappa\big(\|\chi(s)H-u\|^2+\|u\|^2\big)+U(s).
$$

Der mechanische Lagrange-Ausdruck ist $M_s\dot s^2/2+m\|\dot u\|^2/2-A$. Das Gewicht $w$ bleibt algebraisch frei. Die stationären Zusatzgleichungen sind $\partial_w A=0$, $\partial_{t_z} A=0$ sowie verschwindende Zusatzreaktionen an allen vorgeschriebenen alten Uhren. Diese Gleichungen werden zu jedem Zeitpunkt geprüft. Die alten Felder erhalten keine neuen kinetischen Terme.

## Profil und Energievorrat

Auf $0\le s\le1$ setze

$$
g=s^4(35-84s+70s^2-20s^3),\qquad
\chi=g+g''/256,\qquad b=2\chi-g.
$$

Links werden $g,\chi,b$ konstant durch null fortgesetzt, rechts durch eins. Dabei ist $g$ dreimal stetig differenzierbar. Die ersten Ableitungen von $\chi,b$ sind stetig und lokal Lipschitz. Definiere

$$
e=(\chi-g/2)^2+g^2/4+(g')^2/512,\qquad U=\kappa R^2(1/2-e).
$$

Mit $x=s(1-s)$ gilt

$$
g'=140x^3,\quad g'''=840x(1-5x),\qquad
\chi'=\frac{140x}{256}(256x^2-30x+6),\quad
b'=\frac{140x}{256}(256x^2-60x+12).
$$

Die Klammern sind strikt positiv. Ihre Diskriminanten sind $-5244$ und $-8688$. Damit steigen $\chi,b$ im Inneren strikt von null auf eins. Durch Differenzieren und $g''/256=\chi-g$ folgt $e'=b\chi'$. Wegen $e(0)=0$, $e(1)=1/2$ ist $U$ stets nichtnegativ. Der Vorrat fällt von $\kappa R^2/2$ auf null.

## Beweis der Bahn

Starte bei $s=0$, $\dot s=1$, $u=\dot u=0$. Dann gilt für $\tau\ge0$

$$
s=\tau,\qquad u=\tfrac12 Rg(s)n,\qquad w=\eta\chi(s)b(s).
$$

Zur Prüfung liefert die Gewichtsvariation $F=0$. Auf dieser Fläche ist $H=Rn$. Mit $y=u-Rgn/2$ lauten die beiden mechanischen Gleichungen

$$
m\ddot u+4\kappa u=2\kappa R\chi n,\qquad
M_s\ddot s=2\kappa R\chi' n\cdot y .
$$

Die erste Gleichung folgt auf der behaupteten Bahn aus $g''=256(\chi-g)$. In der zweiten kompensiert $-U'$ die Federreaktion auf die Schaltkoordinate exakt. Keine Kraft muss $\dot s=1$ von aussen durchsetzen. Bei festen Uhrdaten gewährleistet das lokal Lipschitz-stetige mechanische System Eindeutigkeit für diese Anfangsdaten.

Unter Verwendung von $n\cdot d_t n=0$ ergibt die **partielle** Variation bei fixierten $w,u,s,\eta$, ausgewertet bei $F=0$,

$$
d_t A=\left(w-\eta\chi b+\frac{2\eta\chi}{R}n\cdot y\right)d_tF
-2\kappa R\chi\, y\cdot d_tn .
$$

Bei $y=0$ erzwingt die Zielgleichung das angegebene $w$. Damit verschwinden alle zusätzlichen Zeitreaktionen, auch an offenen Rändern. Der Lastparameter $\eta$ ist der Endwert des Gewichts. Für $0<s<1$ gilt $0<w<\eta$, für $s\ge1$ gilt $w=\eta$. Der Punkt $s=0$ mit $w=0$ ist die Eintrittsgrenze. Wer dort bereits ein strikt positives Gewicht oder während der ganzen Übernahme $w=\eta$ fordert, erhält mit dieser Konstruktion keine Lösung.

## Arbeit, Energie und Übernahme

Am Eintritt hängen Potential und mechanische Anfangsdaten nicht von $\eta$ ab, da $\chi=0$. Die ideale Wahl des Parameters dort ändert die Energie um null. Wie seine Information zum Gerät gelangt, bleibt eine separate Frage. Der Anbau des neuen Ortes setzt die richtige Zielwurzel voraus. Eine Quelle der Präparationsenergie wird nicht modelliert.

Auf der exakten Bahn beträgt die Summe aus Bewegungsenergie von $u$ und Federenergie $\kappa R^2e$. Deshalb gilt

$$
E=\tfrac12 M_s\dot s^2+\tfrac12 m\|\dot u\|^2+A
=\tfrac12 M_s+\kappa R^2/2 .
$$

Es bleibt kein offener Arbeitsterm. Die kinetische Energie des Schalters bleibt erhalten, $wF=0$, und die Uhren bewegen sich nicht. Nach $\tau=1$ läuft der Schalter frei auf einer unbeschränkten Koordinate weiter. Die Federn halten $u=Rn/2$ mit $\dot u=0$. Der gesamte Vorrat $U(0)$ steckt jetzt in den Federn. Der Rückweg, die Wiederverwendung und ein endlicher Anschlag des Schalters sind damit nicht gelöst.

## Welche Stabilität folgt?

Bei konstanten Uhrdaten folgt

$$
\ddot y+256y=-\tfrac12 Rn\big[g''(\dot s^2-1)+g'\ddot s\big].
$$

Für nahe mechanische Anfangsdaten bleibt die Lösung auf dem festen Laufintervall $[0,2]$ nahe an der Referenzbahn. Das folgt aus der stetigen Abhängigkeit der mechanischen Gleichungen. Damit passiert $s$ die Eins mit positiver Geschwindigkeit. Anschliessend ist $\dot s$ konstant, und $\|\dot y\|^2+256\|y\|^2$ bleibt erhalten. Die Speicherabweichung bleibt klein, kann aber dauerhaft schwingen. Für die frei laufende Schalterposition selbst gibt es diese Schranke bei geändertem Tempo nicht.

Diese Aussage gilt für das mechanische Teilsystem. Eine transversale Störung kann durch $y\cdot d_tn$ die alten Gleichungen verletzen. Selbst eine kleine positive Anfangsauslenkung parallel zu $n$ kann nahe $s=0$ ein negatives rechnerisches Gewicht erfordern. Exakte Übernahme aller Reaktionen ist daher für die angegebene Präparation bewiesen. Ein robuster Fangbereich unter allen Nebenbedingungen ist offen.

Als eigene dissipative Erweiterung könnte man auf der linken Seite der $u$-Gleichung $\gamma\chi(s-1)\dot u$ mit $\gamma>0$ ergänzen und $\dot Q=\gamma\chi(s-1)\|\dot u\|^2$ als Wärmestrom mitzählen. Dann bleibt $E+Q$ erhalten. Für $s\ge2$ ist die mechanische Restschwingung bei konstanten Uhrdaten exponentiell gedämpft. Die exakte Bahn würde dadurch unverändert bleiben. Eine Verletzung alter Reaktionsgleichungen während des Einschwingens würde diese Erweiterung nicht beseitigen.

Die rationale Gegenrechnung in `rampe.py` prüft die Polynomidentitäten und Endwerte. Die Gleichungen des Vektorfelds und die Reichweite der Stabilitätsaussage werden oben analytisch behandelt.
