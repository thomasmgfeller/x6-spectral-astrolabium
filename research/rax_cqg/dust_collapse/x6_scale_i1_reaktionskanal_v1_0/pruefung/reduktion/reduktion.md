# I1.12 · Was der Stamm nach dem Nachstellen der relativen Enduhr spürt

Man kann die beiden neuen Enden am Stamm vergleichen, ohne ihre Impulse einzeln zu messen. Verlangt man, dass das Aufteilen des Endes die **effektive Wirkung des Stamms bis auf eine feldunabhängige Konstante** erhält, so folgen in der I1.11-Klasse beide ursprünglichen Anschlüsse. Bei unveränderter Randwirkung genügt dafür bereits die Übereinstimmung einer einzigen zweiten Richtungsableitung. Das ist eine mögliche physikalische Forderung an eine andere Darstellung desselben Randes. S1 allein verlangt diese Gleichwertigkeit bei einer Änderung der Ordnung nicht.

## 1. Was festgehalten wird

Wir benutzen die [Endklasse und Koeffizienten aus I1.11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/rand.md). Die beiden unvergleichbaren Enden haben je Gewicht $w/2$, $w=2^{-20}$, Uhren $T+u,T-u$ und beliebige Vorgängerideale $A,B$. Das Einzelende hat Gewicht $w$, Uhr $T$ und Ideal $Z$. Schreibe $a=c(A), b=c(B), z=c(Z)$ für die vollständigen Spalten des Stamms, $m=(a+b)/2$, $d=(a-b)/2$ und $\Delta_i=T-t_i$. Der von den Enden abhängige Teil ist

$$
 I=-\frac w2\left[19+\sum_i m_i(\Delta_i^2+u^2)+2u\sum_i d_i\Delta_i\right]+V(T,u).
$$

Der gemeinsame übrige Stammterm hebt sich beim Vergleich auf. Die Geometrie der jeweiligen festen Ordnung trägt keine Feldableitung bei. Zuerst gilt $V=0$. Später gestatten wir einen beliebigen glatten Geräteterm ohne direkten Zugriff auf die Stammuhren oder -gewichte.

Wir halten $T$, die Ordnung, die Eingaben und alle übrigen Felder fest und variieren virtuell $t_i\mapsto t_i+\epsilon x_i$. Nur $u$ darf sich nachstellen. Dafür fordern wir im Inneren der strikten Ordnung einen differenzierbaren Zweig mit $I_u=\Pi_A-\Pi_B+V_u=0$. Diese Relativbedingung ergänzt den offenen Rand. Für die mittlere Uhr stellen wir keine zusätzliche Stationaritätsgleichung auf. Der Versuch findet vor der erneuten Lösung des Stamms statt.

Mit $G=\sum_i(a_i+b_i)$ über **alle** Stammorte, $\kappa=I_{uu}=-wG/2+V_{uu}$ und $I_{\rm eff}(\epsilon)=I(\epsilon,u(\epsilon))$ folgt bei $\kappa\ne0$

$$
 I_{\epsilon u}=\frac w2(a-b)\cdot x,\qquad
 I_{\rm eff}''=I_{\epsilon\epsilon}-I_{\epsilon u}^2/\kappa,\qquad
 K(x)=-I_{\rm eff}''/w=m\cdot x^2+\frac{w}{4\kappa}((a-b)\cdot x)^2 .
$$

Hier bezeichnet $x^2$ die komponentenweisen Quadrate. Die zweite Gleichung folgt durch Ableiten von $I_u=0$ und $I_{\rm eff}'=I_\epsilon$. Für das Einzelende gilt $K_Z(x)=z\cdot x^2$. Wir verwenden

$$
 q_x=(a+b-2z)\cdot x^2,\qquad s_x=((a-b)\cdot x)^2,\qquad
 2(K(x)-K_Z(x))=q_x+\lambda s_x,\quad \lambda=\frac w{2\kappa}.
$$

Bei $\kappa=0$ erzwingt die differenzierte Relativbedingung $s_x=0$, und die doppelte Differenz ist $q_x$. Ein Sprung zwischen Zweigen wäre durch diese Argumentation nicht gedeckt.

## 2. Ohne Geräteterm genügt eine Krümmung

Wähle $v=6e_4+e_{11}+2e_{18}+2e_{21}$, wobei $e_i$ die einzelne Uhr i anregt. Für $G\ne0$ hat die doppelte Differenz den Wert $q_v-s_v/G$. Für $G=0$ werden alle Fälle mit $s_v=0$ mitgeprüft, selbst wenn schon am Ausgangspunkt gar kein stationäres $u$ existiert. Die Richtung wurde anhand der Modellordnungen gewählt.

