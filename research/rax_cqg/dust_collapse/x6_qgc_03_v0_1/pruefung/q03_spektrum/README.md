# X6-QGC-03 · Vom Mittenpilot zum Signalspektrum

**Rechenszenario · 23. Dezember 2026 · Hardware NOT_RUN · Integration NOT_READY · CST-DUST P3 HOLD**

Bei perfekter Phasenreferenz an der Mittenfrequenz kann eine rein quadratische Restphase mit 0,010 ps² Gruppenlaufzeitdispersion einen mittleren Winkelfehler von **3,407 mrad** erzeugen. Die spektrale Sichtbarkeit beträgt dabei noch **99,9950 %**. Für diese Zahlen gilt der zentrierte Entwurf mit 3 nm Filterbreite in beiden Armen. Die reale spektrale Phase ist offen.

## Welche Grösse der Pilot verfehlt

Sei $f$ die Frequenzabweichung des Signals in A vom 810-nm-Pilot in THz. Eine vom Pilot entfernte konstante Phase lässt die spektrale Restphase

$$
\psi(f)=2\pi f\tau+\tfrac12\beta(2\pi f)^2,\qquad
\Gamma=\langle\exp(i\psi)\rangle,\qquad E=|1-\Gamma|.
$$

$\tau$ ist die differentielle Gruppenlaufzeit in ps, $\beta$ die Ableitung dieser Laufzeit nach der Kreisfrequenz in ps². Das Mittel verwendet das normierte gemeinsame Spektrum der zugelassenen Paare. Das Szenario setzt gleiche Teilwegspektren bis auf die Phase voraus. Nach dem H/V-Tausch ist der Pilotvektor für den Pluszweig ideal $(\cos\phi,-\sin\phi)$. Das Signal ersetzt $e^{i\phi}$ durch $e^{i\phi}\Gamma$. Bei Z wird $p_0=[1+\operatorname{Re}(e^{i\phi}\Gamma)]/2$. Über alle Sollphasen beträgt der maximale absolute Fehler **E/2**. Das Verhältnis gilt für normierte Modelleingänge vor Detektoreffekten.

Als verschärftes Rechenbeispiel verwenden wir $E\le\epsilon=\sin(0{,}003)$. Die Kreisscheibe um 1 mit Radius $\epsilon$ hat vom Ursprung aus den halben Öffnungswinkel 3 mrad. Das Kriterium begrenzt den Kontrastverlust auf knapp 0,3 Prozentpunkte und den maximalen Fehler in $p_0$ auf knapp 0,15 Prozentpunkte. Es beansprucht im Grenzfall das gesamte [frühere Übertragsbudget](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/343258decaf75b0b01c490deafa396aa85b424ba/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/q02_stabil/README.md). Räumliche und schaltbedingte Fehler brauchen darin eigene Anteile. Das Beispiel ist keine experimentelle Toleranzvorgabe.

## Unabhängige Rechnung

Im [Quellmodell](quellen/spektrum.py) mit [Entwurfsdaten](quellen/original/design_inputs.json) sind $u$ die Summenabweichung und $v$ die halbe Differenz der beiden Frequenzen. Setze $f=u/2+v$, $f_B=u/2-v$, $w=au+bv$, $a=Lg/c$, $b=L\Delta n_g/c$, $K=4\ln 2$. Die Dichte ist proportional zu

$$
\exp\{-K[(u/P)^2+(f/W)^2+((f_B-D)/W)^2]\}
\left[\frac{\sin(\pi w)}{\pi w}\right]^2 .
$$

Die 10-mm-Quelle hat im Modell $g=0{,}10$ und $\Delta n_g=0{,}10515585$. Die linear umgerechneten Halbwertsbreiten sind $P=0{,}18277242$ THz für die 405-nm-Pumpe und $W=1{,}37079313$ THz bei 3 nm je Filter. Ein positiver Wellenlängenversatz des B-Filters entspricht $D<0$.

Vor der sinc²-Gewichtung sind $u,v$ unabhängige Normalvariablen mit Varianzen $U=[2K(P^{-2}+1/(2W^2))]^{-1}$ und $V=W^2/(4K)$, Mittelwerten $KUD/W^2$ und $-D/2$. Bei festem $w$ bleibt $f$ normalverteilt mit

$$
m=\bar f+\frac{aU/2+bV}{a^2U+b^2V}(w-\bar w),\qquad
S=\frac{UV(a-b/2)^2}{a^2U+b^2V}.
$$

Für $p=2\pi\tau$, $q=4\pi^2\beta$ und $z=1-iqS$ liefert quadratische Ergänzung das bedingte Mittel

$$
z^{-1/2}\exp\{i(pm+qm^2/2)-S(p+qm)^2/(2z)\}.
$$

Darüber bleibt eine eindimensionale positive Gewichtung in $w$ mit der sinc²-Funktion. Für die Massenverhältnisse bleiben die Spitzenübertragungen unverändert.

