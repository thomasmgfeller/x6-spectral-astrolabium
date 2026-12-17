# X6 · Was die synchronen Winkelablesungen zeigen

## 1 · Ziel und Aussagebereich

Auf dem Materialweg 7 → 8 → 9 → 10 laufen zwei verschiedene Zeitbegriffe mit. Die lokale X6-Regel liefert die Feldanzeige tᵢ am Abschluss von i. Die Mechanik aus #554 hat die Zeit s mit dΦ/ds = q > 0 und den Vorrat V = q²/2. Geprüft wird, ob ein einziger positiver Gang ρ die beiden letzten Abschnitte derselben Geschichte beschreibt.

    d₉ = t₉−t₈,     d₁₀ = t₁₀−t₉,     Sᵢ = sᵢ−sᵢ₋₁
    ρ₉ = d₉/S₉,      ρ₁₀ = d₁₀/S₁₀
    d̂₁₀ = ρ₉ S₁₀,     ε = d̂₁₀/d₁₀ − 1 = ρ₉/ρ₁₀ − 1.

Die Vorstudie #558 fand keine simultanen Winkelablesungen. Hier wird die Versuchsanordnung erweitert und von der ersten Beladung an neu vorwärts gerechnet. Bei jedem Abschluss enthält ein Zustand die aktuelle Trägerhistorie, die X6-Werte, die tatsächlichen Rotorimpulse, beide fortgeschriebenen Winkeldifferenzen, den Antrieb, alle bisherigen Zeigerimpulse und die Wärme. Die früheren Zustände bleiben geschlossen.

**Neue Taktvorgabe.** Ein Abschluss erfolgt jeweils nach einer vollen Umdrehung des relativen Antriebswinkels. Der Zustand startet bei Φ = 0 vor Kontakt 8. Je Umlauf sind die ersten drei Winkeleinheiten für den Kontakt belegt. Der Rest F = 2π−3 dient dem freien Lauf. Die drei Ablesungen erfolgen bei Φ = 2π, 4π und 6π. Das Rad wird nie zurückgedreht. Die Vorgabe enthält weder die spätere Zeit noch einen Sollwert für ρ. Sie ist eine zusätzliche mechanische Regel. Die Zuordnung von einem Umlauf zu einem Ereignis ist keine Folgerung aus der kausalen Ordnung.

**Kausalität.** Für jedes neue Ereignis wird aus der Präparation, dem schon erreichten Präfix und der aktuellen Last ein lokales Paket berechnet. Dessen Kräfte stehen während des noch offenen Kontakts zur Verfügung. Die Anzeige wird erst am mechanischen Abschluss festgeschrieben. Der Antrieb übernimmt nur den Impulsvektor j und die maximale Federenergie C. Er erhält keine Zeitdifferenz, kein Ziel für die Dauer und keine Werte von X. Die Last eines späteren Ereignisses verändert keine frühere Messung. Der Vergleich beginnt mit Paar A bei 8 und endet zunächst bei 9. Am zweiten Abschnitt wird mit Paar B geprüft. Die Prognose für die Feldzeit an 10 ist eine bedingte Prognose aus der dort gemessenen mechanischen Dauer. Sie ist keine Vorhersage dieser Dauer vor Beginn des Kontakts.

Die acht Präparationen kombinieren N25 und N26 mit vier früheren Einstellungen. Zu jeder gehören die Regeln Quelle, Bilanz, deren lineare und quadratische Varianten sowie Eingang. Die X6-Feldwerte werden mit den ursprünglichen Daten der Vorstudie rekonstruiert. Die alten Randpräparationen und vorbereiteten Koeffizienten können Information aus einer älteren globalen Rechnung enthalten. Für die strikte Eingangsregel werden die lokalen Feldgleichungen mit den gegebenen Randlasten vorwärts gelöst. Allen Methoden gemeinsam sind vorbereitete Materialparameter und die angenommene Trägerordnung.

## 2 · Wie die Mechanik gekoppelt ist

