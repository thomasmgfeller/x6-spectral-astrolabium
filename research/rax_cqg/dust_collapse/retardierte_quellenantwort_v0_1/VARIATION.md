# Exakte Variationsprüfung des kausalen Quellenversuchs

Stand: 8. Dezember 2026. Prüfumfang: endliche Algebra mit SymPy und exakten
Koeffizienten. Die ausgeführten Kontrollen stehen in
[`Variationsregister.json`](Variationsregister.json); reproduzierbarer Code:
[`variationspruefung.py`](variationspruefung.py).

## Ergebnis und Bezug zum bestehenden Anschlussvertrag

**Ein kausales Antwortfunktional für die festgelegte lineare Feldgleichung
ist exakt verfügbar. Seine Existenz begründet noch keine gemeinsame
physikalische Wirkung für Staub, Feld und wachsende Geometrie.**

Der archivierte [Anschlussvertrag](archiv/Anschlussvertrag_bisher.md) verlangt,
die vorhandene gemeinsame Wirkung einschließlich ihrer freien und festen
Variablen sowie ihrer zulässigen Anfangs- und Randaufgabe zu untersuchen.
Alle bereits freien alten Gleichungen und zusätzlich frei werdenden
Gleichungen müssen dabei erhalten bleiben. Der hier geprüfte Antwortansatz
ersetzt diese offene Aufgabe nicht. Insbesondere werden die archivierten
stationären Widersprüche durch seine algebraische Lösbarkeit weder geändert
noch aufgehoben.

Die Staubdaten bleiben in dieser Studie festgehaltene Hintergrunddaten. Eine
Staubgleichung, eine Bewegung der materiellen Oberfläche und eine
Rückwirkung auf die Ordnung werden nicht implementiert. Die Quellen des
linearen Hauptversuchs sind externe, vorab bestimmte Eingaben. Das unten
behandelte nichtlineare Beispiel ist ausdrücklich eine algebraische
Gegenkontrolle, kein neues Staubgesetz.

## 1. Konventionen und freie Variablen

Für den vierdimensionalen Benincasa–Dowker-Operator verwenden wir die
Normierung

\[
\mathcal A=\frac{\sqrt6\,\ell^2}{4}B_4,
\qquad
\jmath=\frac{\sqrt6\,\ell^2}{4}J.
\]

Dann hat \(\mathcal A\) die Diagonale \(-1\) und die Schichtkoeffizienten
\(1,-9,16,-8\). Die Schichtnummer ist die Zahl der **strikt zwischen**
\(y\prec x\) liegenden Ereignisse. Außerhalb der vier Schichten sind die
entsprechenden Koeffizienten null. Diese Operatorvorgabe geht auf
Benincasa und Dowker zurück [1]. Die Verwendung auf einem kleinen
Testposet behauptet keinen vierdimensionalen Kontinuumsgrenzwert.

Sei \(I\) ein vorab festgelegtes Anfangsideal, \(F=C\setminus I\),
\(f=\phi_I\) festes Anfangsdatum und \(r=\phi_F\) das freie Feld. Die
Anfangsdaten werden nicht variiert. Die zu lösende Gleichung lautet

\[
E(r)=\mathcal A_{FF}r+\mathcal A_{FI}f-\jmath_F=0.
\]

Die Variationsprüfung benutzt unabhängig vom Hauptlöser die explizite
Fünferkette \(0\prec1\prec2\prec3\prec4\), \(I=\{0\}\) und die Matrix

\[
\mathcal A=
\begin{pmatrix}
-1&0&0&0&0\\
1&-1&0&0&0\\
-9&1&-1&0&0\\
16&-9&1&-1&0\\
-8&16&-9&1&-1
\end{pmatrix}.
\]

Die positiven Gewichte \(W_F=\operatorname{diag}(1,2,3,5)\) dienen dazu,
den gewichteten adjungierten Operator ausdrücklich mitzuprüfen. Diese
Testgewichte sind keine physikalisch hergeleitete Volumenrekonstruktion.
Ihre Festlegung begründet auch keine Normierung einer mikroskopischen
Wirkung in Einheiten von \(\hbar\).

## 2. Das minimale Antwortfunktional

