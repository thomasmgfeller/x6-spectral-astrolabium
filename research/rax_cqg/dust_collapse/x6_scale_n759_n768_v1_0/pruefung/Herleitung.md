# X6-SCALE N759–N768 · Welche Kontakte kamen zuerst?

29. Dezember 2026 · CST-DUST-MC-001 · Variante II, Λ = 0 vorgegeben · P3 HOLD

## N759 · Was wäre eine Spur?

Zwei gleich präparierte Stämme mit je 99 Orten enthalten je drei Zweigenden A, B und C. Die Buchstabenfolge ABC nennt die Partner rechts in der Reihenfolge A, B, C links. I = ABC ist der gemeinsame Anfang. H₊ fügt I, C = BCA und D = CAB hinzu, H₋ dagegen T = ACB, S = BAC und R = CBA. Beide ergänzen jedes Zweigpaar einmal. Die 201 alten Orte bleiben beim Vergleich einzeln fest. Die Indizes + und − bezeichnen zwei Gruppierungen, keine physikalischen Phasen.

Die [Vorstudie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/ac9fe30212316cf1902d7f158b263ac28e0cf9bf/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung) lief vor dem [Prüfplan](Pruefplan.md) mit python3 -IBS verify.py erneut durch. Ihre fünf Prüfungen bestätigten unter anderem 4 474 Relationen und 2 592 zulässige Einzelwörter. N616 ist eine Zusatzbedingung. Für die konditionierte Folge ohne Wiederholung wählt sie auf jeder Seite minimal belegte Zweige. So entsteht pro Dreier eine Bijektion. Wir erlauben alle Blockfolgen innerhalb jeder Zerlegung und alle inneren Folgen. Ein bestimmtes k zählt neue Einzelkontakte nach I. Das Verfahren definiert keine Ereigniszeit.

Alle Eingaben werden bei unabhängigen Zweigumbenennungen mitgeführt, auch die Anfangspaarung. Für die reine Ordnung gelten alle Isomorphismen. Für X6-Daten müssen auch Zeiten, Gewichte, Kopplungen und Reaktionen mitgehen. Eine einzige identitätserhaltende Zuordnung über der Präparation widerlegt eine Unterscheidung aus den so transportierten Enddaten.

**A** verlangt eine kausal entstandene, am Ende nachweisbare Spur. **B** verlangt eine tatsächlich erzeugte zwischenzeitliche Wirkung. Dafür prüfen wir auch, was bei extern vorgegebenen Teilmengen mathematisch unterschiedlich wäre. **C** gilt relativ zu einer bestimmten Datenklasse, wenn allein die Beschreibung wechselt. Der [Vertrag §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ac9fe30212316cf1902d7f158b263ac28e0cf9bf/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) lässt Historienträger, Mass und relationale Auslese offen. Er liefert keine zusätzliche Speicherung. Untersucht wird der endliche symmetrische Kern mit gehaltenen Eltern, ohne kalibriertes Raumgebiet, physisches Zeitintervall oder Verfeinerung.

## N760 · Was erreicht einen einzelnen Ort?

Sei F die Menge der neun neuen Kontakte. Für jeden Ort x untersuchen wir seine strikte Vergangenheit P(x) und die inklusive Menge P(x) ∪ {x}. [kegel.py](kegel.py) rekonstruiert beide Ordnungen. Es reduziert die Vorgängermengen auf unmittelbare Eltern und schliesst die Relation erneut transitiv ab. Alle 4 474 strikten Relationen je Ordnung stimmen mit der direkten Konstruktion überein.

| Zahl der Orte aus F in der untersuchten Menge | strikte Vergangenheit | inklusive Vergangenheit |
|---|---:|---:|
| 0 | 210 | 201 |
| 1 | 0 | 9 |
| mindestens 2 | 0 | 0 |

Alle zwölf Kontakte sind maximal. Die je 64 strikten Vorfahren eines Kontakts liegen in den zwei Stämmen. Auch das Entfernen beliebiger anderer maximaler Kontakte ändert diese Vergangenheit nicht. Insbesondere hat kein Ereignis zwei neue Kontakte als gemeinsame Eingangsdaten.

