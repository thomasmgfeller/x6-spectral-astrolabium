# Endlicher Impulsspeicher · Herleitung und Prüfgrenzen

## 1 · Was sich bewegen darf

Die Vorstudie #553 liefert bei jedem neuen Ereignis i die Reaktionen auf mitgeführte Kopien älterer Zeit- und Materialwerte. Betrachte eine einzelne alte Koordinate x mit freier Energie P²/(2I). Zwischen Kontakten im positiven Zeitabstand δ wäre die Bewegung x → x + δP/I. Soll die Koordinate als reelle Zahl bei jedem Kontakt denselben Zeitwert zeigen, muss der Impuls nach jedem der ersten beiden Kontakte null sein. Kanal 14 tritt bei 8, 9 und 10 auf. Bei 9 beträgt der Zuwachs −16 w₉(t₉−t₁₄) und ist strikt negativ. Ein und dieselbe frei driftende Koordinate kann beides nicht leisten.

Deshalb bleiben die mitgeführten Referenzwerte unveränderlich. Die beweglichen Koordinaten sind davon getrennte Rotorwinkel θₐ am aktuellen Schnitt. Sie tragen die gleichen Impulszuwächse wie in #553, ihre Winkel gehen in keine alte Zeitablesung ein. Dieser Wechsel der Freiheitsgrade ersetzt die frühere rein formale Verschiebung des konjugierten Impulses durch eine mechanische Realisierung der **Impulsliste**. Eine kanonische Identität beider Systeme wird nicht vorausgesetzt.

Die Bank hat 14 Zeitadressen 7 bis 14, 16 bis 20 und 22, vier Materialadressen 7 bis 10 sowie je einen Gegenrotor pro Sektor. Ungenutzte Plätze starten mit Impuls null. Ein abgelaufener Kontakt verliert seinen Impuls nicht. Beispielsweise verlässt die Zeitkopie 16 nach dem Kontakt bei 8 die aktive Liste. Der aufgenommene Impuls bleibt auf der Bank. Der früheren Materialmarkierung von 1/16 wird kein zusätzlicher Energiewert zugewiesen.

## 2 · Welche Impulse eintreffen

Es gelten H = κm und wᵢ = S(1+vᵢ) mit S = w₇. Der Koeffizient cₐᵢ hängt von der Zahl der strikten Zwischenereignisse ab und nimmt für null bis drei die Werte 1, −9, 16, −8 an. Am unmittelbaren Vorgänger kommt gM mit g = 2⁻³⁸ und M = 3/4 hinzu. Für die aktive frühere Zeit a und den unmittelbaren Vorgänger b = i−1 definiere

    λₐ = −cₐᵢ wᵢ(tᵢ−tₐ)         p = κ(Uᵢ+1−tᵢ+t_b)
    μ = H(Uᵢ−U_b)                Fₐ = λₐ + 1[a=b] p
    T = −Lᵢ − Σₐ Fₐ              V = −μ + p + κ(Uᵢ−vᵢ).

Dabei bedeutet Uᵢ+1 die Summe aus Uᵢ und der Zahl eins. Die beiden Zeitanteile an b werden als zwei Federn belastet. Auf der Impulsbank treffen sie sich an derselben Adresse. Die Zeitimpulse sind Fₐ und T am neuen Ort. Die Materialimpulse sind μ am Vorgänger und V am neuen Ort. Bei fester Quelle ist V₁₀ = −B bereits enthalten. Ein weiterer Endstoss würde die Quelle doppelt zählen.

Die beiden Gegenrotoren erhalten jeweils die negative Summe ihres Sektors, also +Lᵢ und −μ−V. So summieren sich die Impulsänderungen in jedem Sektor separat zu null. Diese Gegenrotoren sind zusätzliche Modellfreiheiten. Die Umrechnung von Kraft zu Impuls verwendet wie #553 eine normierte Kontaktwirkung. Sie setzt keine gemessene physikalische Sekunde voraus.

