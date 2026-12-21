# Kann der Träger sich selbst synchronisieren?

**Ja, wenn ein verlässlicher Zeitbezug vorhanden ist.** Bei genau bekanntem Anflug kann der Träger seine Zeigerphase an der Fluglage ausrichten, ohne auf den Schalter des Geräts zuzugreifen. Schwankt auch der Anflug unabhängig, übernimmt der laufende Geräteschalter die Zeitreferenz. Eine zusätzliche, anfangs ruhende Achse bewahrt dann den alten Zeigerstand.

## Zwei unterschiedliche Ausgangslagen

| Was ist vor dem Kontakt unbekannt? | Wo bleibt die Information? | Paare im Auslauf |
|:--|:--|--:|
| Nur die Zeigerphase | Im Zeitpunkt des Durchgangs | 4 |
| Fluglage und Zeigerphase | In der Durchgangszeit und in einer zusätzlichen Lage | 5 |

Ein Paar besteht aus einer Lage und ihrem Impuls. Drei Paare tragen die Störspur, also den mechanischen Endzustand nach der Belastung. Hinzu kommen das Paar für den Flug und gegebenenfalls ein Speicherpaar. Die Untergrenze gilt bei festem Endtermin, vollständiger lokaler Rückstellung und regulärer Hamilton-Dynamik.

## Beispiel am bremsenden Anschluss

Ein Zeiger eilt um $1/32$ voraus. Die Ankunft ist unabhängig davon um $1/16$ verspätet. Nach der Korrektur zeigt der Zeiger genau den Sollwert. Am Leser trifft der Träger bei $13/16$ statt bei $3/4$ ein. Die Zusatzachse steht bei $1/32$. Beide früheren Abweichungen bleiben einzeln ablesbar.