**Genügt ein schwächeres Merkmal?** Wir gestatten dem Auswerter sogar die Identität jedes alten Ortes. Das Elternpaar eines neuen Kontakts ist dann erkennbar. Die Zuordnung nach demselben Paar bildet jedes der neun neuen Ereignisse auf sein Gegenstück ab und fixiert die 201 alten Orte. Sie transportiert alle strikten und inklusiven Vergangenheiten mitsamt den dort eingeschränkten Enddaten t, w, R. Damit stimmt auch jede umbenennungsinvariante Funktion dieser Eingaben überein. Das gilt sogar für eine gemeinsame Auswertung aller fertigen Kegel. Die Einschränkung einer Endreaktion auf einen früheren Ort ist dabei keine Zusage, dass sie dort schon kausal verfügbar war.

Im konditionierten Einzelprotokoll aus N757 kann jedes Paar in beiden Zerlegungen an jeder Position stehen. Von den 3! · (3!)³ = 1 296 Anordnungen je Zerlegung enthalten genau 2! · 2! · (3!)² = 144 ein gegebenes Paar an einer festgelegten Position. Die beiden übrigen Blöcke und die zwei übrigen Mitglieder des betroffenen Blocks bleiben jeweils frei permutierbar. Das Programm prüft alle Fälle. Dies sind Anzahlen ohne Wahrscheinlichkeitsmass.

Bei fest vorgeschriebenen Wörtern und alphabetischer Binnenfolge unterscheiden sich beispielsweise die zweiten neuen Paare BB und BC. Beide Kontakte kommen aber in beiden Ordnungen vor. Der Auftrag, genau den zweiten auszuwerten, liefert selbst zusätzliche Information. Auch das Fehlen eines Kontakts in einem extern festgehaltenen Präfix ist keine lokale Nachricht an den anderen Kontakt.

## N761 · Welche Schnitte wählt die Uhr?

In den symmetrischen Eingaben hat jeder Kontakt dieselbe Kombination von Vorfahrenzeiten. Die Bedingung verschwindender Kontaktreaktion liefert bei positivem Gewicht für jeden einzeln

    (τ−r) − 9(τ−q) + 32(τ−ℓ) − 16(τ−v) = 0,
    τ = (r − 9q + 32ℓ − 16v)/8 ≈ 2,67070459056831.

Der Gleichstand folgt aus der gemeinsamen Formel. Die getrennten Zeitbereiche prüft der Code mit nach aussen gerundeten Intervallen. [Kegeldaten](kegel.json)

| Lage relativ zu τ | Orte | Davon neue Kontakte |
|---|---:|---:|
| früher | 196 | 0 |
| gleich | 12 | 9 |
| später | 2 | 0 |

Die beiden späteren Orte p der Stämme liegen bei t ≈ 4,695647901172. Keiner ist mit einem Kontakt kausal vergleichbar. Eine spätere Uhranzeige allein erzeugt keinen Empfang. Schon die gemeinsame Präparation mit beiden p und nur drei Kontakten ist ein Ordnungsideal, das kein globaler Schwellenwert von t auswählt.

Jede strikte oder inklusive Zeitschwelle enthält null oder neun neue Kontakte. Selbst eine beliebige Auswahl allein nach dem Wert t kann den Gleichstand nicht auflösen. Eine andere Ordnung innerhalb der Gleichzeitigkeit, eine vorgegebene Zwischenordnung oder ein Speicher früherer Ablesungen bedürfte einer eigenen Begründung. Die Aussage gilt für den verwendeten symmetrischen Zeitansatz.

## N762 · Die gemischte Antwort trennt vorgegebene Schnitte

### Was an einem Zweig ankommt

Wir halten die Stammzeiten wie in N750 und nehmen eine beliebige Teilmenge X der neun neuen Kontakte als gegeben. N = I + 1_X zählt alle Paare einschliesslich der Präparation. Jeder Kontakt hat auf jeder Seite einen r-, einen q-, zwei ℓ- und zwei v-Orte mit Kopplungen c = 1, −9, 16 und −8 je Ort. Die Kopplungen folgen aus der Zahl der Zwischenorte. Weil andere Kontakte unvergleichbar sind, kann das Hinzufügen eines Kontaktes keine dieser Zahlen in einer vorhandenen Spalte ändern.

