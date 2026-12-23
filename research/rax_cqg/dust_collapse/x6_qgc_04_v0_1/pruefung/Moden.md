# X6-QGC-04 · Komplexe Kopplung und bedingter Ausgangsfehler

**Eigene Ableitung für MTP-P0. Rechenstudie, 23.12.2026.** Messungen fehlen. Der [Rechenlauf](Moden.txt) ist mit `python3 -IBS moden.py` reproduzierbar. Die Begriffe + und − kennzeichnen unten die beiden Teilfelder. Das Vorzeichen der Eingangspräparation wird separat geführt.

## 1 · Gemeinsame Ebene

Alle Felder sind auf eine Ebene am Abgriff Tap zurückzurechnen. Ein einheitlicher Phasenfaktor und die gemeinsame quadratische Phase werden für alle Felder einschliesslich der zurückgerechneten Messmode gleich entfernt. Die Referenzphase enthält die verbleibenden Konstanten am gemeinsamen Koordinatenursprung. Die Orientierung der Basis muss auch über Reflexionen festliegen. Es gelten paraxiale, kreisrunde Gaussmoden gleicher Breite w bei gleicher Frequenz und k = 2π/λ. In den beiden Querrichtungen sei

    u(p,t;r) = √(2/π) w⁻¹ exp(−|r−p|²/w² + i k t·r).
    u+ = u(d/2,a/2)     u− = u(−d/2,−a/2)     g = u(s,b).

Nach dem Tausch ist + der von V kommende H-Anteil. Mit gemeinsamer Krümmung R und auf die mittlere Richtung bezogenen lokalen Strahlneigungen gilt a = Neigungsdifferenz − d/R und b = Messneigung − s/R. Bei M2 ist R im Luftmodell bei x = 515 mm gleich 148,27 mm. Schon 5 µm entsprechen dort 33,72 µrad Korrektur. Obergrenzen gelten für die effektiven Vektoren einschliesslich aller Unsicherheiten. Ohne gemeinsamen Krümmungsradius, bei Astigmatismus oder gemischten Moden sind eigene komplexe Projektionen erforderlich.

Verschiebe beim Integrieren die Koordinate um (p+s)/2. Die lineare Phasenrampe ergibt dann den Fourierfaktor eines Gaussprofils und eine konstante Phase.

    c(p,t) = ⟨g|u(p,t)⟩
           = exp(−|p−s|²/(2w²) − (k w)² |t−b|²/8 + i k (t−b)·(p+s)/2)
    ⟨u−|u+⟩ = exp(−|d|²/(2w²) − (k w)² |a|²/8)
    c+/c− = exp(ℓ+iδ)       ℓ = s·d/w² + (k w)² b·a/4
    δ = k(a·s − b·d)/2
    |c+ c−| = exp(−(|s|²+|d|²/4)/w² − (k w/2)² (|b|²+|a|²/4)).

Ein flächenintegrierender idealer Analysator erfasst den zweiten Ausdruck. Ein Faserausgang erfasst die beiden komplexen Koeffizienten. Beispiel bei 810 nm, d=b=0, a=50 µrad und s=30 µm parallel. Für M2 betragen Kontrast bei gleichhellen Anteilen 0,997821 und Kopplungsleistung je Anteil 0,991191. Die Flächenphase ist null, die selektierte Phase weicht um 5,817764 mrad ab. Ein zentrierter Pilot mit s=b=0 übersieht sie ebenfalls. Das ist ein Gegenbeispiel zur Gleichsetzung der Anzeigen. Keine dieser Zahlen beschreibt einen gemessenen Pilotarm. Bei unterschiedlicher Polarisationstransmission, Phasenfehlern im Abgriff oder unabhängigen Referenzfasern sind weitere Grenzen nötig.

## 2 · Neun Projektionen und zwei Gegenproben

Verwende eine eigene Kohärenzreferenz vor Wmix in getrennten Diagnosefenstern. Die Ausgangsmoden werden über den kalibrierten Gegenweg von O0 und O1 bis auf die gemeinsame Ebene abgebildet. Alternativ muss eine unabhängige komplexe Feldmessung dieselben Modefunktionen liefern. Reziprozität, Verluste, die jeweilige Analysatorstellung, die Polarisationsbasis und die Rückkehr in die Signalkonfiguration müssen nachgewiesen werden. Die Spiegelung der y-Achse am gefalteten Ausgang ist explizit zu vermessen. Die realen Ausgänge dienen als zwei zurückgehaltene Kontrollen ohne Nachanpassung.