Die vier Zeitrotoren haben Einheitsträgheit. Am Kontakt 8 haben ihre Adressen jeweils drei Zwischenereignisse und damit den Zeitkoeffizienten −8. An 9 und 10 verschwinden diese vier aus der aktiven Liste. Im jeweiligen Paar definieren wir

    A = (16,17),    B = (11,20)
    Y = θ₁−θ₂,      Ω = P₁−P₂,    dY/ds = Ω.

Die Nummern sind Adressen am mitgeführten Speicher. Die alten Ereignisse empfangen keinen rückwärts gerichteten Impuls. Beide Paare starten bei Y = Ω = 0. Die beiden Zeiger eines Messpaares tragen stets entgegengesetzte Impulse. Die Anfangsstellung der relativen Winkel ist festgelegt. Alle Y bleiben im Intervall von 0 bis 1 Radiant. Ein lokaler Winkelbereich reicht hier aus. Der Antrieb selbst zählt volle Umdrehungen.

### Energie während eines Kontakts

Die Arbeitsbank beginnt leer, der Vorrat bei 64. Mit E(P) = Σ Pₐ²/2 einschliesslich der Gegenrotoren, alter Federwärme H₀ und einem Impulszuwachs j gelten für die unvermessene Vergleichsbank

    V₀ = 64−H₀−E(P),       V₁ = V₀−C
    V₂ = 64−H₀−E(P+j)−C,   V₃ = V₂+15C/16.

Die vier Werte liegen an den Grenzen von Spannen, Übertragen und Entspannen. Während der Übertragung gilt P(u) = P+uj bei 0 ≤ u ≤ 1. Auf dem Rückweg steigt die Federwärme um C(2u−u²)/16. Die gemessene Bank R enthält zusätzlich die Änderungen aus den Ablesungen. An 9 und 10 gilt wegen getrennter Adressen exakt

    ⟨R−P,j⟩ = 0.

Darum stimmen die Änderungen der kinetischen Energie durch den nächsten Feldkontakt in beiden Läufen bei gleichem Winkelweg überein. Die vorherige Differenz W = V_mit−V_ohne bleibt zwischen zwei Messkontakten konstant. Jeder Messkontakt ändert W entsprechend seiner eigenen Bilanz. Die Geschwindigkeit und die Dauer werden mit dem geänderten Vorrat weitergerechnet. Die vier Zeitrotoren wirken über die Messung auf den Antrieb zurück. Die X6-Kräfte folgen weiterhin aus den mitgeführten Feldregistern. In #554 hängt die Feldregel von keinem der vier Rotorwinkel ab. Dem Feld wird deshalb keine zusätzliche Rückkraft durch einen erfundenen Quellterm zugeschrieben.

Auf jeder aktiven Winkeleinheit ist q² in u ein konkaves quadratisches Polynom mit Koeffizient −ω². Die drei Werte von ω² sind 2C, 2E(j) und 15C/8. Für einen Abschnitt der Länge h ohne Impulssprung zwischen den Geschwindigkeiten x und y folgt aus der Halbwinkelidentität aus #558

    S(h,x,y,ω) = 2 atan(hω/(x+y))/ω.

Das Programm wertet h = 1/2 aus. Bei 8 wachsen beide Geschwindigkeitsdifferenzen erst während der Übertragung linear mit u. Für q² = x²−ω²u² auf dieser ersten Übertragungsrampe ist das Integral von u du/q gleich 1/(x+y). Der Winkelzuwachs bei 8 ist daher Ω am Rampenende mal der Summe dieses Integrals, der Entspannungsdauer und der freien Laufzeit. Bei 9 und 10 ist Ω innerhalb des jeweiligen Umlaufs konstant. Dann wächst Y um die zu Beginn gültige Geschwindigkeit mal die tatsächlich zurückgelegte Zeit.

## 3 · Was die Ablesung verändert

Die Messanordnung benutzt sechs Winkelzeigerpaare, zwei Geschwindigkeitszeigerpaare und vierzehn Zeigerpaare am Vorratsrad. Jedes beginnt leer und behält nach dem Entkoppeln seinen Impuls. Die Summe der Impulse jedes Zeigerpaars ist null. Alle Zeigerenergien bleiben erhalten und werden weiter bilanziert. Kein Zeiger wird zwischen den Ereignissen ohne Energieabrechnung geleert.