Der Kern verwendet für einen Kontakt die folgenden Gleichungen mit L = 280576/531. Die Summe läuft über beide Seiten.

    τ = Σ cᵢ tᵢ / 16,     Σ cᵢ = 16
    M = 137/2 + Σ cᵢ (τ − tᵢ)²,     w = M/L
    s = 16 − 1024 w²,     ΔRᵢ = M cᵢ (τ − tᵢ)

Die Kontaktreaktion −Σ ΔRᵢ verschwindet. Durch die Symmetrie ist jede Kontaktspalte gleich bis auf die angeschlossenen Orte. Die Wirkung wächst gegenüber der Präparation um k s bei k = |X|. Die Änderung der Reaktion eines Stammortes ist sein Beitrag pro Kontakt mal die Anzahl neuer Kontakte seines Zweiges. Insbesondere lässt sich am r-Ort diese Anzahl mathematisch zurückgewinnen, da M(τ−r) strikt positiv ist. Die Zuordnung der Partner folgt daraus im Allgemeinen nicht. AA und BB als Zusätze ergeben dieselben Reaktionswerte wie AB und BA. Der Vergleich von AA mit AB bei festgehaltenen Zweigen verändert dagegen die Reaktion am rechten r-Ort A. Auch in den konkret vorgegebenen Folgen können Zwischenwerte differieren, etwa nach AA, BB gegenüber AA, BC. Diese Fälle sind Neuberechnungen der Randreaktionen für unterschiedliche Vorgaben. Im Kern fehlt ein Gesetz, das diese Werte als zeitliche Signale zurück an die früheren Orte überträgt.

[wirkung.py](wirkung.py) prüft mit dem unveränderten Kern alle 512 Teilmengen, auch ausserhalb des Zählerprotokolls. Es gibt zehn Wirkungswerte und 328 Reaktionsprofile bei fest benannten Zweigen. Die letzte Zahl entspricht der Anzahl verschiedener Zeilen- und Spaltensummenvektoren. In den beiden Familien der erfolgreichen N616-Einzelprotokolle von N757 sind die Mengen dieser Vektoren bei jedem k gleich. Ein Vektor, der zu einer Familie passt, passt damit auch zur anderen.

### Ein Unterschied in der Wirkung jenseits ihres Werts

Zur Gegenprüfung berechnen wir eine **statische gemischte Ableitung** an genau denselben symmetrischen Eingaben. Wir variieren formal die sechs r-Randwerte unabhängig und halten die übrigen Stammzeiten fest. Für jeden vorgegebenen Kontakt werden die stationären τ und w in die Wirkung eingesetzt. Es wird weder ein Antrieb eingeführt noch eine Zeitentwicklung gerechnet. Ein Stamm allein liefert keine gemischte Ableitung über beide Seiten.

Bei einem Kontakt ij gilt ∂τ/∂r_Rj = 1/16 und ∂M/∂r_Rj = −2(τ−r_Rj), da der Term aus der Variation von τ wegen Σ cᵢ(τ−tᵢ) = 0 entfällt. Aus der Ableitung von M(τ−r_Li) am symmetrischen Punkt folgt für die gesamte vorgegebene Ordnung

    Gᵢⱼ = ∂R_Li/∂r_Rj = (L²/4096) ∂²S_red/(∂r_Li ∂r_Rj) = γ Nᵢⱼ
    γ = M/16 − 2(τ−r)².

