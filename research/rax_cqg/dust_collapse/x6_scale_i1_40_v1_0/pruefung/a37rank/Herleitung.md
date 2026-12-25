# I1.37 · Wenn bei 19 auch der Quellenanteil unbekannt ist

**Eine zweite, getrennte Eingabefrage.** Kennt Ereignis 19 den Zweig, D, den Quellenanteil a und das exakte Gewicht bei 16, bestimmt dieses Gewicht über die strikte Monotonie in I1.36 den Versatz. Was ändert sich, wenn a beim Leser fehlt? In diesem Zusatzversuch dürfen a und der Versatz gemeinsam variieren. Der Versuch in I1.36 mit festem a bleibt davon unberührt.

## Ein ganzer Bereich identischer Eingaben

Im Modus L bleiben W = 2049, D, Zweig, Zeitäste und Ordnung mit allen Endverbindungen fest. Auf dem Quadrat $[-1,1]^2$ setzen wir

$$
\alpha=a/(1{,}5\cdot10^{-9}),\qquad
b=(\delta-\delta_0)/10^{-14},\qquad
x=w_{16},\qquad y=w_{19}.
$$

Der Mittelpunkt $\delta_0$ ist $896\cdot10^{-14}$ in N25 und $505\cdot10^{-14}$ in N26. Für jedes zugelassene D zwischen 1941 und 1942,75 sind alle vier partiellen Ableitungen von x und y nach $\alpha,b$ positiv. Über das ganze Quadrat gilt $20\sup x_\alpha < \inf x_b$. Also liegt $x(0,0)$ für jedes $\alpha$ strikt zwischen $x(\alpha,-1/20)$ und $x(\alpha,1/20)$. Stetigkeit und Monotonie liefern genau einen Versatz $b(\alpha)$ dazwischen mit unverändertem $x(0,0)$.

Die strikten Vorgänger von 19 sind 0, 1, 2, 15 und 16. Die Uhren und Gewichte der ersten vier sind konstant, ebenso die Vorgabe bei 2. Die Uhren 16 und 19 folgen nacheinander aus ihren Dichtegleichungen mit eindeutiger Wahl des Astes negativer Ableitung. Darin stehen ausschliesslich dieselben früheren Uhren und unveränderten Kopplungen. Der veränderte Quellterm betrifft 17, 20 und 22 ausserhalb dieser Vorgängermenge. Auf der konstruierten Kurve stimmt nun auch das Gewicht bei 16 exakt überein. Als Eingaben gelten hier diese lokalen Uhren und Gewichte, der Zweig und D. Ein gesondertes Register für a oder später bestimmte Einzelreaktionen sind ausgeschlossen.

## Unterschiedliche Sollwerte trotz gleichen Gewichts bei 16

Durch implizites Ableiten bei festem x erhält man

$$
-\left.\frac{dy}{d\alpha}\right|_x
=\frac{x_\alpha y_b}{x_b}-y_\alpha
=\frac{\det\big(\partial(x,y)/\partial(\alpha,b)\big)}{x_b}.
$$

| Zweig | Strikte untere Schranke | Strikte obere Schranke |
|---|---:|---:|
| N25 | 1,5160 × 10⁻¹⁰ | 1,5163 × 10⁻¹⁰ |
| N26 | 1,5249 × 10⁻¹⁰ | 1,5251 × 10⁻¹⁰ |

Die Schranken gelten überall im Quadrat. Die Abbildung hat Rang zwei. Insbesondere kann eine einzige glatte skalare Nachricht mit einem glatten Decoder die beiden Werte nicht allein aus D und Zweig rekonstruieren, da die Ableitung einer solchen Zusammensetzung höchstens Rang eins hat. Zwei reelle Angaben, etwa $\alpha,b$, genügen im festgelegten stationären Modell. Die Rangschranke gilt für diesen glatten Faktorisierungsansatz. Sie gibt keine absolute Grenze für beliebige Kodierungen reeller Zahlen.

## Scharfer Nachrichtenbedarf bei Ereignis 19

Für $\varepsilon=10^{-11}$ und exakt bekanntes x sind im ungünstigsten Fall **16 verschiedene Meldungen** nötig und hinreichend, um y mit höchstens diesem absoluten Fehler anzugeben. Entsprechend braucht ein Code mit fester Wortlänge vier Bit.

* Auf der Kurve zu $x(0,0)$ durchläuft y ein Intervall mit Länge grösser als $2\cdot15\varepsilon$. Fünfzehn Werte mit Fehlerradius $\varepsilon$ können es nicht überdecken. Für exakte Wiedergabe reicht überhaupt kein endliches Alphabet.
* Umgekehrt kann der Sender allein aus $\alpha$ eines von 16 gleich breiten Teilintervallen angeben. Für das empfangene x ist die Menge möglicher $\alpha$ durch $x(\alpha,-1)\le x\le x(\alpha,1)$ gegeben. Sie ist ein geschlossenes Intervall, weil beide Grenzfunktionen streng wachsen. Der Leser projiziert die Mitte des gemeldeten Teilintervalls auf dieses zulässige Intervall. Der Fehler in $\alpha$ ist dadurch höchstens $1/16$. Bei diesem Ersatzwert wird b eindeutig aus x bestimmt. Der Fehler von y bleibt unter $1{,}5251\cdot10^{-10}/16<\varepsilon$. Die Randpunkte folgen durch Stetigkeit.

Diese Aussage betrifft einen idealen Leser, der die stationäre Abbildung kennt und x exakt erhält. Sie klärt weder die Erzeugung dieses Gewichts noch die Kosten eines realen Übertragungskanals.

## Rationale Kontrolle

Im entpackten Paket führt `python3 -IBS a37rank/test.py` den Zusatztest aus. Er übernimmt die Vollsysteme und die geprüfte Kontraktion aus I1.36. Für die Korrektur $v=F(v,p)$ mit Parametern p liefert die Summe der Beträge der abgeleiteten Monome auf der Box eine obere Schranke $P_i$ für jede partielle Parameterableitung von $F_i$ bei festem v. Die Radien $r_i$ und die Kontraktionsschranke q liefern

$$
\|\partial_p v\|_r\le \frac{\max_i P_i/r_i}{1-q},\qquad
|\partial_p v_k|\le P_k+q r_k\frac{\max_i P_i/r_i}{1-q}.
$$

Zur Steigung des affinen Zentrums wird dieser Fehler beidseitig hinzugerechnet. In der Quotientenformel werden die positiven Faktoren jeweils durch ihre ungünstigsten Intervallgrenzen ersetzt. Alle Schranken und Vergleiche erfolgen mit Brüchen. Interne Modellprüfung. **P3 HOLD.**