### Winkel an den Abschlüssen 8, 9 und 10

Sei Z die relative Koordinate eines frischen Zeigerpaars mit Trägheit eins pro Rad. Für einen ideal kurzen, auf den Winkel Φ beschränkten Messkontakt ergänzen wir die Lagrangefunktion um

    L_m = −(K/2) f(Φ) (Y−Z)² Φ̇,    ∫ f(Φ) dΦ = 1,    K = 1/32.

Der neue Term ist homogen ersten Grades in der Geschwindigkeit und trägt keinen eigenen Term zur Energie bei. Der Impuls des ersten Zeitrotors ändert sich pro dΦ um −K f(Φ)(Y−Z), der seines Partners entgegengesetzt. Am Zeigerpaar sind die Vorzeichen umgekehrt. Im Grenzfall verschwindender Winkelbreite mit positivem q bleiben die Positionen stetig. Bei Z = 0 ergibt sich

    J = KY,     (P₁,P₂) → (P₁−J,P₂+J),     (0,0) → (J,−J)
    Ω⁺ = Ω⁻−2J,     ΔE_Bank = −Ω⁻J+J²,     ΔM = J²
    ΔV = J(Ω⁻−2J).

Die Arbeit am Antrieb folgt aus der Bewegungsgleichung für Φ bzw. aus der erhaltenen Gesamtenergie. Der Speicher gewinnt hier einen kleinen Betrag aus der Bewegung des Zeitpaares. Der ganze neue Impuls wird weitergeführt. Der Test prüft Ω⁺ > 0. Diese Kopplung ist eine vorgeschlagene Erweiterung des mechanischen Modells. Es wird weder eine endliche Schaltbreite noch ein realer Laboraufbau behauptet.

### Geschwindigkeitszeiger nach der ersten Winkelmessung

Nur bei 8 wird danach die Relativbewegung jedes Paars kurz mit einem frischen, gegenläufigen Zeigerpaar der Einzelträgheit β = 1/16 synchronisiert. Die Paarmitte bleibt frei. Die ideale inelastische Kopplung endet beim Gleichlauf. Bei anfänglicher Differenz Ω ergibt sich

    Ω₈⁺ = Ω/(1+β),    p = βΩ₈⁺/2
    (P₁,P₂) → (P₁−p,P₂+p),    ΔM = p²/β,    ΔD = Ωp/2.

M bezeichnet die kinetische Energie aller Messzeiger, D die zusätzliche Messwärme. Die abgegebene Paarenergie ist Ωp−p² = ΔM+ΔD. Dem Antrieb wird dafür nichts abgezogen. Der Zeiger speichert ±p. Nach der Ablesung bei 9 gilt für das jeweilige Paar Ω₉⁺ = Ω₈⁺−2J₉. Die nächste Dauer folgt direkt aus den gespeicherten Zeigern.

    S₉ = (J₉−J₈)/(K Ω₈⁺),       S₁₀ = (J₁₀−J₉)/(K Ω₉⁺).

### Sieben Abgriffe am Antrieb je Prüffenster

An 9 und 10 wird q bei den Kontaktwinkeln 0, ½, 1, 1½, 2, 2½ und 3 abgetastet. Am Winkel null ist die Ablesung des vorherigen Abschlusses bereits beendet. Die Reihenfolge der idealen Kontakte ist festgelegt. Jedes Mal synchronisiert der Antrieb mit einem frischen Zeigerpaar der Trägheit 2η je Rad, η = 1/8192. Die Antriebsräder selbst haben Trägheit zwei.

    q⁺ = q⁻/(1+η),      p = ηq⁺,       q⁻−q⁺ = p
    ΔM = p²/(2η),        ΔD = q⁻p/2,   ΔV = −ΔM−ΔD.

