# X6 · Ganggrenze und unterscheidbare Feldzeiten

## 1 · Drei verschiedene Fragen

Die Kontakte heissen 8, 9, 10 und dann X₁ bis X₄₈. Die angestrebte Feldspanne dᵢ ist die Zeitdifferenz der beiden letzten Kontakte des vorgegebenen Feldmodells. Ein Gerät soll sie nach dem Kontakt schätzen. Die letzte unabhängige Zeitangabe für die Eichung ist t₉. Getrennt geprüft werden die mechanische Zulässigkeit des Abgriffs, der relative Fehler der Anzeige und der zusätzliche Nutzen neuer Signale gegenüber dem bei 9 bekannten Abstand d₉.

Die 51 Fälle aus #566 werden um zwölf Präparationen mit W = 2053, κ ∈ {100, 116}, H/κ ∈ {31/8, 33/8} und U₇ ∈ {−1/40, 0, 1/64} ergänzt. Es gelten weiterhin η = 1/65536, β = 1/16, Startenergie 64, freie Kontakte, keine Zusatzträgheit und unabhängige Lasten in [−10⁻⁶, 10⁻⁶]. Der Feldlöser erhält keine Gerätedaten. Die interne Vorgabe war ein lückenloser Vergleich bis X₄₂ und eine Fortsetzung bis X₄₈, soweit zulässig. Die gezielte Paarprobe und der anschliessende Vergleich feinerer Raster entstanden erst nach Sichtung der jeweils früheren Resultate. Die Pläne sind intern mit SHA-256 dokumentiert.

Rechnerisch wird die bisherige Grenze des Kontaktzählers von 40 auf 58 erweitert. Dieselbe freie Kette läuft ab 8 ohne Rücksetzung weiter. Die Feldgleichungen, Kräfte, Wärme, Rückwirkung und Energieprüfungen bleiben erhalten. Alle alten Winkel- und Radimpulse, die Gänge und die Zeitfehlerhüllen der beiden Winkelgeräte werden bei den 51 bekannten Fällen bis X₃₀ gegen #566 geprüft.

## 2 · Laufende Zeiger und verlässliche Anzeigen

Beim festen Abgriff K = 1/512 würde der nächste Stoss in 58 Fällen an X₄₁ und in fünf Fällen an X₄₂ das Resttempo beider Paare negativ machen. Die Rechnung bricht vor dem Stoss ab. In den 51 bekannten Fällen verteilen sich die Sperren auf 48 und drei, in den zwölf neuen auf zehn und zwei. Das bestätigt die bedingte obere Grenze X₄₂ aus #566. Bereits bis X₄₀ sind nur 50 Folgen durchgehend bestätigt, acht offen und fünf sicher ausserhalb von ±2 %.

Der Regler beginnt mit N = 128 und K = 1/N. Nach dem Kontakt wählt er für beide Zeigerpaare gemeinsam die kleinste Zweierpotenz d ≥ 1 mit 16 J_oben ≤ d Ω_unten. Der neue Nenner ist d N. Der Impuls J ist der gemessene Winkel mal K. Das Resttempo Ω ist 32-mal die Anfangsprobe P abzüglich der doppelten Summe der Impulse ab 9. Die abgegriffene Winkelspanne ist Nᵢ Jᵢ − Nᵢ₋₁ Jᵢ₋₁. Geteilt durch das vorherige Resttempo liefert sie die Dauer. Jedes Signal wird auf δ = 10⁻¹¹ gerundet. Bei einer Leserunsicherheit von ±δ bleibt der Abstand zur erzeugenden Grösse höchstens h = 3δ/2. Der Fehler im Zähler ist höchstens (Nᵢ + Nᵢ₋₁)h. Ein schwächerer Abgriff schützt den Zeiger, erhöht jedoch die Unsicherheit dieser Differenz.

Für κ = 98, H/κ = 61/16 und U₇ = 0 ist der Schritt nach X₃₇ im Lastintervall nicht eindeutig. Der Prüfer berechnet aus den günstigsten und ungünstigsten Endpunkten die kleinste und grösste mögliche Verdopplung. Er führt beide Zweige ab X₃₈ fort und umhüllt ihre Ergebnisse. Damit entsteht kein zusätzlicher Fall. Ob beide Zweige tatsächlich vorkommen, ist offen.

Mit Regel laufen die Zeiger bis X₄₈ vorwärts. Bis X₃₂ bestehen alle 63 Folgen. An X₃₃ werden fünf Anzeigen offen, obwohl der zugrunde liegende mechanische Gang bei allen 63 noch innerhalb der Toleranz liegt. Bis X₄₂ bleiben sechs Anzeigen bestätigt und 57 offen. Bis X₄₈ bleiben alle 63 Anzeigehüllen offen. Mit direktem Zugriff auf die mechanische Dauer ergäben sich bis dahin 35 bestätigte und 28 sicher zu lange Verläufe. Allein eine feinere Ablesung beseitigt die mechanische Abweichung dieser 28 Fälle nicht.

## 3 · Ab Kontakt 10 nur noch sieben Radimpulse