Für jeden Einzelkontakt mit Differenz d und Kopplung r gilt nach #553 für die Hilfsfeder der Steifigkeit K

    b_eff = Kr/(K+r)          s* = −rd/K          K s* = −rd.
    C = K Σ_c (s*_c)²/2 = Σ_c λ_c²/(2K).

In der letzten Summe sind alle Einzelbeiträge einschliesslich p und μ gemeint. Die 13, 10 und 9 Federwege werden vor der Impulsübertragung gemeinsam aufgebaut. Das ursprüngliche negative Wirkungsglied wird nicht dem positiven Energievorrat zugeschlagen. Das gewählte gleichzeitige Spannen ist ein Versuchsprotokoll. Andere Kontaktfolgen könnten andere Spitzen haben.

## 3 · Herleitung eines lokalen Antriebs

Sei j der vollständige Impulsvektor des aktuellen Kontakts und P die vorhandene Belegung. Es gelten positive Trägheiten Iₐ. Innerhalb eines Sektors hat auch der Gegenrotor dieselbe Trägheit. Wir wählen Iₜ = Iᵤ = 1. Mit ⟨x,y⟩ = Σₐ xₐ yₐ/Iₐ ist E(P) = ⟨P,P⟩/2.

Zwei weitere gleich schwere Räder der Trägheit 2 tragen die Drehimpulse +q und −q. Ihr Gesamtdrehimpuls ist null, ihre gemeinsame Energie q²/2. Für den relativen Winkel φ gilt φ̇ = q. Die Punktableitung bezieht sich auf eine lokale mechanische Laufzeit. Sie ist unabhängig von den ausgelesenen CST-Zeitwerten. Der Vorrat startet mit q = √(2E₀) und bleibt auf dem positiven Ast.

Pro Kontakt läuft φ über drei Abschnitte von jeweils einer Winkeleinheit. Der Empfänger stellt die Übersetzung j und die Wege s* aus dem anliegenden Paket ein. Während des mittleren Abschnitts mit dem lokalen Weg u von 0 bis 1 soll dP/du = j gelten. Damit erzwingt Energieerhaltung bei positivem q die Gleichungen

    Ṗₐ = jₐ q                  q̇ = −Σₐ jₐ Pₐ/Iₐ
    dE/dt = q ⟨P,j⟩           d(q²/2)/dt = −q ⟨P,j⟩.

Diese Kopplung lässt sich auch aus einer zeitunabhängigen Lagrangefunktion für einen vorgegebenen Kontakt gewinnen. Sei A(φ) ein stetiger Vektor, dessen Ableitung auf dem Übertragungsabschnitt j und sonst null ist. Sei s(φ) der unten beschriebene Federweg. Für den verlustfreien Fall genügt

    ℒ = φ̇²/2 + Σₐ Iₐ θ̇ₐ²/2 − Σₐ Aₐ(φ) θ̇ₐ − K Σ_c s_c(φ)²/2.

Die zyklischen Winkel liefern konstante kanonische Impulse Iₐ θ̇ₐ−Aₐ. Der mechanische Impuls Pₐ = Iₐ θ̇ₐ ändert sich daher um jₐ. Der lineare Geschwindigkeitsterm fällt aus der Energie heraus. Der relative Winkel wird für den einzelnen Kontakt fortlaufend gezählt. Ein konstanter Offset von A ändert die Gleichungen nicht. Die Wahl des nächsten Programms, die Übersetzungen, die ideale Messung und der Wechsel der Kopplung werden als arbeitsfrei behandelt. Eine autonome Steuerung aus der X6-Wirkung ist damit noch nicht abgeleitet.

## 4 · Energie an jeder Stelle des Hubs

Mit u als jeweiligem Abschnittsweg, 0 ≤ u ≤ 1, gilt folgende Bilanz. D bezeichnet die bereits angefallene Wärme, ρ den Anteil der beim Entspannen verlorenen Federenergie.