Die Radablesung bremst den Antrieb. Aus dem Zeigerimpuls p lassen sich beide angrenzenden Geschwindigkeiten bestimmen. Für eine aktive Winkeleinheit bezeichnen a und b die Geschwindigkeiten nach dem ersten und vor dem mittleren Abgriff, c und d die Geschwindigkeiten nach dem mittleren und vor dem letzten Abgriff. In der ersten und zweiten Hälfte unterscheiden sich die konstanten Anteile von q² durch den mittleren Impuls. Der lineare und der quadratische Koeffizient bleiben gleich. Deshalb gilt

    ω² = 2 [(b²−a²) − (d²−c²)].

Der Radleser summiert für jede Winkeleinheit S(½,a,b,ω) und S(½,c,d,ω). Hinzu kommt F/q⁺ nach dem letzten Abgriff. Die sieben Impulse genügen. Die Zeitrotoren, ihre Winkel und die X6-Feldzeit gehen in diese Bestimmung der Dauer nicht ein. Beide Messwege teilen die Modellannahmen über die mechanische Norm und denselben realisierten Bewegungsverlauf. Sie sind keine voneinander unabhängigen physikalischen Zeitstandards.

### Geschlossene Bilanz im erweiterten System

Während des ganzen Vorgangs gilt mit der momentanen Federenergie E_F und der bis dahin erzeugten Federwärme H_F

    E(R) + V + E_F + H_F + D + M = 64.

Die beiden Zeiger eines Paars und die beiden Antriebsräder haben jeweils Gegenimpulse. Die alte Sektorsumme bleibt erhalten. Die Rechnung kontrolliert die Bilanz an sämtlichen Halbphasen und nach jeder Winkel- und Geschwindigkeitsmessung. Auf den offenen Strecken folgt sie aus den obigen Bewegungs- und Wärmegesetzen. Am Ende von 10 liegen die folgenden Grössen innerhalb der angegebenen Grenzen.

| Grösse | Einschliessung über alle 56 Lastbereiche |
|---|---:|
| Zusätzliche Wärme D | 0,04700 bis 0,08966 |
| Bewegungsenergie M der Zeiger | 0,04700 bis 0,08965 |
| Vorratsänderung W gegenüber dem ungemessenen Lauf | −0,17922 bis −0,09390 |
| Kleinster Vorrat während des letzten Umlaufs | über 19,88 |

Die Messzeiger gewinnen Energie aus der Bank und dem Antrieb. Der Energieverlust des Antriebs allein muss daher nicht D+M entsprechen. Die Ausgangsenergie der präparierten X6-Geschichte, der Aufwand für die Bereitstellung der Kontakte und das endgültige Ablesen oder Löschen der Zeigerspeicher liegen ausserhalb dieser mechanischen Bilanz. Die Zeiger sind endlich und für diesen Durchlauf ausgelegt.

## 4 · Ergebnis vor und nach der Kontrolle

Der erste Gang wird aus A und dem Feldabstand bis 9 bestimmt. Erst im Anschluss gelangt der Datensatz von 10 zum Leser. Die Rechnung über die Lastwürfel verwendet nach aussen gerundete Intervallgrenzen. Die angegebenen Fehler sind relativ zum jeweiligen tatsächlichen zweiten Feldabstand.

| Regeln | Bereiche | Gang 8 → 9 | Gang 9 → 10 | Überschätzung von d₁₀ |
|---|---:|---:|---:|---:|
| Quelle mit beiden Näherungen | 24 | 1,21803–1,21833 | 1,09268–1,09342 | 11,42–11,48 % |
| Bilanz mit beiden Näherungen | 24 | 1,21694–1,21940 | 1,08674–1,09916 | 10,74–12,19 % |
| Eingang | 8 | 1,70472–1,70589 | 1,13531–1,13795 | 49,80–50,26 % |

Die Grenzen je Zeile sind Hüllen. Die Quotienten selbst werden stets auf derselben Geschichte gebildet. Die bei der stationären Präparation gewählte Feldregel ist keine zufällige Stichprobe. Ein über alle Regeln gemittelter Gang wäre hier wenig aussagekräftig.