Das dritte Gerät beginnt wie die geregelte Uhr. Ab 10 entfallen Winkelabgriff und Winkelstoss vollständig. Die Zeiger bewegen sich weiter. Pro Kontakt bleiben sieben Radimpulse x₀ bis x₆. Die Geschwindigkeit nach jedem Abgriff ist q = x/η und unmittelbar davor (1+η)q. Die beiden äusseren Federhübe liefern wie in #564 eine gemeinsame Federenergie C, der mittlere Hub die Impulsnorm im Quadrat M. Die sechs Halbhübe haben paarweise die Krümmungen 2C, M und 15C/8. Alle bleiben strikt positiv. Die aktive Zeit T ist die Summe der sechs Halbzeiten. Für Anfangstempo a, Endtempo b und Krümmung w gilt

    T½ = ∫₀¹ [1 + w u²/(4(a+b)²)]⁻¹ du / (a+b).

Die Berechnung verwendet dieselbe nach aussen abgesicherte Reihe wie #564. Der freie Rücklauf R = π/√(8H) ist bei unverändertem Material und fehlender Zusatzträgheit konstant. Der Leser benötigt den Zahlenwert von H nicht. Er bestimmt R einmal aus der gemessenen Dauer des Winkelpaars A an 9 und der aktiven Radzeit an 9.

    R = S₉,A − T₉
    d̂ᵢ,Rad = d₉ (Tᵢ + R)/(T₉ + R).

Der Nenner der ersten Eichung wird direkt als S₉,A eingesetzt. Als Anschlusskontrolle gilt an jeder Kontaktgrenze nach 9 mit λ = (1+η)²

    λ qᵢ₊₁,₀²/2 = qᵢ,₆²/2 + Gᵢ.

G₉ ist die Rückgabe der beiden Winkelabgriffe an 9. Danach ist Gᵢ = 0. So lässt sich der Übergang zwischen zwei Radfenstern ohne Feldzeit prüfen.

## 4 · Was die Korrektur der Messrückwirkung leistet

W ist die Änderung der Antriebsenergie gegenüber der Rechnung ohne jeden Messabgriff. Vor der Geschwindigkeitsprobe bei 8 ist die Differenzgeschwindigkeit nach dem Winkelstoss gleich 34P, danach gleich 32P. Die Probe ändert die Antriebsenergie nicht. Summiert wird jeweils über beide Winkelpaare.

    W₈ = Σ J₈ · 34P
    W_nach = W_vor − (λ−1)q²/2   je Radabgriff
    G₉ = Σ J₉(32P−2J₉)         zusätzlich nach dem letzten Radabgriff an 9
    q_frei = √(q² − 2 W_nach).

Die letzte Formel wird unmittelbar nach jedem Radabgriff vor einer allfälligen Winkelrückgabe angewendet. Die späteren Feldimpulse treffen die beiden Winkelpaare nicht. Deshalb sind die Krümmungen und die übrigen Energieunterschiede innerhalb der Hübe gleich. Für die rekonstruierte Zeit T⁰ werden an beiden Enden die freien Geschwindigkeiten ohne einen weiteren Faktor 1+η eingesetzt. Der Leser berechnet den korrigierten Gang aus derselben frühen Feldspanne.

    d̂ᵢ,korr = d₉ (Tᵢ⁰ + R)/(T₉⁰ + R).

Der rekonstruierte freie Takt stimmt mit einer getrennten Rechnung ohne Rad-, Winkel- oder Geschwindigkeitsabgriff überein. Der grösste konservative relative Abstand der Dauerhüllen zur freien Referenz liegt unter 3,8·10⁻⁶. Diese Übereinstimmung betrifft zwei Rechnungen derselben Mechanik. Für die Feldspanne ist der Fehler grösser. Ohne Korrektur bestehen bis X₄₈ nur 35 von 63 Verläufen. Mit Korrektur bestehen alle 63 bei einer oberen Fehlergrenze unter 1,725 %. Damit ist die Messrückwirkung im Modell erfasst. Die Frage, ob der Takt die Feldzeit besser vorhersagt, bleibt ein eigener Test.

## 5 · Die entscheidende Gegenprobe

Als Vergleich gibt der Leser bei jedem Kontakt ausschliesslich die bekannte Eichspanne d₉ aus. Diese Vorschrift bekommt nach 9 keine neuen Daten. Sie ist keine Uhr, denn sie erkennt selbst keinen Kontakt. Sie prüft, wie viel Genauigkeit der fast gleichmässige Feldverlauf bereits ohne Messung ermöglicht.

    e₀ = d₉/dᵢ − 1
    e₁ = d̂ᵢ,korr/dᵢ − 1.

Am ersten Prüfkontakt 10 ist die korrigierte Messung in allen 63 Fällen genauer. Von X₁ bis X₄₈ kehrt sich das Verhältnis um. Es gilt an jedem der 3 024 Vergleiche e₀ < 0 < e₁. Selbst die untere Grenze von e₁ übersteigt den grösstmöglichen Betrag von e₀ um mehr als 1,0089 Prozentpunkte. Das gilt über sämtliche eingeschlossenen Lasten und Messunsicherheiten. Der Beweis vergleicht die Endpunkte je Kontakt, nicht nur zwei Maxima über verschiedene Fälle.

