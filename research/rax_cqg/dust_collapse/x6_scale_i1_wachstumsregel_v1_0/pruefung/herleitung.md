# I1.6 · Von den stationären Gleichungen zur Vorwärtsregel

## 1. Welche Wahl folgt aus den bisherigen Ergebnissen?

Wir nehmen die offene Variante A aus [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/README.md) mit allen dort festgelegten Eingaben und Relationen vor dem Endereignis T. Die Kopplungen aus dem Ideal bis 19 bleiben erhalten. Der Zweig $s$ entsteht bei 2 und bestimmt die Zahl der gemeinsamen Kinder $m=(3+s)/2$. Wir suchen zunächst eine Endregel, die für jeden Zweig von den reellen Eingaben unabhängig ist und im ganzen Eingabebereich beider Zweige funktioniert.

Im Referenzlauf werden für jede der 21 kopplungstreuen Ordnungen die drei Modi geprüft. N25 lässt allein die Grundform zu. In N26 bleiben für den gesamten Bereich genau die Grundform und der gemeinsame Zusatz 11 und 13. Jede Einzelergänzung verliert einen Teil des Eingabebereichs. Jede weitere Ergänzung scheitert an einer Gewichts- oder Zeitbedingung. Deshalb bleiben bei den genannten Anforderungen genau zwei Abbildungen vom Zweig auf eine zulässige Endordnung.

**Zusätzliche Auswahlannahme.** Bei zwei gemeinsamen Kindern soll mindestens eine weitere Verbindung zu T entstehen. Dann bleibt nur der gemeinsame Zusatz übrig. Die [Paarregel](abschluss.md) realisiert diesen Fall durch eine positive Bedingung an lokal erzeugte Meldungen. Sie muss auf keine noch fehlende Nachricht schliessen. Die Alternative ohne Zusatz erfüllt die bisherigen Gleichungen ebenfalls. Bei einer von D abhängigen Endwahl gibt es weitere Möglichkeiten. Die zusätzliche Annahme lässt sich nicht aus der Eindeutigkeit bei fester Ordnung beweisen.

## 2. Eingaben und Kalibrierung

Der Modus ist bekannt. Bei 0 sind D und a vorbereitet. Der Modus U behält den D-unabhängigen Schalter aus I1.4. Die Gewichtserzeugung an 2 braucht auch dort Zugang zur vorbereiteten Grösse D. Der Schalter verwendet seine definierte lokale Ausgabe $s$. Die normierte Bilanz gibt $W=2049$. Der Test umfasst zusätzlich ein bei 2 bekanntes, frei wählbares Kalibrierungsintervall $2049\pm0{,}01$. Die Angaben zu den 3 Geschwistern und der Paarregel sind feste Teile der Wachstumsvorschrift.

Für $[l,h]$ im jeweiligen Modus setzen wir

$$
u=(2D-l-h)/(h-l),\qquad v=a/(1{,}5\cdot10^{-9}),\qquad z=(W-2049)/0{,}01.
$$

Die sechs Kombinationen aus Modus und Zweig werden vor jedem konkreten Versuch kalibriert. Es wird keine Lösung an einer später beobachteten Endverknüpfung ausgewählt. Für jede Kombination ist die Ordnung durch die Stammregel und die Paarregel festgelegt. Die Wahl des Zusammenhangs bleibt Modellinformation. Vorab wird das gesamte stationäre Modell dieser Ordnung verwendet. Die Ableitung ist deshalb bedingt und keine Herleitung einer universellen Materiedynamik aus lokaler Stationarität.

Im [Referenzbeweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md) ist das vollständige quadratische Gleichungssystem in zentrierten Variablen $b$ als $H(b,u,v,z)=0$ geschrieben. Die Rechnung arbeitet bei 8, 9 und 10 mit $X_j=w_jt_j$. Der vorbedingte Operator $\Phi=b-PH$ hat auf der normierten Box mit Radien $r_i$ eine Kontraktionskonstante $q<0{,}057$ und Bildradius unter 0,801. Die Referenz liefert auch die globale Eindeutigkeit unter den Zulässigkeitsbedingungen. Die Eingangsgrössen in diesem Abschnitt sind symbolisch. Die Korrekturen b sind von den festen Grundwerten und einem affinen Ursprung in u getrennt.

## 3. Warum die Herleitung ohne Antworttabelle funktioniert

Sei $\mathcal A$ der Raum aller Potenzreihen in u, v, z, deren absolute Koeffizientensumme endlich ist. Die Summe ist eine Norm. Der Raum ist vollständig, da er ein Folgenraum mit summierbaren Beträgen ist. Durch die Faltung der Koeffizienten gilt die Produktabschätzung $\|fg\|_1\le\|f\|_1\|g\|_1$. Alle drei Koordinaten haben Norm eins. In der Norm $\|b\|_r=\max_i\|b_i\|_1/r_i$ gelten deshalb genau dieselben absoluten Schranken wie beim Aufbau der Referenzbox. Für die Differenz zweier Produkte verwenden wir $xy-x'y'=x(y-y')+(x-x')y'$. Die quadratischen Terme liefern den Faktor zwei in der Lipschitzschranke der Referenz.

