# Wann tritt das Geburtsideal des X6-Lesers auf?

Der Leser aus N25 und N26 lässt sich bei seiner Entstehung an seiner
achtpunktigen abgeschlossenen Vergangenheit erkennen. Diese Struktur
ist in einer flachen zweidimensionalen Raumzeit möglich. Bei 4’096
gleichverteilten Ereignissen in einem Diamanten liegt die
Wahrscheinlichkeit mindestens eines solchen Lesers bei rund 0,324 %.
Beide vollständigen Archivordnungen scheiden dagegen als
zweidimensionale Permutationsordnungen aus.

## 1 · Eine Regel mit ausschliesslich früheren Daten

Sei $S=J^-(r)$ die strikte Vergangenheit des eben hinzukommenden
Ereignisses $r$. Die Erkennung verlangt genau sieben Elemente in $S$.
Es gibt einen Grundpunkt $o$ unter allen sechs anderen. Von diesen
sechs bilden vier eine Kette. Die zwei übrigen sind untereinander und
zu sämtlichen Kettengliedern unvergleichbar. Äquivalent sind genau
sechs strikte Vergleiche in der Sechsermenge, an denen zusammen genau
vier Orte beteiligt sind. Denn sechs Vergleiche erschöpfen die
sechs ungeordneten Paare dieser vier Orte.

**Archivprüfung.** In N25 und N26 erfüllt genau das Ereignis 18 diese
Regel. Der Grundpunkt ist 0, die Kette lautet $1\prec2\prec15\prec16$,
das ungeordnete Paar ist $\{17,20\}$. Die Regel verwendet allein die
Ordnung innerhalb des Ideals. Eine spätere Wahl eines passenden
Teilintervalls in einer grösseren Vergangenheit wäre eine andere
Aufgabe. Es wird weder eine Uhr noch eine Orientierung anhand einer
späteren Reaktion gewählt. Die beiden Paarquellen bleiben vertauschbar.

**Erweiterungssatz.** Bleibt die alte Ordnung ein nach unten
abgeschlossener Teil der neuen, so bleiben alle alten Urteile erhalten.
Kein neuer Ort liegt dann in der Vergangenheit eines alten Orts. Die
Aussage gilt bei beliebig vielen solchen Fortsetzungen. Ergänzungen
zwischen alten Ereignissen können das Urteil verändern.

| Archiv | Mögliche Vergangenheiten einer neuen maximalen Geburt | Davon mit genau einer der Quellen | Davon mit neuem Geburtsmotiv |
|:--|--:|--:|--:|
| N25 | 470 | 132 | 4 |
| N26 | 506 | 132 | 4 |

Die beiden rechten Zählungen beziehen sich jeweils auf alle möglichen
Vergangenheiten. Jede ist ein Ordnungsideal. In einer linearen
Erweiterung erzeugt das Hinzufügen eines Punktes zu allen bisher
aufgebauten Idealen, die seine Vorgänger enthalten, jedes Ideal genau
einmal. Die Zählung setzt kein Wahrscheinlichkeitsmass auf Erweiterungen.
Bei genau einer enthaltenen Quelle lässt sich der alte Tausch nicht unter
Festhalten der neuen Geburt fortsetzen. Die lokale Symmetrie des alten
Lesers bleibt erhalten.

Drei der vier neuen Motive verwenden die Kette $1,2,3,j$ mit
$j\in\{4,5,6\}$. Sie enthalten die Stellermarke an 3. Für das
ursprüngliche S3-Profil mit der Marke an 1 und ohne die Marke an 3 im
Leserideal bleibt die vierte Vergangenheit, genau $J^-(18)$. Auch sie
kann erneut auftreten. Globale Einmaligkeit folgt aus der Regel nicht.

## 2 · Ein sechspunktiges Hindernis für den gesamten Aufbau

In einem flachen Diamanten in $1+1$ Dimensionen führt die Wahl von
Nullkoordinaten $u=t+z$ und $v=t-z$ bei Lichtgeschwindigkeit eins auf
zwei aufsteigende Koordinatenordnungen. Bei stetig verteilten Punkten
treten Gleichstände fast sicher nicht auf. Die Kausalordnung ist der
Schnitt zweier linearer Ordnungen. Unvergleichbare Paare müssen darin
entgegengesetzte Richtungen haben.

Sind $a\prec b$ und ist $c$ zu beiden unvergleichbar, kann $c$ in der
ersten Ordnung nicht zwischen $a$ und $b$ liegen. Sonst würde das
Umkehren beider unvergleichbaren Paare in der zweiten Ordnung die
Richtung von $a\prec b$ verletzen. In beiden Archiven ergeben die
Relationen die folgende Folge gerichteter unvergleichbarer Paare.

$$
\begin{aligned}
 &(2,17),\ (2,22),\ (18,22),\ (18,21),\\
 &(18,19),\ (17,19),\ (17,2).