S_red bezeichnet die Wirkung nach Elimination der Kontaktwerte. Dies ist die Reaktionskonvention des Kerns. Das direkte Intervall ergibt 1,18297402 < γ < 1,18297403. Als unabhängige Rechenprobe wertet das Programm s an rationalen Mittelpunktsdaten mit formalen Änderungen ±h beider Randwerte aus. Die gemischte zentrierte Differenz D(h) enthält für dieses Polynom vom Gesamtgrad höchstens vier nur einen konstanten und einen quadratischen Term in h. Daher extrahiert (4D(1/2)−D(1))/3 den gemischten Koeffizienten exakt. Diese algebraischen Auswertungsstellen sind keine zugelassenen physischen Präparationen. Bei festgehaltenem τ und jeweils neu eliminiertem w entfällt M/16 in γ. Die Wahl der Randbedingungen gehört also zur Definition der Antwort.

Die Kennzahl (Rang G, |det G|/γ³) bleibt bei unabhängigen Zeilen- und Spaltenpermutationen und beim Seitentausch erhalten. Die folgende Tabelle umfasst alle Reihenfolgen der drei Gruppen und alle Teilmengen der nächsten Gruppe am vorgegebenen Schnitt k. In Koordinaten 0,1,2 lauten die drei Gruppengleichungen j = ±i + b modulo 3 mit b = 0,1,2. Die fest vorgegebenen H₊ und H₋ sind enthalten.

| k | mögliche Kennzahlen H₊-Familie | mögliche Kennzahlen H₋-Familie |
|---:|---|---|
| 0 | (3,1) | (3,1) |
| 1 | (3,1), (3,2) | (3,1), (3,2) |
| 2 | (3,1), (3,4) | (2,0), (3,2) |
| 3 | (3,2), (3,8) | (2,0) |
| 4 | (3,1), (3,3), (3,8) | (2,0), (3,2) |
| 5 | (2,0), (3,5), (3,8) | (3,1), (3,2) |
| 6 | (1,0), (3,9) | (2,0) |
| 7 | (2,0), (3,7) | (3,1), (3,4) |
| 8 | (3,1), (3,5) | (3,1), (3,5) |
| 9 | (3,4) | (3,4) |

**Korrektur der einfacheren Vermutung.** Der Determinantenbetrag allein versagt bei k = 6. I+C+D = J hat Rang eins und I+T+S Rang zwei, beide mit Determinante null. Der Rang allein versagt etwa bei k = 2. Zusammen trennen die beiden Angaben bei festem k von 2 bis 7 die Familien. Bei II und IT sind alle Zweige gleich oft eingesetzt und die Reaktionen gleich. Dennoch hat G dort Rang drei bzw. zwei. [Rechendaten](wirkung.json)

Damit ist die Aussage, die Wirkung sei auf allen Zwischenordnungen auch als Funktion der Randdaten gleich, zu stark. G reproduziert jedoch gerade die **aktuelle** Paarmatrix und hängt bei gegebener Kontaktmenge von keiner früheren Einfügung ab. Am Schluss stimmen die reduzierten Funktionen sogar für gemeinsame Randvariationen überein, weil sie dieselben Summanden enthalten. Ein extern festgehaltener Schnitt und der Vergleich hypothetischer Variationen belegen keinen im Modell ausgeführten Reiz, keinen Leser und keine dynamisch ausgewählte Folge. Eine mögliche vorübergehende Wirkung in einer weiter spezifizierten Dynamik lässt sich aus diesem statischen Test weder behaupten noch allgemein ausschliessen.

### Kontrolle der Randbedingung

[polynom.py](polynom.py) extrahiert den gemischten Koeffizienten nochmals mit rationalen Mittelpunkten. Für die beiden Verschiebungen x,y der r-Zeiten ist die reduzierte Grösse −M²/4 bis auf eine Konstante die mit L²/4096 multiplizierte Kontaktwirkung. Für Polynome bis Grad vier extrahieren die Gewichte (1,−8,8,−1)/12 auf (−2,−1,1,2) den linearen Koeffizienten exakt, wie die fünf Monome zeigen. Das Tensorprodukt extrahiert xy. Die Stützstellen dienen nur der Polynomauswertung, auch ausserhalb der zulässigen Zeitordnung.

