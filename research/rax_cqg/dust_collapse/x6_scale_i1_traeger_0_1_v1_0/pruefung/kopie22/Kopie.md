# I1.22 · Mechanische Kopie und lokale Rückstellung

**Eine klassische Kopie mit echter Rückwirkung ist unter zusätzlichen Annahmen möglich.** Zwei Koordinaten je Bit genügen für ein autonomes Lesegatter. Nach einer Zeiteinheit trägt ein vorbereitetes Ziel das Quellbit. Die Quelle kehrt exakt zum Ausgangszustand zurück. Nach zwei Zeiteinheiten ist das Ziel wieder leer, falls das Gatter ungestört weiterläuft. Im Minuszweig trägt die Quelle zur Halbzeit zwölf Dreizehntel der mechanischen Paarenergie als Bewegungsenergie.

Die Konstruktion verwendet neue Freiheitsgrade. Die Wörter stammen aus der [Quantisierung von I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/Genauigkeit.md). Wir behandeln bereits vorbereitete klassische Zeichen. Erfassung des reellen Quellenanteils, Bereitstellung der leeren Speicher, Zeitsteuerung einer Folge von Gattern und physische Realisierung des Rechners bleiben eigene Aufgaben. Alle Energien und Zeiten gelten in Modelleinheiten.

## 1. Eine einzige feste Hamiltonfunktion

Ein Bit $b$ wird durch das Vorzeichen $(-1)^b$ bei verschwindendem Impuls dargestellt. Der Wert $+1$ ist die logische Null. Anfangs seien $x=\sigma$ und $y=\tau$ mit $\sigma,\tau\in\{-1,+1\}$. Die Masse beider Koordinaten beträgt $m>0$. Die zwei Matrizen sind

$$
K_+=\begin{pmatrix}7&3\sqrt3\\3\sqrt3&13\end{pmatrix},\qquad
K_-=\begin{pmatrix}21&4\sqrt3\\4\sqrt3&13\end{pmatrix}.
$$

Für eine weltweit definierte Kraft setzen wir

$$
B(u)=35u^4-84u^5+70u^6-20u^7,\qquad
G(u)=u-\tfrac52u^4+3u^5-u^6
$$

auf $[0,1]$. Ausserhalb wird B links durch null und rechts durch eins fortgesetzt. Es gelten $\chi_+(x)=B(8x+1/2)$ und $\chi_-=1-\chi_+$. Die ungerade Sättigungsfunktion h ist für $z\ge0$ definiert durch

$$
h(z)=\begin{cases}
z&0\le z\le5/4,\\
5/4+G(2z-5/2)/2&5/4<z<7/4,\\
3/2&z\ge7/4.
\end{cases}
$$

Mit $v_r=(h(x-r),h(y))^\mathsf{T}$ für $r=\pm1$ lautet die Hamiltonfunktion eines Paars

$$
H=\frac{p_x^2+p_y^2}{2m}+V,\qquad
V=m\pi^2\sum_{r=\pm1}\chi_r(x)Q_r,\qquad
Q_r=\tfrac12 v_r^\mathsf{T}K_r v_r.
$$

Beide Matrizen sind positiv definit. Die Gewichte sind nichtnegativ und summieren sich zu eins. Somit ist $H\ge0$ und die Hesse-Matrix in den Impulsen ist die positive Matrix $I/m$. Welche lokale Feder wirkt, bestimmt die tatsächliche Lage x. Das Gatter benötigt keine von a abhängige externe Wahl. Das Vorzeichen $\sigma$ bezeichnet hier ein Speicherbit. Der spätere Schalter wird mit $s$ bezeichnet.

## 2. Kraft und Regularität

Die Anschlusswerte von B und den ersten drei Ableitungen sind $(0,0,0,0)$ und $(1,0,0,0)$. Für G sind es $(0,1,0,0)$ und $(1/2,0,0,0)$. Daher ist V global $C^3$ und die Kraft $C^2$. Aus $B'=140u^3(1-u)^3$ und $G''=-30u^2(1-u)^2$ sowie $u(1-u)\le1/4$ und $|1-2u|\le1$ folgen die Betragsgrenzen

