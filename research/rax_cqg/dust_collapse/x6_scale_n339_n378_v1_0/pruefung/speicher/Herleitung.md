# N339–348 · Was kann ein lokaler Speicher entscheiden?

[Plan](Plan.md) · [Programm](test.py) · [Rohprotokoll](Lauf.txt) · [Intervallkern](../kern.py)

Variante II, Λ = 0. A, B, C, D, E bezeichnen die fünf Sechserstämme mit den vorgegebenen Marken 0, 1, 1, 2, 3. Die Buchstaben dienen der Zuordnung. Gleiche Marken dürfen verschiedene Träger haben. Die ersten sechs Prüfungen betreffen die Logik, die letzten vier eine explizit präparierte Ordnung mit zusätzlichen Orten. Keine externe Messung.

## N339 · Stimmt die Kontrolle aus N316?

Jede der 120 Permutationen führt jeden neuen Stamm mit allen früheren in Ankunftsfolge zusammen. Die Differenz der Marken muss im Betrag eins sein. Von zehn Vergleichen ergeben immer fünf ein Angebot, nämlich AB, AC, BD, CD und DE. Ohne Beschränkung ist der Graph verbunden und hat bei D drei Nachbarn. Die protokollierten Zeilen N339 nennen nach der Folge die tatsächlich behaltenen Kanten unter der Sperre von N340, dann Komponentenzahl und Höchstgrad.

## N340 · Was kostet das erste Vorrecht?

Sobald ein Ende bereits zwei Zusagen hat, lehnen wir ab. Die Vergabe beider Enden ist atomar vorausgesetzt. Nur D kann drei Angebote bekommen. Die beiden zuerst gesehenen darunter gewinnen. Die drei möglichen Verlierer B, C und E sind in der Ankunftspermutation bezüglich ihrer Position an D austauschbar. Jeder verliert 40-mal. Ohne DE bleibt ein Viererring und E ist isoliert. Ohne BD oder CD bleibt ein Pfad. Damit bestätigt die Rechnung die 80 verbundenen und 40 getrennten Fälle aus N316. Eine erlaubte physikalische Reihenfolge für diese Vergabe folgt daraus nicht.

## N341 · Vermeidet eine Sammlung den Wettlauf?

Jeder Stamm speichert die Menge der ihm angebotenen Partner. Nach Abschluss erhält b bei a genau dann eine Zusage, wenn höchstens zwei Mitglieder dieser Menge eine mindestens so hohe Marke haben wie b. Beide Enden müssen zustimmen. Die Bevorzugung hoher Marken ist eine neue Annahme. Sie verwirft einen Gleichstand, der über Platz zwei hinausreicht, als Ganzes.

Die Vereinigung der Mengen ist assoziativ, kommutativ und idempotent. Das Programm prüft alle 32³ Tripel von Teilmengen der fünf Angebote, alle 120 Ankunftsfolgen, die 120 Permutationen der fünf positiven Angebote sowie 120 Umbenennungen. Bei D erhält E den Vorzug, während B und C gemeinsam leer ausgehen. Stets bleiben AB, AC und DE. Der Höchstgrad zwei ist gesichert, der Zusammenhang scheitert. Der Tausch B gegen C bleibt eine Symmetrie wie in N304.

## N342 · Wie viele Speicherzustände erfordert die genaue Liste?

Bei k bekannten möglichen Partnern und beliebigen bereits empfangenen Teilmengen verlangt eine exakte spätere Zugehörigkeitsabfrage 2^k unterscheidbare Zustände. Zwei verschiedene Teilmengen unterscheiden sich bei einer Anfrage aus der symmetrischen Differenz. Daher reichen und erfordern lokale Bitmasken hier 2, 2, 2, 3 und 1 Bit, zusammen zehn Bit für die getrennten Masken. Die zugehörigen Partneradressen müssen bereits verfügbar sein. Die Schranke gilt weder für einen zentral geteilten Speicher noch für eine reine Entscheidung ohne Anfragepflicht.

Bei direkter Auswertung beider Richtungen mit vollständigem Scan pro Angebot entstehen zusätzlich 2² + 2² + 2² + 3² + 1² = 22 Markenvergleiche einschliesslich der Selbstvergleiche des jeweiligen Angebots. Fünf beidseitige Entscheide setzen den Austausch dieser Antworten voraus. Das ist der Aufwand des angegebenen Verfahrens.