Mit einem unabhängigen Differenz- bzw. Antwortfeld \(a\) definieren wir

\[
S_{\rm resp}[r,a]
=a^{\mathsf T}W_F
\bigl(\mathcal A_{FF}r+\mathcal A_{FI}f-\jmath_F\bigr).
\]

Die Ableitungen werden zuerst gebildet. Erst anschließend wird der
physikalische Limes \(a=0\) genommen:

\[
\partial_aS_{\rm resp}=W_FE(r),
\qquad
\partial_rS_{\rm resp}=\mathcal A_{FF}^{\mathsf T}W_Fa.
\]

Damit ergibt die erste Gleichung genau die festgelegte kausale
Feldgleichung. Die zweite Gleichung ist bei \(a=0\) erfüllt. Der avancierte
adjungierte Operator besteht im Hilfsfeldsektor fort; er ist nicht aus
der ganzen verdoppelten Beschreibung entfernt.

Da \(W_F\) und \(\mathcal A_{FF}\) invertierbar sind, ist die vollständige
stationäre Lösung in dieser endlichen linearen Aufgabe eindeutig:

\[
r=\mathcal A_{FF}^{-1}(\jmath_F-\mathcal A_{FI}f),\qquad a=0.
\]

Das Register prüft diese Aussage symbolisch für beliebige reelle Symbole
\(f_0,\jmath_1,\dots,\jmath_4\). Es prüft außerdem den wichtigen
Negativfall: Setzt man \(a=0\) **vor** der Variation, ist die Wirkung
identisch null und die Feldgleichung geht verloren.

Ein solches Antwortfunktional schreibt eine bereits gewählte Gleichung
variationsfähig auf. Diese Konstruktion allein erklärt nicht, warum
gerade diese Gleichung die Staub- oder Gravitationsphysik beschreiben soll.

## 3. Warum bloßes Verdoppeln nicht ausreicht

Für \(b=\jmath_F-\mathcal A_{FI}f\) sei

\[
S_0[z]=\tfrac12z^{\mathsf T}W_F\mathcal A_{FF}z-z^{\mathsf T}W_Fb.
\]

Mit \(\phi_\pm=r\pm a/2\) ergibt die bloße Differenz

\[
S_0[\phi_+]-S_0[\phi_-]
=a^{\mathsf T}
\frac{W_F\mathcal A_{FF}+\mathcal A_{FF}^{\mathsf T}W_F}{2}r
-a^{\mathsf T}W_Fb.
\]

Die Symmetrisierung bleibt also bestehen. In der ausgeführten
Fünferkettenkontrolle lautet die erste Gleichung dieser naiven
Verdopplung

\[
-r_1+r_2-\frac{27}{2}r_3+40r_4+f_0-\jmath_1=0.
\]

Sie enthält zukünftige Feldwerte. Die gewünschte erste kausale Gleichung
ist dagegen

\[
-r_1+f_0-\jmath_1=0.
\]

Der zusätzliche Kreuzterm

\[
\tfrac12a^{\mathsf T}
\bigl(W_F\mathcal A_{FF}-\mathcal A_{FF}^{\mathsf T}W_F\bigr)r
\]

reproduziert algebraisch \(S_{\rm resp}\). Seine physikalische Herkunft
ist ein zusätzlicher Prüfgegenstand. Galley [2] und Galley, Tsang und
Stein [3] zeigen, warum verdoppelte Variationsprinzipien geeignete
Kreuzkopplungen und passende Anfangs- bzw. Gleichheitsbedingungen
benötigen. Die Verdopplung der Variablennamen allein erfüllt das nicht.

Die Aussage betrifft den tatsächlichen Gradienten einer Einfeldwirkung.
Sie verbietet keine Funktionale mit derselben Lösungsmenge: Bei
invertierbarer \(\mathcal A_{FF}\) hat beispielsweise ein quadratisches
Residuenfunktional dieselbe Lösung, liefert aber die Normalgleichungen
mit einem adjungierten Faktor. Dadurch wird es noch nicht zu einer
physikalisch hergeleiteten kausalen Materiewirkung.

## 4. Quellen mit Abhängigkeit vom aktuellen Feld

