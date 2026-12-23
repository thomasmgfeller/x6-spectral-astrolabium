# I1.15 · Was die lokalen Felder bei 16 und 19 bestimmen

**Selbst mit der festen Paarregel reichen die bisherigen Uhren, Gewichte und Reaktionen in U für keines der beiden Gewichte aus.** Bei 19 gilt das sogar dann, wenn das wahre Gewicht bei 16 bereits bekannt ist. Das Ergebnis hängt davon ab, welche Präparationsdaten die Ereignisse zusätzlich empfangen.

## Vergleichsbedingungen

Es gelten die sechs Referenzfamilien der offenen Variante A. Der Leser kennt den Modus, den Zweig $s$, die Paarregel, alle Felder und Sollreaktionen in seiner strikten Vergangenheit sowie die Schalterausgaben bei 2. Zunächst gilt $W=2049$. Gesondert untersuchen wir ein ungemeldetes, unabhängig einstellbares $W$ zwischen 2048,99 und 2049,01. Der Schalter liefert auch dann den nominellen Bilanzwert 2049.

Die Vergangenheiten sind $P_{16}=\{0,1,2,15\}$ und $P_{19}=P_{16}\cup\{16\}$. Auf $P_{16}$ sind Uhren und Gewichte fest. Die Zeitgleichungen bei 16 und 19 haben je dieselben Vorgängerdaten für die Uhr. Ihr halber Ableitungswert liegt an der Lösung unter $-0{,}99$. Damit ist die gewählte Wurzel jeweils eindeutig. Ein zusätzliches Feld in $P_{19}$ kann die Fälle unterscheiden, nämlich $x=w_{16}$.

Der Schalter identifiziert $D$ in L und B durch das bei festem $s$ streng affine $J_2$. In U sind alle Schalterdaten einschliesslich $J_0,J_1,J_2$ unabhängig von $D$. Der Parameter $a$ beeinflusst die Quellen bei 17, 20 und 22 ausserhalb beider Vergangenheiten. **Eine eigene Übertragung von $D$ und $a$ ist zusätzliche Information.** Der Ausschluss gilt nur bei fehlenden Angaben. Die vollständige Präparation mitsamt $W$ und der festen Paarregel bestimmt die stationäre Referenz.

## Vergleich bei 16

Bei festem $D=1941$ und $W=2049$ variiert nur $a$ von $-A$ bis $+A$, wobei $A=1{,}5\cdot10^{-9}$. Alle Angaben auf $P_{16}$ bleiben gleich. In allen sechs Familien gilt $x_a>12{,}96$. Die zwei stationären Lösungen haben deshalb Gewichte bei 16 im Abstand von mehr als $3{,}888\cdot10^{-8}$. Für jede gemeinsame Antwort beträgt der grössere Fehler mehr als $1{,}944\cdot10^{-8}$.

## Zwei vollständige Lösungen mit identischem x

Seien $d=D/10^6$ und $y=w_{19}$. Alle Vergleichsrechnungen verwenden den ganzen stationären Stamm mit 33 bzw. 35 Gleichungen und festem Endgewicht $2^{-20}$. Eine Aufteilung in zwei gleiche Enden mit identischen Eltern und gleicher Uhr bewahrt alle inneren Beiträge.

In U wählen wir $x_*=x(1941/10^6,0,2049)$. Für jedes $a\in[-A,A]$ gibt es genau ein $d(a)$ im erlaubten Bereich mit $x(d(a),a,2049)=x_*$. Denn $x_d<0$ und die Änderung von x durch a ist kleiner als die garantierte Änderung bis zum näheren d-Rand. Stetigkeit und strikte Monotonie sichern die Gleichheit exakt. Auf dieser Kurve gilt
$$
\frac{dy}{da}=y_a-y_d\frac{x_a}{x_d}\in(-0{,}101673,-0{,}101072).
$$

Die Tabelle gibt abgerundete Werte für $D(-A)$ und $D(A)$ mit Intervallbreite $10^{-10}$. Die letzte Spalte begrenzt den Abstand zwischen den beiden Gewichten bei 19.

| Stamm | $D(-A)$ ab | $D(A)$ ab | $10^{10}[y(-A)-y(A)]$ |
|---|---:|---:|---:|
| N25 | 1940,9999780971 | 1941,0000219028 | (3,0323554 bis 3,0323555) |
| N26 | 1940,9999779692 | 1941,0000220307 | (3,0499821 bis 3,0499822) |