## N343 · Wann wird ein Doppelangebot erkannt?

Die Folge AB, AB, AC, BD, CD, DE liefert bei blosser Zählung mit Sperre AB, AB, CD, DE. Die Menge eliminiert den zweiten Empfang von AB auch dann, wenn die ganze Liste wiederholt wird. Dazu muss derselbe Schlüssel wiedererkannt werden. Die Erkennung schafft keine atomare Sperre für zwei getrennte Ausführer nach dem Lesen. N347 prüft diesen Unterschied.

## N344 · Darf man vor Abschluss ausgeben?

Ohne DE würden beide Seiten AB, AC, BD und CD bestätigen. Kommt DE noch an, entfallen BD und CD. Die Freigabe ist somit nicht monoton in der Eingabemenge. Eine unveränderliche Ausgabe von BD vor der Klärung von DE ist unsicher. Ein bekannter vollständiger Katalog, eine garantierte Frist oder eine zusätzliche Nachricht könnte den Eingang schliessen. Keine dieser Voraussetzungen entsteht durch Mengenvereinigung.

## N345 · Tragen die direkten Speicherorte ihre Rückwirkung?

Die fünf Stämme umfassen 495 Orte. Für jedes der fünf Angebote lesen m parallele Schreiborte W bei 4,8 die vier Ausgänge p,r,r,r beider Stämme. Bei 4,8 + τ liest je Stamm ein Sammler T sämtliche W der eigenen Angebote. Bei 4,8 + 2τ liest je bestätigtem Paar ein Ort O beide T. Es gilt τ = 1/256. Die Zeiten, Rollen, Elternlisten und Marken sind vorgegeben. Der Test bilanziert die Kosten dieser Struktur. Die freie Variation der Wirkung wird nicht als Auswahlalgorithmus benutzt.

Für alle Orte j mit nᵢⱼ strikt dazwischenliegenden Orten gilt c = (1,−9,16,−8,0,…) und

    Mⱼ = 137/2 + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²
    L = 280576/531,   wⱼ = Mⱼ/L,   ausser den vier fixen 1/8 je Stamm
    Sⱼ = 1024(wⱼ−1/8)² − wⱼ [19 + (1062/137)(Mⱼ−137/2)]/2
    ΔRᵢ = L wⱼ c(nᵢⱼ)(tⱼ−tᵢ),   ΔRⱼ = −ΔRᵢ   je Paar i ≺ j.

Mit dem Intervallkern der Vorserie prüfen wir alle Spalten einschliesslich der Rückwirkung auf frühere Orte. Die Beiträge heben sich in der Summe der R auf. Alle 295 alten Vergleichsreaktionen bleiben unverändert und alle 90 Zielreaktionen schliessen null ein, mit Betrag unter 10⁻¹³. Die Abschirmung prüft der Kern über die Zahl der Zwischenorte. Die Lastgrenze 25 000 ist ein Testwert für |R|.

| m | Orte | Gewichtsverstösse | Grösstes absolutes R, gerundet |
|---:|---:|---:|---:|
| 1 | 508 | 5 | 299 715,35 |
| 2 | 513 | 4 | 144 606,45 |
| 3 | 518 | 5 | 127 251,07 |
| 4 | 523 | 0 | 125 659,88 |

Die ersten drei Zeilen sind formale Diagnosen unzulässiger Spalten. Im vierten Fall wirken bei D zwölf Schreiborte auf jeden ℓ-Ort. Alle späteren Leser dieses Stamms sehen mindestens vier Zwischenorte von ℓ aus. Das vierte Modell scheitert an der Last. Der Ausschluss betrifft diese Termine und Belegungen.

## N346 · Kann ein gemeinsamer Puffer entlasten?

Explorativ nach N345 setzen wir pro Stamm vier Puffer P zwischen die bisherigen vier Ausgänge und die W. Jeder P erhält alle vier Ausgänge und die Zeit t(p)+hτ mit h von 1 bis 4 wie in N320. Alle W lesen jetzt die acht P der zwei Stämme. Die vier P schirmen frühere Orte gegenüber W und dessen Nachfolgern ab. Damit treffen ℓ nur die vier P als neue Beiträge. Für m von 1 bis 4 bestehen die Gewichts- und Lastprüfungen. Dieser Vergleich übernimmt das Zeitfenster der Vorserie.