Eine unverändert von null verschiedene Diagonale des Grundoperators
garantiert die lineare Lösung bei externer Quelle. Enthält die Quelle
selbst das aktuelle Feld, verändert sich der Jacobioperator:

\[
D_rE=\mathcal A_{FF}-D_r\jmath_F[r].
\]

Das Register prüft das eindimensionale Spielmodell

\[
E(u)=-u+h-\bigl(j_0+\kappa u+\lambda u^2\bigr),
\quad E'(u)=-1-\kappa-2\lambda u.
\]

Bei \(\kappa=-1,\lambda=0\) verschwindet die Diagonale. Bei
\(h=1,j_0=\kappa=0,\lambda=1\) gibt es zwei reelle Lösungen
\((-1\pm\sqrt5)/2\); bei \(\lambda=-1\) gibt es keine reelle Lösung.
Beide Fälle werden exakt geprüft. Die retardierte Form der ursprünglichen
linearen Matrix reicht daher für ein solches nichtlineares Gesetz nicht
als Eindeutigkeitsbeweis.

Für eine Quelle, die nur strikt vergangene Feldwerte benutzt, kann die
Vorwärtseinsetzung dagegen erhalten bleiben. Das zusätzliche
Zweiereignisbeispiel \(\jmath_2=j_2+\lambda r_1^2\) prüft ausdrücklich,
dass die Diagonale dort weiterhin \(-1,-1\) lautet. Keines dieser
Spielmodelle wird als Staubkopplung in den Hauptversuch übernommen.

## 5. Grenzen für Rückwirkung und Geburtsgewichte

Wenn ein Parameter \(q\) die Matrix oder Quelle verändert, gilt für die
reine Antwortwirkung

\[
\partial_qS_{\rm resp}
=a^{\mathsf T}W_F\partial_qE
\quad\Longrightarrow\quad
\left.\partial_qS_{\rm resp}\right|_{a=0}=0
\]

bei den hier festen Gewichten. Auch eine Variation der Gewichte trägt
weiterhin einen Faktor \(a\). Die reine Antwortwirkung liefert so keine
zusätzliche Gleichung für die Geometrie. Eine solche Gleichung durch
weitere Multiplikatoren einzuschreiben würde deren physikalische
Herleitung weiterhin voraussetzen. Das Register prüft einen tatsächlich
von \(q\) abhängigen Operator und eine \(q\)-abhängige Quelle, damit der
Nullbefund nicht durch vorher fehlende Parameterabhängigkeit entsteht.

Zudem gilt

\[
S_{\rm resp}[r,0]=0,
\qquad \exp\bigl(iS_{\rm resp}[r,0]\bigr)=1.
\]

Der physikalische Wert dieses Funktionals kann daher kein
nichttriviales Geburtsgewicht liefern. Eine Einzweig-Mikrowirkung,
eine verdoppelte Antwortwirkung und ein Dekohärenzfunktional sind
verschiedene Gegenstände. Für eine Wirkung über diskrete Ordnungen
wäre außerdem anzugeben, welche Ordnungsänderungen oder Historiensummen
zulässig sind.

## 6. Was für eine physikalische In-In-Theorie noch fehlt

Eine mikroskopische Schwinger–Keldysh-Konstruktion beginnt beispielsweise
mit

\[
Z[J_+,J_-]=\operatorname{Tr}
\bigl(U[J_+]\rho_0U[J_-]^\dagger\bigr).
\]

Sie benötigt Anfangszustand, Zeitentwicklung, Endverklebung durch die
Spur und ein konsistentes Maß. Effektive Wirkungen besitzen notwendige
Normierungs-, Realitäts- und Positivitätsbedingungen [4]. In einer
üblichen Konvention zählen dazu

\[
S[r,0]=0,\qquad S[r,a]^*=-S[r,-a],\qquad
\operatorname{Im}S[r,a]\ge0.
\]

Die hier geprüfte reelle Antwortwirkung erfüllt diese drei notwendigen
algebraischen Bedingungen mit verschwindendem Imaginärteil. Das ist
kein hinreichender Nachweis einer unitären mikroskopischen Theorie.
Anfangskorrelationen, Fluktuationskern, Maß und gegebenenfalls
Jacobi-/Normierungsfaktoren bleiben unbestimmt. KMS-Bedingungen sind
zusätzliche thermische Bedingungen, keine allgemeine Annahme dieses
Staubkollapsversuchs.

