# Lichtlaufzeit und Intervallzertifikat

## 1. Vier Weltlinien und zwei Sendeepochen

In der Kontrollraumzeit ist c=1. Vier Materialmarken haben Positionen Xᵢ(t)=(1−ηt)Pᵢ mit |Pᵢ|=R, von der Synchronisation zur Laborkoordinatenzeit null an gemessen. Die runde Schale darf auch ruhen. Für η≥0 und ηR<1 ist die Eigenzeitrate aller Marken g=√(1−η²R²). Alle Uhren werden durch den gleichen zentrischen Lichtblitz bei dessen Ankunft auf der Schale auf null gesetzt. τ=gt, h=η/g. Ein gemeinsamer konstanter Einheitenwechsel ist zulässig. Vereinbart sind homothetische Bewegung mit fester Mitte, unveränderte Richtungen, flache Lichtwege, unverzügliche Reflexion und dieselbe Taktrate an allen Marken. Die Gültigkeit dieser Annahmen lässt sich aus zwei Epochen allein nicht beweisen.

Gesucht sind bei τ=0 die sechs räumlichen Sehnenquadrate sᵢⱼ=|Pᵢ−Pⱼ|². Für einen bei τ=0 gestarteten Lichtpuls sei u die Dauer von der Auslösung bis zur ersten Reflexion auf der synchronisierten Bordzeitskala. Die beiden Teilwege haben im Allgemeinen verschiedene Laufzeiten. Aus dem flachen Lichtkegel folgt u²=sᵢⱼ(1−hu). Denn die räumliche Distanz zwischen Ausgangsort und bewegtem Spiegel erfüllt |Pᵢ−(1−ηt)Pⱼ|²=(ηRt)²+(1−ηt)sᵢⱼ. Der Rückweg dauert in Eigenzeit (1−hu)u. Das folgt aus der Symmetrie der gleich langen Radialvektoren und der Skalierung aller Längen beim zweiten Start. Für die lokal am ursprünglichen Sender gemessene Umlaufdauer D ergibt sich

    D = 2u − h u²,    y = 1−hu = √(1−hD),
    sᵢⱼ = D² / [ y (1+y)² ].

Bei h=0 gilt sᵢⱼ=D²/4. Bei einer zweiten Emission zur bekannten Eigenzeit Δ skalieren alle räumlichen Längen um den Faktor 1−hΔ, die Geschwindigkeiten bleiben gleich. Daher D₂=(1−hΔ)D₁. Jede Paardoppelmessung grenzt denselben Parameter h ein. Der Leser schneidet die sechs zulässigen Bereiche und die Lebensdauerbedingung der Schale. Für gegebenes gemeinsames h müssen auch erste Messung und zurückgerechnete zweite Messung überlappen. Jeder Satz verträglicher Rohdaten liegt in den berechneten Sehnenintervallen. Eine zusätzliche gemeinsame Skala multipliziert alle Sehnenquadrate mit derselben positiven Zahl; die Entscheidung verwendet nur Verhältnisse. Die Orientierung des Zentrums oder seine Distanz zu einer realen N23-Station werden nicht daraus bestimmt.

## 2. Eine Garantie für die gemeinsame Unsicherheit

Jede präzise mit den Zeitintervallen verträgliche Konfiguration wird in den berechneten äusseren Boxen eingeschlossen. Die Rechnung lässt teilweise mehr Kombinationen zu, als physisch zusammenpassen. Daher ist ein strikter positiver Befund auch für die tatsächliche gemeinsame Unsicherheitsmenge gültig. Ein über die Schwelle reichendes Intervall bedeutet zunächst Unentschiedenheit des Verfahrens. Das grobe Paar 009/075 weist in einem konkreten Fall zwei tatsächlich verträgliche Welten nach. Die meisten Intervalloperationen sind exakt rational. Wurzeln werden auf ein dyadisches Raster 2⁻⁷² nach aussen gerundet. Zur Ausgabe werden die Intervallenden nochmals nach aussen gerundet; die Entscheidungen fallen vorher.

Für vier Punkte auf der runden Schale mit ihrem Umzentrum im Inneren ihres Tetraeders sei k der kleinste Abstand des Zentrums zu einer Fläche, geteilt durch den Umradius R. Die kleinste geschlossene Kugelkappe, welche alle vier Richtungen umfasst, hat den Flächenanteil (1+k)/2. Denn für die gerichtete Sichtachse beschreibt die kleinste Stützhöhe der konvexen Hülle um das Zentrum die grösste Verlagerung einer trennenden Ebene. Eine bestimmte Achse verwirklicht die nächste Flächenebene, und die Kugelkappenformel verknüpft deren Kosinus mit dem Flächenanteil. Für p≥1/2 ist somit k²>(2p−1)² die strikte Bedingung. Die Gleichheit genügt bei eingeschlossenem Kappenrand nicht.

Die erste Implementierung schliesst die Differenz-Grammatrix ein, weist mit den führenden Hauptminoren positive Definitheit nach und berechnet die vier baryzentrischen Umzentrumskoordinaten per Cramer-Regel. Nur bei vier strikt positiven Untergrenzen wird der zentrierte Abstand über den Umkreisradius jeder Fläche ausgewertet. Dies ist die Intervallversion der Sehnenrechnung aus PR #429.