Die [neun Projektionen](Proben.csv) verwenden das Zentrum und für jede Achse einzeln die Messlagen ±S₀ = ±0,10 mm sowie die effektiven Neigungen ±B₀ = ±0,00060 rad. Bei einer Verschiebung muss die Krümmung mitgeführt werden. Die positive und negative Phase werden jeweils mit dem unabhängigen Vier-Schritt-Verfahren ermittelt. Bei M2 entspricht eine um 100 µm verschobene Sonde mit b = 0 einer lokalen Neigungsänderung um 674,44 µrad. Bleibt diese Korrektur aus, können bei d = 2 µm und a = 0 ein Fehler von 5,232 mrad in einer einzelnen Probe und eine scheinbare Neigungsdifferenz von 13,49 µrad entstehen. Die Symmetrieprüfung kann diesen linearen Fehler übersehen.

    aᵢ = wrap(φ(+S₀)−φ(−S₀))/(k S₀)
    dᵢ = −wrap(φ(+B₀)−φ(−B₀))/(k B₀).

Die Paarmittel müssen zum Zentrum passen. Fordere |wrap(φ+ + φ− − 2φ₀)| ≤ 4ε. Zwischen den Messungen auftretende Drift, Positionierfehler und zusätzliche Phasen der geänderten Messoptik gehören in ε. Die Grobmessung muss k S₀ |a| + 2ε < π und k B₀ |d| + 2ε < π sichern. Ohne sie kann selbst eine Neigungsdifferenz von 16,2 mrad bei allen neun Stellungen wie null aussehen. Das Programm fordert deshalb unabhängige Grobgrenzen und prüft die Differenz nahe dem Schnitt der Winkelkoordinate. Sie müssen für dieselben Felder gelten.

Aus Einzelgrenzen ε folgen Unsicherheitsradien 2√2 ε/(k S₀) und 2√2 ε/(k B₀). Für ε = (0,412406 + 0,100) mrad sind dies 1,869 µrad und 0,312 µm aufgerundet. Die zweite Zahl im Fehleransatz ist eine zusätzliche Voraussetzung. Bei den Ausgangskontrollen ist je Port der Winkelrest zwischen gemessenem Phasenabstand zur Mitte und dem aus s,b,d,a berechneten δ samt Unsicherheiten zu begrenzen. Zwei Referenzmessfehler, Unsicherheiten aller Vektoren und Wiederkehrfehler gehen in die Verträglichkeitsprüfung ein. Die zulässige Modellabweichung ist separat zu budgetieren. Ein unauffälliger Rest allein bestätigt das Gaussmodell nicht. Neun Mittenmessungen garantieren keinen Breitbandübertrag.

## 3 · Fehlergrenze bei zwei unterschiedlichen Ausgängen

Sei das vor der Projektion normierte Spektrum gemeinsam, ebenso der Bezugszustand für alle acht Umkehrzellen einer logischen Achse. Die normierte spektrale Phase der zentralen Bezugsmode einschliesslich des Plattenstapels ist ψ(f) mit ψ(0)=0. Der Winkel zum Sollwert bei der Mittenfrequenz sei durch Φ begrenzt. Für jede relevante Frequenz muss die Abweichung jeder Ausgangsphase von dieser gemeinsamen Referenz zusätzlich durch u begrenzt sein. Dies umfasst eine Prüfung der Dispersion der Differenz über das Band. Die drei spektralen Projektionen dienen auch diesem Abgleich. Getrennte kleine Beträge der gemittelten Fehler genügen dafür alleine nicht.

Mit den oberen Normgrenzen D,A,S,B für d,a,s,b und c = (k_max w_max / 2)² gilt bei einem Verlust von höchstens L je zentralem Anteil durch den Tausch, ohne kohärente Rückkehr der Seiten,

    u = k_max (A S + B D) / 2
    ℓ_max = D S/w_min² + c A B − ln(1−L)/2
    H = (S²+D²/4)/w_min² + c (B²+A²/4) − ln(1−L).

