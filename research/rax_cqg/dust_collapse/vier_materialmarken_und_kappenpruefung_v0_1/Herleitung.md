# Geometrie, Leseregel und Grenzen

## Der Lichtweg begrenzt die Materialrichtungen in den flachen N35-Kontrollen

Sei C das im gewählten Zweig feste Zentrum und P die ruhende Station. Für eine Sendung zur Zeit s und Empfang zur Zeit e am selben Ort beträgt bei Lichtgeschwindigkeit 1 und unverzüglicher Reflexion die Weglänge bis zum Kontakt X genau (e−s)/2. Seine Uhr ist (s+e)/2. Aus den archivierten Intervallenden folgt für alle sechs Kontakte einer Realisierung ein gemeinsames Maximum L der Weglänge sowie eine gemeinsame obere Kontaktuhr u. Ihr radialer Abstand von C beträgt mindestens r = R(1/2) − (u−1/2)/8. Der Leser nutzt an dieser Stelle die Radien der Kontrollgeometrie ausdrücklich als Eingabe für eine Richtungsdiagnose.

Für den Winkel θ zwischen X−C und P−C ist der Abstand von X zur Geraden CP höchstens |X−P|. Damit ist sin² θ ≤ x²=(L/r)². Weil |X−P|<r≤|X−C|, ist die Projektion auf CP positiv und θ spitz. Die normierte Kappenfläche ist (1−cos θ)/2. Wegen √(1−x²) ≥ 1−x² folgt durch Rationalisieren der Zählerdifferenz

    (1 − √(1−x²))/2 = x² / [2 (1+√(1−x²))] ≤ x²/(4−2x²).

Im Programm werden nur rationale Schranken verwendet. Die Kappenmitte darf von der Kontrollrealisierung abhängen. Die Winkel beziehen sich auf radiale Materialrichtungen vom Kugelzentrum, nicht auf die Emissionsrichtungen im lokalen Sender. Bei fester Mitte und radial bewegtem Material bleiben diese Richtungen entlang der Materialweltlinien gleich.

## Minimaler Test für eine einzelne Akzeptanzkappe

Für eine Einheitsachse a ist die geschlossene Kappe mit Anteil p durch a·v ≥ 1−2p definiert. Dazu genügt die Integration des Flächenelements sin θ dθ dφ. Die vier Einheitsvektoren v_i eines regulären Tetraeders haben paarweise Skalarprodukt −1/3 und Summe null. Ihre konvexe Hülle enthält um den Ursprung die Kugel mit Radius 1/3. Jede der vier gegenüberliegenden Ebenen ist im Abstand 1/3 vom Ursprung. Für jede Achse a folgt min_i a·v_i ≤ −1/3 und max_i a·v_i ≥ 1/3 aus den Stützfunktionen der beiden Körper. Für p<2/3 ist mindestens eine Marke ausserhalb. Für p>1/2 ist mindestens eine innerhalb. Bei p=2/3 und a=v_1 liegen die drei anderen auf dem eingeschlossenen Rand.

Beliebige höchstens drei Richtungen gehören zu einer gemeinsamen geschlossenen Halbkugel. Sind die drei Vektoren linear abhängig, eignet sich eine Normale zu ihrem linearen Spannraum. Sind sie unabhängig, löst man a·v_i=1 für alle drei und normiert a. Bei p>1/2 kann die grössere Kappe also so orientiert werden, dass alle drei Treffer liefern. Diese Minimalität betrifft feste, unterscheidbare Richtungen und eine Garantie für jede Orientierung. Es ist kein Stichprobenresultat.

Bei Fehler höchstens δ in jedem Richtungswinkel, bezogen auf ein und dieselbe gedrehte Referenzanordnung, bleibt ein Miss sicher, solange δ < arccos(−1/3)−arccos(1−2p). Der Ausdruck beträgt am archivierten Dezimalwert rund 3,15137°. Die sphärische Dreiecksungleichung genügt. Eine einfachere rationale hinreichende Bedingung bei euklidischen Abständen der normierten Richtungsvektoren ist ε < 4/3−2p. Der Prüfer behandelt den archivierten Dezimalwert als rationalen Eingabewert. Die Klassifikation gilt auf dem ganzen Intervall 0,640 < p < 0,641.