| Stamm | Ungeordnete Paare | $G=0$ | Davon $s_v=0$ | $K_Z(v)$ | Kleinster positiver Abstand in $K(v)$ |
|---|---:|---:|---:|---:|---:|
| N25 | 102 378 | 1 122 | 135 | −360 | $7/16$ |
| N26 | 119 316 | 1 319 | 137 | 65 | $2/25$ |

Der einzige Treffer ist jeweils $(Z,Z)$. Die Abstände sind exakte kombinatorische Grenzen. Eine zertifizierte Abweichung einschliesslich Gesamtfehler strikt unter der Grenze genügt. Für $A=B=Z$ liefert $I_u=-w(\sum_i z_i)u=0$ wegen $\sum_i z_i=-27$ bzw. $-4$ genau $u=0$. Damit realisiert das geteilte Einzelende die Bedingung auf sämtlichen Eingaben. Umgekehrt gibt es auf höchstens drei gemeinsamen Achsen stets eine fremde Spalte mit identischen Einträgen [gemäss I1.11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/vier.py). Zwei Kopien derselben Spalte und $u=0$ bestehen dann jede solche Krümmungsprobe. Vier gemeinsame Uhren sind in diesem kombinatorischen Sinn minimal.

## 3. Unbekannter Geräteterm

Wir ergänzen $h=e_4+e_6+e_{11}+e_{13}$ und vergleichen am selben Arbeitspunkt bei unverändertem Gerät. Insbesondere ist $\kappa$ für beide Richtungen gleich. Setze $q=q_v,s=s_v,r=q_h,t=s_h$ und $E=\max(|K(v)-K_Z(v)|,|K(h)-K_Z(h)|)$.

Für $\kappa>0$ erzwingt bereits die Übereinstimmung dieser zwei Krümmungen $A=B=Z$. Positive Krümmung in der relativen Uhr ist hier eine mechanische Zusatzannahme, keine allgemeine Stabilitätsaussage über die S1-Wirkung.

| Stamm | $K_Z(h)$ | Untergrenze für $E$ fremder Paare bei $\kappa>0$ | Ohne Vorzeichen nach Ausschluss des Zusatzes 18 |
|---|---:|---:|---:|
| N25 | −18 | $2$ | $1573/24085$ |
| N26 | −6 | $11/185$ | $327/9157$ |

**Rechnung.** Das Infimum von $2E$ über alle reellen $\lambda$ ist $D=|qt-rs|/(s+t)$ für $s+t>0$, andernfalls $\max(|q|,|r|)$. Die Dreiecksungleichung liefert die Schranke, $\lambda=-(q+r)/(s+t)$ erreicht sie im ersten Fall. Auf der positiven Halbachse ist das Infimum $\max(D,0,f(q,s),f(r,t))$, mit $f(q,s)=q$ für $s>0$, sonst $|q|$. Denn die zwei durch $|q+\lambda s|\le b$ und $|r+\lambda t|\le b$ gegebenen Intervalle schneiden sich ab $b=D$. Beide erreichen die abgeschlossene positive Halbachse genau unter den zusätzlichen Schranken. Bei einem Infimum am Rand muss $\lambda=0$ physikalisch nicht realisierbar sein.

**Ohne Vorzeichen.** Genau ein fremdes Paar pro Stamm bleibt bei $E=0$, nämlich $Z$ und $B=Z\cup\{18\}$ bei $\lambda=-1$. Die Fälle mit $\kappa=0$ und differenzierbarer Fortsetzung verlangen $s=t=0$ und ergeben keinen zusätzlichen Treffer. Für das fremde Paar stimmt die erste Ableitung am Ort 18 nicht. Wegen $I_u=0$ gilt

$$
 \partial_{t_{18}} I_{\rm eff}=\frac w2(t_B-t_{18})>0,
 \qquad \partial_{t_{18}}I_Z=0.
$$

Hier ist 18 direkter Vorgänger von B, und die strikte Ordnung liefert die Ungleichung. Bei endlichen Fehlern braucht man dafür eine gesonderte Untergrenze der Zeitlücke. In N26 unterscheiden sich die ganzen Spalten nur an 18. Bei $\lambda=-1$ kann dort sogar die gesamte Hesse-Matrix den Unterschied verdecken. Dieser Befund zur Kopplung behauptet keine vollständige stationäre Lösung für das fremde Paar.

