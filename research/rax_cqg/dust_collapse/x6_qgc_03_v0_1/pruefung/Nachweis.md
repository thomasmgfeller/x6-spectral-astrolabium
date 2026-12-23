# X6-QGC-03 · Gemeinsame Wegprobe

Entwurfsstand 0.1 vom 23.12.2026. Die Schranken gelten im jeweils genannten Modell. Keine physische Messung und keine Vorregistrierung. Die 24 Zeilen ergänzen die bisherigen 15 Haupteinstellungen. Alle Angaben zu Fehlern und Stichproben ausser den ausdrücklich übernommenen Daten sind neue Planungsannahmen. Einheiten für Winkel in Formeln sind Radiant.

## 1 · Vorzeichen und Symmetrie

Im Pluszweig bei 90° erwartet X6-QGC-02 logisch Y = −1 für beide offenen Wege O. Für nur H und nur V sind die **unnormierten** X-Erwartungen +½ und −½. Die Vorzeichen enthalten den bekannten Z-Rahmen. H bzw. V benennt den offenen Weg vor dem Tausch. Die letzte Viertel- und Halbwellplatte haben die Grundwinkel (b,a) = (−45°,0°) für Y und (−45°,−22,5°) für X. Bei Z wären es (0°,0°). Es werden nur diese beiden Platten der Analyse verstellt. Zu jeder Grundeinstellung gehören alle Kombinationen

- r = +1,−1 mit Q-Achse b bzw. b+90°,
- k = 0,1,2,3 mit W-Achse a+45°k und s = (−1)^k,
- Vorzeichen w = rs bei Y und w = s bei X oder Z.

In b und a dürfen feste Nullfehler enthalten sein. q und h sind die tatsächlichen Verzögerungen von Q und W. Sei n = (sin 2b,0,cos 2b), m = (sin 4a,0,cos 4a), c = cos²(h/2), d = 1−c. Durch Rückdrehung des Z-Messvektors unter W ergibt sich

    c Z + d s m + sin(h) sin(2a + kπ/2) Y.

Darauf folgt die Rückdrehung um n mit Winkel −rq. Das s-gewichtete Mittel über k beseitigt den Z-Sockel und die Sinuskomponente. Das zusätzliche Mittel über r zerlegt die Rodrigues-Formel in geraden und ungeraden Anteil. Die signierten effektiven Messvektoren sind

    x = d [(n·m)n + cos(q)(m−(n·m)n)]      für X bzw. Z,
    y = −d sin(q) n × m                     für Y.

Hier bezeichnet x bei X und y bei Y je die Auswertung mit den zugehörigen Grundwinkeln. Beide Normen sind höchstens eins und x·y = 0. Ohne Gewicht bleibt ein Vektor der Norm höchstens c. Die Identitäten gelten punktweise in der Frequenz, sofern die Verzögerungen und Nullfehler beim Verstellen stabil bleiben. Die X-Analyse muss für H und V dieselbe sein. Die acht Winkelpaare sind innerhalb dieses gleich gewichteten Rasters notwendig, wenn je r die drei Terme mit Koeffizienten s, s sin(kπ/2) und s cos(kπ/2) verschwinden und die r-Gruppen gleich gross sein sollen. Die letzten beiden Bedingungen erzwingen gegenüberliegende Paare, die erste dann alle vier oder keines. Diese Einschränkung ist keine globale Minimalitätsaussage.

Für einen festen Achsenfehler je Platte bis A, Verzögerungsfehler bis 2π/L und zusätzliche Stellabweichungen bis j begrenzt analyse.py die Vektordifferenz zu den Sollachsen. Bei X und Z liegt n um höchstens 2A neben der Zielachse und m um höchstens 6A neben n. Damit genügen c_max + 2 sin A + 1−cos(6A) + sin(2π/L) sin(6A). Bei Y genügt 1−(1−c_max) cos(2π/L) cos(6A), mit c_max = sin²(π/L). Die verwendeten kleinen Winkel liegen im monotonen Bereich. Eine Achsdrehung j ändert die Plattendrehung durch Konjugation mit zwei Drehungen um 2j. Die Vektordifferenz wächst um höchstens 4j je Platte, auch bei ungleichen Vorzeichen. Beide Ausgänge sind binär, daher ist die Wahrscheinlichkeitsgrenze die halbe Vektordifferenz.