**Beispiel N26, 2042, feste Quelle, Lasten null.** Paar A liefert S₉ ≈ 0,816876 bei d₉ ≈ 0,994986. Mit ρ₉ ≈ 1,218037 und der zweiten Dauer aus B von etwa 0,927415 folgt d̂₁₀ ≈ 1,129626. Der X6-Abstand ist 1,013378. Die Abweichung beträgt rund +11,47 %. Der Radleser bestätigt die zweite Dauer. Würde man die Geschwindigkeitsänderung durch den Winkelzeiger bei 9 ignorieren, erschiene die zweite Dauer als 0,835993.

**Zwei verschiedene Fehlerquellen.** Im Raster unterschätzt diese falsche Auslese die zweite Dauer um 6,43 bis 9,86 %. Die tatsächliche Verlängerung der mechanischen Zeit durch das Gerät gegenüber einem Lauf ohne Zeiger ist viel kleiner. Mit identischen Feldern und gleicher Winkelgeometrie gilt für jede offene Teilstrecke

    ds_mit / ds_ohne = (1+W/V_ohne)^(−1/2).

Der Quotient wird auf jedem Halbabschnitt und auf dem freien Rest eingeschlossen. Im ganzen Lastwürfel verlängert der Leser die erste Prüfdauer um 0,0275 bis 0,0660 % und die zweite um 0,0660 bis 0,3847 %. Die Umrechnung scheitert auch nach Berücksichtigung dieses Effekts.

## 5 · Welche anderen Taktvorgaben sind ausgeschlossen?

### Fester Vorlauf und Nachlauf

Seien T₉, T₁₀ die unbelasteten aktiven Dauern aus #558 und q₈, q₉, q₁₀ die jeweiligen unbelasteten Endgeschwindigkeiten. Dieselben beliebigen Winkel a ≥ 0 vor und b ≥ 0 nach jedem aktiven Kontakt ergeben

    S₉⁰ = T₉ + a/q₈ + b/q₉,       S₁₀⁰ = T₁₀ + a/q₉ + b/q₁₀
    d₉ S₁₀⁰ − d₁₀ S₉⁰ = A + aL + bR.

In allen 56 Lastwürfeln gilt A > 0, L < 0, R > 0 und L+R > 0. Für b ≥ a ist Gleichgang ohne Belastung deshalb unmöglich. Durch Zerlegung in aktiven Anteil, gemeinsamen Vor- und Nachlauf a sowie restlichen Nachlauf b−a liegt jeder der drei positiven Teilquotienten über 1,0055. Der Gesamtquotient liegt ebenfalls darüber. Bei überwiegendem Vorlauf kann für einen einzelnen Fall ein bestimmtes a die Gleichung erfüllen. Eine solche Anpassung mit d₁₀ wäre keine unabhängige Prognose.

Die nächste Grenze erlaubt Rückwirkungen. Bleibt der punktweise Betrag der Vorratsabweichung gegenüber dem entsprechenden unbelasteten Verlauf höchstens 1, gilt wegen V_ohne ≥ m = 19,97 für das Verhältnis zweier Zeitverzerrungen die Schranke

    G = 1,06 > √((m+1)/(m−1)).

Bei Gleichgang müsste zugleich d₉ S₁₀⁰ ≤ G d₁₀ S₉⁰ und G d₉ S₁₀⁰ ≥ d₁₀ S₉⁰ gelten. Einsetzen und Intervallrechnung in den acht Fällen der festen Quelle und den acht Fällen der Eingangsregel ergeben notwendige Bedingungen für einen gemeinsamen mechanischen Aufbau.

    Feste Quelle    a < 2,03 + 2,52 b
    Eingang         a > 8,80 + 8,60 b

Sie sind für jedes b ≥ 0 unvereinbar. Die Schranke verlangt keine identische Zahl ρ für die beiden Feldregeln. Schon die Forderung, dass jede der beiden ihren eigenen konstanten Gang auf beiden Abschnitten haben darf, reicht für den Widerspruch bei gleicher mechanischer Geometrie.

### Beliebige Verteilung innerhalb einer Umdrehung