| Funktion | Wert | Ableitung 1 | Ableitung 2 | Ableitung 3 |
|---|---:|---:|---:|---:|
| $\chi_r$ | 1 | 35/2 | 1 680 | 107 520 |
| $h$ | 3/2 | 1 | 15/4 | 60 |
| $Q_r$ | 54 | 72 | 318 | 4 860 |
| $V/(m\pi^2)$ | 54 | 1 017 | 96 078 | 6 570 090 |

Für mehrere Argumente gilt jede Grenze pro partieller Ableitung der angegebenen Gesamtordnung. Beispielsweise ist $|B'''|\le210$ wegen $B'''=840u(1-u)[(1-2u)^2-u(1-u)]$. Die dritte Tabellenzeile folgt durch die Produktregel auf zwei h-Faktoren mit halber Summe der absoluten Matrixeinträge kleiner als 24. Bei der vierten Zeile verwendet man für den Anteil ohne Ableitung von $\chi$ die konvexe Kombination. Bei jeder Ableitung von $\chi_+$ bleibt die Differenz der Q-Terme. Ihr Betrag ist höchstens 54, der ihrer Ableitungen höchstens zweimal die jeweilige Tabellengrenze.

Für die Kraft selbst genügt eine schärfere Abschätzung. Aus den Matrixzeilen folgen $|\partial_xQ_r|\le42$ und $|\partial_yQ_r|\le30$. Damit gilt im ganzen Phasenraum

$$
|F_x|\le(42+54\cdot35/2)m\pi^2=987m\pi^2,\qquad
|F_y|\le30m\pi^2,\qquad
\|F\|_2<988m\pi^2.
$$

Die Ableitungsgrenzen sichern globale Lipschitz-Stetigkeit der Bewegungsgleichungen bei fester Masse. Die endliche Energie jedes Ausgangszustands bleibt im autonomen Gatter erhalten.

## 3. Exakte Bahn, Auslese und Rückwirkung

Im Bereich $|x-\sigma|<15/16$ und $|y|<5/4$ ist nur der Zweig $\sigma$ aktiv und die Sättigung unverändert linear. Mit $q=(x-\sigma,y)^\mathsf{T}$ und $\Omega=\pi\sqrt{K_\sigma}$ gilt $\ddot q=-\Omega^2q$. Die beiden Kreisfrequenzen sind $l\pi,h_*\pi$. Die Tabelle nennt zusätzlich das Gewicht r des höheren Modus in y.

| $\sigma$ | $l$ | $h_*$ | $r$ |
|---|---:|---:|---:|
| +1 | 2 | 4 | 3/4 |
| −1 | 3 | 5 | 1/4 |

Mit $C_n(t)=\cos(n\pi t)$ folgt aus den beiden Eigenprojektoren für $q_0=(0,\tau)^\mathsf{T}$ und $p_0=0$

$$
x(t)-\sigma=\frac{\sqrt3\,\tau}{4}(C_{h_*}(t)-C_l(t)),\qquad
y(t)=\tau[(1-r)C_l(t)+rC_{h_*}(t)].
$$

Der Betrag der ersten Auslenkung ist höchstens $\sqrt3/2$, der zweiten höchstens eins. Die Bahn bleibt also für alle Zeiten im angegebenen Bereich und löst die volle Hamilton-Gleichung. Bei $t=1$ verschwinden die beiden Sinuswerte und beide Kosinuswerte sind gleich $\sigma$. Das ergibt

$$
(\sigma,\tau,0,0)\longmapsto(\sigma,\sigma\tau,0,0).
$$

Auf Bits ist das $(b,c)\mapsto(b,b\mathbin{\oplus}c)$. Bei $c=0$ entsteht die Kopie. Jedes Bitpaar hat die Energie $E_*=13m\pi^2/2$, unabhängig von beiden Vorzeichen. Der anfängliche Kraftbeitrag auf die Quelle ist $-m\pi^2(K_\sigma)_{12}\tau\ne0$.

Bei $t=1/2$ ist die Bilanz besonders einfach. In der Tabelle sind alle Einträge durch $m\pi^2/2$ geteilt. Der gemischte Term ist die Kopplungsenergie $m\pi^2(K_\sigma)_{12}(x-\sigma)y$.