\end{aligned}
$$

Bei jedem Schritt bleibt ein Eintrag fest, und die beiden anderen
Einträge sind vergleichbar. Daher muss die Aussage „erster Eintrag
liegt in der ersten linearen Ordnung vor dem zweiten“ längs der
ganzen Folge denselben Wahrheitswert besitzen. Das letzte Paar kehrt
das erste um. Dieser Widerspruch schliesst beide Gesamtordnungen und
alle sie als induzierte Teilordnungen enthaltenden Erweiterungen aus.
Er entscheidet keine Einbettbarkeit in höherer Dimension.

## 3 · Exakte Wahrscheinlichkeiten im flachen Diamanten

Wir setzen $N$ unabhängige, nach Raumzeitvolumen gleichverteilte
Punkte in einen festen flachen Diamanten. Seine Eckpunkte zählen
nicht als Ereignisse. Dies ist auch die Verteilung einer homogenen
Poisson-Streuung unter der Bedingung der Punktzahl $N$. Die lineare
Transformation in Nullkoordinaten hat konstante Jacobi-Determinante
und bildet das Gebiet auf ein Rechteck ab. Die beiden Koordinaten
sind daher unabhängig gleichverteilt. Nach Sortieren in $u$ bilden
die Ränge in $v$ eine gleichverteilte Permutation.

Bei sieben Vorgängern sind genau drei der $7!$ Rangfolgen geeignet.

$$
(1,4,5,6,7,3,2),\quad
(1,7,3,4,5,6,2),\quad
(1,7,6,2,3,4,5).
$$

Der kleinste Punkt kommt zuerst. Jeder Einzelpunkt muss in der
ersten Ordnung ganz vor oder ganz nach der Viererkette liegen, in
der zweiten entsprechend entgegengesetzt. Die zwei Einzelpunkte
kehren ihre Reihenfolge ebenfalls um. Je nachdem, ob null, einer
oder beide der Kette vorangehen, ergibt sich genau eine Rangfolge.
Das direkte Aufzählen aller 5’040 Permutationen bestätigt diese Liste.

| Genauer Versuchsaufbau | Wahrscheinlichkeit |
|:--|--:|
| Zwei feste Spitzen und sechs zufällige innere Punkte | $3/6!=1/240$ |
| Feste obere Spitze mit sieben zufälligen Vorgängern | $3/7!=1/1680$ |
| Acht zufällige Punkte ohne feste Spitzen | $3/8!=1/13440$ |

Diese Zahlen betreffen verschiedene Konditionierungen. Das zufällige
Motiv ist unmarkiert. Die Anbringung von S3-Marken bräuchte eine
eigene Verteilung.

### Erwartete Anzahl

Sei $M_N$ die Anzahl der erkannten Leser unter den $N$ Punkten.
Der $i$-te Punkt in der $u$-Sortierung hat unter den ersten $i$
Punkten einen gleichverteilten $v$-Rang $R_i$ zwischen 1 und $i$.
Die Ränge sind unabhängig, weil jeder zulässigen Folge von
Einschubrängen durch schrittweises Einsortieren genau eine
Permutation entspricht. Genau sieben Vorgänger hat er bei $R_i=8$.
Deren relative Anordnung ist wiederum gleichverteilt. Für
$H_n=\sum_{k=1}^n1/k$ und $N\ge8$ folgt

$$
\Pr(\text{Treffer bei } i)=\frac{1}{1680\,i},\qquad
\mathbb E[M_N]=\frac{H_N-H_7}{1680}.
$$

Die Sortierung dient der Zählung. Welche Punkte das Kriterium
erfüllen, ist koordinatenunabhängig. Eine in dieser Sortierung erste
Entdeckung definiert keine physikalisch bevorzugte Geburt.

### Mindestens ein Treffer

Überlappende Vergangenheiten machen die Treffer abhängig. Für eine
exakte Zählung führen wir nach jedem Schritt die Rangfolge der sieben
kleinsten bisherigen $v$-Werte in $u$-Reihenfolge. Bei Einschubrang
$r\le7$ streichen wir aus dieser Folge die alte 7, erhöhen jeden
verbliebenen Eintrag $\ge r$ um eins und hängen $r$ an. Sei $T_r$
diese Operation. Bei $r>7$ bleibt die Folge unverändert. Nur bei
$r=8$ und einer der drei geeigneten bisherigen Rangfolgen entsteht
ein Treffer.

Sei $b(p)$ der Indikator für die drei geeigneten Rangfolgen und
$A_i(p)$ die Zahl bisher trefferfreier Permutationen der Länge $i$
mit Zustand $p$. Für alle $7!$ Zustände gilt $A_7(p)=1$. Die exakte
Rekursion für $i\ge8$ lautet

