# Was erzwingen die alten Lasten?

Diese Gegenrechnung ist intern. Sie benutzt die Vorgaben aus N45 und eine eigene Darstellung der Ordnungsintervalle. Alle Aussagen betreffen dieselbe alte Präparation, neun untereinander unvergleichbare neue Ereignisse und die volle Zielreaktion aus N45. Die Verbindung mit einer gemeinsamen Wurzel ändert die folgenden Argumente nicht.

## Ein bis sechs vollständige Vorgängerarme

Jedes Kind j sieht eine nichtleere Teilmenge von mⱼ ganzen Viererketten mit Zeiten (17, 32, 48, 56). Es gibt keine weiteren Vorgänger ausser der optionalen gemeinsamen Wurzel bei 0. Deren Kopplung verschwindet, da mindestens vier Ereignisse dazwischenliegen. Für jedes beteiligte Armstück gilt mit c = (−8, 16, −9, 1) und d = (47, 32, 16, 8)

    Σ cᵢ = Σ cᵢdᵢ = 0,   Σ cᵢdᵢ² = −3528.

Damit gilt auch bei einer gemeinsamen Verschiebung aller vier Differenzen dieses Kindes, also für jede neue Uhr yⱼ > 56,

    Fⱼ = 19(1−mⱼ),   wⱼ = 1/8 + Fⱼ/4096 = (531−19mⱼ)/4096.

Die neue Uhrgleichung verschwindet. An einem alten Arm hat jeder Ort i die Reaktionsänderung ΔJᵢ/h = cᵢ Σⱼ wⱼ(yⱼ−uᵢ), summiert über die zugehörigen Kinder. Das Teilen durch cᵢ und die Differenz zwischen zwei verschiedenen alten Orten eliminiert die yⱼ. Aus der vorgeschriebenen Reaktion 3(493/4096)(−376,512,−144,8) folgt so je Arm

    Σⱼ (531−19mⱼ) = 3·493.

Modulo 19 muss die Kinderzahl je Arm kongruent zu drei sein, da 531 und 493 beide Rest 18 haben. Bei höchstens neun Kindern sind es genau drei. Dann ist die Summe der mⱼ je Arm sechs. Über die sechs Arme summiert wird jedes Kind genau mⱼ-mal berücksichtigt. Somit gelten

    Σⱼ mⱼ = 18,   Σⱼ mⱼ² = 36,   Σⱼ (mⱼ−2)² = 0.

Jedes Kind hat genau zwei Elternspitzen. Der Test prüft die beiden ganzzahligen Reduktionen durch vollständige Aufzählung. Die Folgerung gilt nur bei den angenommenen Vorgängermengen, Feldern und Lasten. Insbesondere folgt hieraus kein Wachstumsgesetz.

## Mehrere Kinder am selben Paar

Die Gleichungen verbieten keine Wiederholungen eines Elternpaars. Bei yⱼ = 64 ist daher jede symmetrische 6×6-Matrix mit ganzzahligen nichtnegativen Einträgen, Nulldiagonale und Zeilensummen drei zulässig. Ein oberer Eintrag zählt die Kinder des entsprechenden Paars. Die Rekursion füllt zeilenweise den noch offenen Grad mit einer sortierten Liste späterer Indizes. Sie verwirft negative Restgrade. Dies erzeugt jede solche Matrix genau einmal. Im Protokoll bedeutet etwa „01 01“ zwei verschiedene Kinder mit Elternspitzen 0 und 1.

Die maximalen Ereignisse und ihre jeweiligen unmittelbaren Vorgänger sind intrinsisch erkennbar. Deshalb liefert eine Isomorphie der Ordnungen eine Umbenennung der sechs Arme samt Erhaltung aller Vielfachheiten. Umgekehrt lässt sich jede solche Umbenennung durch passende Bijektionen der gleichartigen Kinder erweitern. Die Bahngrösse unter den Armvertauschungen ist 720 geteilt durch die Stabilisatorgrösse. Für die Automorphismenzahl der gesamten Ordnung muss noch mit f = ∏ Mₐᵦ! über die 15 ungeordneten Paare a < b multipliziert werden. Die Ketten selbst besitzen keine innere Permutationsfreiheit.