| $\sigma$ | Kinetik x | Kinetik y | Feder x | Feder y | Gemischt | Summe |
|---|---:|---:|---:|---:|---:|---:|
| +1 | 0 | 0 | 21/4 | 13/4 | 9/2 | 13 |
| −1 | 12 | 1 | 0 | 0 | 0 | 13 |

Im Minuszweig gilt dort $x=\sigma$, $y=0$, $\dot x=-2\sqrt3\pi\tau$, $\dot y=\pi\tau$. In beiden Zweigen liegt bei $t=1$ die volle Energie wieder im quadratischen y-Term. Bei $t=2$ sind alle vier Ausgangswerte wiederhergestellt. Das Ergebnis ist im laufenden Gatter nur zeitweise als Kopie verfügbar.

## 4. Störungen und freie Endlage

Die Lösung mit zusätzlichem Anfangsfehler $\delta q$ und Geschwindigkeit $v_0=p_0/m$ weicht von der Idealbahn um

$$
\cos(\Omega t)\delta q+\Omega^{-1}\sin(\Omega t)v_0
$$

ab. Bei $\|\delta q\|_2\le1/40$ und $\|v_0\|_2\le1/4$ ist der Betrag höchstens $1/40+1/(8\pi)$. Zusammen mit den obigen Auslenkungen bleiben die Grenzen $15/16$ und $5/4$ strikt gewahrt. Die Lösung ist daher im ganzen Schlauch gültig. Bei einer Zeiteinheit werden die Anfangsfehler relativ zum idealen Endzeichen genau zu $(\sigma\delta q,\sigma p_0)$. Die analogen Abweichungen bleiben erhalten. Eine logische Rückstellung erzeugt keinen mikroskopisch gereinigten Speicher.

**Gemischte Randbedingung.** Fixiere jetzt $q(0)=q_0=(0,\tau)^\mathsf{T}$. Die Endlage bei $\Delta$ sei frei. Die natürliche Randbedingung lautet $p(\Delta)=0$. In der eben geprüften Menge $\|v_0\|_2\le1/4$ gibt es für jedes $|\Delta-1|\le1/1024$ genau eine solche Bahn. Denn

$$
p(\Delta)/m=-\Omega\sin(\Omega\Delta)q_0+\cos(\Omega\Delta)v_0.
$$

Alle Eigenwerte der Kosinusmatrix haben im Betrag mindestens $c=1-(5\pi/1024)^2/2>0{,}9998$. Einzige Möglichkeit und tatsächlich zulässige Lösung ist

$$
v_0=\Omega\tan(\Omega\Delta)q_0,\qquad
\|v_0\|_2\le(5\pi)^2/(1024c)<1/4.
$$

Am Ende ist $q(\Delta)=\cos(\Omega\Delta)^{-1}q_0$, sein Abstand zu $\sigma q_0$ also höchstens $1/c-1<0{,}00012$. Bei exakt einer Zeiteinheit ist der Anfangsimpuls null. Für eine abweichende Dauer verlangt die Endbedingung im Allgemeinen einen geänderten Anfangsimpuls. Eine unbekannte Störung wird dadurch nicht im Voraus kompensiert. Die Eindeutigkeit bezieht sich auf den geprüften Bereich und die Endimpulse. Bei $\Delta=1$ hängt die Endlage im Bereich überhaupt nicht vom Anfangsimpuls ab.

## 5. Wirkung und Energie pro Register

Auf der stationären Bahn im linearen Bereich ist der Lagrange-Ausdruck die Zeitableitung von $m q^\mathsf{T}\dot q/2$. Aus $p(\Delta)=0$ erhält man

$$
I_\sigma(\Delta)=-\frac m2q_0^\mathsf{T}\Omega\tan(\Omega\Delta)q_0,\qquad
I_\sigma'(\Delta)=-\frac m2q_0^\mathsf{T}\Omega^2\sec^2(\Omega\Delta)q_0=-E_\sigma(\Delta).
$$

