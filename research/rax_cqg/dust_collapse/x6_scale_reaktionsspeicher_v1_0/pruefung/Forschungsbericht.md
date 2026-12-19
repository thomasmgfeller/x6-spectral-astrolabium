# Ein Speicher für zwei Geburten

<div class="lead">

Kann ein einziger lokaler Speicher zwei nacheinander eintreffende Lasten ausgleichen, wenn er bei der Vorbereitung keine der beiden kennt? Wir verlangen, dass die früheren Uhren, Gewichte und Quellenimpulse während des gesamten Übergangs unverändert bleiben. Auch der Schalter muss seine Energie ausweisen.

</div>

<div class="finding">

**Ergebnis der gemeinsamen Prüfung**

Ja, in einer eigens konstruierten Erweiterung. Ein vorgespannter Speicher kann bei jeder Geburt einen von zwei Lastwerten übernehmen. Die zweite Wahl bleibt bis zum zweiten Kontakt offen. Die Rechnung schliesst die Energie des Schalters, der Federn, des bewegten Speichers und der Umschaltung ein. Die unveränderte X6-Wirkung liefert diesen Mechanismus nicht.

</div>

<nav aria-label="Inhalt">
<a href="#last">01 · Reaktionen</a> <a href="#ausschluss">02 · Ausschluss</a> <a href="#folge">03 · Zweite Geburt</a> <a href="#bilanz">04 · Lastfolge</a> <a href="#geraet">05 · Konstruktion</a> <a href="#energie">06 · Energiebilanz</a> <a href="#stoerung">07 · Störtest</a> <a href="#beleg">08 · Prüfstand</a>
</nav>

### Was die Antwort einschränkt

| Anforderung | Befund |
|:--|:--|
| Feste Gegenkraft oder reguläres Gerät ohne weiteren Eingang | Ein fester Gegenbeitrag scheitert bereits bei der ersten Geburt. Für reguläre dynamische Speicher gilt ein eigener Ausschluss. |
| Die zweite Geburt hat genau dieselben alten Vorgänger | Die neue Uhr besitzt in allen 52 geprüften Zuständen keine zulässige Lösung. |
| Ein gemeinsames Gerät mit unmittelbarem Eingang und passenden Vorgängern | Vier Lastfolgen und vier Anschlüsse erfüllen die Bedingungen in allen 52 Zuständen. |
| Beliebige kleine Störungen des Speichers | Eine ausdrückliche Gegenrechnung verletzt den exakten Ausgleich. |

**Entscheidend ist der Zeitpunkt der Information.** Das Gerät kennt bei der Vorbereitung die beiden möglichen Werte. Erst beim Kontakt erfährt es die jeweilige Wahl. Das Modell erklärt weder die Entstehung dieser Wahl noch die Energie zur Erzeugung der kausalen Ordnung.

## 01 · Wo die erste Geburt Kräfte auslöst {#last}

Wir übernehmen die veröffentlichte Variante A. Ein neuer Ort $z_1$ hat Leser 18 als einzigen direkten Vorgänger. Seine gesamte Vergangenheit ist $S=\{0,1,2,15,16,17,18,20\}$. Die alten Beziehungen bleiben bestehen. Für die neue Uhr $T$ und das zugehörige Gewicht $w$ gilt im Feldteil der Wirkung

$$
\Delta\mathcal I=-wF/2,\qquad
F=19+\sum_{i\in S}b_i(T-t_i)^2.
$$

Der Koeffizient $b_i$ nimmt bei null bis drei Zwischenorten die Werte $1,-9,16,-8$ an und verschwindet danach. Wir variieren zuerst alle Zeiten und das Gewicht. Die Gewichtsgleichung $F=0$ legt die einzige zulässige Uhr fest. Ihr Abstand zu 18 liegt zwischen $0{,}156787635824$ und $0{,}156787635825$.

### Reaktionen pro Einheit des Gewichts

Die Last $f=-\nabla_t F/2$ enthält auch die Zielreaktion. Positive und negative Werte geben die Richtung der Änderung in der jeweiligen Zeitgleichung an. Die Zahlen sind gerundet.

| Ort | Reaktion | Bedeutung |
|:--|--:|:--|
| 2 | −25,417565 | Alter Anfangsrand |
| 15 | +34,835131 | Grösste Einzelreaktion |
| 16 | −10,592564 | Frühere innere Uhr |
| 17 und 20 | je −2,719898 | Beide Quellen sind einzeln zu prüfen |
| 18 | +0,156788 | Direkter Vorgänger |
| Neues Ziel | +6,458007 | Selbst zu erfüllende Zeitgleichung |