| Filter je Arm | Relative spektrale Paarmasse | τ bei E = ε in ps | β bei E = ε in ps² | τ bei 99 % Kontrast in ps | β bei 99 % Kontrast in ps² |
|---|---:|---:|---:|---:|---:|
| 3 nm | 1,0000 | 0,09404 | 0,008804 | 0,17266 | 0,16294 |
| 2 nm | 0,9325 | 0,11189 | 0,012483 | 0,20503 | 0,28451 |
| 1 nm | 0,7309 | 0,14973 | 0,022381 | 0,27389 | 0,72921 |
| 0,5 nm | 0,4411 | 0,21085 | 0,044393 | 0,38561 | 1,53487 |

Die Werte sind numerische Schnittpunkte bei jeweils nur einem Fehlerterm. Absolute Paar- und Einzelraten, Hintergrund und Detektorselektion bleiben separat zu bestimmen. Für beide Fehler gleichzeitig folgt aus $|e^{ix}-1|\le |x|$ und $|e^{ix}-1-ix|\le x^2/2$ die hinreichende Schranke

$$
E\le 2\pi|\tau\langle f\rangle|+2\pi^2\langle f^2\rangle(\tau^2+|\beta|).
$$

- Zentriert bei 3 nm gilt $\langle f^2\rangle=0{,}01726755$ THz². Damit genügt $\tau^2+|\beta|\le0{,}00880157$ ps². 0,09 ps und 0,008 ps² erfüllen einzeln das Beispielkriterium. Zusammen ergeben sie 0,19226 Prozentpunkte maximalen Fehler.
- Bei 3 nm und einem um +1 nm verschobenen B-Filter sinkt der einzelne τ-Schnittpunkt auf 0,01778 ps. Die Partnerselektion verschiebt das mittlere Signal um +0,02684 THz. Eine unabhängige Prüfung des A-Filters allein würde diesen Effekt übersehen.

## Was spektrale Kontrollen leisten

Für $\tau=0$ und $\beta=1/\pi$ ps² zeigen die drei Proben bei −1, 0 und +1 THz alle den Zeiger +1. Bei $\pm1/\sqrt 2$ THz beträgt er −1. Zwei schmale, dort gleich verteilte Linien können die Sollkurve nahezu umkehren. Mit zusätzlichem halbem Gewicht in der Mitte kann der Kontrast vollständig verschwinden. Im regulären 3-nm-Modell liefert dieselbe Phase $\Gamma=0{,}970536+0{,}084693i$ und bis zu **4,4836 Prozentpunkte** Fehler.

Eine belastbare Kontrolle benötigt zusätzliche Information zwischen den Frequenzproben. Sei $T(f)$ der komplexe normierte Übertrag mit $|T|\le1$. Die lineare Interpolation der Proben $\hat T_j$ auf dem Band $[-F,F]$ mit Abstand $h$ hat für $\sup|T''|\le M$ einen Interpolationsfehler von höchstens $Mh^2/8$ für die exakten Stützwerte. Sei $\hat A_j$ das Integral der jeweiligen linearen Hutfunktion unter dem geschätzten Spektrum, mit nichtnegativen Gewichten und Summe höchstens 1. Bei simultanem Kalibrierfehler $\eta$, Gewichtsfehler $\sum|\hat A_j-A_j|\le d$ und Aussenmasse höchstens $\rho$ folgt

$$
E\le\left|\sum_j\hat A_j(\hat T_j-1)\right|+Mh^2/8+\eta+2d+2\rho.
$$

Für $T=e^{i\psi}$ genügt $M=\sqrt{q^2+(|p|+|q|F)^4}$. Bei $\tau=0{,}05$ ps, $\beta=0{,}005$ ps², $F=1$ THz und 3-nm-Filtern betragen $M\approx0{,}32778433$ THz⁻² und $\rho\approx0{,}000212826$. Setzt man $\eta=0{,}0002$ und $d=0{,}00005$ an, liefern 17 gleichmässige Stützstellen die obere Schranke 0,0035231 und 33 Stellen 0,0028280. Das betrifft die Nachweisbarkeit der Grenze. Die wahre Modellabweichung bleibt gleich.

Vor einem Bestätigungslauf sind die komplexen Quadraturen je Stellung und Eingangszeichen einschliesslich des Übertrags vom Abgriff bis zur Signalanalyse unabhängig zu bestimmen. Die spektralen Gewichte müssen zur tatsächlichen Partnerselektion passen. Eine Krümmungsgrenze lässt sich aus endlich vielen Phasenpunkten allein nicht garantieren. Ohne unabhängige Belege für Krümmung, Aussenmasse, Kalibrierung und Gewichte bleibt diese Kontrolle offen.

## Nachrechnung

`python3 -IBS spektral.py` unter Python 3.12. [Lauf.txt](Lauf.txt) enthält die Referenz. Die Dateien in `quellen` sind unveränderte Auszüge aus [X6-QGC-02](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/343258decaf75b0b01c490deafa396aa85b424ba/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/original). Der Prüfer lädt die frühere lineare Rechnung nur zum Vergleich. Er vergleicht 18 lineare Punkte, berechnet sechs Szenarien zusätzlich direkt in zwei Dimensionen auf je zwei Gittern und variiert Schrittweite sowie Integrationsbereich der eindimensionalen Summe. Die numerische Konvergenz liefert keine Unsicherheitsgrenze für reale Optik.