## 2 · Zusammengesetztes optisches Fehlerbudget

Für die normierte Mitte wird die Zustandsabweichung des Stapels pro Frequenz durch D begrenzt, siehe q03_optik/Grenzen.md. Ein zusätzlicher frequenzunabhängiger relativer Skalarfehler R bis π kostet höchstens sin(R/2). R ist hier die **gesamte weitere** Restphase ohne den schon berechneten Anteil der drei lokalen Jones-Matrizen und ohne die spektrale Restphase. Ein Pilot, der den Stapelfehler bei der Mittenfrequenz kompensiert, darf nicht ohne Messung als Sammelbeleg für R verwendet werden. Insbesondere muss dann auch der Unterschied der Stapelfehler zum Pilot bewertet werden.

Das komplexe spektrale Mittel Γ aus q03_spektrum/README.md liefert bei spektral konstantem Sollzustand und identischen Teilwegspektren einen Spurabstand bis |1−Γ|/2. Der Durchlass u der Mitte kann frequenzabhängig sein. Bei 1−L ≤ u ≤ 1 beträgt der Unterschied zwischen dem ursprünglichen und dem mit u gewichteten Mittel jeder Wahrscheinlichkeit p höchstens

    |Cov(p,u)|/E[u] ≤ sqrt(Var(p) Var(u))/(1−L) ≤ L/(4(1−L)).

Hier bezeichnet L den maximalen Seitenanteil, nicht den Nenner der Retardanzangabe. Damit addieren sich D, der spektrale Fehler, der Gewichtungsterm, der Analysefehler und sin(R/2). Es werden keine statistischen Auslöschungen angesetzt. Voraussetzung sind ideale Eingangspräparation, Versetzer, räumliche Überlagerung, feste Mischplatte und Polarisationsauslese ausser den einzeln modellierten Fehlern. Die Schranke ist vor der Detektion und konditioniert auf die Mitte. Zusätzliche Dispersion, Flächenfehler, betriebliche Drift oder Polarisationsmischung benötigen eigene Messungen. Ein zu grosser oberer Wert ist eine fehlende Garantie und beweist kein Versagen.

## 3 · Zwei falsifizierbare Modellklassen

Jeder geeignete Partner B− definiert eine Gelegenheit. Für Maske m und Frequenz sei ρ_m=(t_m I+v_m·σ)/2 der positive, gegebenenfalls unternormierte Signalzustand unmittelbar vor der Analyse. Dann ist |v_m|≤t_m. Frequenz, unaufgelöste Komponenten und gemeinsame unabhängige Zufallsvariablen dürfen in ein gemeinsames Mass aufgenommen werden. Die Zustände beziehen sich auf denselben Nenner je Gelegenheit. Die Nullmenge besteht aus folgenden Alternativen sowie ihren konvexen Mischungen mit gemeinsamen Gewichten für O,H,V.

1. Additive inkohärente Beiträge ohne Änderung des je anderen Wegs. ρ_O = ρ_H + ρ_V.
2. Ein gemeinsamer Zustand mit skalarer Abschwächung. ρ_H = h₀ ρ_O und ρ_V = v₀ ρ_O mit 0 ≤ h₀,v₀ ≤ 1. Die Summe der Durchlässe ist frei.

Beide Beziehungen dürfen komponentenweise unterschiedlich gewählt werden. Sie setzen ein unverändertes Quellensemble voraus. Es folgt t_H,t_V≤t_O. Die erste Beziehung setzt perfekte Teilung in die zwei einzeln aufgenommenen Beiträge voraus. Bei stabiler rein abschwächender Übersprechung ist die Erweiterung ρ_m = Σ_k f_mk ρ_k mit f_Ok = 1 und 0 ≤ f_Hk,f_Vk ≤ 1 bereits durch komponentenweise Anwendung von Klasse 2 erfasst.