| Abschnitt | Verlauf | Änderung des Vorrats seit Abschnittsbeginn |
|---|---|---|
| Spannen | s = u s*, Impulse fest | −C u² |
| Übertragen | s = s*, P(u) = P + u j | −u ⟨P,j⟩ − u²E(j) |
| Entspannen | s = (1−u)s*, Impulse fest | +(1−ρ) C (2u−u²) |

Beim Spannen gilt q̇ = −K Σ s_c s*_c. Beim Entspannen gilt q̇ = (1−ρ) K Σ s_c s*_c. Die Wärme wächst dort um ρC(2u−u²), ihre Rate ist nichtnegativ. Der Verlustfall ist eine zusätzliche dissipative Kopplung. Die Summe

    E(P) + q²/2 + K Σ s_c²/2 + D = E₀

bleibt dadurch jederzeit konstant. Nach dem Kontakt beträgt die Änderung des Vorrats −W−ρC mit W = ⟨P,j⟩ + E(j). Der Kreuzterm kann W negativ machen. Ein negativer Wert beschreibt Rückgewinnung aus der Bewegung. Der Endwert von E(P) ist stets nichtnegativ.

Die kinetische Energie ist im Übertragungsweg konvex. Ihr Maximum auf dem geschlossenen Abschnitt liegt daher an einem der beiden Enden. Zusammen mit dem monotonen Spannen und Entspannen folgt der für dieses Protokoll notwendige und hinreichende lokale Annahmetest

    D + C + max(E(P), E(P+j)) ≤ E₀ − E_min
    oder gleichwertig  q²/2 ≥ E_min + C + max(0,W).

Hier sind q und D die Eingangswerte. Die Wärme des aktuellen Kontakts entsteht erst während des Entspannens. Bei E_min = 1 bleibt q ≥ √2. Jeder Teilhub dauert höchstens 1/√2 in der lokalen Laufzeit. Der Test schliesst das Stehenbleiben vor dem Ziel aus. Bei Sperre gibt es keine Teilübertragung und keinen rückwirkenden Eingriff. Für jeden angenommenen Zustand gilt |Pₐ| ≤ √(2Iₐ(E₀−E_min−D)). Die gemeinsame Ellipsoidgrenze ist schärfer als eine Einzelgrenze je Adresse.

## 5 · Warum eine eigene Energiequelle relevant ist

Fixiere die Geschichte durch 9 und die Quelle B. Bei x = t₁₀ ist c = Σₐ cₐ,₁₀ = −24+gM. Die lokalen Gleichungen geben

    d(x) = S (19 + Σₐ cₐ,₁₀ (x−tₐ)²)/(2κ)
    U(x) = [H U₉ + B + κ(1−x+t₉+d(x))]/(H−κ)
    w(x) = S(1+U(x)−d(x))
    w₂ = S² c (2κ−H)/(2κ(H−κ)) > 0.

Der quadratische Leitkoeffizient w₂ ist positiv, da H > 2κ. Die Zeitimpulse der Vorgänger haben kubische Leitkoeffizienten −cₐ,₁₀ w₂. Der Zeitgegenrotor trägt c w₂, denn T₁₀ = 0 auf dem stationären Endzweig. Die Materialimpulse sind höchstens quadratisch. Für die Einheitsbank ist der Koeffizient von x⁶ in E(P+j(x)) gleich

    a₆ = w₂² (Σₐ cₐ,₁₀² + c²)/2 > 0.