Bei m = 1 ergeben sich 528 Orte, 136 zusätzliche Links, Gewichte von rund 0,008043 bis 0,380011 und S = −3 333,58898670. Die grösste Änderung einer bestehenden Reaktion beträgt +25 361,34611761 bei ℓ. Ihr Ausgangswert war negativ, daher liegt der Endwert bei +24 073,92279067. Eine eigene Schranke von 25 000 auf den Änderungsbetrag wäre verletzt. Der Gesamttest prüft den Endwert.

## N347 · Kann eine falsche Ausgabe exakt dieselbe Wirkung haben?

Ja. Ersetze den Ausgang AC durch einen zweiten, getrennten Ausgang AB mit identischer Zeit. Die drei Ausgaben lauten dann AB, AB und DE. Die Symmetrie B ↔ C des Vorbaus vor den Ausgaben macht die Spaltenbeiträge für AB und AC gleich. Die Ausgänge sind maximal und untereinander unvergleichbar. Deshalb bleiben alle Gewichte in Ausgabereihenfolge und die Gesamtwirkung **exakt** gleich. Beide Ordnungen sind verschieden, denn die Eingangspaare der Ausgänge haben unterschiedliche Vielfachheiten. Die Lastspitze bleibt bei m = 1 exakt gleich, weil ℓ abgeschirmt ist und sämtliche übrigen Rollen in beiden Fällen unter 24 000 bleiben.

Die lokalen Reaktionen verraten den Fehler. Ohne Fehler gilt R(T_B) = R(T_C). Jeder zusätzliche direkte Ausgang AB erhöht die Differenz um τ L w(AB), der Wegfall von AC nochmals um denselben Betrag. Bei m = 1 ergeben sich 0,2728300790 für einen zusätzlichen Ausgang und 0,5456601581 für den Tausch. Im ersten Fall wächst die Zahl der Orte auf 529. Der Tausch verändert auch Reaktionen an W und P. Als invariant auswertbarer Hinweis genügt der Betrag der Differenz. Dieser Test setzt Zugang zu den fertigen Reaktionen voraus und verhindert die Ausgabe nicht vorab.

## N348 · Welche Bilanz bleibt offen?

Für den gepufferten Normalfall zählen wir 80 Links zu P, 40m zu W, 10m zu T und sechs zu O. Bei m = 1 erhält jeder der zwanzig p/r-Ausgänge vier zusätzliche ganze Einheiten. Jede neue Kante trägt eine Einheit, nur W → T trägt vier. Die fünf W empfangen je acht und geben je acht ab. 40 Einheiten bleiben bei P, 34 bei T und sechs bei O. Der Tausch lässt diese Summen unverändert. Bei der Extraausgabe bleiben 32 bei T und acht bei O. Der Test prüft jeden Abgang auf Deckung. Die Einheiten sind ein gesonderter Modellvorrat, ohne Zuordnung zu Energie oder Staubmasse.

**Abbruch der autonomen Deutung.** Bereits die fünf Schreibvorgänge verbinden die Stämme einschliesslich der später abgelehnten Paare. Der Ausgabegraph misst somit eine andere Beziehung als die tatsächliche Vernetzung der Vorgeschichte. Selbst die erfolgreichen Pufferfälle setzen Adressierung, Zugriffsrecht, Präparation, Zeitfenster und Abschluss voraus. Markenspeicherung, Vergleichsschaltung, atomare Einmalausgabe, Rückstellung und Energiequelle sind physikalisch offen. P3 bleibt HOLD.

Die Zeilen model und buffer nennen m, Fall, Schreibzeit, Orte, zusätzliche Links, Zahl fehlerhafter Gewichte, Gewichtsgrenzen, Rolle und signierten Spitzenwert, Rolle und grösste signierte Änderung am Bestand nach Betrag, ΔS, S und den gemeinsamen Gewichts- und Lastentscheid. vector gruppiert die nullbasierten Ortsnummern nach Rolle, Gewicht, R und Änderung gegenüber dem Vorbau mit fünf Stämmen, für hinzugefügte Orte gegenüber null. Die Zahlen sind gerundet. Die Tests nutzen Interna mit nach aussen gerundeten Intervallen.