Es gibt **760 Matrizen in neun Bahnen**. Zwei Bahnen mit zusammen 70 Matrizen sind einfach. Mit gemeinsamer Wurzel sind alle neun Ordnungen zusammenhängend. Für jede der 760 Matrizen rechnet der Test die vollen 33 und 34 Ereignisse aus, mit umgekehrter Benennung zusätzlich je einen Vertreter pro Bahn. Für ein vergleichbares Paar a < v ist die Zahl der Zwischenorte die Anzahl gesetzter Bits in der Schnittmenge von Zukunft(a) und Vergangenheit(v). Alle Kinder besitzen dasselbe Muster von Intervallgrössen. Alle 1 520 Rechnungen treffen ihre jeweiligen Zielwerte. Der geometrische Anteil D beträgt ohne bzw. mit Wurzel 27 bzw. 28, der Staubanteil −48796579/1204224 bzw. −57155363/1204224, der Zusatz jeweils 3249/16384. Weder die freie stationäre Gleichung noch das lokale strikte Vergangenheitsbild eines isolierten Kindes kann die Einfachheitsannahme begründen.

## Zweite Zählung und drei Stichprobenräume

Drei unterscheidbare Enden pro Arm werden paarweise verbunden. Ein inneres Paar am selben Arm ist verboten. Inklusion und Exklusion zählt die zulässigen Paarungen. Für j vorgegebene Arme gibt es je drei Möglichkeiten, ein inneres Paar festzulegen, und die übrigen Enden werden beliebig gepaart. Damit erhält man

    Σⱼ₌₀⁶ (−3)ʲ binom(6,j) (17−2j)!! = 11 608 920.

Jeder Matrix entsprechen (3!)⁶ / f Paarungen. Die Zuordnung der drei Enden zu den drei Kindern pro Arm zählt die Vertauschungen paralleler Kinder doppelseitig mit, die simultane Umbenennung dieser Kinder beschreibt dieselbe Paarung. Die über die Matrizen summierten Zahlen liefern exakt die obige Gesamtsumme.

Gleichgewichtung der Matrizen, der Bahnen oder der zulässigen Endenpaarungen ergibt für das Ereignis „einfach“ jeweils 7/76, 2/9 oder 1008/3583. Alle drei Konventionen respektieren Umbenennungen, keine ist durch die stationären Daten ausgezeichnet. Es handelt sich um bedingte Endverteilungen. Die zusätzliche Unterscheidbarkeit der Enden ist eine Zählkonvention. Sie belegt keine Existenz physikalisch markierter Kanäle.

## Bewegliche Uhren bei unveränderten alten Reaktionen

Für die Lösungen mit zwei Vorgängern und yⱼ = 64 + δⱼ bleibt die Wirkung konstant. Die vier alten Reaktionsänderungen an Arm a bleiben genau dann gleich, wenn die Summe der dort anliegenden δⱼ verschwindet. Sei A die vorzeichenlose 6×9-Inzidenzmatrix. Der zulässige Verschiebungsraum ist lokal ker A. Ein Vektor im linken Kern erfüllt xₐ = −xᵦ für jedes verbundene Paar. Jede bipartite Komponente des Armgraphen liefert daher eine freie Amplitude, jeder ungerade Kreis erzwingt auf seiner Komponente null. Es gilt

    dim ker A = 9−6 + Anzahl bipartiter Komponenten des Armgraphen.

Der Prüfer ermittelt die Dimension separat durch rationale Elimination. Sie beträgt vier für K₃,₃ und drei für das Prisma. In beiden Fällen ist die alternierende Verschiebung um ±1 auf einem Viererkreis zulässig. Die isolierte Verschiebung eines Kindes um +1 erhält dagegen die Wirkung und verfehlt die Zielreaktionen. Diese Freiheitsgrade des Randproblems sind keine dynamisch nachgewiesenen Schwingungen. Wenn die Enduhren selbst als Beobachtungen festgelegt sind, entfällt der Spielraum. Für die frühere Selektion oder eine Interferenzprognose fehlt weiterhin ein Gesetz.