Bei stationär mitgeführtem τ verschiebt sich dieses um (x+y)/16. Bei künstlich festgehaltenem τ fehlt der Term M/16 und das Ergebnis ist −2(τ−r)² statt γ. Das Vorzeichen der statischen Antwort hängt also von der Randbedingung ab. Es ist keine Interferenzphase. Der unabhängige Test rekonstruiert alle Rang- und Determinantenmengen direkt aus den sechs ausgeschriebenen Paarungen.

Am gemeinsamen Ende gilt noch mehr. Die Zuordnung über gleichen Elternpaaren transportiert jede Spalte mit allen Intervallzahlen. Daher sind die beiden Gesamtwirkungen als Funktionen mittransportierter Variablen identisch, auch vor dem Einsetzen der symmetrischen Werte. Wo die Ableitungen existieren, werden auch sie transportiert. Eine Folge wechselnder vorgegebener Teilwirkungen wäre ein zusätzliches Protokoll.

## N763 · Entscheidung vor den abhängigen Tests

**STOP.** Die vorbereiteten Kriterien aus N759 sind nicht erfüllt. Es gibt in den beiden Endordnungen weder eine unterscheidende erhaltene Modellgrösse noch einen angegebenen kausalen Mechanismus, der eine der trennenden Zwischenkonfigurationen auswählt und ihre Information weitergibt. Die statische Empfindlichkeit gehört zur jeweils vorgegebenen Ordnung. Auch eine mathematisch aus der wiederholten Paarung definierbare Teilmenge belegt keine frühere Ausführung.

Die Entscheidung stützt sich auf N760–762. Sie setzt weder das Ergebnis der externen Kontrollprobe noch eine Annahme über eine zukünftige Dynamik voraus. Ein nicht modellierter kurzzeitiger Einfluss bleibt offen.

## N764 · Zeitentwicklung und Stabilität

NOT_RUN. Ohne nachgewiesenen Träger fehlen die Zustandsgrösse und ihre Bewegungsgleichung.

## N765 · Erhalt beim weiteren Wachstum

NOT_RUN. Eine Fortsetzung um einen empfangenden Ort würde die geprüfte Ordnung ändern. Eine vorhandene Übertragungsregel wurde nicht gefunden.

## N766 · Bilanz des Mechanismus

NOT_RUN. Für Speicherung, Auslese und Rückwirkung liegt kein realisierter Prozess vor. Aus diesem Abbruch folgt kein Nullverbrauch.

## N767 · Wie viel verrät eine von aussen gespeicherte Folge?

Die [unabhängige Kontrolle](kontrolle.py) setzt versuchsweise das Zusatzprotokoll N616 und einen externen Mitschrieb voraus. Es gelten die Bedingungen von N757, also I als Anfang und jedes Paar von J genau einmal als erfolgreicher Einzelkontakt. Wir lassen **alle** Reihenfolgen der drei Dreier und ihrer Einträge zu, damit kein Ergebnis aus der vorab bekannten Position eines bestimmten Paares folgt. Für die beiden konkreten Wörter allein wäre die Menge möglicher Eingaben kleiner. Die sechs Zähler geben die Einsätze der drei linken und der drei rechten Zweige seit I an. Die Beobachtung bei k ist ein künstlich gelieferter Vektor, k keine Eigenzeit.

Mit Zweigen 0, 1, 2 sind alle sechs Paarungen j = s i + h modulo 3, mit s = ±1 und h = 0, 1, 2. Gleiche Steigung und unterschiedliche Verschiebung ergeben disjunkte Paarungen. Entgegengesetzte Steigungen schneiden sich einmal. Die drei disjunkten Paarungen haben somit dieselbe Steigung. Ihr s entspricht dem Vorzeichen relativ zur vorgegebenen Anfangspaarung I. Für jedes s entstehen 6 · 6³ = 1 296 Folgen. Das Programm prüft zusätzlich die Minimalstände vor jeder Einfügung.

| Ablesungen aus k = 0 bis 9 | Zahl der Positionspaare | Ergebnis |
|---|---:|---|
| (1,2), (4,5), (7,8) | 3 | Stets trennend, je 18 mögliche Vektorpaare pro Vorzeichen, keines gemeinsam |
| Zwei innere Positionen aus verschiedenen Dreiern | 12 | Fallweise trennend, je 54 mögliche Vektorpaare, davon 36 gemeinsam |
| Mindestens einmal Gleichstand aller Zähler | 30 | Vollständig überlappende Mengen |