## Sechs Sehnen bei abweichender Geometrie

Für vier Punkte auf derselben runden räumlichen Schale genügen exakte quadrierte Sehnen im selben Längenmass. Sie beziehen sich auf den euklidischen Raum der runden Kontrolle oder äquivalent auf den Richtungsraum der runden Schale mit gemeinsamem Skalenfaktor. Radarumlaufzeiten in einer allgemeinen gekrümmten Geometrie erfüllen diese Voraussetzung nicht automatisch. Wenn Intervalle statt exakter Sehnen gemessen werden, muss die Ungleichung für die ganze gemeinsame Unsicherheitsmenge nachgewiesen werden. Das Programm prüft exakte Tupel.

Wähle den ersten Punkt als Ursprung der Differenzvektoren e_i. Ihre Gram-Matrix ist G_ij=(s_0i+s_0j−s_ij)/2 mit Sehnenquadraten s. Das Umzentrum hat Koeffizienten b aus G b = diag(G)/2. Positive Baryzentrik (1−Σb_i,b_1,b_2,b_3) weist seine Innenlage nach. Mit R² = b·diag(G)/2 und den Quadraten a,b,c der drei Seiten einer Fläche gilt für deren Umkreis r_f² = abc/(2ab+2ac+2bc−a²−b²−c²). Der quadrierte Abstand der Fläche vom Umzentrum ist R²−r_f². Somit ist k² = min_f(1−r_f²/R²) das Quadrat des relativ zur Umkugel grössten zentrierten Innenradius. Die kleinste Stützhöhe eines konvexen Tetraeders mit innen liegendem Umzentrum ist genau k in diesen Einheiten. Für p≥1/2 ist die Trennung exakt dann garantiert, wenn k² > (2p−1)². Bei Gleichheit kann die geschlossene Akzeptanzkappe alle vier erfassen. Entartete Geometrie und ein Umzentrum ausserhalb oder auf dem Rand werden vom implementierten Zertifikat zurückgewiesen.

Für die Verzerrungskontrolle startet man mit den Ecken (1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1). Nur die erste Ecke wird um die z-Achse mit cos α=(1−t²)/(1+t²), sin α=2t/(1+t²) gedreht. Der Prüfer vergleicht die rationale Sehnenrechnung mit den Abständen zu den aus Kreuzprodukten gewonnenen Flächenebenen sowie allen 24 Umbenennungen und einer Skalierung der Sehnenquadrate.

## Grenze bei offenen Empfangsfenstern und allgemeinen Masken

Beim regulären Tetraeder kann jedes nichtleere echte Teilmuster auftreten. Die normierte Summe der jeweils getroffenen Eckvektoren ist ein expliziter Achsenzeuge. Der Code verifiziert alle 14 Orientierungszeugen ohne numerische Winkel. Unter Vollsicht ist nur das vollständige Treffermuster zulässig. Der unabhängige Registervergleich ergänzt jeden unbekannten Platz durch beide möglichen Bits und prüft die beiden Hypothesen. Ein nicht bestätigter Ausfall bleibt offen. Falsche Geometrie, Totzeit, ungleiche Wellenlängenkanäle oder unbestätigte Auslösung werden durch dieses ideale Zweimodell-Protokoll nicht geschätzt.

Eine allgemeine Akzeptanzmaske kann vier kleine Umgebungen der Marken enthalten, die zusammen weniger als den gewünschten Anteil p überdecken. Durch Hinzunehmen eines disjunkten Bereichs passender Fläche erhält man exakt p und vier Treffer. Somit unterscheiden vier Treffer diese Maske und Vollsicht nicht. Der Versuch identifiziert auch weder die positive physische Masse noch einen Arealradius.

## Quellen

- Forschungsstand und Archiveingaben auf [GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/de7d3927fa76c56585512bd5128ba676ad1caae6/research/rax_cqg/dust_collapse). Die drei genauen Dateipfade und SHA-256-Werte stehen in Herkunft.json.
- Geometrischer Hintergrund zur klassischen tetraedrischen Vierkappenüberdeckung und Literaturverweis auf L. Fejes Tóth (1943) im [Eintrag zur Vierkappenüberdeckung](https://leapsinbounds.org/constants/spherical-covering-4/). Die obige Anwendung auf das Register wird hier direkt hergeleitet.