**Folgerung.** Die Gleichheit der effektiven Wirkung bis auf eine Konstante in einer Umgebung erzwingt alle drei benötigten Ableitungen. Es genügt, die Gleichheit bei festem T zu fordern. Bei $A=B=Z$ entkoppelt die Relativuhr vom Stamm. Die beiden Endbeiträge zur Stammgleichung bei i summieren sich zu $w z_i(T-t_i)$. Das Mittel T liegt strikt nach allen Vorgängern. Damit gilt bei exakter Stationarität des Stamms wieder das Einzelproblem mit seiner Eindeutigkeit. Insbesondere sind $t_3=t_3^*$ und $w_{19}=w_{19}^*$. Bei den virtuellen Änderungen antwortet jeder Endimpuls mit der Hälfte der ursprünglichen Antwort, sofern das Gerät die relative Uhr unabhängig vom Stamm wählt. Das folgt auf jedem regulären Zweig aus $I_{\epsilon u}=0$. Auf einem entarteten Zweig kann die Auswahl zwischen gleichwertigen relativen Uhren eine zusätzliche Vorschrift erfordern. Für beliebige Geräte ist die Existenz eines zulässigen Zweigs nicht garantiert.

## 4. Grenzen und Gegenproben

**Eine Krümmung trotz positiver Steifigkeit.** Betrachte einen festen [stationär zulässigen D3-Punkt aus I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/uhr.md) in L oder B mit $u=0$, $A=Z$ und Eltern von B gleich 11, 23, 24. Die Uhr 3 weicht um über $3{,}83\cdot10^{-11}$ von der Referenz ab. Stelle einmalig die Konstante $p$ auf den Wert von $I_u$ ohne Gerät an diesem Punkt ein. Mit $V=-pu+(7w/4)u^2$ gilt nun $I_u=0$. Die Stammgleichungen bleiben dort erhalten, $G=-1$ ergibt $\kappa=4w>0$. Dennoch gilt $K(v)=-79+48^2/16=65$. Die zweite Probe erkennt das fremde Paar. Das Beispiel benutzt eine für einen Punkt eingestellte Vorspannung. Es widerlegt die Folgerung aus Relativstationarität und der ersten Krümmung allein für diese Geräteklasse.

**Warum zwei Richtungen auf diesen sechs Achsen?** Für $U=(4,6,11,13,18,21)$ liefern in N26 die Elternmengen $(13),(13,21),(23),(12,13,23),(13,23,24)$ die folgenden fünf Differenzen $d'=z-a$ auf U.

$$
 \begin{pmatrix}
 9&1&1&0&0&16\\
 9&1&1&0&0&15\\
 9&1&1&1&0&25\\
 0&0&10&0&0&25\\
 8&0&1&0&0&0
 \end{pmatrix}.
$$

Ist eine Zeile nicht orthogonal zur getesteten Richtung x, so tarnt $\lambda=(d'\cdot x^2)/(d'\cdot x)^2>0$ das Paar $(A,Z)$. Sind alle orthogonal, erzwingen die ersten zwei Zeilen $x_{21}=0$, dann die dritte $x_{13}=0$, die vierte $x_{11}=0$, die fünfte $x_4=0$ und die erste $x_6=0$. Die verbliebene Achse 18 sieht bei allen fünf Paaren keinen Unterschied.

**Warum sechs Achsen?** Auf den zwölf gemeinsamen I1.11-Achsen $4,5,6,7,11,12,13,14,16,18,21,23$ seien für ein fremdes Paar alle Stellen mit $a_i=b_i=z_i$ neutral. Zusätzlich kann jede einzelne Stelle j mit $a_j\ne b_j$ und $a_j+b_j<2z_j$ unsichtbar gemacht werden. Wähle $\lambda=(2z_j-a_j-b_j)/(a_j-b_j)^2$. Auf dem gemeinsamen Träger aus den neutralen Achsen und j verschwindet die gesamte Differenz der Hesse-Matrizen. Alle 1 586 gemeinsamen Teilmengen mit höchstens fünf Uhren liegen in einem solchen Träger mindestens eines Stamms oder sind bereits ganz neutral. Damit genügen auch beliebig viele Krümmungsproben auf einer solchen gemeinsamen Teilmenge nicht. Beide Minimalitätsaussagen gelten vor einer Auswahl stationär realisierbarer Paare und bei unbekannter positiver Steifigkeit.

[reduktion.py](reduktion.py) prüft mit der Standardbibliothek beide Stämme, alle Ideale mit Wiederholung, sämtliche Schranken, die D3-Koeffizienten und die unteren Grenzen des Probenumfangs. Aufruf im Ordner mit `python3 -IBS reduktion.py`. Die stationäre Existenz des D3-Punkts und die Eindeutigkeit des Einzelproblems werden aus den angegebenen Vorarbeiten übernommen.