Er bleibt für jede x-unabhängige Vorbelegung positiv. Bei jeder konstanten positiv definiten kinetischen Form ist er der halbe quadratische Wert des nicht verschwindenden kubischen Leitvektors. Da L₁₀ höchstens kubisch ist, erreichen die quasistatischen Arbeitsansätze −∫L₁₀ dx und ∫x dL₁₀ höchstens Grad vier, B ΔU höchstens Grad zwei. Ihre Summe kann die kinetische Änderung auf keinem offenen Intervall identisch decken. Die Federn enden entspannt. Dies ist eine begrenzte Ausschlussaussage für diese Arbeitsansätze. Andere Energiebeiträge des Feldes, zeitabhängige Antriebe oder abweichende kinetische Gesetze bleiben möglich.

Die rationale Kontrolle in gradprobe.py prüft an sieben äquidistanten Endzeiten je Präparation exakt Δ⁶E = 720 a₆ h⁶ mit h = 10⁻⁹. Alle 56 zugehörigen Lastwerte liegen im untersuchten Bereich. Die rationale Probe verwendet Mittelpunkte. Der Gradbeweis selbst folgt aus den Gleichungen.

## 6 · Wiederholte Eingriffe und gezielter Rückhub

Auf der unveränderten Bank sei J = j₈+j₉+j₁₀. Nach n gleichen, vollständig akzeptierten Wörtern von der leeren Bank wäre E(nJ) = n²E(J). Die Prüfung der Zwischenkontakte bleibt erforderlich. Bei 64 Einheiten scheitert im Raster die Wiederholung für sechs Feldverfahren am ersten Kontakt der zweiten Folge. Das rein eingehende Verfahren erreicht die ersten zwei Kontakte der zweiten Folge und scheitert am dritten.

Auch eine wechselnde Wortwahl kann den Aufbau der Materiallast nicht verhindern. Die durchgehenden Bereichsrechnungen liefern Jᵤ₁₀ < −7 für jedes Wort. Auf der Einheitsbank wäre daher nach n vollständigen Wörtern schon die Energie dieses einzelnen Kanals grösser als 49 n²/2. Für n = 2 schliesst der vollständige Vergleich aller 56 × 56 Bereichspaare sogar E(J₁+J₂) > 132,51 ein. Dies ist eine hypothetische Anforderung. Die gesperrte Bank überschreitet ihre Grenze niemals. Die Paarrechnung erlaubt die Wiederverwendung derselben Adressen für andere Präparationen und Verfahren. Sie beschreibt einen Prüfstand und keine Verlängerung der kosmologischen Geschichte über Ereignis 10 hinaus.

Für einen Rückhub werden anschliessend −j₁₀, −j₉ und −j₈ mit entgegengesetzten Federwegen und gleichen Spannenergien neu angefordert. Die resultierenden Impulse sind exakt null. Die Winkel dürfen weitergelaufen sein. Frühere Ereignisse bleiben gleich. Der Rückhub benötigt die drei vorangegangenen Pakete oder eine äquivalente Information. Er wird hier gezielt vorgegeben.

    D_Z = 2ρ(C₈+C₉+C₁₀)
    R = max über die sechs Kontakte von D_vor + C + max(E_vor,E_nach)
    A = E₀ − E_min.

R wird für den ersten Zyklus mit D = 0 berechnet. Ist R > A, gelingt kein ganzer Zyklus. Ist R ≤ A und D_Z = 0, reicht die Energie beliebig lange. Sonst gilt exakt

    n_max = 1 + floor((A−R)/D_Z).

Jeder weitere Zyklus startet mit denselben Impulsen und um D_Z verringerter Vorratsenergie. Wärme wird auf dem Prüfstand mitgeführt. Kühlung oder erneutes Aufladen ist ausgeschlossen. Weder die einfachere Umkehr der Vorzeichen von L noch eine verschwindende Lastsumme erzeugt automatisch die geforderten Rückpakete.

## 7 · Zahlen am Beispiel und Kontrollen

N = 25, W = 2042, feste Quelle, Lasten (+10⁻⁶, −10⁻⁶, 0), K = 2H, Anfangsenergie 64, verlustfrei. Alle Werte sind gerundet.