Für die Klickindikatoren I₀,I₁ gilt je Zelle mit physischer Messrichtung z_j das lineare Marginalmodell

    E[I_i] = b_i + ∫ a_i (t_m + (−1)^i z_j·v_m)/2 ,
    G = (a₀+a₁)/2,  T = ∫ G t_O .

Die nichtnegativen a_i enthalten die Signalwahrscheinlichkeit, Quanteneffizienz und ggf. den Faktor 1−b_i. Sie müssen referenzseitig für alle Masken und Stellungen identisch sein, dürfen aber kanal- und frequenzabhängig sein. Gleiche Zellengewichte werden **vor** der Messung festgelegt. D_m ist das arithmetische Mittel der acht w E[I₀−I₁]. N ist nur für O das ungewichtete Mittel der acht E[I₀+I₁]. Leer zählt null, doppelt zählt in N zweimal. Es werden keine Anteile auf die erfassten Signalklicks konditioniert.

Ohne Restfehler eliminieren die Vorzeichen konstante Hintergründe und die asymmetrische Verstärkung des Spurterms. C=−D_O, K_X=D_H−D_V. Für die erste Klasse misst C+K_X die Projektionen auf −y+x und −y−x, für die zweite auf −y+(h₀−v₀)x. Diese Vektoren haben Norm höchstens √2. Integration liefert C+K_X≤√2 T. Gleichheit ist bei idealen Achsen und passender reiner Polarisation möglich. Für N bleibt wegen |a₀−a₁|/2≤G und der ungewichteten Restachse die Untergrenze (1−c_max)T. Positive Hintergrundklicks können sie nur erhöhen.

## 4 · Fehlerreserve und Gegenbeispiele

Gegenüber dem Referenzmodell dürfen die a_i um relativ höchstens δ schwanken, der Betrag der Abweichung von b₀−b₁ von einer maskenspezifischen Konstante höchstens d_b sein. Die beiden Analyseplatten haben je höchstens j zusätzliche Winkelabweichung. Ferner soll die mittlere gewichtete Eingangsabweichung je Zelle ∫G‖ρ′_m−ρ_m‖₁≤ηT erfüllen, mit voller Spurnorm. Bei festen Referenzzuständen kostet der Verstärkungsfehler höchstens 2δT und der Stellfehler 8jT, jeweils für Summe oder Differenz. Der Beitrag der Zustandsabweichung ist höchstens 2(1+δ)ηT, da die tatsächliche Summen- wie Differenzobservable im Signalteil Operatornorm höchstens 2(1+δ)G hat. Die Schranke gilt für das Modell der Zellmittel. Bei korrelierter zeitlicher Änderung von Zustand und Operator muss die Abweichung über alle Einzelschritte mitbegrenzt werden.

    e = 8j + 2δ + 2(1+δ)η
    C + K_X ≤ (√2 + 3e) T + 3d_b ,    N ≥ (1−c_max−e)T
    κ ≥ (√2+3e)/(1−c_max−e) ,         E[W] = C + K_X − κN − 3d_b ≤ 0 .

Der Nenner muss positiv sein. Im Rechenbeispiel j=0,05°, δ=0,005, η=0,001, d_b=0,000002 und |h−π|≤2π/300 **im ganzen Nutzband**. Dann genügt κ=1,50. Andere Fehler sind damit kaum noch abgedeckt. Ein Wechsel der Retardanz mit der Stellung oder unbeschränkte Mehrpaar-, Totzeit- und Zuordnungseffekte invalidieren die Folgerung.