$$
A_i(q)=(i-7-b(q))A_{i-1}(q)
       +\sum_p A_{i-1}(p)
        \left|\{r\le7: T_r(p)=q,\ r\ge1\}\right|.
$$

Daher gilt $\Pr(M_N\ge1)=1-\sum_q A_N(q)/N!$. Für die Rechnung
beginnen wir mit Klassen gleichen $b$-Werts. Wir unterteilen so lange,
bis zwei Zustände derselben Klasse bei den sieben Einschüben jeweils
gleich häufig in jede Zielklasse übergehen. Dann kann die Rekursion
exakt auf den Klassensummen laufen. Das Programm prüft diese Bedingung
für jeden Zustand. Es verbleiben 16 Klassen. Minimalität wird nicht
beansprucht.

| $N$ | Mindestens ein Leser | Erwartete Leserzahl |
|--:|--:|--:|
| 8 | 0,007440 % | 0,000074405 |
| 9 | 0,013228 % | 0,000140542 |
| 25 | 0,063868 % | 0,000728036 |
| 26 | 0,065839 % | 0,000750930 |
| 256 | 0,182026 % | 0,002102076 |
| 1’024 | 0,252839 % | 0,002926380 |
| 4’096 | 0,323657 % | 0,003751337 |

Für $N=9$ beträgt die Trefferwahrscheinlichkeit genau $1/7560$,
die erwartete Anzahl dagegen $17/120960$. Das Programm zählt zur
Kontrolle alle $8!$ und $9!$ Permutationen unabhängig von der
Rekursion auf. Sämtliche Rechnungen verwenden ganze Zahlen und
Brüche. Die ausgegebenen Ganzzahlintervalle für die Tabelle sind
durch $10^{15}$ zu dividieren und haben Breite höchstens $10^{-15}$
in den jeweiligen Grundgrössen. Die Prozentwerte der Tabelle sind
auf sechs Nachkommastellen gerundet.

## 4 · Der Grenzfall grosser Ordnungen

Die Wahrscheinlichkeit mindestens eines Treffers geht gegen eins,
während der erwartete Anteil $\mathbb E[M_N]/N$ gegen null geht.
Für den ersten Schluss genügt die Divergenz des Erwartungswertes
allein nicht. Ein direkter Beweis nutzt die unabhängigen Einschubränge.

Behalte ab Schritt 8 nur Einschübe mit $R_i\le8$. Unabhängigkeit
und $\Pr(R_i\le8)=8/i$ liefern fast sicher unendlich viele solcher
Schritte. Denn ab jeder festen Position $m>8$ ist
$\prod_{i=m}^n(1-8/i)$ im Grenzwert null. Die beibehaltenen Ränge
sind unabhängig und gleichverteilt auf 1 bis 8. Übersprungene
Schritte beeinflussen den Zustand nicht.

Sieben beibehaltene Einschübe können durch die Rangfolge
$(1,2,3,4,5,2,2)$ aus jedem Anfangszustand den Zustand
$(1,4,5,6,7,3,2)$ erzeugen. Beim $j$-ten dieser sieben Schritte
ist der eingeschobene Rang höchstens $j$. Die neuen Werte liegen
deshalb alle unterhalb der noch verbliebenen alten. Ein folgender
Einschub mit Rang 8 liefert den Treffer. In disjunkten Achterblöcken
hat diese feste Folge jeweils Wahrscheinlichkeit $8^{-8}$. Die
Wahrscheinlichkeit, sie in den ersten $k$ Blöcken nie zu sehen, ist
$(1-8^{-8})^k$ und geht gegen null. Der zweite Schluss folgt aus der
harmonischen Summe. Diese Grenzaussagen ergeben keine hohe
Trefferwahrscheinlichkeit für die untersuchten endlichen Grössen.

## 5 · Reproduktion und Reichweite

Mit Python 3.12 und der Standardbibliothek liest
`python3 -IBS motiv.py Modell.json` die fixierte Modelldatei aus
S4. Alternativ kann die Hasse-Datei `Daten.json` aus S3 übergeben
werden. Die Funktionsschnittstelle lautet `run(pfad)`. Beide
Datenwege liefern dasselbe Ergebnis. Die Quellwerte sind durch
SHA-256 festgelegt.

Der Versuch prüft das exakte achtpunktige Geburtsideal. Eine
eingebettete Kopie mit zusätzlichen früheren Ereignissen wäre
häufiger und erfüllt dieses Kriterium nicht. Das Resultat belegt
die strukturelle Möglichkeit des Lesers und seine Beständigkeit
unter Fortsetzungen mit festgehaltener Vergangenheit. Die
Erzeugung der Uhren, eine Auswahl zwischen vertauschten Quellen,
die stationären A7-Gleichungen und ein Kontinuumsgrenzwert bleiben
separate Fragen.