Bei $\Delta=1$ sind der Wert und die zweite Ableitung null, die erste Ableitung beträgt $-E_*$. Für $\eta=\Delta-1$ folgt

$$
I_\sigma(1+\eta)=-E_*\eta-\frac{m\pi^4}{6}(K_\sigma^2)_{22}\eta^3+O(\eta^5).
$$

Der Faktor im dritten Grad ist 196 bzw. 217. Somit ist eine allgemeine Unabhängigkeit vom gespeicherten Zeichen bei abweichender Dauer ausgeschlossen. Eine reine Zeitstreckung der ursprünglichen Bahnform ergäbe $E_*(1/\Delta-\Delta)/2$, denn die mittleren kinetischen und potenziellen Energien betragen je $E_*/2$. Bei einer Zeiteinheit stimmen Wert und Steigung überein, die zweite Ableitung der gestreckten Vergleichsbahn beträgt jedoch $E_*$.

Für 19 parallele Paare beträgt die mechanische Energie $E=19E_*=247m\pi^2/2$. Die Wahl $m=w_1/(19\cdot13\pi^2)$ ergibt $E=w_1/2$. Ein zusätzlicher konstanter Hamilton-Term $B=w_1/2$ erhöht die aktive Energie auf $E+B=w_1$. Die Gesamtwirkung $\sum I_\sigma-B\Delta$ hat bei einer Zeiteinheit den Wert $-w_1/2$ und die Steigung $-w_1$. Sie stimmt dort mit $-w_1\Delta^2/2$ bis zur ersten Ableitung überein. Die zweite Ableitung ist null gegenüber $-w_1$ beim ursprünglichen Term. Die Massenwahl und der konstante Beitrag sind zusätzliche Festlegungen.

**Ruhender Speicher und Schaltarbeit.** Ein konkreter separater Ruhemodus benutzt die gleiche Kinetik und für jede Koordinate z das Potenzial

$$
V_0(z)=\frac{m\pi^2}{2}\sum_{r=\pm1}\chi_r(z)h(z-r)^2.
$$

Es hat bei beiden Zeichen stabile Minima der Energie null und denselben Glattheitsnachweis. Beim idealen augenblicklichen Wechsel vom Ruhemodus zum Lesegatter an einem Sollwort beträgt die Arbeit am System $+E$, bei Rückkehr nach einer Zeiteinheit $-E$. Mit dem eigens zugeschalteten B sind es $+(E+B)$ und $-(E+B)$. Die gemischte Kopplungsenergie verschwindet an beiden Schaltpunkten. Für einen ideal rückgewinnenden Steller ist die Nettoarbeit null. Er muss den vollen Betrag verfügbar halten. Bei drei solchen Läufen mit zwischenzeitlicher Ruhe betragen zugeführte und zurückgegebene Arbeit jeweils dem Betrag nach $3(E+B)$, falls B jedes Mal mitgeschaltet wird. Ein dauernd vorhandener Energieoffset zählt zu keiner Umschaltarbeit.

Diese Bilanz setzt unveränderte Lage und Impulse beim Potenzialwechsel voraus. Die räumlichen Kräfte bleiben beschränkt. Der ideale Zeitschalter hat keine nachgewiesene endliche Schaltleistung. Ein autonomer Steller für mehrere Gatter, Temperatur, Dämpfung, Präparationskosten und Verluste sind damit nicht bestimmt.

## 6. Wer behält die Information?

Sei $X$ ein Codewort, $0$ ein vorbereitetes Nullwort und $\oplus$ das bitweise XOR. Die Rollen Q, T und L bedeuten Quelle, Träger und lokaler Leser. Ein Lauf auf Q und T und zwei lokale Läufe auf T und L ergeben bei passend geschalteten Gattern

$$
(X,0,0)\ \longrightarrow\ (X,X,0)\
\longrightarrow\ (X,X,X)\
\longrightarrow\ (X,0,X).
$$

