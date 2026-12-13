# Ordnung, Feldgleichungen und Zertifikate

## Welche Einfügungen werden erfasst?

Die alte strikte, transitive Relation auf den 23 beschrifteten Orten bleibt als induzierte Ordnung erhalten. Sei P die alte Vergangenheit von a, U seine alte Zukunft und Q die alte Vergangenheit von b. P und Q sind Ideale, U ist ein Filter. Nötig und hinreichend sind P ⊆ Q, 21 ∈ Q, 21 ∉ P ∪ U und P × U als Teil der alten strikten Relation. Damit ist auch P ∩ U leer. Die beiden zusätzlichen Relationen sind a ≺ b und 21 ≺ b, wobei die letzte bereits in Q kodiert ist. Ein alter Nachfolger von b würde der Maximalität von 21 in N23 widersprechen. Umgekehrt ist die so ergänzte Relation transitiv, da jede Kette über a mit alten Endpunkten bereits durch P × U abgedeckt ist. Aus diesen Daten folgt die erweiterte Ordnung eindeutig.

Die Enumeration erzeugt die 434 alten Ideale einmal durch Hinzunahme eines Ortes in topologischer Reihenfolge, ein zweites Mal aus den maximalen Antiketten jedes Ideals. Für die Filter wird die zweite Konstruktion auf der dualen Ordnung wiederholt. Es ergeben sich 42 114 Tripel (P,Q,U). In einer CSV-Bitmaske steht das Bit mit Wert 2^i für den alten Ort i. Beschriftete Anbindungen sind die Zähleinheit. Kein Quotient nach Automorphismen wird gebildet.

## Drei notwendige Gleichungen auf N25

Für neue Relationen gibt die Anzahl der strikt zwischenliegenden Ereignisse den Schichtkoeffizienten k an. Für 0, 1, 2 und 3 Zwischenorte lautet er 1, −9, 16 und −8, danach 0. Die Archivkonstante der Dichtezeile ist 19. Die Gewichte von a und b sind strikt positiv und beide Uhren werden frei variiert. Für i∈P sei k_i der Koeffizient i→a, für i∈Q sei ℓ_i der Koeffizient i→b. Beim letzten kommt a genau dann als Zwischenort hinzu, wenn i∈P. Für a→b ist λ der Schichtwert von |U∩Q|. Somit reichen P, Q und λ für diese drei Gleichungen aus. Es gibt 12 175 verschiedene Tripel (P,Q,λ). Für je einen Vertreter wird die vollständige Relation aufgebaut und jede benötigte Schicht direkt als Schnitt von Zukunft und Vergangenheit gezählt.

Mit alten Rohuhren Y_i, t=Y_a und s=Y_b müssen folgende Ausdrücke verschwinden.

    D_a(t) = 19 + Σ k_i (t−Y_i)²
    D_b(t,s) = 19 + Σ ℓ_i (s−Y_i)² + λ(s−t)²
    −G_b/w_b = Σ ℓ_i (s−Y_i) + λ(s−t)

Die alten Gewichte gehen in diese drei notwendigen Zeilen nicht ein. Eine Einfügung kann alte Gleichungen verändern. Deren zusätzliche Anforderungen können eine durch die neuen Zeilen ausgeschlossene Anbindung nicht wieder zulassen. Die Zeitordnung verlangt unter anderem t > max Y_P (falls P nicht leer), s > max Y_Q und s > t. Die Hauptprüfung darf weitere Bedingungen wie t < min Y_U fortlassen, weil sie nur Ausschlüsse behauptet.

Seien n=Σℓ_i, M=Σℓ_iY_i, C=19+Σℓ_iY_i². Am terminalen stationären Punkt muss H(t)=(n+λ)(C+λt²)−(M+λt)² verschwinden. Diese notwendige Gleichung gilt auch bei n+λ=0. Schreibe D_a=At²+Bt+C_a und H=dt²+et+f. Eine gemeinsame endliche Wurzel verlangt

    (Af−dC_a)² − (Ae−dB)(Bf−eC_a) = 0.

Dies folgt aus der Sylvester-Determinante und bleibt als notwendige Bedingung bei Gradverlust gültig. Eine identisch verschwindende Determinante entscheidet den Test nicht. Auf der Archivbox schliesst die Resultante 41 617 schwere und 41 619 leichte Anbindungen aus. Ein zweiter Rechenweg umschliesst lineare und quadratische Nullstellen von D_a, prüft die Zeitordnung und setzt sie in G_b und D_b ein. Er schliesst allein alle 42 114 Fälle auf jedem Zweig aus, darunter die 497 bzw. 495 algebraisch unentschiedenen Fälle. Die Wege teilen die archivierten Eingaben und die Schichtregel. Es handelt sich um eine interne Gegenrechnung.

Jeder rationale Uhreingang wird auf ein ganzzahliges Raster mit Einheit 10⁻¹² nach aussen gerundet. Alle Produkte werden anschliessend exakt mit beliebig grossen Ganzzahlen ausgeführt. Auch Quadrate, Wurzeln und Quotienten werden nach aussen eingeschlossen. Der konstante Dichteanteil ist in diesen Einheiten 19·10²⁴. Die CSV-Endpunkte beziehen sich auf die Polynome in dieser Skalierung. Bei unbeschränkbaren linearen Wurzeln oder möglicherweise verschwindendem Nenner bleibt die betroffene Prüfung offen. Für die Zusatzboxen werden offene Fälle ergänzend um ihre jeweilige Kandidatenuhr zentriert. Ein künstliches System mit bekanntem gemeinsamen Nullpunkt prüft, dass ein kompatibler Fall auffindbar bleibt.