Ein Apparat, der ausschliesslich von den Uhren an 18 und am Ziel abhängt, hat an 15 die Ableitung null. Er verfehlt die grösste Reaktion vollständig. Unser Gerät darf deshalb die ganze Vergangenheit des Ziels lesen. Bei vier weiteren alten Pflichtzeiten neben 18 und am Ziel müssen die Gleichungen einzeln aufgehen. Wir gleichen zusätzlich die Reaktion am offenen Rand 2 aus.

**Kontrollidentitäten.** Es gilt $\sum_i f_i=0$ und $\sum_i t_i f_i=19$. Die zweite Zahl ist ein Zeitmoment. Erst ein Modell mit eigener Mechanik legt eine Energie fest.

## 02 · Warum eine vorbereitete Gegenkraft scheitert {#ausschluss}

Wir wählen als Prüfwerte $a=1/64$ und $b=1/32$. Die Wahl dient dem Test zweier klar getrennter positiver Gewichte. Die frühere Lösung und alle Einstellungen vor dem Versuch sind in beiden Fällen identisch.

### Feste Gegenkraft

Für einen festen Gegenbeitrag $r$ an 15 folgt aus der Dreiecksungleichung

$$
\max(|a f_{15}+r|,|b f_{15}+r|)
\ge (b-a)|f_{15}|/2>0{,}27214945.
$$

Selbst die bestmögliche feste Einstellung hinterlässt bei mindestens einer Wahl diesen Fehler. Da das Muster der Last für einen gegebenen früheren Zustand feststeht, würde ein einzelner Skalar seine Stärke beschreiben. Für die exakte Darstellung aller 52 Zustände durch feste lineare Muster sind sechs Muster nötig. Das ist eine Rangaussage, keine Mindestzahl mechanischer Speicherzellen.

### Ausschluss für eine dynamische Klasse

Auch ein beweglicher Apparat kann scheitern. Nach Elimination der algebraischen Gleichungen seien $y$ sein vollständiger Zustand, $w$ das einzige wählbare Signal und $r$ die Reaktionsänderung einer alten Pflichtzeile. Nehme stetige, lokal in Zustand und Eingang Lipschitz-stetige Funktionen an, mit $B\ne0$ entlang des betrachteten regulären Zweigs.

$$
\dot y=f(\tau,y,w),\qquad r=A(\tau,y)+B(\tau,y)w.
$$

Exakter Ausgleich erzwingt $w=-A/B$. Damit entsteht eine Differentialgleichung für $y$ ohne freien Eingang. Aus demselben Anfangszustand folgt durch Eindeutigkeit höchstens ein stetiger Lastverlauf. Zwei frei wählbare Verläufe sind ausgeschlossen.

**Wo die Erweiterung ansetzt.** Beim neuen Gerät wirkt die gerade gewählte Stärke unmittelbar auf eine Federaufhängung. Der Apparat erhält damit beim Kontakt einen zusätzlichen Eingang. Das Gewicht wird weiterhin unabhängig variiert. Die neue Wirkung ist auf den Ausgleich abgestimmt.

## 03 · Wann eine zweite Geburt überhaupt möglich ist {#folge}

Zwei alternative Lasten am selben Ort prüfen nur die erste Entscheidung. Wir verlangen zusätzlich einen echten Nachfolger $z_1\prec z_2$. Seine Vergangenheit umfasst $S$, den ersten neuen Ort und eine Menge $X$ weiterer früherer Orte. Jeder dieser Orte muss mit seiner Vergangenheit aufgenommen werden.

### Die erste Geburt verändert die zweite Gleichung

Zwischen jedem Ort aus $S$ und dem zweiten Ziel liegt jetzt auch $z_1$. Damit ändern sich die Koeffizienten. Für $d=t_{z_2}-t_{z_1}>0$ und $X=\varnothing$ erhält man in allen 52 Fällen

$$
F_2(d)=32d^2+2Bd+C,\qquad B>9{,}67,\quad C>5{,}94.
$$

Alle Summanden sind positiv. Solange die freie Gewichtsvariation $F_2=0$ verlangt, hilft an diesem Punkt auch ein beliebig grosser Reaktionsspeicher nicht.

### Systematische Suche nach einem Anschluss

Wir prüfen alle zulässigen Ergänzungen mit höchstens zwei alten Orten und einen zusätzlichen symmetrischen Fall. Die früheren Rollen müssen sich nach dem Wachstum mit der ursprünglichen S2-Regel erneut eindeutig erkennen lassen.