Dieser zusätzliche Test wurde nach Auswertung des Hauptlaufs entwickelt. Für die reine Eingangsregel kann man sogar den freien Weg F = 2π−3 je Umlauf unterschiedlich verteilen, auch in mehreren Stücken im Inneren der drei aktiven Abschnitte. Dabei bleibt während jedes freien Stücks der aktive Hubzustand stehen, das Rad läuft weiter. Die drei aktiven Wege und ihre Kräfte bleiben erhalten. Ein rückwärts gerichteter Hub, ein angehaltenes Rad oder eine geänderte Übersetzung sind eigene Programme.

Wegen der stückweisen Konkavität von q² wird die kleinste unbelastete Geschwindigkeit am Rand eines Abschnitts erreicht. Im ersten Prüffenster ist sie in jedem Eingangsbereich grösser als 11,109. Im zweiten ist sie höchstens √128, da der Vorrat höchstens 64 beträgt. Mit der je Lastwürfel berechneten Untergrenze q_min gilt folglich

    ρ₉⁰/ρ₁₀⁰ ≥ R₀ = d₉ (T₁₀ + F/√128) / [d₁₀ (T₉ + F/q_min)] > 1,1104.

Sei δ eine obere Schranke für den Betrag der punktweisen Vorratsabweichung im Vergleich zum jeweils selben unbelasteten Weg. Für δ < m folgt

    ρ₉/ρ₁₀ ≥ R₀ √((m−δ)/(m+δ)).

Bei δ ≤ 1 bleibt die Überschätzung grösser als 5,61 %. Für Gleichgang wäre δ ≥ m(R₀²−1)/(R₀²+1) > 2,08 erforderlich. Dies ist eine notwendige Spitzenabweichung des Vorrats. Sie ist weder eine Mindestwärme noch ein hinreichendes Rezept. Der Hauptlauf erfüllt |W| < 0,18. Für andere Verteilungen ist die Schranke an δ eine eigene Voraussetzung. Die Rechnung schliesst beliebige andere mechanische Uhren nicht aus.

### Verstärkung für die tatsächlich gewählten Zeiger

Bleiben alle hier modellierten Abgriffe erhalten und verursacht das Verteilen der Freilaufstücke selbst keine zusätzliche Arbeit, lässt sich die Voraussetzung an δ für die Eingangsregel nachweisen. Ein Radabgriff nimmt höchstens 64 [1−(1+η)⁻²] < 1/64 aus dem Antrieb. Alle vierzehn zusammen entnehmen weniger als 7/32.

Bis zum ersten möglicherweise negativen Rückfluss eines Winkelzeigers wäre daher V ≥ m−7/32. Die gesamte Dauer der drei vollen Umdrehungen wäre kleiner als 6π/√(2(m−7/32)) < 3,01. Bei der Beladung erreicht jedes Zeitpaar höchstens seine anfängliche volle Geschwindigkeitsdifferenz Ω₀. Solange keine Umkehr erfolgt, ist Y ≤ 3,01 Ω₀. Selbst einschliesslich des nächsten Stosses können die drei Winkelablesungen und die Geschwindigkeitsablesung die Differenz insgesamt um höchstens

    (6 K · 3,01 + β/(1+β)) Ω₀ < 0,624 Ω₀

verkleinern. Damit bleibt die Bewegung positiv und jeder Winkelstoss gibt einen nichtnegativen Betrag an das Rad zurück. Induktion über die Stösse schliesst die befürchtete Umkehr und den ersten negativen Rückfluss aus. Die Summe aller Rückgaben ist durch die anfängliche Differenzenergie (Ω₀,A²+Ω₀,B²)/4 < 0,00019 beschränkt. Die Paarmitten bleiben unberührt.

Somit gilt −7/32 ≤ W ≤ 0,00019. Für jede solche Aufteilung des freien Winkels folgt in den acht Eingangsbereichen

    ρ₉/ρ₁₀ ≥ R₀ √[(m−7/32)/(m+0,00019)] > 1,1042.