Im letzten Schritt steuert L den Träger T. Der Rückgriff auf Q entfällt. Der Träger kann an seinem Empfangsort zurückgestellt werden, solange der Leser die Information behält. Der Transport zwischen getrennten Orten ist in dieser lokalen Rechnung vorausgesetzt. Ein unbekannter Anfangsinhalt $Z$ des Lesers führt dagegen aus $(T,L)=(X,Z)$ über $(X,X\oplus Z)$ zu $(Z,X\oplus Z)$. Der alte Leserinhalt bleibt erhalten. Eine Kopie ohne bekanntes Ziel wäre in diesem Verfahren nicht gesichert.

Für beliebige Verteilungen des Wortes hat die Dreiergruppe an allen vier Sollzuständen die diskrete Shannon-Entropie $H(X)$. Bei Gleichverteilung auf sämtlichen $2^{19}$ Wörtern sind es 19 Bit. Zwei identische Kopien haben jeweils dieselbe Einzelentropie und teilen die gesamte Information. Die gemeinsame Entropie vergrössert sich beim Kopieren nicht.

**Lokale Grenze.** Sind nur T und bekannte Hilfszustände zugänglich, wäre eine vollständige Rückstellung aller lokalen Zustände auf dieselbe Konfiguration für mehrere X nicht injektiv. Das widerspricht der Eindeutigkeit des Hamilton-Flusses in beide Zeitrichtungen, selbst wenn eine ferne Kopie existiert. Bei 524 288 möglichen Wörtern muss die verbleibende lokale Umgebung mindestens ebenso viele Endzustände unterscheiden können. Auch kontinuierliche Restbewegungen oder ein Steller können diese Information tragen. Bei beibehaltenen lokalen Seitendaten Y und zunächst festem Hilfszustand muss ein Restregister für jeden Wert von Y die zugehörigen möglichen X unterscheiden. Für eine deterministische umkehrbare Abbildung $(X,Y,0)\mapsto(0,Y,R)$ folgt genau $H(R\mid Y)=H(X\mid Y)$. Diese Aussage über klassische Register enthält keine thermische Mindestarbeit.

**Auslesen des Rechenergebnisses.** Bei bekanntem Schalter und exaktem Sollwert $j_2$ kann im Prinzip schon die auf $10^{-13}$ gerundete I1.21-Prognose für $A_3$ als bleibende Information dienen. Sei $P_s(x,u)=\sum c_{ij}x^iu^j$ das [Empfängerpolynom](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/kanal.py) einschliesslich des gemeinsamen Nenners. Für $|x|,|u|\le1$ ist

$$
M=c_{01},\qquad R_*=\sum_{(i,j)\ne(0,1)}j|c_{ij}|,\qquad
M-R_*\le\partial_u P_s\le M+R_*.
$$

Die Zellmitten haben Abstand $2/2^{19}$. Ihre Prognosen unterscheiden sich daher um mindestens $2(M-R_*)/2^{19}>1{,}84\cdot10^{-11}$. Die Rundung bleibt injektiv. Der Gesamtfehler zur wahren Ausgangssumme liegt mit dem [Zertifikat aus I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/Genauigkeit.md) unter $10^{-18}+(M+R_*)/2^{19}+5\cdot10^{-14}<9{,}789\cdot10^{-12}$. Damit ist der Zellindex aus dem Ergebnis rekonstruierbar. Ein reversibler Rechner könnte ihn zurückrechnen und zur Rückstellung verwenden. Das hier gebaute mechanische Gatter realisiert die Kopie des Wortes. Es implementiert weder diese Polynomauswertung noch ihre Umkehrung.

## Nachrechnung

Im Paketverzeichnis genügt Python 3 mit Standardbibliothek.

~~~sh
python3 -IBS kopie22/kopie.py
~~~

Der [Prüfer](kopie.py) kontrolliert die Polynomanschlüsse, Schranken, Eigenmoden, Energien, das zulässige Zeitintervall, alle 524 288 Wörter und die Abstände der Prognosen mit ganzen Zahlen und Brüchen. Für die Eigenmoden setzt er $x-\sigma=\sqrt3\,u$ und berücksichtigt den Massenfaktor 3 in u. Die Aussagen zwischen den geprüften Zeitpunkten folgen aus der analytischen Lösung. Der Nachweis ist ein internes klassisches Modell. Eine physische Messung liegt nicht vor.