**Warum zwei genügen können.** Nach dem ersten Kontakt eines Dreiers erkennt man auf jeder Seite den einmal zusätzlich eingesetzten Zweig. Nach dem zweiten erkennt man jeweils den noch fehlenden Zweig. Beide Beobachtungen zusammen legen damit auch das mittlere Paar fest. Multipliziert man das Vorzeichen der rekonstruierten Paarung mit demjenigen der mitgeführten Anfangspaarung, bleibt der Wert unter jeder unabhängigen Umbenennung erhalten. Bei Seitentausch werden beide Bijektionen invertiert. Der Code prüft die drei trennenden Positionspaare mit je 36 möglichen Beobachtungen und 72 Abbildungen, insgesamt 7 776 Vergleiche. Bei verschiedenen Dreiern kennt man je ein Paar. Diese beiden Felder müssen in unterschiedlichen Linien der jeweiligen Zerlegung liegen. Zu jedem der neun ersten Felder bleiben sechs zweite zur Wahl, davon vier in beiden Zerlegungen zulässig. Das ergibt 54 und 36.

**Welche Kanäle fehlen dürfen.** Bei festen, über die Zeit identifizierten Zweigen genügen zwei Zähler pro Seite für die Positionen 1 und 2. Der dritte folgt jeweils aus der bekannten Summe k. Kennt man auf einer Seite höchstens einen Zweig, kann man die beiden unbeobachteten Zweige in allen neun Zusatzkontakten vertauschen und I festhalten. So entsteht eine andere zulässige Folge mit umgekehrtem Vorzeichen und identischem Mitschrieb aller beobachteten Zähler. Dies ist eine Änderung der Fortsetzung, keine globale Umbenennung. Selbst zehn Ablesungen reichen dann nicht. Von 64 festen Kanalauswahlen trennen genau 16 stets. Die Aussage betrifft diese Kanalart, keine allgemeine Untergrenze für Informationsspeicher.

**Negativkontrolle.** AA, BB und AB, BA ergeben nach zwei Kontakten dieselben sechs Zähler, obwohl sie zu verschiedenen Zerlegungen gehören. Kein einzelner vollständiger Zählerstand trennt in diesem Versuch. Die Zwischenordnung selbst enthält mehr Daten. Die [Ergebnistabellen](kontrolle.json) zählen Möglichkeiten ohne Wahrscheinlichkeitsmass. Ein externer Vergleich kann Korrelationen offenlegen. Daraus folgt weder eine im Kern realisierte Ablesung noch eine vorübergehende dynamische Wirkung. Es wurde kein zusätzlicher Speicher in X6 eingebaut.

## N768 · Urteil

* A ist für die beiden fertigen Konfigurationen im vorgegebenen Kern ausgeschlossen. Sogar die Funktionen der gemeinsam variierten Randwerte stimmen überein.
* B ist als ausgeführte Wirkung nicht nachgewiesen. Andere maximale Kontakte ändern die lokale Kontaktgleichung nicht. Die Reaktion früherer Orte enthält dagegen Nachfolgerbeiträge. Dass sich bei geänderter Vorgabe die stationäre Lösung oder ihre Empfindlichkeit ändert, ersetzt keine Übertragung in der Zeit. Eine zusätzliche Dynamik mit vorübergehender Wirkung bleibt offen.
* C trifft auf die Einteilung derselben fertigen Daten zu. Verschiedene extern festgelegte Zwischenordnungen können dagegen auch im Antwortverhalten verschieden sein.

Der untersuchte Ansatz liefert damit keinen internen Geschichtsspeicher. Der Befund gilt für die zwei symmetrischen Stämme und die beschriebenen Gleichungen. Keine Aussage über beliebige Kausalsets, keine physikalische Messung, kein Interferenznachweis. Die Kontrollen sind intern und deterministisch. P3 HOLD. Pilotradien und Kontrollpunkte NOT_RUN.