Damit bleibt die Vorhersage um **mehr als 10,42 %** zu gross, auch wenn die Lage der freien Stücke für beide Fenster getrennt gewählt wird. Dies ist eine Grenze für den Gang der mechanischen Bewegung. Der Siebenpunktleser aus Abschnitt 3 setzt für seine konkrete Rekonstruktion die vorgegebene Lage des Freilaufs am Ende voraus. Bei verteilten Stücken müsste er deren Lage und die zugehörigen Geschwindigkeiten zusätzlich kennen.

## 6 · Nachrechnung, Unabhängigkeit und nächste Entscheidung

Die Lasten an 8, 9 und 10 variieren unabhängig von −10⁻⁶ bis +10⁻⁶. Die Intervallrechnung benutzt die geprüften Feldbereiche von #554, rekonstruiert die Impulse und vergleicht die unbelasteten Dauern mit #558. Die Grundauflösung der Ganzzahlintervalle beträgt 10⁻⁷². Für π wird die Machin-Identität mit alternierenden Schranken verwendet. Bei der Halbwinkelzeit ist z = ω²/[4(x+y)²] kleiner als 1/4. Für atan(√z)/√z werden die Terme 0 bis 19 und der Rest zwischen 0 und 4⁻²⁰/41 benutzt. Die Endgrenzen werden nach aussen auf 24 Dezimalstellen gerundet.

Im Dreipunktraster gibt es je Kombination aus Präparation und Regel 3, 9 und 27 unterschiedliche Präfixe. Jeder wird einmal berechnet. Die vorherigen Siegel werden auf unveränderten Inhalt geprüft. Der Leser erhält nur Zählerstände, Zustandskennungen und die Feldanzeige. Die absoluten Fehler der gemeldeten Impulse und Zeitwerte sind im Test jeweils höchstens 10⁻¹¹ in ihrer Modelleinheit. Es werden keine echten Laborfehler daraus abgeleitet.

In allen 504 ersten und 1 512 zweiten Fenstern schliessen die drei Leser die tatsächliche mechanische Dauer ein. Die relativen Abweichungen der Grenzen des ermittelten Gangs gegenüber dem internen Wert bleiben unter 8,30 · 10⁻⁸ bei A, 5,27 · 10⁻⁷ bei B und 1,94 · 10⁻⁸ beim Rad. Das sind Rastergrenzen für den gewählten Zählschritt. Die 56 kontinuierlichen Beweise für den Gangwechsel beziehen sich auf die Mechanik vor Rundung der Anzeigen. Sechs ungültige Eingabepakete werden verworfen. Ein absichtlich verschobener Winkelzeiger fällt im Vergleich auf.

Eine getrennte Gleitkommarechnung rekonstruiert bei Lasten null die 56 Wege. Sie berechnet die Geschwindigkeit aus der gesamten momentanen Energie und integriert die Winkeldifferenzen und Zeiten mit der Simpson-Regel bei 256 und 512 Schritten je Halbabschnitt. An den 168 Umlaufenden weichen die verglichenen Werte von der analytischen Rechnung um weniger als 1,3 · 10⁻¹³ ab. Beide Implementierungen verwenden dieselben früheren X6-Felddaten.

**Konsequenz.** Ein gemeinsamer simulierter Zustand mit gleichzeitig auswertbaren mechanischen Phasen und Feldzeiten liegt für den gewählten Versuchsaufbau vor. Die Ablesungen stimmen mechanisch überein. Eine feste Eichung von s auf t ist für diesen Aufbau widerlegt. Der Versuch endet an 10. Eine neue Zeitfreigabe für X wird daraus nicht abgeleitet. Auch die physikalische Bedeutung von t als Staubeigenzeit folgt daraus nicht.

Der nächste trennscharfe Versuch wäre ein lokaler Auslöser für den Ereignisabschluss, dessen Gang aus der eingehenden Dynamik folgt. Er müsste ohne Kenntnis der späteren Feldzeit auskommen. Ein an 9 festgelegter Gang wäre an 10 ohne Nachstellen zu prüfen. Die Anpassung einer Wartezeit an den bereits bekannten Abstand würde den Test zirkulär machen.