| Ort | Energie nach dem Kontakt | Arbeit W | Spannenergie C | Beanspruchung in der Spitze | Vorrat danach |
|---|---:|---:|---:|---:|---:|
| 8 | 40,834762 | +40,834762 | 0,021170 | 40,855932 | 23,165238 |
| 9 | 33,240247 | −7,594514 | 0,027204 | 40,861966 | 30,759753 |
| 10 | 43,705369 | +10,465122 | 0,018408 | 43,723777 | 20,294631 |

Beim zweiten Kontakt müssen die Federn vor der Rückgewinnung gespannt werden. Seine Spitze übertrifft deshalb die erste, obwohl die kinetische Energie später sinkt. Bei diesem Wort beträgt die Wärme eines ganzen Rückhubzyklus mit ρ = 1/16 rund 0,00834777. 2 309 vollständige Zyklen passen in das Budget.

Bei allen 336 nichttrivialen Rasterfällen mit Lastsumme null gilt E(J−J₀) > 0. Hier bezeichnet J₀ das Ergebnis desselben Verfahrens ohne äussere Zeitlast. Im Beispiel liegt E(J−J₀) bei 1,996 · 10⁻¹². Dagegen ist E(J)−E(J₀) rund −5,591 · 10⁻⁶, denn diese Differenz enthält zusätzlich ⟨J₀,J−J₀⟩. Die kleine Antwortenergie ist kein Mass für den absoluten Bedarf.

| Variante, jeweils einzeln geändert | Bereich der idealen Spitzen im Raster, nach aussen gerundet | Vollständig bei 64 |
|---|---:|---:|
| Ausgangsmodell | 43,4498 bis 43,7792 | 1 512 |
| K = 4H | 43,4404 bis 43,7701 | 1 512 |
| Iᵤ = 1/2 | 86,4379 bis 87,4529 | 0 |
| Iᵤ = 2 | 21,9039 bis 21,9711 | 1 512 |

Die Impulse bleiben bei der Steifigkeitsänderung gleich, die Spannenergie halbiert sich. Die Trägheit der Materialrotoren bestimmt die Kapazität wesentlich stärker. Eine beliebig grosse Trägheit würde die kinetischen Kosten rechnerisch klein machen. Deshalb sind die Werte vor der Rechnung festgelegt, aber noch nicht physikalisch geeicht.

## 8 · Reichweite der Nachrechnung

Die acht vorbereiteten Eingänge sind N = 25, 26 und W = 2042, 2045, 2051, 2054. Quelle hält die Endkraft fest. Bilanz hält die Zeitbilanz des unmittelbaren Vorgängers fest und lässt die Endkraft variieren. Beide nutzen die bekannte Restkette. Die Varianten 1 und 2 verwenden vorbereitete lineare beziehungsweise quadratische Antworten aus #553. Eingang bestimmt die drei Feldgrössen der aktuellen Zelle aus ihren Eingängen und erzeugt andere Zeitwerte. Die Speicherregel selbst verwendet in allen sieben Fällen nur das aktuelle Paket und die mitgeführte Bank. Die Gleichheit der Feldentwicklungen wird nicht behauptet.

Pro Fall und Verfahren gibt es 3 + 9 + 27 verschiedene Präfixe. Die 2 184 Originalzustände werden mit den Siegeln aus #553 verglichen. Die lokale Entscheidung wird für jedes Präfix in einem eigenen Aufruf eines getrennten Prozesses kontrolliert. Dieser erhält über die Eingabeschnittstelle keine späteren Lasten und keine Referenzlösungen. Die Archivdateien selbst sind keine Eingaben des Speicherkerns. An den Abschnittsgrenzen sowie den drei Hubmitten werden die Bilanzidentitäten durch auswärts gerundete Intervalle kontrolliert. Die Identität über den gesamten Weg folgt aus Abschnitt 4.