Die zweite Fassung verwendet die Orthogonalprojektion auf jede Fläche. Für die drei von A ausgehenden Differenzvektoren seien ihre Normquadrate x,y,z und paarweisen Produkte u,v,w in der Reihenfolge AB·AC, AB·AD, AC·AD. Setze T=xy−u², V=det G und L=zT−y(x−u)v−x(y−u)w. Durch Projektion von AD auf die Flächenebene und Anwendung der gleich grossen Umzentrumsabstände ergibt sich für den signierten Abstand des Umzentrums von ABC, positiv in Richtung D,

    d = L / (2√(TV)),   r_ABC² = xy |B−C|² / (4T),    R² = d² + r_ABC².

T>0, V>0 und L>0 an allen vier Flächen sichern innere Lage. Für jede Fläche ist d²/R²=1/[1+xy |B−C|² V/L²]. Diese Formel vermeidet den Verlust von Präzision bei der Subtraktion fast gleich grosser Zahlen in 1−r_ABC²/R². Die äusseren Schranken beider Methoden werden, sofern verfügbar, geschnitten. Die sechs Kanten werden vor der Intervallrechnung über alle 24 möglichen Benennungen kanonisch sortiert.

## 3. Unabhängige Kontrolle der Vorwärtsrechnung

Der Generator löst jede der beiden gerichteten Lichtstrecken separat. Für die raumzeitlich gleichzeitige Ortsdifferenz w vom Sender zum Ziel beim Start, die Zielgeschwindigkeit v und die Flugzeit t gilt t²=|w+vt|². Die positive Wurzel ergibt sich aus der quadratischen Gleichung. Beim Rückweg werden die bewegten Endpunkte neu eingesetzt. Die berechnete Gesamtzeit wird in Eigenzeit umgerechnet und auf einen Zählbereich [jδ,(j+1)δ] abgebildet; der Prüfer fordert, dass die vollständige Einschliessung im gleichen Zeitbin liegt. Die Referenz für k² berechnet ein getrennter Koordinatenweg mit Kreuzprodukten der Flächennormalen. Für alle 78 Meldesätze werden wahrer gemeinsamer Kontraktionsparameter, sechs wahre Sehnenquadrate und jede ausgegebene k²-Schranke geprüft. Bei einem nicht positiven unteren Rand einer Messbox bleibt die Intervallrechnung konservativ.

Ausgangsecken sind (1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1). Die erste Ecke wird gemäss PR #429 um die z-Achse gedreht, mit cos α=(1−t²)/(1+t²) und sin α=2t/(1+t²). Für die vier t-Werte werden 0, 1/20, 1/10 und 1/5 benutzt. In der bewegten Kontrolle ist η=64/1027 und g=1021/1027, also h=64/1021. Ruhend gilt h=0. Für die drei primären Formen werden die festen Kappenachsen (1,1,1),(1,0,0),(−1,−1,−1) sowie Vollsicht geprüft. Bei t=1/5 wird absichtlich die Kappenachse benutzt, die am ehesten alle vier Marken enthält. Sie ist die nach innen gerichtete Normale der Fläche mit kleinstem Zentrumsabstand. Der Leser bekommt keine dieser Achsen.

## 4. Warum das alte Zeitfenster für diese Methode nicht genügt

In der flachen Vergleichsfamilie aus PR #423 ist der Radius r(t)=R−(t−1/2)/8. Im ganzen Zeitraum von Archivbeginn bis tₑ=17/32 gilt r≥R−1/256. Sind vier mitgeführte Richtungen in keiner geschlossenen Kappe mit Anteil p unterzubringen, so gibt es zu jeder der vier Marken mindestens eine weitere mit Skalarprodukt <1−2p. Andernfalls würde die mit der ersten Marke als Achse gebildete Kappe alle vier enthalten. Bei einem Hinweg zwischen diesem Paar gilt für den räumlichen Abstand seiner zeitlich verschiedenen Endpunkte

    |X₁−X₂|² = (r₁−r₂)² + 2 r₁r₂(1−n₁·n₂) > 4 p (R−1/256)².

Für den Rückweg gilt dieselbe Schranke. Bis zum Fensterschluss wäre also eine Laborumlaufdauer >4√p (R−1/256) notwendig. Diese Zeit und das verfügbare Budget werden auf derselben Archiv-Laborkoordinate verglichen. Die Uhren des neuen Kontrollmodells werden dafür nicht mit der physischen Staubuhr identifiziert. Die Schranke betrifft dieses vollständige nach Archivbeginn betriebene Sechspaar-Lichtprotokoll auf den beiden grossen vorgegebenen Kugeln. Die Schale muss für die ganze Eichung im Bereich des angegebenen linearen Kontrollgesetzes liegen. Frühere Präparation, andere Radien oder ein anderer Messkanal ändern die Fragestellung.

[Projektstand und PR #429](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/429) · [Herleitung der flachen Radiusfamilie aus PR #423](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/abccaa2a52d53c5f978f47c625b164af5b343d22/research/rax_cqg/dust_collapse/n23_einbettung_und_radiusauslese_v0_1/Herleitung.md)