Beim Vierstossversuch aus [#588](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/588) sinkt die Trägerenergie von 2,5 auf rund 2,496487 Einheiten. Der Betrag der Entnahme bleibt gleich. In der Synchronisierung selbst ist die Nettoarbeit auf der konstruierten Bahn null.

> Die Rechnung spart die vorherige Ausrichtung des ankommenden Zeigers. Sie setzt weiterhin ein bekanntes Tempo, eine Referenz und freie Speicherkapazität voraus. Sie zeigt keine Synchronisierung zweier beliebig unbekannter Uhren ohne Bezug.

**P3 bleibt auf HOLD.** Die Ergebnisse betreffen ein erweitertes mechanisches Modell an den beiden bisherigen Geburten. Die Kopplungen sind konstruiert. Eine unabhängige Replikation und ein Laborversuch stehen aus.

# Was die Prüfung verlangt

Im Vorgänger brachte jeder Träger den bereits synchronen Zeiger mit. Hier tritt die Abweichung vor der Übergabe auf. Mit $t=5,9,14,\ldots$ als Beginn eines Transfers und $u=s-t$ als relativer Schalterstellung läuft auf der Referenzbahn $\dot s=1$. Punkte bezeichnen Ableitungen nach der mechanischen Zeit $\tau$.

## Zwei unabhängige Fehler

Für den Flugort $z$ und den dritten inneren Trägerwert $r=B_3$ gilt im freien Zulauf

$$
z=u-\tfrac18+\varepsilon,\qquad r=4+u+\delta,\qquad \dot z=\dot r=1.
$$

Ein positives $\varepsilon$ bedeutet einen Vorsprung im Flug. Ein positives $\delta$ bedeutet einen vorauseilenden Zeiger. Die Phase ist hier eine reelle Verschiebung des frei laufenden Zeigers. Sie ist kein Winkel modulo einer Periode. Die ersten beiden Trägerachsen ruhen bei null.

Bei $u=0$ muss $r=4$ mit $\dot r=1$ gelten. Beide übrigen Trägerachsen müssen wieder ruhen. Der Flug darf den Restversatz $\eta$ mit $|\eta|\leq1/16$ tragen. Die frühere Störspur und alle unbekannten Versätze sollen aus dem Auslauf rekonstruierbar bleiben. Das Gerät erhält keine Liste der Fehlerwerte.

## Geltungsbereiche der vier Konstruktionen

| Variante | Zeitbezug | Zulässige Phase | Flugfehler |
|:--|:--|:--|:--|
| A* | Flug allein | $\lvert\delta\rvert\leq1/64$ | $\varepsilon=0$ |
| A | Flug und Schalter | $\lvert\delta\rvert\leq1/64$ | $\varepsilon=0$ |
| B | Schalter und Speicher | jedes endliche $\delta$ | $\lvert\varepsilon\rvert\leq1/16$ |
| C | Schalter und Speicher | $\lvert\delta\rvert\leq1/32$ | $\lvert\varepsilon\rvert\leq1/16$ |

B verwendet einen geschwindigkeitslinearen Term und setzt keine einheitliche Weggrenze. C hat eine unter Geschwindigkeitsumkehr unveränderte Wirkung mit begrenzter Potentialänderung. Die Bereiche sind nachgewiesene Betriebsbereiche dieser Konstruktionen.

## Gemeinsame räumliche Begrenzung

Für $0\leq v\leq1$ sei $g(v)=35v^4-84v^5+70v^6-20v^7$, links konstant null und rechts konstant eins. Die Ortsfunktion

$$
\chi(z)=g(16(z+3/4))-g(32(z+1/16))
$$

ist eins von $-11/16$ bis $-1/16$. Sie verschwindet ausserhalb $(-3/4,-1/32)$. Alle neuen Wechselwirkungen liegen vor dem Hauptkontakt $0<z<1/2$.

# A* · Der Flug liefert die Referenz

Bei genau vorbereitetem Flug braucht die Korrektur weder den Geräteschalter noch einen weiteren Speicher. Sie verwendet vorübergehend die erste, noch unbelastete Trägerachse $y=B_1$. Ihre Wand ist für $|y|\leq1/2$ flach. Die zweite Achse bleibt frei in Ruhe.

## Das räumliche Kontaktgesetz

Schreibe $w=r-33/8$, $\xi=(z+4w)/5$ und $Y=(w-z,y)^\mathsf T$. Dann ist $\xi$ die massengewichtete Lage. Mit $G=g(4\xi+2)$, $f=1-5G$ und $p=4G(1-G)$ wählen wir

$$
M=\begin{pmatrix}f&-p\\p&f\end{pmatrix},\quad
D=\mathrm{diag}(4/5,1/16),\quad K=M'(\xi)M^{-1}.
$$

Die Determinante $f^2+p^2$ bleibt positiv. An der einzigen Nullstelle von $f$ ist $p=16/25$. Eine reine Streckung mit Vorzeichenwechsel auf einer Achse würde hier singulär. Die Querbewegung vermeidet das. Die neue Kinetik lautet

$$
T_*=\tfrac52\dot\xi^2+\tfrac12\|\dot Y-\chi(z)KY\dot\xi\|_D^2.
$$

Die Abbildung der Geschwindigkeiten ist dreieckig und invertierbar. Ausserhalb des Kontakts folgt die freie Kinetik $\dot z^2/2+2\dot r^2+\dot y^2/32$. Das Potential der Wand bleibt unverändert.

## Exakte Lösung ohne Fehlermessung

Bei $\varepsilon=0$ ist einlaufend $Y=(\delta,0)^\mathsf T$. Setze $\xi=u-1/8+4\delta/5$ und $Y=M(\delta,0)^\mathsf T$. Während $M$ sich ändert, gilt $-1/2\leq\xi\leq-1/4$ und $|z-\xi|\leq1/20$. Damit ist $\chi=1$. Ferner bleibt $|y|=|p\delta|\leq1/64$.

Die Klammer im zweiten Quadrat verschwindet identisch. Alle seine ersten Variationen sind null. Die Wand übt keine Kraft aus und $\ddot\xi=0$. Nach der Zone ist $M=-4I$. Die Rückrechnung ergibt

$$
z=u-\tfrac18+4\delta,\qquad r=4+u,\qquad y=0.
$$

Die Fluggeschwindigkeit bleibt zwischen $29/64$ und $99/64$. Die drei kanonischen Impulse in der Reihenfolge $(z,r,y)$ sind auf der Lösung $(1,4,0)$. Die Energie ist durchgehend $5/2$. Die Kopplung enthält weder $u$ noch $\delta$ als Eingang.

## Was ein Zeitstempel verrät

Ein Vorsprung $\delta=1/64$ wird zu einem Flugvorsprung $1/16$. Statt bei $u=3/4$ erreicht der Träger die Lesefläche schon bei $11/16$. Die frühere Phase ist aus dieser Zeitdifferenz rekonstruierbar, auch nachdem der Zeiger seine Abweichung verloren hat.

# A · Warum der Flug viermal so weit rückt

Eine zweite Konstruktion bestätigt die Übertragung mit dem vorhandenen Schalter. Sie hilft, die Herkunft des Faktors vier und die Rolle der Zeitreferenz zu trennen.

## Ein direkter Austausch der Versätze

Setze $h=g(4u+1)$ und $D_0=z+1/8-u+4(r-4-u)$. Mit $H=h'(u)\chi(z)D_0$ wählen wir für Flug und Zeiger

$$
L_A=\tfrac12(\dot z-H\dot u)^2+2(\dot r+H\dot u/4)^2 .
$$

Auf der Bahn $z=u-1/8+4h\delta$, $r=4+u+(1-h)\delta$ bleibt $D_0=4\delta$. Beide Klammern sind eins. Die Beiträge zur Variation von $H$ haben die Faktoren $-1$ und $+1$ und heben sich auf. Auch der zusätzliche Schalterimpuls ist null. Der freie Schalter wird nur einmal gezählt.

## Bedingte Notwendigkeit des Faktors vier

Betrachte eine glatte Familie von Lösungen der kraftfreien Vorzone mit festen Anfangs- und Endzeiten. Es gelte $L=T-V$ mit homogener quadratischer Kinetik. Gesamtenergie und Potentialverlauf seien unabhängig von $\delta$. Anfangs variiert allein $r$ um $\delta$, am Ende allein $z$ um $F(\delta)$. Die Wirkung ist über die Familie konstant, denn $L=E-2V$. Die Randvariation liefert

$$
0=\frac{dS}{d\delta}=p_z^{\mathrm{out}}F'(\delta)-p_r^{\mathrm{in}}=F'(\delta)-4 .
$$

Mit $F(0)=0$ folgt $F=4\delta$. Der zulässige Flugpuffer $1/16$ begrenzt damit die symmetrische Phase auf $1/64$. Diese Grenze bindet die beschriebene Klasse. In B und C trägt ein eigener Ausgang die Phase.

## Gegenversuch mit unbekannter Fluglage

Bei gleichzeitigem Anflugfehler liefert A* die Ausgangsversätze $(4\delta-3\varepsilon,\varepsilon)$ für Flug und Zeiger. A liefert $(2\varepsilon+4\delta,-\varepsilon/4)$. Das gilt im Bereich vollständiger örtlicher Kopplung. Für $\varepsilon=1/128$ und $\delta=0$ verbleibt am Zeiger somit $1/128$ oder $-1/512$.

> Werden Flug und Zeiger gemeinsam verschoben, sieht eine autonome Vorzone ohne weitere Zeitreferenz dieselbe einlaufende Bahn zeitversetzt. Bei eindeutiger Entwicklung verschiebt sich die auslaufende Bahn ebenso. Ein absoluter Gleichlauf mit dem Gerät ist damit nicht festgelegt.

# B und C · Zwei unabhängige Fehler

Der Träger erhält einen freien Schieber $b$ mit Masse eins. Er kommt in der Lage null und in Ruhe an. Jede Lage hat bei ruhendem Schieber dieselbe freie Energie. Die anfängliche Lage ist eine definierte Speicherressource. Sie benötigt keinen mitlaufenden zweiten Zeiger.

## Erst speichern, dann korrigieren

Setze $k=g(4u+2)$ und $h=g(4u+1)$. In der ersten Hälfte der Vorzone bewegt die Differenz zwischen dem ankommenden Zeiger und dem laufenden Schalter den Schieber. In der zweiten Hälfte verschiebt die gespeicherte Lage den Zeiger.

$$
d=k'(u)\chi(z)(r-4-u),\qquad a=-h'(u)\chi(z)S(b).
$$

Für B gilt $S(b)=b$. Für C verwenden wir $S(b)=b[1-g(32|b|-1)]$. Damit ist $S(b)=b$ bei $|b|\leq1/32$ und $S(b)=0$ bei $|b|\geq1/16$. Die Gleichungen enthalten ausschliesslich gegenwärtige Lagen und Geschwindigkeiten.

<!--VERLAUF-->

## Welche Wirkung führt diese Bewegung aus?

Ordnen wir die schon vorhandene Schalterkinetik einmal dem betrachteten Block zu, lautet seine Lagrangefunktion

$$
L=2\dot u^2+\tfrac12\dot z^2+2(\dot r-a\dot u)^2+
\tfrac12(\dot b-d\dot u)^2+F.
$$

**Variante B** verwendet $F=4a\dot u$. Dieser geschwindigkeitslineare Term ändert das Vorzeichen bei Umkehr aller Geschwindigkeiten. Er trägt zur Bewegung und zum kanonischen Impuls bei. Im Energieausdruck verschwindet sein direkter Beitrag.

**Variante C** verwendet $F=2a(\dot u^2+1)$. Der erste Teil ändert die Schalterträgheit. Der zweite Teil entspricht dem Potential $-2a$. Die gesamte Wirkung ist unter Umkehr der Geschwindigkeiten invariant. Für begrenzte Phasen bleibt C damit in der Form einer quadratischen Kinetik mit Potential.

# Energiebilanz einschliesslich Schalter

Im Intervall $-1/2\leq u\leq0$ gilt für jeden zugelassenen Flugfehler $\chi(z)=1$. Bei $\lvert\delta\rvert\leq1/32$ in C und beliebigem endlichem $\delta$ in B ist die folgende Bahn eine Lösung.

$$
z=u-1/8+\varepsilon,\qquad b=k\delta,\qquad r=4+u+(1-h)\delta .
$$

Solange $k'$ aktiv ist, gilt $h=0$. Sobald $h'$ aktiv ist, gilt $k=1$. Damit ist $\dot b-d\dot u=0$ und $\dot r-a\dot u=1$. Bei $\dot u=1$ liefern beide Varianten $\partial_a F=4$ und $\partial_{\dot u}F=4a$, wobei im zweiten Ausdruck $a$ festgehalten wird.

## Die Reaktion des Schalters

Die Ableitung des Zeigerquadrats nach $a$ ist $-4$. Sie hebt den Beitrag von $F$ auf. Der Faktor der Ableitungen von $d$ ist null. Damit verschwinden alle Ortsableitungen dieses Blocks. Die kanonischen Impulse sind konstant.

$$
(p_u,p_z,p_r,p_b)=(4-4a+4a,\ 1,\ 4,\ 0)=(4,1,4,0).
$$

Alle vier Euler-Lagrange-Gleichungen sind somit erfüllt. Für den Einbau ins alte Gerät wird nur $L-2\dot u^2$ ergänzt. Der zusätzliche Schalterimpuls und die zusätzliche Schalterreaktion verschwinden. Der alte Nachlauf darf noch aktiv sein. Die mechanische Kopplung enthält keine X6-Feldwerte.

## Wo die Energie während der Korrektur liegt

| System auf der Lösung | Kinetik | Potential | Energie |
|:--|--:|--:|--:|
| B mit einmal gezähltem Schalter | $9/2$ | 0 | $9/2$ |
| C mit einmal gezähltem Schalter | $9/2+2a$ | $-2a$ | $9/2$ |
| Zusätzlicher Beitrag zum Gerät | | | $5/2$ |

Bei C und $\delta=1/32$ gilt in der Mitte der Korrektur $a=-35/128$. Die Kinetik beträgt $253/64$, das Potential $35/64$. Zusammen ergeben sie $9/2$. Der Schieber trägt nach der Kopplung seine Lage bei verschwindendem Impuls und null freier Energie.

> Wer die Kompensation $F$ weglässt, erhält im Allgemeinen eine unerfüllte Bewegungsgleichung. Die Summe der freien Energien der sichtbaren Achsen allein beschreibt den Kontakt nicht.

# Wie viel Speicher ist unvermeidbar?

Die unbekannten Daten umfassen auch die sechs unabhängig veränderlichen Komponenten der Störspur aus #587. Diese bleibt bei der Synchronisierung erhalten. Sei der Zeitpunkt vor und nach dem gesamten Vorgang fest. Alle veränderlichen Ausgänge einschliesslich Flug und Hilfsachsen werden gezählt. Die übrigen Enddaten seien fest.

## Rang und Nullrichtungen

Betrachte die Eingabefamilie bei festen Geburtsdaten. Die sechs Störgrössen füllen lokal einen offenen Bereich dreier kanonischer Paare. Ihre eingeschränkte symplektische Form hat Rang sechs. Jeder zusätzliche, unabhängige Lagefehler mit festem Impuls erzeugt eine Nullrichtung dieser Form auf der Eingabefamilie.

Bei der Vorzone für einen Arbeitsblock kann der alte Nachlauf noch andauern. Nach Ende der Störfolge ist der Fluss wieder autonom und kraftfrei nach aussen. Der Rang lässt sich vor Beginn der Vorzone in den entkoppelten Koordinaten des Vorgängers bestimmen. Das Umrechnen der Messachsen erhält die symplektische Form.

Ein regulärer Hamilton-Fluss bewahrt diese Form. Für den Bildtangentialraum $T$ der Dimension $d$ in einem Ausgangsraum mit $m$ Paaren gilt

$$
\ker(\omega|_T)=T\cap T^\omega,\qquad
\dim T^\omega=2m-d,\qquad 2m\geq d+\dim\ker(\omega|_T).
$$

| Unbekannte neben der Spur | $d$ | Rang | Nullrichtungen | Mindestzahl Paare |
|:--|--:|--:|--:|--:|
| $\delta$ | 7 | 6 | 1 | 4 |
| $\delta,\varepsilon$ | 8 | 6 | 2 | 5 |

Bei zwei unabhängigen Fehlern reichen vier auslaufende Paare deshalb auch dann nicht aus, wenn der Flugimpuls frei verändert werden dürfte. Beide Konstruktionen mit Schieber erreichen fünf. Eine externe Aufzeichnung oder ein veränderlicher Schalterendzustand wären weitere Informationsträger und müssten mitgezählt werden.

## Was bei vielen Durchgängen bleibt

Für die direkte Kombination von $n$ unabhängigen solchen Übergaben addieren sich Dimension und Nullität. Bei zwei unbekannten Versätzen je Spur ergibt das mindestens $5n$ auslaufende Paare. Die Vorzone löscht keine Phase. Bei Wiederverwendung müsste die alte Schieberlage weitergegeben oder durch einen eigens bilanzierten irreversiblen Prozess entfernt werden.

## Welche Auflösung braucht der Leser?

In A* und A liegen die 33 Lesezeiten des Prüfrasters jeweils $1/256$ auseinander. Ein Zeitfehler unter $1/512$ genügt zum eindeutigen Runden. In C gibt es $33\cdot17=561$ Kombinationen. Hier genügen Fehler unter $1/256$ in der Zeit und unter $1/1024$ in der Schieberlage. Das Raster C braucht bei fester Wortlänge mindestens zehn Bit zusätzlich zur Störspur. Kontinuierliche Werte sind bei endlicher Genauigkeit nur näherungsweise bestimmbar.

# Den Ausgang vollständig lesen

Ab $u=0$ gelten die Eingangswerte von #588 mit dem Flugversatz $\eta=4\delta$ in A* und A bzw. $\eta=\varepsilon$ in B und C. Jeder Träger durchquert die Kontaktzone auf der Bahn $z=u-1/8+\eta$.

| Ereignis | Relative Stellung $u$ | Bereich |
|:--|:--|:--|
| Eintritt bei $z=0$ | $1/8-\eta$ | $[1/16,3/16]$ |
| Austritt bei $z=1/2$ | $5/8-\eta$ | $[9/16,11/16]$ |
| Messung bei $z=5/8$ | $u_* =3/4-\eta$ | $[11/16,13/16]$ |

Die volle Freigabe von #588 umfasst den gesamten Kontakt. Der Messzeitpunkt kann nach dem Beginn der lokalen Kopie bei $3/4$ liegen. Zu diesem Zeitpunkt ist der Träger räumlich entkoppelt. Die Kopie muss nicht auf die Messung warten.

## Phase und Störspur rekonstruieren

In A* und A liefert $(3/4-u_*)/4$ die ursprüngliche Phase. In B und C liest man $\varepsilon=3/4-u_*$ und $\delta=b_*$. Alternativ kann man bei $u=3/4$ die Fluglage bestimmen. Dann gilt $\eta=z-5/8$. Ein Leser, der nur das Passieren einer festen Fläche ohne Zeitstempel registriert, verliert diese Information.

Für den auslaufenden inneren Zustand $(V_*,P_*)$ und den freien Fluss $\Phi$ aus #588 ist der bei $u=0$ abgegebene Zustand

$$
(q_0,p_0)=\Phi_{-u_*}(-V_*,-P_*).
$$

Mit einer konstant angesetzten Flugzeit $3/4$ wäre die Rückrechnung bei versetztem Flug im Allgemeinen falsch. Die sechs Werte beschreiben den mechanischen Endzustand der Störung. Verschiedene Kraftverläufe können dazu führen.

## Die Nettobilanz bleibt vorzeichenrichtig

$$
E_{\mathrm{ein}}=5/2,\quad E_{\mathrm{aus}}=5/2+\mathcal W,\quad
E_{\mathrm{gesamt}}=392/25+(5/2)n+\sum_{i=1}^n\mathcal W_i .
$$

Der Vierstossnachweis aus #588 gibt für die auslaufende Energie das Intervall $[2{,}496486831604,2{,}496486831621]$. Damit bleibt die Entnahme von mehr als $7/2000$ pro Wiederholung bestehen. Das Modell liefert keine unbegrenzte Versorgung.

Die $392/25$ Einheiten des ortsfesten Geräts enthalten den laufenden Schalter. Der Träger bringt $1/2$ für den Flug und $2$ für das Zeigertempo mit. Die Vorbereitung der Träger und die Rückgewinnung freier Speicher sind keine Schritte der berechneten Bahn. Der Leser wertet den Zustand ideal und ohne Rückwirkung aus. Der Energiebedarf einer realen Aufzeichnung bleibt offen.

# Wo die Voraussetzungen entscheidend sind

## Positive Kinetik und endliche Reserven

In A und B ergänzen wir zur alten Kinetik positive Geschwindigkeitsquadrate. In A* ist die Kinetik in den Koordinaten $\xi,Y$ positiv definit. In C bleibt nach Abzug der bewegten Quadrate der Schalterterm $2(1+a)\dot u^2$. Weil $|h'|\leq35/4$ und $|S|\leq1/16$ gilt, ist $|a|\leq35/64<1$. Der Block ist auch abseits der Sollbahn regulär.

Im stärkeren Vergleich mit dem ursprünglichen Aufbau aus #582 sinkt die Schalterreserve aus #587 von 3 auf mindestens $3-4(35/64)=13/16$. In der Nachlaufphase ist der dortige Cauchy-Faktor damit höchstens

$$
\frac7{12}+\frac{(105/32)^2}{52}+
\frac{[(35/16)(1/4)(26/25)]^2}{256}<0{,}793<1 .
$$

Während des ersten Archivtausches gilt $x=c-e$ und die Geschwindigkeit des Schalters tritt im Anschluss nicht auf. Die bisherige Potentialreserve von 2,76 bleibt selbst nach Abzug von $35/32$ positiv. Diese Vergleiche gelten auf den zugelassenen Bahnen.

## Wo die Synchronisierung versagt

- **C bei zu grossem Versatz.** Für $\delta=1/8$ schreibt der Schieber den richtigen Wert. Wegen $S(1/8)=0$ erfolgt aber keine Korrektur. Entfernt man die Begrenzung, wird bei $b=1$ in der Rampenmitte eine kinetische Richtung negativ.
- **B ohne Kompensation.** Ohne den Term $4a\dot u$ bleibt eine zusätzliche Kraft auf den Schieber. Die gewünschte Bahn verletzt dann die Variationsgleichung.
- **Fehlende Referenz.** Die Gegenprobe in A* zeigt bei einem Flugfehler $1/128$ genau denselben Restfehler im Zeiger. Das selbständige Gerät braucht einen Bezug zur Sollzeit.

## Physikalische Reichweite

B erlaubt formal jedes endliche $\delta$. Dabei können Weg, Kopplungsstärke und Betrag der Zeigergeschwindigkeit unbeschränkt wachsen. Der Zeiger kann während der Korrektur rückwärts laufen. Die Varianten A*, A und C behalten im angegebenen Bereich ein positives Zeigertempo. Die unbekannte Lage des freien Zeigers ist von einem unbekannten Gangfehler zu unterscheiden.

# Nachrechnung und nächste Frage

Der Standardlauf prüft das unveränderte [Archiv von #588 auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/91509d429654d2203aeef3c38235c1a2abd1bb28/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0) einschliesslich seiner Vorarbeiten. Die sieben neuen Ergebnisdateien werden offline neu berechnet. Nach dem Entpacken im Paketordner mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

| Kontrolle | Umfang und Ergebnis |
|:--|:--|
| Rationale Variationsrechnung | 833 lokale Zustände mit 3’099 Euler-Lagrange-Zeilen, ebenso vielen Impulsen und 833 Energievergleichen. |
| Information | 1’188 Kombinationen in vier Modellen mit exakter Rückrechnung der Versätze. Rangrechnung für beide Eingabefamilien. |
| Flug und Übergabe | Sieben Lastfälle je Modell, insgesamt 28 Durchgänge. Ausgewählte Randlagen der Freigabe und beide Vorzeichen der Arbeit. |
| Gegenproben | Unter anderem ausgelassene Kopplungen, zu grosse Phase in C und ein unabhängiger Anflugfehler in beiden Vierpaarvarianten. |

## Wie genau ist die numerische Kontrolle?

Die Rechnung integriert die Vorzone auf der analytisch nachgewiesenen Impulsfamilie und den anschliessenden Kontakt in allen 14 kanonischen Variablen aus #588. Bei 5’120 Schritten pro Zeiteinheit bleiben die Abweichungen der Ausgangsenergie und der rückgelesenen sechs Ausgangswerte unter $10^{-10}$. Der Fehler der lokalen Arbeitsbereitschaft bleibt unter $10^{-9}$. Die Berechnung verwendet die nominelle Durchgangszeit und kontrolliert den tatsächlich erreichten Ort.

Das sind numerische Stichproben. Die Beweise stützen sich auf die angegebenen Lösungen und die erste Variation. Die alte Feldbahn wird unter den Annahmen des Vorgängers beibehalten. Der mechanische Schalter ist keine abgeleitete physikalische Eigenzeit.

## Nächster entscheidender Test

> Kann der Träger zusätzlich einen unbekannten Anfangsfehler des Zeigertempos ausgleichen, ohne die alte Kernbahn zu verändern? Dann variiert bereits die Eingangsenergie. Für die Prüfung müssen Lage und Impuls des Zeigers getrennt bilanziert werden.

Das Herstellen der Träger, die physische Realisierung der Kopplungen und die Wiederaufbereitung des belegten Speichers sind offene Aufgaben. Die Untersuchung ist eine interne Modellprüfung. **P3 bleibt auf HOLD.**