Der unnormierte Effekt pro Port ist Gⱼ Dⱼ† Pⱼ Dⱼ. P₀ und P₁ sind für dieselbe Frequenz komplementäre Projektoren der realen, ansonsten verlustfreien Analyse. Dⱼ ist diagonal mit exp((ℓⱼ+iθⱼ)/2) und dessen Kehrwert, |ℓⱼ|≤ℓ_max, |θⱼ|≤Φ+u≤π. Der Skalar Gⱼ liegt nach Ausklammern gemeinsamer Verluste zwischen exp(−H) und 1. Gemeinsame spektrale Filter gehören ins Bezugsspektrum. Die rückprojizierte räumliche Mode pro Port muss für die beiden Polarisationsanteile gleich sein. Beliebige polarisationsempfindliche Kopplungen sind ausgeschlossen.

Ohne G beträgt die Operatornorm des Diagonalfehlers höchstens exp(ℓ_max)−1. Aus |P₀₁|≤1/2 folgt für die Nebendiagonale die Grenze sin((Φ+u)/2). Somit ist der absolute Fehler je Port höchstens e als Summe dieser Terme, auch nach Mittelung über f. Für ideale Massen p und 1−p lautet der Fehler nach Normierung |(1−p)e₀ − p e₁| / (1+e₀+e₁) ≤ e/(1−2e) für 2e<1. Für die verbliebenen positiven Massen ändert ein Skalarverhältnis bis exp(H) den Anteil um höchstens tanh(H/4), wie Maximieren von rp/(rp+1−p)−p zeigt. Dies bleibt gültig für frequenzabhängige Faktoren, da deren effektive Mittel im selben Intervall liegen.

Erst danach mitteln wir die acht normierten Zellen gleichgewichtet. Für den gemeinsamen Bezugszustand gilt die [Analysatorgrenze](quelle/Analyse.txt) aus QGC-03 bei achsfestem Retardanzfehler über die Zellen je Frequenz. Die danach verbleibende ideale Projektion hat durch die spektrale Phase den Zusatzfehler |1−Γ|/2 oder weniger, weil der Betrag der Nebendiagonale des Eingangszustands höchstens 1/2 ist. Das setzt ausser der Phase eine frequenzunabhängige ideale Präparation voraus. Die absolute Phase des Plattenstapels geht nur einmal über die direkte Referenz ein. Es wird kein früheres Gesamtbudget dazugezählt.

    Fehler ≤ e/(1−2e) + tanh(H/4) + 0,002967/2 + 0,00168731.

Für k≤7800/mm, 0,27≤w≤0,35 mm am Tap, L=0,000992 und (D,A,S,B)=(2 µm,25 µrad,5 µm,20 µrad) folgt 0,75643 Prozentpunkte aufgerundet. Die geometrischen und optischen Schranken müssen über das ganze verwendete Spektrum gelten. Die spektrale Restmasse in der Interpolation begrenzt nur den Phasenterm. Bei Abweichungen ausserhalb des Rasters muss man dort die Projektion ebenfalls belegen oder den abweichenden Anteil an den registrierten Ereignissen gesondert nach oben begrenzen und hinzurechnen. Ein idealer langer Gauss-Schwanz ist kein Beleg. Gleiches gilt für Aberrationen, ungleiche Detektion, Mischgewichte, Präparation, Rückreflexe und Seitenlicht. Die Zahl ist eine innere optische Teilschranke für konditionierte Wahrscheinlichkeiten. Sie gilt weder für die vollständige Zählstatistik noch als Zertifikat der Hardware.

Für die separate Pilotmode mit S≤0,5 µm und B≤2 µrad kann sich der geometrische Versatz zwischen Kalibrierung und Lauf um bis zu 2u = 0,12870 mrad ändern. Innerhalb der angesetzten Änderungsgrenze von 0,200 mrad bleiben dann 0,07130 mrad für alle übrigen Änderungen.

Methodischer Vergleich zur [komplexen Interferenz von Gaussstrahlen](https://pubmed.ncbi.nlm.nih.gov/24922024/) und zum [Überlapp bei Faserkopplung](https://www.rp-photonics.com/tutorial_passive_fiber_optics6.html). Die Rechnungen und Grenzwerte dieses Dokuments gehören zum X6-Entwurf.