Ein polarisationsselektives Element im ungeteilten Strahl kann zwei orthogonale Komponenten eines reinen Eingangs projizieren und nach gemeinsamer Transformation dieselben drei Zustände erzeugen. Auch kohärente klassische Wellen können die mittleren Intensitäten nachbilden. Ein weiterer Gegenfall ist die Zellwahl der Quelle selbst. Selbst wenn in jedem Zeitschlitz ρ_H=ρ_V=ρ_O/2 gilt, kann ρ_O passend zur aktiven Messachse jeweils den Eigenwert −w bei O, +w bei H und −w bei V haben. Bei idealen gleichen Detektoren folgt C+K_X=2N. Unabhängige Versuche allein verhindern dies nicht. Die gemeinsame Ensemblebedingung ist wesentlich.

## 5 · Fester Test und bedingte Teststärke

Jede der acht Zellen je Maske m bekommt vorab genau n l_m geeignete B−. Für die vier Ergebnisse leer, nur 0, nur 1, doppelt sei u_O=−w(I₀−I₁)−κ(I₀+I₁), u_H=w(I₀−I₁), u_V=−w(I₀−I₁). Festes 0<λ<min(l_O/3,l_H,l_V) und κ=1,5 machen alle Faktoren positiv, auch beim Doppelklick. Definiere

    log E_test = Σ_i log(1+λu_i/l_m) − 8nλ·3d_b .

Unter unabhängigen Versuchen mit den genannten Zellmitteln gilt E[E_test]≤1, denn 1+x≤exp(x) und Σ_i E[u_i/l_m]≤8n·3d_b. Markov liefert P(E_test≥500)≤0,002. Die beiden Portindikatoren je Gelegenheit dürfen abhängig sein. Eine neue Stichprobe nach einem negativen Ergebnis, freies Stoppen, Wahl von λ anhand von Messdaten oder unkontrollierte serielle Abhängigkeiten sind ausgeschlossen. Alternativ würde bei Abhängigkeit eine fast sichere Schranke für die Summe der bedingten Erwartungswerte unter jeder zulässigen Vergangenheit genügen, über das Produkt der auf die bedingten Mittelwerte normierten Faktoren. Dieser Ersatz ist im Experiment offen.

Unter der präzisen unabhängigen Planungsalternative mit Zellwahrscheinlichkeiten p_mj aus zeuge.py folgt für jedes t>0 durch Markov auf E_test hoch −t

    log P(Verfehlen) ≤ t log 500 + 8n [t λ 3d_b + Σ_m l_m (1/8) Σ_j log E_mj[(1+λu_mj/l_m)^(−t)]] .

Für diese zweite Schranke wird die gemeinsame Vierfelderverteilung benötigt. Ein Signal höchstens je Gelegenheit und unabhängige Hintergrundklicks sind zusätzliche Annahmen. O hat Spur 1 und signierte Y-Komponente −0,95. Die Einzelmasken haben Spur 0,505 und X-Komponenten ±0,495·0,94. Die unterschiedliche Abschwächung der Achsen ist z.B. durch eine Mischung aus Identität, X- und Y-Paulioperationen mit Gewichten 0,945, 0,025 und 0,030 möglich. Für den Filtervergleich wird die offene Quadratur mit Re Γ multipliziert. Der angenommene Partnerstrom bleibt dabei konstant. Diese Kopplung ist eine Sensitivitätsrechnung, keine Ableitung des tatsächlichen bedingten Durchlasses aus der Paarmasse.

Das endliche Raster prüft teilerfremde l_O,l_H=l_V zwischen 1 und 6, λ in 1 bis 95 Hundertsteln seiner Obergrenze und t von 0,05 bis 1,50 in Schritten von 0,05. Minimiert wird der rechnerische Bedarf 8n Σl_m vor der Aufrundung von n auf Tausender. Es besteht kein globaler Optimalitätsanspruch. Bei gleichem Endumfang bevorzugen wir hier die kleinere obere Verfehlungswahrscheinlichkeit. Der Exponent t dient der Leistungsrechnung und fliesst nicht in die Testentscheidung ein. Für eine gemeinsame Fehlergarantie sind alle separaten Tests und Kalibrierfehler zusätzlich zu budgetieren. Nichteinhaltung der Voraussetzungen sperrt eine positive Entscheidung.