Auch eine Kopplung der Form
\(\sum_xv_x\mathcal L(\phi_x,(B\phi)_x,\rho_x)\) ist nicht automatisch
eine nur am Punkt ausgewertete Wechselwirkung: \((B\phi)_x\) benutzt
Vergangenheitsdaten. Gewöhnliche Einfeldvariation erzeugt den Term
\(B^{\mathsf T}(v\mathcal L_{B\phi})\) und somit wieder adjungierte
Beiträge. Ein passendes vollständiges Variationsproblem muss diese
Beiträge und die Randdaten ausdrücklich behandeln.

Ein künftiges Staubmodell muss außerdem transportierte Masse,
Kontinuitätsgleichung, Normierung und Bewegung des Staubstroms sowie
die gekoppelte Geometrie definieren. Kettenzählung oder inverse
Diamantvolumina allein liefern diese Struktur nicht. Brown–Kuchař [5]
geben dafür einen präzisen Kontinuumsmaßstab; eine diskrete Ableitung
dieser Eigenschaften wird hier nicht behauptet.

## 7. Reproduktion und Status

Voraussetzung ist Python mit SymPy. Alle Kontrollen sind symbolisch und
verwenden exakte ganze bzw. rationale Zahlen; es gibt keine numerischen
Toleranzen oder nachträglich angepassten Parameter.

```bash
python variationspruefung.py
python variationspruefung.py --check
```

Der erste Aufruf erzeugt das Register. Der zweite reproduziert die
Prüfungen und vergleicht den vollständigen deterministischen
Registerinhalt, ohne die Datei zu verändern.

| Gegenstand | Status |
| --- | --- |
| Endliche Variationsidentitäten und 13 zugehörige Kontrollen | PASS |
| Naive Verdopplung als kausales Variationsprinzip | Gegenbeispiel exakt bestätigt |
| Physikalische Herleitung einer mikroskopischen In-In-Wirkung | NOT_ESTABLISHED |
| Dynamische Staub- und Geometrierückwirkung | NOT_DERIVED |
| Lösung der archivierten stationären Widersprüche | durch diese Kontrolle nicht erbracht |
| Nichttriviale Geburtsgewichte aus dem physikalischen Antwortwert | nicht vorhanden; Exponential gleich 1 |
| Kontinuumsgrenzwert und P3-Prüfungen | NOT_TESTED bzw. NOT_RUN |

Der anschließende physikalische Schritt bleibt die vollständige
Spezifikation und Prüfung der **vorhandenen** gemeinsamen Wirkung und
ihrer Anfangs-/Randaufgabe. Ein Erfolg dieses Quellenversuchs stellt
dafür eine belastbare algebraische Kontrolle bereit, keine Freigabe
der dynamischen Staub- oder P3-Aufgabe.

## Primärquellen

1. D. M. T. Benincasa, F. Dowker: *The Scalar Curvature of a Causal Set*,
   Physical Review Letters 104, 181301 (2010).
   <https://arxiv.org/abs/1001.2725>
2. C. R. Galley: *The classical mechanics of non-conservative systems*,
   Physical Review Letters 110, 174301 (2013), insbesondere Gleichungen
   (2)–(6). <https://arxiv.org/abs/1210.2745>
3. C. R. Galley, D. Tsang, L. C. Stein: *The principle of stationary
   nonconservative action for classical mechanics and field theories*
   (2014), insbesondere Appendix E.
   <https://arxiv.org/abs/1412.3082>
4. M. Crossley, P. Glorioso, H. Liu: *Effective field theory of dissipative
   fluids*, JHEP 09 (2017) 095; arXiv-Version v3 insbesondere
   Gleichungen (1.27)–(1.29), (5.39)–(5.40).
   <https://arxiv.org/abs/1511.03646>
5. J. D. Brown, K. V. Kuchař: *Dust as a Standard of Space and Time in
   Canonical Quantum Gravity*, Physical Review D 51, 5600–5629 (1995),
   insbesondere Gleichungen (2.15), (2.21), (2.24), (2.25).
   <https://arxiv.org/abs/gr-qc/9409001>