## Die vierte Zeile und ein tatsächlicher Teiltreffer

Für den freien Seitenort ist, bis auf die gemeinsame Vorzeichennormierung des Archivs,

    G_a = −w_a Σ k_i(t−Y_i) + λw_b(s−t) + Σ_{j∈U} k_aj w_j(Y_j−t).

Alle Materiegewichte sind nichtnegativ. An a und b sind sie positiv. Nach drei Zeilen bei Zusatzradius 1/1024 verbleibt je Präparation genau eine Klasse (P,Q,λ), mit sechs bzw. fünf möglichen U. In beiden Klassen ist λ=1 und jede kausal erlaubte erste Wurzel hat Σ k_i(t−Y_i)<0. Schwer folgt dies aus Σ k_i=0 und einem strikt positiven ersten Moment. Leicht ist Σ k_i<0, die kleinere Wurzel liegt zu früh. Auf der grösseren Wurzel ist die halbe Ableitung von D_a strikt negativ. Die exakte Nachprüfung benutzt hier direkt rationale Archivgrenzen. Für U leer und U={10} kann beim positiven Beitrag von b die Uhrbilanz folglich nicht verschwinden. Alle sieben verbleibenden Konstellationen haben mindestens einen negativen alten Schichtkoeffizienten k_aj. Die Möglichkeit einer Vorzeichenkompensation beweist keine stationäre Lösung.

| Zweig | Alte Vergangenheit P des Seitenorts | Verbleibende alte Zukunftsmengen U |
|---|---|---|
| Schwer | {0,1,2,15} | {9,10}, {8,9,10}, {7,8,9,10}, {7,8,9,10,18} |
| Leicht | {0,1,2,15,16,17,19,20,22} | {9,10}, {8,9,10}, {7,8,9,10} |

Q steht für beide Klassen explizit im JSON. In beiden Zeilen ist P vollständig in der alten Vergangenheit von 21 enthalten. Folglich ist keine der 27 236 Varianten mit einem unmittelbaren positiven Zufluss von einer zu 21 unvergleichbaren alten Marke darunter.

Für den leichten Zweig belege die Altuhrkoordinaten zuerst mit den rationalen Mittelpunkten der Archivintervalle. Auf dem Segment 0≤z≤1 ändere die Uhren von 15,16,17,20 um −z/1024 und die von 19,21,22 um +z/1024. Alle übrigen Uhren bleiben fest. Wähle U leer. Die Einschlüsse in Nachpruefung.json garantieren über das gesamte Segment eine positive Diskriminante der ersten Dichtegleichung, eine stetige grössere Wurzel t und eine stetige terminale Uhr s aus G_b=0. Alle alten und neuen Ordnungslücken sind auf diesem Segment grösser als 0,03265. D_b ist am einen Ende positiv, am anderen negativ. Der Zwischenwertsatz liefert mindestens einen Punkt mit allen drei Gleichungen erfüllt. Zugleich gilt dort für alle w_a,w_b>0 strikt G_a>0. Diese Konstruktion bestätigt unabhängig von der Breite des ursprünglichen Ausschlussintervalls, dass die vierte Zeile qualitativ zusätzliche Information trägt.

## Erhaltener alter Sattel

Wird exakt derselbe alte stationäre Feldzustand beibehalten, ist eine noch einfachere Aussage möglich. Solange b der einzige neue Nachfolger von 21 ist und alle anderen neuen Orte mit 21 unvergleichbar sind, kann keiner von ihnen in einem alten Intervall mit Endpunkt 21 liegen. Auch zwischen 21 und b liegt dann kein Ort. Die einzige Änderung der alten freien Uhrzeile G_21 ist +w_b(s−Y_21)>0. Dies schliesst auf exakt festgehaltenem altem Sattel eine positive Fortsetzung dieser Form unabhängig von der Zahl der seitlichen Orte aus. Bei einer gemeinsamen Neuvariation muss die alte Uhrzeile diese Änderung kompensieren.

## Archivgrundlage

Beide Datenregister und die unveränderten Python-Quelldateien sind im Paket enthalten. Die Quellobjekte wurden beim Einlesen gegen ihre Git-Blob-Kennung geprüft. SHA256SUMS deckt alle Nutzdateien ab. Der lokal vor der Rechnung festgelegte Prüfvertrag hat die SHA-256-Summe 2b3b744e186daf600baa0da98c154f22ca792a5509403c65e3b9cf23c63df9e0. Zusatzboxen, Vorzeichenfilter und Zwischenwertzeuge sind nachgelagerte Auswertungen. Die Rechnung nutzt die endliche archivierte Staubwirkung. Ein Übergang zu einer anderen Wirkung, einer kontinuierlichen Raumzeit oder einer messbaren Oberfläche ist hier offen.

[Ordnung, Konventionen und Herleitung der stationären Zeilen, PR 436](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0bd6dd8da6bb02fdd91a4425c222bf3029adadfe/research/rax_cqg/dust_collapse/p3_ereignis_21_fortsetzung_und_materialgrenze_v0_1)

[Quellregister N22 und N23 am selben Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0bd6dd8da6bb02fdd91a4425c222bf3029adadfe/research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1/quellen)