| Zusätzliche alte Orte | Zweite Uhr | Frühere Rollen |
|:--|:--|:--|
| Keine, nur 3, nur 19 oder 3 und 19 | Unmöglich | Eindeutig |
| Nur 22, 3 und 22 oder 19 und 22 | Möglich | 22 verliert die eindeutige Anschlussrolle |
| 3 zusammen mit 4, 5 oder 6 | Möglich | Eindeutig |
| 3, 4, 5 und 6 gemeinsam | Möglich | Eindeutig |

Bei unveränderten Rollen sind somit mindestens zwei zusätzliche alte Orte erforderlich. Für die drei kleinsten Anschlüsse liegt $d$ zwischen $1{,}42988988$ und $1{,}42989002$. Der symmetrische Anschluss erreicht etwa $0{,}984307$ und vermeidet die Wahl eines einzelnen Kindes von 3.

Die Geometrie ist in diesem Versuch vorgegeben. Ein autonomes Gesetz für die Wahl des Anschlusses bleibt offen.

## 04 · Die Reihenfolge verändert die gespeicherte Energie {#bilanz}

Der erste Lastvektor $f_1$ wird an neu hinzukommenden Adressen mit Nullen ergänzt. Der zweite $f_2$ enthält die erste neue Uhr als Vorgänger. Mit den gewählten Stärken $\eta_1,\eta_2$ trägt der Datenteil der beiden Federn nach dem zweiten Eintrag die Energie

$$
E_{12}=\frac12\|\eta_1 f_1+\eta_2 f_2\|^2.
$$

Der gemischte Term ist $\eta_1\eta_2 f_1^\top f_2$. Für $X=\{3,4\}$ liegt das Skalarprodukt zwischen $-1590{,}797701$ und $-1590{,}797629$. Die Lasten wirken also in mehreren gemeinsamen Komponenten gegeneinander.

### Derselbe Anfangszustand bei allen vier Lastfolgen

Die Tabelle zeigt den kurzen Anschluss mit 3 und 4. Alle Energien sind dimensionslos und auf fünf Nachkommastellen gerundet. Die Differenz bezieht sich auf den Datenteil beim Vergleich der abgeschlossenen Geburten.

| Erste Wahl | Zweite Wahl | Nach 1 | Nach 2 | Differenz |
|:--|:--|--:|--:|--:|
| Klein | Klein | 0,24759 | 0,59417 | +0,34658 |
| Klein | Gross | 0,24759 | 2,41065 | +2,16306 |
| Gross | Klein | 0,99036 | 0,94856 | −0,04180 |
| Gross | Gross | 0,99036 | 2,37667 | +1,38630 |

**Klein, dann gross benötigt hier am meisten Platz.** Bei umgekehrter Reihenfolge nimmt der Datenteil weniger Energie auf, als er schon hatte. Diese Differenz verbleibt im übrigen Speicher. Beim symmetrischen Anschluss mit allen drei Kindern von 3 liegt der grösste Endwert dagegen bei zweimal gross und beträgt rund $1{,}60085$.

Wer den gemeinsamen Endwert allein als Summe zweier voneinander unabhängiger Einzelbeiträge ansetzt, macht beim kurzen Anschluss in mindestens einem Fall einen Fehler von über $0{,}09709458$. Das folgt aus der gemischten Differenz aller vier Tabellenwerte. Ein gemeinsamer Zustand oder eine getrennt bilanzierte Ausgleichsgrösse ist wesentlich.

## 05 · Wie ein Gerät beide Entscheidungen speichert {#geraet}

Der Apparat hat eine bewegte Schaltkoordinate $s$ und einen Vektor $u$ mit zwölf Datenachsen, einer Ausgleichsachse und zwei Achsen für die Zwischenablage. Die Achsen stehen für Rollen der Vorgänger und Ziele. Darin unbenutzte Einträge bleiben null. Das Gerät greift nur auf Daten der jeweils erreichten Vergangenheit und des Ziels zu.

### Drei Bewegungen mit demselben Anfangszustand

1. **Erster Kontakt.** Der Eingang legt $\eta_1$ fest. Das erste Gewicht wächst ab null. Am Ende steht auf den Datenachsen $2u_{\mathrm{Daten}}=\eta_1 f_1$.
2. **Zwischenablage.** Zwei weitere Achsen übernehmen die erste Wahl. Die Uhr und das Gewicht am ersten Ziel bleiben fest. Der externe erste Eingang ist bereits abgetrennt.
3. **Zweiter Kontakt.** Erst jetzt wird $\eta_2$ festgelegt. Aus der Zwischenablage und den nun verfügbaren Lastvektoren entsteht der gemeinsame Eintrag $2u_{\mathrm{Daten}}=\eta_1f_1+\eta_2f_2$.