Folglich gibt es einen einzigen Reihenfixpunkt auf dieser Box. Die Iteration ab null konvergiert mit $\|b-b^{(n)}\|_r\le0{,}801q^n/(1-q)$. Auswertung an jedem Punkt des geschlossenen Würfels vertauscht mit Addition und Multiplikation. Der ausgewertete Grenzwert ist wegen der Eindeutigkeit die exakte Lösung. Damit ist ein Verfahren für beliebige Genauigkeit bestimmt. Die unendliche Reihe ist kein in endlich vielen Schritten vollständig auslesbarer Dezimalwert.

Die Implementierung [polynom.py](polynom.py) arbeitet mit Gesamtgrad vier und dem Koeffizientenraster $10^{-60}$. Sie beginnt mit dem Nullpolynom und schneidet nach jeder Abbildung höhere Grade ab. Höhere Grade können wegen der nichtnegativen Exponenten keinen niedrigeren Grad beeinflussen. Nach spätestens neun Schritten liegt ein Kandidat p vor. Diese Schrittzahl allein trägt keine Genauigkeitsaussage.

[Zertifikat](zertifikat.py) prüft die gesamte Koeffizientensumme von p in jeder Koordinate gegen $r_i$. Anschliessend berechnet es **ohne Abschneiden** bis Grad acht

$$
d_i=\|\Phi_i(p)-p_i\|_1,\qquad
\eta=\frac{\max_i(d_i/r_i)}{1-q},\qquad
\|b_i-p_i\|_1\le r_i\eta .
$$

Die letzte Ungleichung folgt durch Einsetzen des Fixpunkts und Umstellen. Das Raster, das Abschneiden, die Zentrierung und die endliche Iterationszahl sind über das vollständige Residuum abgedeckt. Dieselbe ganzzahlige Auswertung prüft separat jede ursprüngliche Zeile von H, bevor P angewendet wird. Im Code ist der Monomindex $i+32j+1024k$ eindeutig, da selbst nach Verdoppelung des Grads jeder Exponent höchstens acht ist.

Alle 204 Feldausdrücke werden neu erzeugt und mit [Felder.json](Felder.json) verglichen. Die Koeffizienten stehen als Tripel von Exponenten und exakter Bruch- oder Dezimalzeichenfolge. Die [Anzeigedaten](Anzeige.json) sind der Ausschnitt für die Zielgewichte. Kein Zahlenwert aus diesen Dateien dient als Startwert der Herleitung. [daten.py](daten.py) kann die beiden Dateien separat regenerieren. Die Referenz bestimmt ihre Zentrierungen aus dem vollständigen Modell und neu gerechneten Näherungen.

## 4. Was der endliche Lauf garantiert

Alle Kandidaten liegen in den Referenzboxen. Somit gelten sämtliche strikten Zeit- und Gewichtsschranken. Die Abweichungen der freien Modellkoordinaten von der eindeutigen Lösung liegen unter $5{,}8\cdot10^{-20}$. Die Zeiten an 8, 9 und 10 ergeben sich als Quotienten. Aus $w_j>6\cdot10^{-5}$ und $t_j<590$ folgt bei Koordinatenfehlern $e_X,e_w$ die Schranke $(e_X+590e_w)/(6\cdot10^{-5})$. Der Prüfer setzt die jeweiligen engeren Schranken ein und bestätigt für jede dieser Zeiten einen Fehler unter $10^{-12}$. Die Restbeträge aller vorgeschriebenen F- und J-Zeilen liegen unter $7\cdot10^{-21}$. Offene Zeilen an 8, 9, 10 und T werden nicht als erfüllt mitgezählt.

Für x und y liefert Grad vier die gleichmässigen Schranken $2{,}1\cdot10^{-23}$ und $4{,}6\cdot10^{-25}$. Streicht man sämtliche Terme ab Grad zwei und addiert die Summe der gestrichenen Beträge zum jeweiligen Fehler, folgen $1{,}04\cdot10^{-9}$ und $2{,}56\cdot10^{-11}$. Die affine Fassung ist damit bereits für die geforderten Gewichtstoleranzen geeignet. Der vollständige Vorwärtslauf verwendet Grad vier. Die Schranke für alle Gleichungen gilt nur für die gemeinsame höhergradige Fassung.

## 5. Was am einzelnen Ereignis geschieht

Die [Vorwärtsregel](vorwaerts.md) verwendet bei 2 zwei positive Beträge. Der erste wird an 16 in das dortige Gewicht umgerechnet, der zweite an 19. Ihre Umrechnung ist die Dreiecksbilanz aus [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/basisfall.md), hier mit ausdrücklich hergeleiteten Eingangskoeffizienten. Für die Rolle der beiden kontinuierlichen Grössen siehe [Signalzahl](signalzahl.md). An 18 und 21 lässt sich der Schalter aus je einem bereits gesetzten Gewicht und der Quellenvorbereitung zurücklesen. Die genaue Begründung steht im [Nachweis zum Rücklesen](ruecklesen.md). Die vorberechneten Zahlen sind keine gemessenen Materialkonstanten.

Die Wachstumsvorschrift setzt Quellen, Stammrollen, Kopplungskorrekturen und Randkonventionen voraus. Sie erzeugt bei diesen Vorgaben Felder und Endverknüpfung ohne Zugriff auf später gemessene Werte. Eine Änderung des Wachstumsgesetzes verlangt eine neue Kalibrierung. Die Gleichungen der vollständigen Lösung werden nach dem Lauf ausgewertet. Es wird keine Stationarität jedes unfertigen Präfixes behauptet.
