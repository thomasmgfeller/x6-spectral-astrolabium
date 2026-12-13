# Rechnungen und Modellgrenzen

## Geometrische Schranke des gemeinsamen Vorgängers

Sei C die zeitlich feste Kugelmitte, P₀ der Ort von Ereignis 0, u die normierte Empfangsuhr, R der Radius bei u=1/2. Die archivierte Aussenmarke 15, ihr Uhrintervall und die obere Weggrenze D₀₁₅ liefern mit der reproduzierten Linsenuntergrenze L für R

    d = |P₀−C| ≥ d_min = L − (t₁₅,oben−1/2)/8 − D₀₁₅ > 0.
    r = |X−C| ≥ r_min(u) = L − (u−1/2)/8.

Die alten Ereignisse 1 bis 22 liegen alle in der strikten Zukunft von 0. Kann die Sonde X eine Nachricht aus dem alten System empfangen, liegt X im abgeschlossenen Lichtkegel von 0. Es folgt |X−P₀|≤s(u)=u−t₀,unten. Für alle früheren Zeiten im betrachteten Fenster kann die gemeinsame obere Schranke s(u_end) und die untere Schranke r_min(u_end) verwendet werden. Für den Winkel θ zwischen P₀−C und X−C folgt aus dem Kosinussatz

    cos θ ≥ min(0, (d_min² + r_min² − s²)/(2 d_min r_min)) = c₀.

Der hier in beiden Präparationen negative Zähler erlaubt den Einsatz des kleinsten Nenners für eine untere Schranke. Bei positivem Zähler ist die schwächere Schranke null sicher. Der Anteil der Einheitskugel in der Kappe θ≤arccos(c₀) beträgt (1−c₀)/2, wie die Integration von sin θ von 0 bis zum Kappenrand zeigt. Die zweite Rechnung benutzt die Kappenhöhe [s²−(r_min−d_min)²]/(2d_min) im äquivalenten Grenzproblem. Sämtliche Endwerte beruhen auf exakten Brüchen, das Zentrum wird nicht geschätzt. Die archivierte schwächere Schranke b auf cos(θ₁₇/2) liefert analog den Raumwinkelanteil höchstens 1−b².

Soll für p>1/2 geometrisch ein Anteil p möglich werden, muss wenigstens

    s(u)² ≥ d_min²+r_min(u)²+2(2p−1)d_min r_min(u)

gelten. Bis u=1 nimmt die linke Seite vom Fensterschluss an zu, die rechte ab. Rationale Bisektion schliesst den frühesten Zeitpunkt ein, zu dem diese notwendige Bedingung aufhört zu sperren. Der Eintritt in die erlaubte Zeitspanne garantiert noch keine erreichbare Sonde. Der Vergleichswert von 0,9595573746 stammt aus einer konservativen Verbreiterung der früheren Flächenintervalle bei ansonsten unbekannter Akzeptanz. Eine beidseitig gemessene kleinere Akzeptanz kann viel informativer sein. Die späte Zieluhr T* der Staubkugel wird im geometrischen N23-Teil nirgends eingesetzt.

## Statistischer Leser für gemessene Teilabdeckung

Sei U das normierte Raumwinkelmass der ganzen materiellen Schale. Die Erfassungswahrscheinlichkeit a(ω)∈[0,1] muss während des Messfensters auch über den radialen Kragen dieselbe Richtungsfunktion sein. Für eine sphärische Geometrie faktorisiert der Volumenanteil dann als p=∫a dU. Für eine Quelle mit Richtungsverteilung Q ist die Erfolgswahrscheinlichkeit q=∫a dQ. Uniform präparierte und unter denselben Winkelmarken transportierte Richtungen liefern Q=U in den gewählten sphärischen Modellen. Eine gleichmässige Färbung bereits detektierter Ereignisse würde eine andere Stichprobe erzeugen. Eine Sensorabweichung zwischen Test- und Nutzsignal ist ebenfalls eine zusätzliche systematische Unsicherheit.