Eine zweite Rechnung integriert die Rotation in der lokalen mechanischen Laufzeit analytisch. In der Übertragung gelten ω = √(2E(j)), a = ⟨P,j⟩/ω, ȧ = ωq und q̇ = −ωa. Die Lösung ist eine Drehung des Paars (a,q). Auf dem Ast q > 0 liegt das Ziel bei a + ω. Das Spannen startet bei a = 0 mit ω = √(2C). Das Entspannen startet bei a = −ω mit ω = √(2(1−ρ)C). Die Rechnung testet je neun Zeitpunkte in jeder Phase und beide Verlustwerte. Diese numerische Kontrolle mit Gleitkommazahlen entscheidet keine Kapazitätsgrenze.

### Lasten zwischen den Rasterpunkten

Jede der drei Lasten darf unabhängig alle Werte im abgeschlossenen Intervall von −10⁻⁶ bis +10⁻⁶ annehmen. Für Quelle und Bilanz wird der an die unbelastete Lösung anschliessende Zweig eingeschlossen. Mit normierten Lasten p werden konstante, lineare und quadratische Anteile der Feldabweichung getrennt fortgepflanzt. Sei h = h₁ + h₂ + e die Abweichung, J die affine Jacobi-Matrix der quadratischen Feldgleichungen und M(z) = J(X+z)−J(X). Nach Abzug des quadratischen Lastanteils ist der verbleibende nichtlineare Term exakt M(h+h₁)(h−h₁)/2. Die Gleichheit folgt aus M(x)y = M(y)x.

Für die Restvariablen ist A die aktuelle Jacobi-Matrix am unbelasteten Punkt, R ihre numerische Näherungsinverse, Dₚ die Ableitung nach den alten Feldern. Das Bild der Fehlerbox wird aus den vorkonditionierten Koeffizientenresten, dem alten Fehler unter R Dₚ, dem nichtlinearen Rest und (1−R A)e eingeschlossen. Die Abweichung der separat rekonstruierten Zeitzeile 7 ist enthalten. Alle Bildradien sind strikt kleiner als die gewählten Radien. Auf einer gemeinsamen grösseren Box ist die Norm von 1−R J für die aktuellen Unbekannten kleiner als 0,000249. Bei Bilanz zählt die Endkraft mit Skala 256. Diese Kontraktion sichert die lokale Lösung. Über weiter entfernte Zweige folgt nichts.

Bei den vier vorbereiteten Antworten werden die Polynome direkt mit Intervalllasten ausgewertet. Bei Eingang werden die drei Nullstellen der kubischen Gleichung mit getrennten Vorzeichenintervallen eingeschlossen. Es wird die positive zulässige Wurzel aus #553 verwendet. Jede Bank wird daraus schrittweise mit Intervallen aufgebaut. Der Gegenrotor der Zeit erhält nach der exakten Summenidentität die aktuelle Last. Die Feldkontrolle umfasst 624 Rasterpräfixe und 48 zusätzliche Präfixe der beiden impliziten Verfahren. Die Energiekontrolle umfasst alle 2 184 Rasterpräfixe. Die Paarschranke kombiniert unabhängig eingeschlossene Endimpulse und setzt keine Korrelation der beiden Wörter voraus.

### Offene physikalische Frage

Die lokale Bilanz gilt am gesteuerten Empfänger. Die energetischen Kosten des Feldlieferanten, der Steuerung und der Erzeugung eines erlaubten Rückpakets sind offen. Ein nächster Test müsste den Materialimpuls an 10 durch eine vorwärts erzeugte lokale Kopplung entladen und deren Wirkung auf ein neu hinzutretendes Ereignis berechnen. Dabei dürfen weder ein vergangener Wert noch ein nachträglich eingesetztes negatives Paket den Ausgleich liefern. Erst dann lässt sich prüfen, ob die Entladung in der wachsenden Geschichte selbst funktioniert.
