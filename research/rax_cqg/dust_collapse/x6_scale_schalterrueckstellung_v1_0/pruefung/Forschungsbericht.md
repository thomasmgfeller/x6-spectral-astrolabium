# Kann der Träger den Schalter zurückstellen?

**Ja, wenn eine unabhängige Zeitreferenz vorhanden ist.** Der auslaufende Träger kann den alten Schalterstand und das alte Tempo aufnehmen. Der Schalter läuft anschliessend in der richtigen Phase mit Solltempo weiter. Die Kopplung wird durch die Bewegung selbst ausgelöst.

In der [Vorstudie #592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/592) konnte bereits beim dritten Einsatz die Freigabe zu früh enden. Nun erhält derselbe Träger nach der Übergabe einen zweiten räumlichen Kontakt. Eine einmal richtig gestellte Archivuhr kann dabei als gemeinsame Referenz für eine beliebige vorab festgelegte Zahl von Trägern dienen.

## Was dafür nötig ist

| Verfügbare Vorbereitung | Ergebnis im Modell |
|:--|:--|
| Alle zugänglichen Zeiten gemeinsam unbekannt | Exakte absolute Rückstellung ausgeschlossen. Eine gemeinsame Zeitverschiebung bleibt unbeobachtbar. |
| Alter Arbeitszeiger im Auslauf | Einmal ausreichend, falls er vorher exakt lief und unbelastet blieb. |
| Frische laufende Referenz | Ihre Phase und ihr Tempo werden übernommen. Kleine Fehler bleiben unter angegebenen Grenzen beherrschbar. |
| Archivuhr und ruhende Reserve | Bei idealer Vorbereitung gelingt jede Rückstellung. Pro Einsatz sind eine neue Achse und zwei Energieeinheiten erforderlich. |

> Der zyklische Tausch dämpft einen kleinen Gangfehler der Archivuhr auf höchstens 10,8 Prozent seines alten Betrags. Eine gemeinsame Phasenverschiebung bleibt erhalten. Fehler der neuen Reserve können die Freigabe erneut gefährden.

Die zusätzlichen Kräfte bleiben endlich. Im gesamten Versuchsaufbau genügt weiterhin die aus #592 übernommene Grenze von 42’523 normierten Einheiten je geprüfter Kraftkomponente. Die Rückstellung betrifft den Schalter. Ein bereits entstandener Fehler des örtlichen Arbeitszeigers bleibt bestehen.

**Interne Modellprüfung · P3 bleibt auf HOLD.** Eine Herleitung aus der X6-Ordnung, ein physischer Aufbau und eine unabhängige Replikation stehen aus.

# Der freie Abschnitt nach der Übergabe

Wir verwenden den Arbeitsblock W an Adresse 18 und die Mechanik aus [#588](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/588) bis [#592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/592). Für die festen Bezugstermine $t=9,14,\ldots$ gelten die mechanische Zeit $T=\tau-t$ und die Schalterstellung $u=s-t$. Die Phase ist eine reelle Lage. Rückstellung bedeutet anschliessend $u=T$ und $\dot u=1$. Der Punkt bezeichnet die Ableitung nach $\tau$.

## Die unbekannten Eingänge

Der einlaufende Träger hat Flugbahn $z=cT-1/8+\varepsilon$ und Zeigerbahn $4+\delta+vT$. Jede Grösse darf im angegebenen Bereich unabhängig variieren.

| Variante | Flugtempo $c$ | Ortsfehler | Phasenfehler | Zeigertempo $v$ |
|:--|:--|:--|:--|:--|
| R+ | $7/8$ bis $9/8$ | $\pm1/16$ | $\pm1/32$ | $-5/4$ bis $5/4$ |
| L | $31/32$ bis $33/32$ | $\pm1/64$ | $\pm1/64$ | $127/128$ bis $129/128$ |

Bei $T=-3/4$ seien $u=T+\sigma$, $\dot u=1+\alpha$, Zusatzlage $b=29/8+\rho$ und Zusatztempo $\beta$. Die vier anfänglichen Fehler und die beiden Fehler jeder neuen Zusatzachse $b$ haben Betrag höchstens $e=1/16\,384$. Die neue Reserveachse $a$ ist von dieser Achse verschieden. Die beiden Körperachsen $a,b$ und der Schalter haben jeweils Masse 4.

## Welche Zustände der Träger vorfindet

Der Anlauf von #592 liefert nach seiner Rampe die freie Schalterbahn $U=\phi+(1+p)T$. Nach der Hauptübergabe läuft der örtliche Zeiger auf $4+d+(1+q)T$. Der auslaufende Träger enthält den früheren W-Zustand und die frühere Zeigerbewegung. Für seinen Flug gilt

$$
z=wT-1/8+\eta,\qquad 7/8\leq w\leq9/8,\qquad -0{,}071\leq\eta\leq1/16.
$$

In R+ ist $(w,\eta)=(c,\varepsilon)$. In L gilt $w=\sqrt{c^2-1/8}$ mit dem korrigierten Ortsabschnitt aus #591. Nach dem Schreiben bei $u=1$ ist der Schalter wieder frei. Eine Korrektur in diesem Abschnitt nützt dem nächsten Einsatz. Sie kann die frühere Kopie nicht nachträglich ändern.

# Was ohne Zeitreferenz unmöglich ist

Die Mechanik soll ihre Kopplung aus dem jeweiligen Zustand bestimmen. Eine gemessene Sollzeit, ein von aussen programmierter Korrekturimpuls oder eine vorgegebene Schalterbahn würden die Frage verändern.

## Zwei ununterscheidbare Abläufe

Betrachte einen autonomen Fluss mit eindeutigen Lösungen. Die zugelassene Eingangsfamilie enthalte mit einem Ablauf $X(T)$ auch den zeitverschobenen Ablauf $X(T+\Delta)$ für ein kleines $\Delta\ne0$. Das gilt für offene freie Einlaufdaten, wenn alle beteiligten laufenden Zeiger und der Flug gemeinsam verschoben werden dürfen und ruhende Hilfsachsen unverändert bleiben.

Beide Abläufe durchlaufen auf derselben räumlichen Fläche denselben Zustand zu verschiedenen Zeiten. Ein Beispiel ist ein Flug mit $w=1$, $\eta=0$ und $U=T$. Verschiebt man beide Geraden um $\Delta=1/262\,144$, erreicht der Träger $z=19/8$ bei $T=5/2-\Delta$ anstelle von $5/2$. Der ursprüngliche freie Schalter zeigt beim Durchgang in beiden Fällen $5/2$.

Wäre der erste Schalter nach dem Kontakt auf $u=T$ zurückgestellt, dann müsste aus derselben autonomen Bewegung für den zweiten $u=T+\Delta$ folgen. Für beide $u=T$ zu fordern, ist widersprüchlich.

> Schon ein beliebig kleiner gemeinsamer Zeitversatz verhindert die eindeutige absolute Rückstellung. Das Argument allein schliesst eine Korrektur des Tempos oder einen relativen Gleichlauf nicht aus.

## Wann das Argument nicht greift

Eine vorher geeichte Archivuhr oder ein fest vorbereiteter, zeittragender Einlauf bricht die Voraussetzung der gemeinsamen Verschiebbarkeit. Auch ein auswertbarer, zeitlich geeichter Lastpuls könnte Zeitinformation liefern. Im Versuch beginnen die neuen Pulse erst nach dem Rückstellkontakt. Der Ausschluss betrifft Familien ohne zugängliche Zeitmarke und gilt unabhängig von der zulässigen Kraft.

Eine zweite, davon unabhängige Grenze ergibt sich aus dem Platz für die früheren Zustände. Sie wird in Abschnitt 12 hergeleitet.

# Zwei Achsen tauschen ihren Lauf

Eine zusätzliche Achse auf dem auslaufenden Träger liefert vor dem Kontakt die freie Bahn $A=\chi+(1+r)T$. Beide Achsen haben Masse 4. Die Flugmasse ist eins. Die räumliche Kopplung beginnt bei $z=5/4$ und endet bei $9/4$. Setze $j=g(z-5/4)$ mit

$$
g(x)=35x^4-84x^5+70x^6-20x^7
$$

für $0\leq x\leq1$, links null und rechts eins. Für die festen Messachsen gilt

$$
X=\binom{u-2}{a-2}=M Y,\qquad
Y=\binom{U-2}{A-2},\qquad
M=\begin{pmatrix}1-j&j\\-j&1-j\end{pmatrix}.
$$

Der Schalter interpoliert zwischen den laufenden Bahnen. Die Reserveachse wechselt die Richtung. Wegen $D=\det M=(1-j)^2+j^2\geq1/2$ bleibt der Übergang überall invertierbar.

## Ein zeitunabhängiges Bewegungsgesetz

Striche bezeichnen Ableitungen nach $z$. Mit $Y=M^{-1}X$ lautet der Kontaktterm einschliesslich der drei einmal gezählten freien Achsen

$$
L_2=\dot z^2/2+2\left\|M^{-1}\big(\dot X-\dot z M'Y\big)\right\|^2 .
$$

Die Geschwindigkeitsabbildung ist invertierbar. In den Koordinaten $Y,z$ wird die Wirkung frei. Der Ort löst den Tausch aus, ohne die Werte von $\phi,p,w$ abzufragen. Vor und nach dem räumlichen Kontakt gilt in den Messachsen die freie Kinetik. Am Ende folgt exakt

$$
u=A,\quad P_u=4(1+r),\qquad a=4-U,\quad P_a=-4(1+p).
$$

Damit übernimmt der Schalter auch jeden Fehler der Referenz.

## Ein Sonderfall ohne neue Achse

Bei einem alten unbelasteten W-Zeiger $9+T$ trägt der Träger nach der Hauptübergabe $V_R=-9-T$. Dann kann man $a=-V_R-9$ verwenden. Das ergibt zunächst $A=T$. Beim nächsten unbelasteten Einsatz liefert die vorherige Kopie aber $A=T+d+5q+qT$. Die ursprüngliche Genauigkeit ist damit im Allgemeinen verloren. Diese Nutzung ersetzt eine frühere Spurkomponente und zählt weder deren Paar noch deren Energie zweimal.

# Die Archivuhr lädt eine ruhende Reserve

Nach der Archivübergabe in #588 läuft der freie Archivzeiger im Idealfall auf $R_A=\tau-1$. Über den festen Bezug des jeweiligen Trägers wird daraus $H=R_A-(t-1)=T$. Dazu braucht es einen zusätzlichen mechanischen Anschluss an die vorhandene Uhr. Die Konstante $t-1$ gehört zur vorab festgelegten Anordnung. Die aktuelle Zeit $\tau$ tritt im Kopplungsgesetz nirgends auf.

## Die Anlaufenergie kommt vom Träger

Die Achse $a$ kommt bei $7/8$ in Ruhe an. Sie bringt zwei Einheiten potentielle Energie mit. Wir setzen $v_H=H-5/4$ und $b_H=a+11/4$ in die Anlauframpe von #592 ein. Für $x=4v_H+2$ im Einheitsintervall gilt

$$
f=x^5(126-420x+540x^2-315x^3+70x^4),\quad
B'=f,\quad B(-1/2)=29/8.
$$

Hier bezeichnen Striche Ableitungen nach $v_H$. Mit $D_b=b_H-B$ ist das Potential innerhalb der Rampe

$$
V=2(1-f^2)-4f'D_b+\frac{2(f')^2}{1-f^2}D_b^2.
$$

Vorher ist $V=2$, danach $V=0$. Der quadratische Koeffizient setzt sich rechts mit null fort. Die Ortsmaske und das Gesamtpotential der neuen Stufe sind

$$
\mu=g(32z-13)-g(16z-18),\quad
V_a=\mu V+2(1-\mu)[1-g(4z-2)].
$$

## Warum der Gang der Uhr erhalten bleibt

Auf der vorbereiteten Bahn $a=B-11/4$ gilt $\dot a=f$. Bei festem $a$ ist $\partial_H V=0$, während $-\partial_a V=4f'$. Die Archivuhr erfährt dort keine Gegenkraft. Ihre eigene Energie 2 bleibt erhalten. Für die geladene Achse ist $2f^2+2(1-f^2)=2$. Am Ende läuft sie auf $A=H=T$.

Bei $H=T+\Delta$ und gleichem Tempo entsteht dagegen $A=T+\Delta$. Auch eine genaue Reserve beseitigt den ursprünglichen Zeitversatz nicht.

# Der zyklische Tausch

Würde man jetzt nur Schalter und Reserve tauschen, bliebe jede Rückwirkung des Ladevorgangs auf der Archivuhr. Im folgenden Versuch werden alle drei gleich schweren Achsen beteiligt. Der Schalter erhält den bisherigen Archivlauf, das Archiv den Lauf der geladenen Reserve und der Träger den bisherigen Schalterlauf.

## Drei gleichzeitig laufende Achsen

Bezeichne mit $Y=(U,H,A)^\mathsf T$ die freien Bahnen nach dem Laden, mit $X=(u,h,a)^\mathsf T$ die festen Messachsen. Der Buchstabe $h$ steht für die relative Lage der physischen Archivuhr. Mit der zyklischen Vertauschung $P(U,H,A)=(H,A,U)$ setzen wir

$$
N=(1-j)I+jP,\qquad X=NY,\qquad
\det N=1-3j(1-j)\geq1/4 .
$$

Die inverse Matrix ist $[(1-j)^2I-j(1-j)P+j^2P^2]/\det N$. Das Bewegungsgesetz entsteht wie beim Zweiertausch durch die Kinetik

$$
L_3=\dot z^2/2+2\left\|N^{-1}\big(\dot X-\dot z N'Y\big)\right\|^2 .
$$

Der Ortsparameter $j$ bleibt derselbe. Die Anfangs- und Endmatrizen sind orthogonal. Im Innern ist die Kinetik positiv definit. Die kanonischen Impulse folgen aus der vollständigen Geschwindigkeitsableitung.

$$
P_X=4N^{-\mathsf T}\dot Y,\qquad P_z=w-P_X^\mathsf T N'Y .
$$

Damit gilt $P_X^\mathsf T dX+P_z\,dz=4\dot Y^\mathsf T dY+w\,dz$. Die Abbildung erhält die kanonische Zweiform. Am Ausgang sind die Geschwindigkeiten ebenso zyklisch vertauscht wie die Lagen.

## Exakte Wiederholung unter idealer Vorbereitung

Für $H=A=T$ ergibt sich $(u,h,a)=(T,T,U)$. Wenn der nächste Träger eintrifft, läuft die Archivuhr weiterhin korrekt. Weil die Achsen auf der gemeinsamen Sollbahn übereinstimmen, bleibt sie während des idealen Tauschs unverändert, sofern auch $U=T$ gilt. Bei fehlerhaftem $U$ nimmt der Auslauf dessen beide Werte auf.

Für Schalter und Archiv auf der jeweiligen Sollbahn ist nach jeder Übergabe dieselbe Ausgangslage für den nächsten Anlauf erreicht. Die Gleichungen gelten für jede vorab festgelegte endliche Zahl von Trägern. Die benötigten Reserven wachsen mit dieser Zahl.

# Warum der Gangfehler abnimmt

Der folgende Nachweis betrifft den zyklischen Kontakt mit exakt ruhender Reserve bei Lage $7/8$. Die Archivuhr darf vor dem Laden selbst fehlerhaft sein. Bei $T=1/2$ seien ihr Standfehler $s_H$ und ihr Tempofehler $\gamma$. Setze $e=1/16\,384$ und

$$
|s_H|+5|\gamma|\leq e.
$$

In der verschobenen Zeit $T'=T-5/4$ hat die Archivuhr nach dem Laden die freie Bahn $H=5/4+\phi_H+(1+p_H)T'$. Die Reserve hat $A=5/4+d_H+(1+q_H)T'$. Die vier Koeffizienten liefert die Rampe aus #592 mit Eingängen $(s_H,\gamma,0,0)$.

## Nichtlineare Abschätzung

Bei $s_H=0$ begrenzt die Intervallrechnung die Beträge von $\phi_H,p_H,d_H,q_H$ durch das $0{,}774$-, $1{,}102$-, $0{,}703$- bzw. $0{,}108$-Fache von $|\gamma|$. Dazu wird bei $|\gamma|\leq e$ die lineare Lösung samt nichtlinearem Rest auf 4’096 Zellen eingeschlossen.

Die Skalierung gilt bis hinunter zu null. Bei einem kleineren Eingangsfaktor $b=|\gamma|/e$ skaliert der lineare Anteil mit $b$. Der nichtlineare Restantrieb enthält Produkte von mindestens zwei Fehlern, während die positive Nenneruntergrenze gleich bleiben kann. Die mit $b$ skalierten oberen Grenzen bleiben daher auf jeder Zelle gültig.

Verschiebt man $s_H$, ändern sich die beiden Tempi nicht. Die Lageabschnitte ändern sich um $(1+p_H)s_H/(1+\gamma)$ und $(1+q_H)s_H/(1+\gamma)$. Damit gilt

$$
|\phi_H-s_H|\leq0{,}775|\gamma|,\quad |d_H-s_H|\leq0{,}704|\gamma|.
$$

## Der nächste Einsatz

Nach dem zyklischen Tausch sind $s_H'=d_H+17q_H/4$ und $\gamma'=q_H$. Der nächste Schalter startet bei $\sigma'=\phi_H+3p_H$, $\alpha'=p_H$. Also

$$
|s_H'|+5|\gamma'|\leq |s_H|+1{,}71|\gamma|\leq e,\qquad
|\sigma'|\leq |s_H|+4{,}09|\gamma|\leq e.
$$

Auch $|\alpha'|\leq e$. Damit schliesst sich die Induktion. **Der Faktor 0,108 gilt für den Archivgang.** Die Phase kann auf einem von null verschiedenen Wert bleiben. Ein exaktes Ergebnis für beide Schalterwerte verlangt einen exakten Zeitbezug.

# Welche Zeitfenster gesichert sind

Im Versuch mit einer laufenden frischen Referenz seien $|\chi|,|r|\leq1/1\,024$. Nach dem Tausch und der freien Weiterentwicklung bis $T=5-3/4$ gilt

$$
\sigma'=\chi+\tfrac{17}{4}r,\quad\alpha'=r,\quad
|\sigma'|\leq21/4\,096,\quad |\alpha'|\leq1/1\,024.
$$

Jede folgende Referenz darf in diesen Grenzen anders vorbereitet sein. Für die Anlaufachse $b$ gilt unverändert $|\rho|,|\beta|\leq1/16\,384$. Die nach aussen gerundete Intervallrechnung umfasst die dadurch vergrösserte Eingangsmenge und auch die engere aus Abschnitt 7.

| Grösse nach dem Hauptanlauf | Betragsgrenze |
|:--|--:|
| Schalterphase $\phi$ und Gangfehler $p$ | 0,00631 und 0,00208 |
| Zeigerfehler bei Schalterstellung 1 | 0,00434 |
| Schalterfehler bei $T=1/12$ | 0,00648 |
| Schalterfehler bei $T=19/28$ | 0,00772 |

Die Hauptübergabe bleibt vollständig in $1/16\leq u\leq11/16$. Am späten Austritt genügen $0{,}00772<1/112$. Beim Anlauf verschieben sich die Rampentermine um weniger als 0,0058. Die Ortsreserven aus #592 bleiben erhalten.

## Reihenfolge des Auslaufs

Während des Ladens ist die Archivmaske im Bereich $7/16\leq z\leq9/8$ vollständig offen. Für $|H-T|\leq1/64$ auf der Rampe genügt das Zeitintervall $[47/64,65/64]$. An den Maskenrändern stimmen die jeweiligen Potentiale samt ersten Ableitungen überein. Der Ladevorgang darf sich mit der Kopie des Kerns überlappen. Beide nutzen getrennte Achsen und die Ortsableitung des Ladepotentials ist dort null. Die Energie des laufenden Archivzeigers wird im Gerät einmal gezählt.

Der neue Tausch liegt zwischen $T=7/6$ und $2446/875<2{,}796$. Für jeden Termin wird nur die Differenz zur freien Kinetik mit $g(10(u-1))-g(10(u-3))$ gewichtet. Im gesamten Kontakt gilt $1{,}1<u<3$. Verschiedene Termine belegen damit getrennte Schalterbereiche. Der unbelastete Anschluss öffnet bei ruhender Wand $Y=C$ und Federlage null. Die vier Lastpulse wirken erst von $T=3{,}30$ bis $3{,}90$ bei voller Öffnung.

# Wann die Reserve nicht mehr reicht

Wir lassen den langsamsten und spätesten R+-Träger wiederholt ankommen. Es gilt $c=7/8$, $\varepsilon=-1/16$. Die vier ersten Gerätefehler sind $+e$. Jede neue Anlaufachse $b$ wiederholt ihre beiden Fehler $+e$. Am freien Austritt $T=19/28$ ist der Schaltervorlauf $F=\phi+(19/28)p$ ausschlaggebend. Bei $F>1/112$ beginnt die Abschaltung vor der räumlichen Trennung.

<!--DRIFT-->

Die Grafik zeigt numerische Vorläufe ohne Korrektur und mit zyklischem Tausch bei exakter oder fehlerhafter Reserve. Die darüber hinaus gerechneten Intervallgrenzen sichern die folgenden Überschreitungen. Die ursprüngliche Gegenprobe stammt aus #592.

| Vorbereitung | Erstmals verfehlt | Eingeschlossener Vorlauf |
|:--|:--|:--|
| Ohne Rückstellung | 3 | 0,01902 bis 0,01973 |
| Frisch, beide Fehler $+1/512$ | 2 | 0,01422 bis 0,01432 |
| Archiv, einfacher Tausch | 4 | 0,00928 bis 0,01061 |
| Archiv, zyklischer Tausch | 4 | 0,00924 bis 0,01075 |

In den beiden letzten Fällen ist die Archivuhr anfangs exakt. Die geparkte Reserveachse $a$ hat bei $T=1/2$ bei jedem Einsatz denselben Lage- und Tempofehler. Beim einfachen Tausch sind beide $+15/262\,144$, beim zyklischen beide $-1/16\,384$. Der zweite Fall liegt ausserhalb der Voraussetzung einer exakt ruhenden Reserve in Abschnitt 7.

> Bei der zyklischen Gegenprobe beträgt der extrapolierte Vorlauf beim vierten Einsatz rund 0,009997. Der Wert folgt aus der freien Fortsetzung bis zum geplanten Austritt. Was nach dem Beginn der Abschaltung geschieht, bleibt offen. Eine Umkehr des Schalters ist daraus nicht abzuleiten.

# Wie gross werden die Kräfte?

Wie in #592 unterscheiden wir die Ableitung des kanonischen Impulses $|\dot P_i|$ und die Trägheitskraft $m_i|\ddot q_i|$ in der jeweiligen Messachse. Wir begrenzen beide einzeln. Die neuen Kontakte werden für eine grössere Menge geprüft. Die freien Geraden jeder beteiligten Uhrenachse dürfen im Achsenabschnitt und im Tempo jeweils bis zu $1/64$ abweichen. Flugtempo und Ortsabschnitt bleiben in der Hülle von Abschnitt 2.

## Der Zweiertausch

| Messachse | $m_i\lvert\ddot q_i\rvert$ | $\lvert\dot P_i\rvert$ |
|:--|--:|--:|
| Schalter | 3,357 | 21,583 |
| Reserve | 51,084 | 39,991 |
| Flug | 0 | 75,634 |

Alle Tabellenwerte sind obere Grenzen. Die kleinste Schaltergeschwindigkeit übersteigt 0,78822. Die freie Fluggeschwindigkeit bleibt $w$, ihr kanonischer Impuls ist im Innern veränderlich. Beim Nennflug in der Kontaktmitte ergibt sich beispielsweise $\dot P_z=1225/64$.

Die Rechnung verwendet rationale Polynome mit gemeinsamem Nenner $D^2$. Auf 512 Teilintervallen sind dessen Bernstein-Koeffizienten positiv. Daher ist der Quotient eine konvexe Mischung der Koeffizientenquotienten. Quadratische Parameterabhängigkeiten werden im Grad zwei eingeschlossen, die übrigen über Eckwerte. Direkte Auswertungen liefern die Gegenschranken.

## Der zyklische Tausch

Setze $E=P-I$. Aus $T<3$ folgen $\|EY\|_\infty\leq1/8$ und $\|E\dot Y\|_\infty\leq1/32$. Zudem gilt $\|N^{-\mathsf T}\|_\infty\leq3$. Die gemeinsame Komponente $4\mathbf{1}$ verschwindet in den Skalarprodukten mit $EY$ und $E\dot Y$. Es bleibt $\|P_X-4\mathbf{1}\|_\infty\leq3/16$.

Aus zweimaligem Ableiten von $X=NY$ und einmaligem Ableiten der Impulse ergeben sich **Trägheitskräfte unter 18 und kanonische Kräfte unter 5**. Die drei Uhren laufen mit mindestens $693/1024$ vorwärts. Die Ladeachse benötigt während des idealen Anlaufs höchstens $4(2520/256)<40$. Die frühe Hauptübergabe bleibt mit der bisherigen Obergrenze 42’523 der bestimmende Abschnitt.

# Was mit der Energie geschieht

Der genaue Schalter der Masse 4 trägt zwei Energieeinheiten. Kommt er mit Gangfehler $p$ zum Tausch, sind es $2(1+p)^2$. Bei idealer Rückstellung übernimmt die Auslaufachse gegenüber ihrem Anfangsvorrat den Unterschied

$$
\Delta E_a=2(1+p)^2-2=4p+2p^2 .
$$

Beim ersten Archivversuch geht der Schalter zu schnell. Die Reserve trägt anschliessend 2,00416838 Einheiten. Beim zweiten geht er zu langsam. Die Reserve verlässt das Gerät mit 1,99798292 Einheiten. Ein reiner Phasenversatz bei richtigem Tempo kann ohne Änderung der Endenergie übertragen werden.

## Gemeinsame Bilanz

Im lokalen Anteil $E_{\mathrm{lok}}$ zählen wir Schalter, Archivuhr und den gesamten W-Block. Zu Beginn sind dies $2(1+\alpha)^2+2(1+\gamma)^2+2$. Der unveränderte Gerätesockel $392/25-6$ wird beidseitig ergänzt. Für jeden Träger gilt

$$
E_{\mathrm{ein}}=c^2/2+2v^2+2\beta^2+R+E_a,\quad
E_{\mathrm{aus}}=w^2/2+2\nu^2+E_{\mathrm{Spur}}+P_a^2/8.
$$

Hier sind $R=2$ bei R+ und $R=0$ bei L. Das alte Zeigertempo nach der Ladestufe ist $\nu=v$ bzw. $\nu=\sqrt{v^2-31/32}$. Die neue Reserve bringt laufend $E_a=2(1+r)^2$ oder ruhend $2+2\dot a_0^2$ mit. Die Spur enthält den alten W-Block. Bei der Nutzung seines Zeigers ohne Zusatzpaar entfällt der eigene Reserveterm und die veränderte Spur ist direkt zu zählen.

Am gemeinsamen Endtermin nach $n$ Kontakten lautet die Bilanz

$$
E_{\mathrm{lok},0}+\sum_{i=1}^n E_{\mathrm{ein},i}+\sum_{i=1}^{n-1}\mathcal W_i
=E_{\mathrm{lok},n}+\sum_{i=1}^n E_{\mathrm{aus},i}.
$$

Für sechs Einsätze mit genauer Archivuhr, sechs geparkten Reserven und vier Gruppen aus je vier glatten Lastpulsen erhält man ohne den gleichen Sockel

| Anfang und Arbeit | Einheiten | Ende | Einheiten |
|:--|--:|:--|--:|
| Gerät anfangs | 6,00024415 | Gerät zuletzt | 5,99609829 |
| Sechs Träger | 33,26684575 | Sechs Ausläufe | 33,26615498 |
| Portarbeit | −0,00483663 | | |
| Summe | 39,26225327 | Summe | 39,26225327 |

Die Arbeit ist $\int F\dot x_W\,d\tau$ mit Vorzeichen. Die zwölf vorbereiteten Reserveeinheiten sind bereits enthalten. Sie bezeichnen einen Energieinhalt und keinen nachgewiesenen irreversiblen Verbrauch.

# Wo die frühere Schalterzeit bleibt

Die vollständige Auslese findet jetzt bei $z_*=19/8$ hinter dem neuen Kontakt statt. Der alte Leser bei $5/8$ erreicht die Träger vor der Rückstellung. Jeder Flug erreicht die neue Fläche vor $T=3$. Die Lastpulse beginnen später.

## Rückwärts vom letzten Ausgang

Zur bekannten mechanischen Durchgangszeit $T_*$ wird die alte freie Schalterbahn direkt aus der neuen Reserve gelesen. Beim Zweiertausch sind $U_*=4-a_*$ und $\dot U=-P_a/4$. Beim zyklischen Tausch sind $U_*=a_*$ und $\dot U=P_a/4$. In beiden Fällen gilt

$$
p=\dot U-1,\qquad \phi=U_*-\dot U T_* .
$$

Weiter ist $\eta=5/2-wT_*$. Aus der alten Achse $b$ erhält man $\nu=-P_b/4$ und den ursprünglichen freien Zeigerabschnitt $d_0=4-b_*-\nu T_*$. Bei L folgen die inversen Ladestufen. Der gespiegelte freie Block wird zum früheren W-Zustand zurückentwickelt.

Der letzte lokale Zeiger liefert zusammen mit $\phi,p$ die vier Eingangswerte der letzten Hauptrampe. Bei der zyklischen Variante liefern letzter Schalter und Archiv die beiden Ausgänge der Archivrampe. Deren Umkehr ergibt den früheren Archivzustand und die Vorbereitung der Reserve. Mit der bekannten Last kann man nun von der ausgelesenen W-Spur zur vorherigen Kopie zurückgehen und den Vorgang wiederholen.

Die Auswertung benutzt einen kalibrierten Zeitbezug und die Lastfolge. Bei idealer Rückstellung kann der korrigierte Schalter die Zeit am Leser liefern. Bei fehlerhafter Referenz ist eine unabhängige Zeitangabe für absolute Werte erforderlich. Ein unbekannter Kraftverlauf folgt im Allgemeinen nicht eindeutig aus seinem Endzustand.

## Wie viel Speicher ist nötig?

Die offene Familie aus #592 hat sechs Spurwerte, vier Anflugwerte und vier Gerätefehler. Ihre eingeschränkte symplektische Form hat Rang 14. Ein regulärer Hamilton-Fluss erhält diesen Rang. Bei festem Schalteraustritt, festem Archiv und sonst festen Enddaten bleiben mindestens sieben veränderliche Lage-Impuls-Paare nötig.

Eines liegt im örtlichen Zeiger. **Sechs müssen auslaufen.** Die fünf bisherigen Paare und das neue Rückstellpaar erreichen diese Untergrenze. Bei einer frei variablen Zusatzreferenz kommen zwei Eingabewerte hinzu und auch das Schalterende bleibt variabel. Für eine festgelegte W0-Spur gilt die offene Rangannahme nicht.

# Was nachgerechnet wurde

Die Rechnungen trennen exakte Identitäten, Intervallgrenzen und numerische Bewegungsversuche. Die neuen räumlichen Kontakte wurden in den festen Messachsen variiert. Für die numerischen Folgen setzt der Integrator den Schalter am Ausgang nicht auf Sollwerte.

| Prüfung | Umfang und Ergebnis |
|:--|:--|
| Rationale Variation | Zweiertausch an 2’052 Zuständen, Archivladung an 458 und zyklischer Tausch an 76. Zusammen 7’834 Euler-Lagrange-Gleichungen sowie 2’586 Energieprüfungen. |
| Zweiertausch | 65 Hamilton-Versuche mit 256 und 512 extrapolierten Schritten. 33’345 fein aufgelöste Zustände, Endfehler unter $5\cdot10^{-11}$ und Zeitumkehr unter $10^{-10}$. |
| Zeitfenster | 4’096 Zellen je Anlauframpe mit ganzzahliger Rundung nach aussen. Die Gegenbeispiele berücksichtigen die Rückwirkung auf die Uhren. |
| Vergleich | Zehn Varianten und 56 Zeilen im langsamen R+-Versuch. Vergleich der freien Vorläufe und Fehlerwerte für 512 und 1’024 Rampenschritte unter $10^{-10}$. |
| Fortlaufende Bewegung | Vier Folgen zu sechs Übergaben, abwechselnd R+ und L. Endzustand des Schalters gegen die übergebene Referenz unter $10^{-10}$. Gesamtenergie, Gittervergleich und Rücklesen unter $10^{-8}$. |

## Vier Folgen mit wechselndem Anflug

Die ersten beiden Reihen verwenden laufende Reserven, einmal ideal und einmal mit beiden Fehlern $+1/1\,024$. Die beiden anderen verwenden den zyklischen Tausch mit geparkten Achsen. Die Archivuhr startet einmal genau und einmal mit $s_H=e/4$ und $\gamma=e/8$.

Im letzten Versuch sinkt der Betrag des Fehlers im Schaltertempo nach dem Tausch von rund $8{,}33\cdot10^{-6}$ auf rund $6\cdot10^{-11}$. Ein Standfehler von rund $1{,}46\cdot10^{-5}$ bleibt. Die berechnete Bahn zeigt damit den Unterschied zwischen einer richtigen Geschwindigkeit und einer richtigen Zeit.

Für den Hauptkontakt werden mindestens 8’192 bzw. 16’384 Schritte pro Zeiteinheit verwendet. Die Korrektur hat 512 bzw. 1’024 extrapolierte Schritte beim Zweiertausch und 1’024 bzw. 2’048 klassische Runge-Kutta-Schritte beim zyklischen Tausch. Freie Stücke und die Kernkopie werden analytisch fortgesetzt.

# Nachrechnung und nächste Grenze

Im entpackten Prüfverzeichnis genügt Python 3.12 mit der Standardbibliothek. Der Standardlauf kontrolliert die Prüfsummen, führt die [unveränderte Vorstudie #592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5b1991170f136def332cb6b260564590c7f7fa42/research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/) einschliesslich ihrer Vorarbeiten aus und vergleicht zehn neue Ergebnisdateien byteweise.

~~~sh
python3 -IBS verify.py
~~~

| Frage | Datei im Verzeichnis daten |
|:--|:--|
| Garantierte Zeitfenster und Gegenbeispiele | Vertrag.json |
| Energieladung und Achsentausch | Archiv.json, Variation.json, Zyklus.json |
| Kräfte und Hamilton-Bewegung | Kraefte.json, Hamilton.json |
| Vergleich der Vorläufe | Vergleich.csv und Vergleich.json |
| Arbeit, Ausläufe und Rücklesen | Folgen.csv und Folgen.json |

## Was die Rechnung offenlässt

Die vorgestellte Mechanik ist eine konstruktive Erweiterung. Der Anschluss an den frei laufenden Archivzeiger ist eine neue Kopplung. Die Träger und ihre festen Terminbezüge sind vorab vorgesehen. Eine Entstehung dieser Komponenten aus der diskreten X6-Ordnung ist damit nicht gezeigt.

Innerhalb der Bilanzgrenze werden alle benutzten Achsen, die bereitgestellte Energie, die Kopplungsenergie, die äussere Arbeit und die auslaufenden Zustände berücksichtigt. Die Herstellung der vorbereiteten Träger, ein realer Leser mit Rückwirkung, die Sammlung, das Löschen und die Wiederaufladung sind nicht modelliert. Auch eine Wärmemenge oder ein Wirkungsgrad eines geschlossenen technischen Betriebs folgt daraus nicht.

> Der nächste Versuch sollte die Reserveachse selbst ungenau vorbereiten und deren Fehler mit einer weiteren auslaufenden Speichermöglichkeit abführen. Entscheidend ist eine Schranke für die Phase über viele Einsätze, wenn kein neuer, bereits genauer Zeitgeber eintrifft.

**P3 bleibt auf HOLD.** Die Studie liefert einen internen mechanischen Existenznachweis mit benannten Ressourcen. Eine externe Replikation und eine physische Prüfung stehen aus.