Die unabhängige Referenzstichprobe liefert K~Bin(n,q). Die beiden Poisson-Zählungen haben Mittelwerte ρpV und ρ (Einheitsstandard). Bei Konditionierung auf ihre Summe ist die Gebietsanzahl binomialverteilt mit Parameter t=pV/(1+pV). Für beide Anteile werden zweiseitige Clopper-Pearson-Grenzen über Beta-Quantile bestimmt. Das einzelne Schwanzbudget ist 0,05/24. Die Vereinigungsschranke deckt alle 12 Parameterintervalle der sechs Fälle je Serie simultan mit Wahrscheinlichkeit mindestens 0,95 ab. Sie benötigt keine Unabhängigkeit zwischen den experimentell gekoppelten Welten. Die Zahlenrechnung prüft ausgewählte Beta-Quantile unabhängig über Binomialwahrscheinlichkeiten und rundet die Endintervalle nach aussen. Es handelt sich um numerische Quantile, nicht um einen formalen Gleitkommabeweis.

Sei [v₋,v₊] das aus t/(1−t) gewonnene Intervall des effektiv gezählten Vierervolumens und [p₋,p₊] das Akzeptanzintervall. Für p₋>0 liegt das vollständige Volumen in [v₋/p₊,v₊/p₋]. Bei p₋=0 gibt es mit diesem Verfahren keine endliche obere Flächengrenze. Falls ‖Q−U‖_TV≤ε, so gilt wegen 0≤a≤1 die Ungleichung |p−q|≤ε. Deswegen werden vor der Division die beiden Enden um ε nach aussen verschoben und auf [0,1] begrenzt.

Wie im Vorgängerversuch wird die radiale Eigendicke aus der gemessenen Radarumlaufdauer d und |∂T log L|≤1/8 zwischen (d/2)exp(−Δ/8) und (d/2)exp(Δ/8) eingeschlossen, mit Δ=1/16 und allen zulässigen Taktfehlern. Bei sphärischer Symmetrie, 0≤∂ℓ S≤1 und −1≤∂T S≤0 gilt q_R−Δ≤R*≤q_R+w_oben für q_R²=V/(4π∫ℓ(T)dT). Quadrieren auf dem nichtnegativen Bereich liefert das Flächenintervall. Die Maske ist ein räumlicher Erfassungsanteil zusätzlich zur gemeinsamen lokalen Volumeneichung. Beides wird nur einmal korrigiert.

## Was bei gemeinsamem blindem Fleck übrigbleibt

Im alten Gegenpaar gilt pV_klassisch=V_verformt, während A_verformt=(16/25)A_klassisch. Die Radarwege sind gleich. Hat auch die Testquelle ihren gesamten Träger in der akzeptierten Kappe, ist q=1 im klassischen ebenso wie im verformten Modell. Für verdeckte Modellzuordnung stimmt damit die gesamte Datenverteilung überein. Für einen gemeinsamen positiven Schätzwert minimiert der harmonische Mittelwert den grössten relativen Fehler; dieser beträgt (1−16/25)/(1+16/25)=9/41. Bei zufälligen Schätzern mit derselben Verteilung in beiden Welten liefert Konvexität mindestens denselben maximalen erwarteten relativen Absolutfehler. Eine einmal zufällig gedrehte und danach festgehaltene Punktquelle ist ebenfalls keine Folge unabhängiger Richtungen. Die Chance auf lauter Treffer beträgt in diesem Fall p statt p hoch n.

## Quellen und Eingaben

- [GitHub-Stand und Ursprung des frühen N23-Gegenrichtungstests](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d8a2514a1e9c8c88546276fce0e8835933bd8c0b/research/rax_cqg/dust_collapse/n23_zentrumspruefung_und_radarechos_v0_1)
- [Frühe Echos der markierten Staubschale, PR #427](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/427)
- [NIST Technical Note 2119, Abschnitt 4.1, exakte Binomialintervalle](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2119.pdf)
- Das vorherige Arbeitsresultat „Die Fläche der markierten Staubschale“ ist mit den benötigten Daten, der Akzeptanzschwelle und der geprüften Generatorquelle im Ordner quellen enthalten. Die Prüfsummen sind im Verifikationsprogramm festgehalten.