Über die Gesamtfolge ab 10 bleibt der Betrag der konstanten Vergleichsabweichung unter 0,685 %. Beschränkt auf X₁ bis X₄₈ bleibt er unter 0,215 %. Eine Toleranz von ±2 % trennt den Beitrag der laufenden Messung deshalb nicht vom Vorteil fast konstanter Feldabstände. Eine engere Toleranz allein löst dieses Problem nicht.

## 6 · Können verschiedene Feldzeiten identisch aussehen?

Für jede der 63 Präparationen und jeden Prüfkontakt X₁, X₂₄ und X₄₈ wird eine eigene unbelastete Vorgeschichte zweimal fortgesetzt. Nur am jeweiligen letzten Kontakt liegt die Last einmal bei −10⁻⁶ und einmal bei +10⁻⁶. Der Leser sieht die Last nicht. Die Feldspannen sind in allen 189 Paaren nachweislich verschieden. Ihre Differenz beträgt ungefähr 1,264·10⁻⁸ bis 1,594·10⁻⁸ in Modellzeiteinheiten.

Bei 72 Paaren stimmen alle quantisierten Anzeigen bis einschliesslich des Abzweigs überein. Davon entfallen 30 auf X₁, 20 auf X₂₄ und 22 auf X₄₈. Die Kennungen der sichtbaren Folgen werden aus den Messwerten und der sichtbaren Vorgängerkennung neu gebildet. Interne Zustandskennungen können dem Leser damit keine Zusatzinformation liefern. Bei 117 weiteren Paaren unterscheiden sich einzelne Werte um genau einen Schritt, sodass sich die Leserintervalle überlappen.

Beispiel P an X₂₄. Die zwei Feldspannen liegen bei rund 0,964030389749 und 0,964030403900. Die sieben ganzzahligen Radwerte beider Verläufe lauten

    16719725  16719469  16719211  16719745  16718580  16718328  16718074

Für zwei verschiedene positive Spannen a < b mit derselben Beobachtung muss jede daraus gebildete deterministische Punktschätzung denselben Wert y liefern. Um beide relativen Fehler auf ε zu begrenzen, muss b(1−ε) ≤ y ≤ a(1+ε) gelten. Folglich ist ε ≥ (b−a)/(a+b). Gleichheit erreicht der harmonische Mittelwert. Für die identischen Paare liegen diese paarweisen Schranken bei ungefähr 6,31·10⁻⁹ bis 8,24·10⁻⁹ relativ. Das widerlegt eine exakte allgemeine Rekonstruktion aus diesen Anzeigen bis zum Kontakt. Die Schranke liegt weit unter 2 %. Spätere Beobachtungen und andere Messverfahren sind davon nicht erfasst.

## 7 · Was eine höhere Auflösung ändern würde

Die Nachprüfung rundet dieselben sieben letzten Radimpulse jeder Alternative erneut. Die Dynamik und die gemeinsame Vorgeschichte bleiben gleich. Bei ±1 Leseschritt sind zwei siebendimensionale Intervallboxen disjunkt, sobald ein Kanal mindestens drei ganzzahlige Schritte Abstand hat. Bei zwei Schritten berühren sich die geschlossenen Intervalle noch.

Am Raster 10⁻¹² sind 165 der 189 Paare getrennt. Bei 10⁻¹³ sind es alle 189. Bereits der fünfte Radimpuls, in der Rechnung mit Index 4 bezeichnet, ist für die negative Last um 23 bis 32 Schritte grösser. Dieser Kanal wurde nach dem Vergleich der sieben Kanäle ausgewählt. Die Rechnung spricht für einen neuen Test mit zurückgehaltenen Präparationen. Weder ein reales Auflösungsvermögen noch die Umkehrbarkeit bei beliebigen Lasten folgt aus dieser nachträglichen Auswertung.

## 8 · Reproduktion und Aussagegrenzen

Die nach aussen gerundeten Ganzzahlintervalle verwenden intern 10⁻⁷², gespeicherte Grenzen 10⁻²⁴. Der zweite Rechenweg verwendet dieselben Feldimpulse bei Nulllast, Simpson-Integration und Runge-Kutta auf 128 und 256 Schritten. Er prüft neun mechanische Grössen je Kontakt und beim Radgerät zusätzlich die freie Laufzeit mit absoluter Toleranz 10⁻⁸. Ein getrennter Prozess erhält nur die Leserprogramme, den Betriebsmodus und die Anzeigen mit öffentlichen Kennungen. Er reproduziert 189 Folgen mit 8 762 Vergleichskontakten ohne Feldziele ab 10.

Alle Resultate beziehen sich auf eine festgelegte endliche Modellkette. Eine unabhängige Messung der Eigenzeit des kollabierenden Staubballs steht aus. Das Feld liefert die Impulse, reagiert aber nicht auf das Messgerät. Die Rückwirkung innerhalb des Geräts wird bilanziert. Ein zusätzlicher Energieaufwand für die Umschaltung ist nicht modelliert. P3 bleibt offen.