Der Puffer verwendet die Einheitsrichtungen $(3/5,4/5)$ und $(0,1)$. Die lineare Abbildung $(x,y)\mapsto(-x+2y)/64$ liest daraus die erste Wahl ab. Am Ende steht die zweite Wahl zunächst allein an der Adresse $z_2$, weil die erste Geburt dort keine Last hat. Nach Abzug des zweiten Beitrags ist an $z_1$ die erste Wahl wieder lesbar. Das Gerät benötigt keine versteckte Kopie des ersten Eingangs.

### Weshalb die ursprünglichen Zeilen stimmen

Das Potential enthält $w_i F_i/2$, zwei Federn und einen Vorrat. Die gesteuerte Feder enthält zusätzlich einen Term, der proportional zu den $F_i$ ist. Sein Wert ist auf der Lösung null. Seine Ableitung kompensiert genau die Reaktionen. Nach Variation bleibt für beliebige virtuelle Uhrenänderungen

$$
d_tU=\tfrac12\sum_i(w_i-h_i\eta_i)\,d_t F_i=0 .
$$

Die Funktionen $h_i$ beschreiben die Aufschaltung. Die Zielgleichungen liefern auf der konstruierten Bahn $w_i=h_i\eta_i$. Dies berücksichtigt auch die Änderung von $F_2$ bei einer Variation der ersten neuen Uhr.

## 06 · Woher die Energie beim Schalten kommt {#energie}

Die Anfangsdaten sind für sämtliche Lasten $s=0$, $\dot s=1$, $u=\dot u=0$. Der Schalter trägt kinetische Energie $1/2$. Der vorgespannte Vorrat enthält $121/50$. Die Punkte bezeichnen Ableitungen nach einer zusätzlichen mechanischen Zeit. Eine Gleichsetzung mit der X6-Eigenzeit wird nicht vorausgesetzt.

Mit der gesteuerten Aufhängung $X_{\mathrm{F}}$ und dem Vorrat $V(s)$ lautet die gesamte Zusatzenergie relativ zum unveränderten alten Zustand

$$
\mathcal E=\frac{\dot s^2}{2}+\frac{\|\dot u\|^2}{128}
+\frac12\sum_i w_iF_i+\|X_{\mathrm{F}}-u\|^2+\|u\|^2+V(s).
$$

### Bilanz während des Vorgangs

Die Feldterme haben auf der Bahn Wert null. Zusätzlich zu jeder Zeile kommt die konstante Schalterenergie von $0{,}5$. Die Zahlen sind gerundet.

| Stellung | Beide Federn | Bewegung von $u$ | Vorrat | Gesamt |
|:--|--:|--:|--:|--:|
| Start | 0 | 0 | 2,42000 | 2,92000 |
| Erste Übernahme, Mitte | 0,60500 | 0,04523 | 1,76977 | 2,92000 |
| Erster Eintrag fertig | 2,42000 | 0 | 0 | 2,92000 |
| Umlagerung, Mitte | 1,21000 | 0,09047 | 1,11953 | 2,92000 |
| Puffer belegt | 2,42000 | 0 | 0 | 2,92000 |
| Zweite Übernahme, Mitte | 1,21000 | 0,09047 | 1,11953 | 2,92000 |
| Beide Einträge fertig | 2,42000 | 0 | 0 | 2,92000 |

Die Bewegungsgleichungen liefern zwischen den Tabellenpunkten ebenfalls exakt $73/25$. Bei der grössten Datenenergie verbleiben auf der Ausgleichsachse mehr als $0{,}00934874$. Es findet keine Nachladung statt.

Der Eingang ändert beim Ankoppeln den Potentialwert um null. Die Uhren ruhen und die Gewichtsarbeit verschwindet wegen $F_i=0$. Der Schalter läuft nachher reibungsfrei weiter. Wer ihn anhält, muss auch seine verbleibende Energie aufnehmen.

## 07 · Der Störtest trennt zwei Aussagen {#stoerung}

Im Vorgängerversuch liess sich ein nominell positives Gewicht durch eine Variablenverschiebung wirkungslos machen. Deshalb prüfen wir, ob der neue Speicher eine lastabhängige Antwort zeigt, wenn man ihn aus seiner Sollstellung verschiebt.

### Ein Eingriff an der Adresse von 18

Am Ende der ersten Geburt ändern wir ausschliesslich die Speicherkomponente $u_{18}$ um $\epsilon$. Die eingesetzte Zusatzenergie ist $2\epsilon^2$. Anschliessend prüfen wir die Zeitgleichungen durch eine virtuelle Änderung. Die erste neue Uhr bleibt fest. Die Variation an 18 beträgt eins, jene an 15 beträgt $-f_{1,18}/f_{1,15}$. Alle übrigen Komponenten sind null.