Jede gemeinsame Schätzung verfehlt mindestens einen der beiden Werte um mindestens den halben Abstand. Bei gleichem frühem Zufallsgesetz gilt das auch für den grösseren erwarteten Absolutfehler. Bei verborgenem freiem $W$ gilt eine zweite Konstruktion in **allen sechs Familien**. Nun bleibt $D=1941$ fest, $W(a)$ hält x konstant. Mit W anstelle von d liegt die obige Ableitung zwischen $-0{,}104$ und $-0{,}101$. Bei bekanntem W in L und B dagegen bestimmen $D,W,x$ wegen $x_a>0$ das fehlende a eindeutig.

## Wie viele zusätzliche Meldungen genügen?

Die Zahlen gelten pro Empfänger für die absoluten Fehlerziele $e_x=2{,}2\cdot10^{-9}$ und $e_y=5{,}3\cdot10^{-11}$. Bei 19 ist x exakt gegeben. Eine mögliche Meldung bedeutet null zusätzliche Bit. Die beiden Spalten eines Falls sind getrennte Aufgaben. Der informierte Sender darf die Präparation und das stationäre Lösungsverfahren verwenden.

| Familie | x, W bekannt | y, W bekannt | x, W verborgen | y, W verborgen |
|---|---:|---:|---:|---:|
| L oder B, N25 | 9 | 1 | 23 | 3 |
| L oder B, N26 | 10 | 1 | 23 | 3 |
| U, N25 | 514 | 3 | 528 | 3 |
| U, N26 | 520 | 3 | 534 | 3 |

Für x haben die Ableitungen nach den verborgenen Angaben feste Vorzeichen. Das Bild ist ein Intervall. Seine halbe Breite liegt zwischen den Summen der jeweiligen Eingangsradien mal kleinster bzw. grösster absoluter Steigung. Für jede eingetragene Zahl k liegen beide Grenzen strikt zwischen $(k-1)e_x$ und $ke_x$. Damit scheitern $k-1$ Meldungen und k gleich breite Zellen mit Mittelpunktantwort genügen.

Für y hat das Bild auf jeder oben konstruierten Kurve die Länge $>4e_y$. Zwei Antworten können es nicht abdecken. Drei genügen durch die folgende explizite Rechnung. Für L und B setzen wir $\lambda=0{,}0248$. In U wählt der Prüfer $\lambda$ so, dass der Beitrag von d zu $z=y-\lambda x$ klein wird. Wir verwenden die Mittelpunkte $c_a,c_W$ der Ableitungsintervalle von z. Der Bezugspunkt c hat $a_c=0,W_c=2049$ und den bekannten D-Wert, in U die Mitte des D-Bereichs. Es gilt gleichmässig
$$
|z-z_c-c_a a-c_W(W-2049)|<2\cdot10^{-14}.
$$
Der Sender rundet $c_a a+c_W(W-2049)$ auf den nächsten Wert in $\{-h,0,h\}$ mit $h=1{,}05\cdot10^{-10}$. Der Betrag vor Rundung liegt unter $3h/2$. Der Empfänger addiert die Meldung zu $y_c+\lambda(x-x_c)$. Der Gesamtfehler bleibt selbst mit einem x-Fehler bis $10^{-11}$ unter $e_y$. Der Bezugspunkt wird aus dem Modell berechnet. Die Zählung belegt keine physikalische Übertragung.

**Vorsicht bei gerundetem x.** Die gröbere Zusage $|\Delta x|<e_x$ allein genügt in U selbst bei bekanntem a und W und fehlendem D nicht für die y-Toleranz. Zwei x-Werte im Abstand $4{,}39\cdot10^{-9}$ erlauben dieselbe Anzeige in ihrer Mitte. Wegen $y_d/x_d>0{,}02463$ liegen die y-Werte mehr als $2e_y$ auseinander. Das gilt für eine Fehlerschranke ohne zusätzliche Kenntnis eines Rundungsgesetzes.

## Nachrechnung

[Der Prüfer](informationsgrenze.py) berechnet die sechs Kontraktionsboxen und die Ableitungen nach der Methode aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/quellen.md) neu. Die Lösung liegt in einer zulässigen Box mit Bildschranke unter 0,801 und Kontraktionszahl unter 0,057. Für die Ableitungen wird die lineare Gleichung des differenzierten Fixpunkts mit rationalen Restintervallen eingeschlossen. Die Endwerte der Kurven folgen durch wiederholte Anwendung des Mittelwertsatzes. Alle Dezimalgrenzen werden mit Brüchen geprüft. Aufruf im entpackten Archiv mit `python3 -IBS informationsgrenze.py`.