Diese Richtung $D$ ist so gewählt, dass $DF_1=0$ gilt. Jede Nachstellung des Gewichts bleibt in dieser Richtung wirkungslos. Die gestörte Feder liefert jedoch

$$
DU=2\eta_1\epsilon .
$$

Bei $\epsilon=1/1000$ kostet der Eingriff $1/500\,000$. Die Antwort beträgt für die kleine Last $1/32\,000$ und für die grosse $1/16\,000$. Sie wechselt beim Umkehren der Störung ihr Vorzeichen.

### Eine allgemeine Grenze

Betrachte ein Zusatzpotential $\sum_i w_iF_i/2+H(t,y)$ mit Gerätezustand $y$. Wenn jede kleine Störung von $y$ durch Gewichtsänderungen allein kompensierbar wäre, müsste auf jeder Richtung mit $DF_i=0$ auch $DH=0$ in einer ganzen Umgebung gelten. Differenzieren nach $y$ ergäbe $\partial_y(DH)=0$.

Hier ist diese Ableitung $2\eta_1\ne0$. Die Last hinterlässt also eine unterscheidbare Antwort. Genau diese Antwort schliesst für das Gerät den geforderten offenen Bereich vollständig ausgeglichener Störungen aus.

**Folgerung.** Wir haben eine exakte Bahn mit einer lesbaren Last und einer messbaren Reaktion im erweiterten Modell. Die resultierende Zusatzkraft an den alten Uhren verschwindet auf der ungestörten Bahn. Ein robuster Selbstausgleich für beliebige kleine Störungen ist damit widerlegt, soweit allein die Gewichte nachgestellt werden dürfen.

## 08 · Was belegt ist und was offen bleibt {#beleg}

### Umfang der Prüfung

Fünf Agenten haben Reaktionsvektor, Kausalordnung, Ausschlussbedingungen, mechanische Umschaltung und frühere Energiekonventionen gegengeprüft. Der Nachweis kombiniert analytische Rechnungen mit nach aussen gerundeten rationalen Einschliessungen. Die 52 Zustandsboxen umfassen 22 ältere Lösungen und 30 zulässige A7-Fälle. Die verworfene Lösung mit negativem Gewicht an 6 bleibt eine dokumentierte Negativkontrolle.

| Prüfung | Umfang |
|:--|:--|
| Zweite Geometrie | 11 Varianten je Zustand, auch die gescheiterten |
| Positive Kombinationen | 52 Zustände × 4 Anschlüsse × 4 Lastfolgen = 832 |
| Bewegung und Energiebilanz | Drei Polynomberechnungen mit je 29 rationalen Stellen bis Grad 28 |
| Weitere Kontrollen | 780 partielle Ableitungen, 180 Auslesetests und vier Querstörungen |

Die 832 Kombinationen sind rechnerische Fälle mit gemeinsamen Voraussetzungen. Sie ersetzen keine unabhängigen Experimente. Der Beweis für den ganzen Verlauf benutzt die Polynomidentitäten und die analytische Variation. Eine externe Replikation und eine vollständige Formalisierung in Lean stehen aus.

### Die Systemgrenze entscheidet

Die Bilanz umfasst die gesamte definierte Zusatzmechanik ab ihrer Vorbereitung. Die Erzeugung der kausalen Ordnung, die physische Herkunft der Eingänge, ein verlustbehafteter Transport, eine externe Messapparatur und das Zurücksetzen sind offen. Der geometrische S1-Wirkungsterm ändert sich um $19g_D$ und danach um $-23g_D$ oder $-26g_D$. Für diese Wirkungsdifferenzen gibt S1 keine mechanischen Energiekosten vor. Der Beweisanhang trennt beide Buchungen.

**Nächster entscheidender Versuch.** Eine zusätzliche, aus eigener Energie betriebene Regelung soll die Störung an 18 aufnehmen. Dabei müssen alle alten Gleichungen auch während der Korrektur gelten. P3 bleibt auf HOLD.

**Reproduktion.** Im entpackten Paket startet «python3 -IBS verify.py» den vollständigen lokalen Lauf einschliesslich der Vorgänger. Die Beweise und die genauen Modellgrenzen stehen in den Anhängen.

**Projektgrundlagen.** [Wirkung S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) · [Rollen S2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) · [A7-Zweige](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/579) · [Schnittstellen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/580) · [Kompensation bei einer Geburt](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/581)
