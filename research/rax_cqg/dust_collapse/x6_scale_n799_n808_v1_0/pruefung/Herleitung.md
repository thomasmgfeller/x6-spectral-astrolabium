# Erzwingen die X6-Gleichungen eine Runde?

[Prüfplan](Pruefplan.md) · [Neun reproduzierte Vorarbeiten](Referenzen.md) · [Fachprüfung](Fachpruefung.md) · [Gegenrechnung](Kontrolle.md) · [Beschluss](N803.md)

## N799 · Welche Information setzt N616 voraus?

Die Frage betrifft Variante II bei vorgegebenem Λ = 0 und den gestützten Referenzstämmen mit r = 1,8. Die strikte Vergangenheit bestimmt bei gegebenen Eltern die stationäre Uhr eines neuen Kontakts. Ein Vorschlag bestimmt bereits, welche Eltern und wie viele neue Orte betrachtet werden. Für [N616–617](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md) sind zusätzlich erforderlich

1. Eine Versuchseinteilung, eine Quelle unabhängiger Zufallsziehungen und das Gesetz für die Teilmenge G der neun möglichen Paare. [N561–565](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/pruefung/Herleitung.md) belässt ausserhalb von drei Paaren die Referenz mit Einzelchance 1/3. Bei drei Paaren variieren die Bahnmassen (M,V,P,S) mit t in [0,2/7] als (t, 4/7−2t, 5/14+t, 1/14), innerhalb einer Bahn gleichverteilt. Bereits t und das Versuchsgesetz sind Vorgaben.
2. Je Seite drei bei null gestartete Zähler mit Zugriff auf das Minimum und alle Verwendungen im gemeinsamen Vorschlag. Beide Seiten müssen dasselbe Angebot prüfen. Es darf weder leer sein noch einen Zweig mehrfach oder oberhalb des bisherigen Minimums nutzen.
3. Beidseitige Zustimmung vor dem Anfügen aller vorgeschlagenen Kontakte. Bei Annahme bleiben sämtliche früheren Kontakte erhalten und die Zähler steigen um die neuen Inzidenzen. Bei Ablehnung bleibt alles unverändert. Es gibt weitere Versuche ohne Frist. Bei Gleichstand sind die Zweige wieder verfügbar, auch dasselbe Paar. Der Test endet bei sechs Zählern 37. Die Lastgrenze ist vorgegeben.

Selbst ein autonomer Prüfer für G würde Partnerwahl, Versuchstakt und Verteilung noch offenlassen. Die 512 Fälle pro Zustand prüfen den Entscheider unabhängig vom Gewicht eines Angebots.

## N800 · Was kostet die Überlappung?

Für k Kontakte im Angebot sei dᵢ dessen Grad am Zweig i und zᵢ dessen bisherige Nutzung. Jede Spalte X hat dieselben Schichten und dieselbe stationäre Zeit x★ ≈ 2,670704591. Die Kontakte sind unvergleichbar. Bei gehaltenen alten Uhren addieren sich die Spalten der ursprünglichen Wirkung S. Im mechanischen Potential V = −L² S/4096 ergibt dies ΔV = k v mit v ≈ −624,323531808. In dieser Komponente fehlt jede Paarwechselwirkung der neuen Spalten.

Für die gestützte Endlage sei F₀ der anfängliche Reaktionsvektor. Der Zuwachs bᵢ eines Zweigs belegt sechs alte Orte. Alle sechs Träger sind disjunkt, unter Zweigtausch gleich und haben je Summe null. Ein Kontakt an i,j fügt bᵢ+bⱼ hinzu. Für κ = 10⁶ setzt der mechanische Aufbau zusätzlich an

    F = F₀ + Σ zᵢ bᵢ ,    U* = ‖F‖²/(2κ) ,    W = V + U*
    α = v + F₀·(bᵢ+bⱼ)/κ ≈ −629,986692825
    β = ‖bᵢ‖²/κ ≈ 1,696125862 .

Bei Änderung B = Σ dᵢ bᵢ ist ΔU* = F·B/κ + ‖B‖²/(2κ). Der erste Term umfasst auch die alten Nutzungen. Weil Σdᵢ = 2k, folgt

    C = Σ [zᵢ dᵢ + dᵢ(dᵢ−1)/2]
    ΔW = k(α+β) + β C .

Die internen Kreuzbeiträge zählen jedes Paar von Inzidenzen am selben Zweig genau einmal. Diese Endlagengleichung gilt auch für ungleiche z bei unveränderter Geometrie, gleicher Stützung und linear additiven Reaktionen. Für zᵢ ≤ 37 und dᵢ ≤ 3 ist C ≤ 76k. Damit fällt W für jeden nichtleeren Zusatz, denn α+77β < −499. Überlastete Fortsetzungen sind rein formal. Der Spitzenbetrag beträgt bei 37 Nutzungen rund 24 689,41 und bei 38 rund 25 391,49. Geprüft wurden alle sechs Zweige von 0 bis 40 und die 81 Skalarprodukte der neun Kontaktzuwächse.

Der Kreuzterm stammt aus dem Aufwand des mechanischen Trägers. Auf der vorbereiteten zweiten Rampe mit Parameter h sind die versetzten Ruhelagen und ihre Gegenkräfte einzubeziehen. Bei j gemeinsamen Zweigen ergibt sich γ = jβ und W(h)−W(0) = (α+γ)h + βh². Die Steigung bleibt negativ. Der Schalter gewinnt die abgegebene Energie, T + W bleibt konstant. Bei Startenergie 1 reproduziert [dynamik.py](dynamik.py) für AA gefolgt von BB, AB oder AA die Endenergien T ≈ 1257,581134, 1255,885008 und 1254,188882. Auch die letzten beiden vorbereiteten Wege laufen durch. Rückwirkung und Arbeit sind im betreffenden Gerät bilanziert, dessen Reserven und Kopplungen die Wege vorgeben. Die Endlagensumme ist wegunabhängig. Für beliebige Bündel folgt daraus keine Bahn.

## N801 · Vollständiger Eingaberaum

Der Sollentscheid in [testfeld.py](testfeld.py) liest Zweige, Zähler und Stopp direkt. Jede zulässige Teilpaarung kann man zur Bestimmung erreichbarer Zähler in zulässige Einzelschritte zerlegen. Die übrigen benutzten Zweige bleiben bis zu ihrem Schritt minimal. Umgekehrt sind die Einzelschritte selbst erlaubte Angebote. Die Breitensuche ist deshalb vollständig. Beide Seiten haben dieselbe Summe, ihre Zähler differieren höchstens um eins. Für jedes m = min z von 0 bis 36 existieren 1 + 9 + 9 Zustände mit jeweils gleich vielen minimalen Zweigen links und rechts. Der gemeinsame Stopp ergibt 37·19+1 = 704. [kontrolle.py](kontrolle.py) konstruiert die offenen Teilmengen und Teilbijektionen direkt und verwendet die Normdifferenz.

| Disjunkte Kategorie in Prüfpriorität | Fälle |
|---|---:|
| Stopp, nur Tabellenabfrage | 512 |
| Aktiv, leer | 703 |
| Aktiv, Überlast | 20 165 |
| Lastverträglich, interne Wiederholung, evtl. weitere Fehler | 316 400 |
| Lastverträglich, keine interne Wiederholung, oberhalb Minimum | 19 116 |
| Freigabe nach N616 | 3 552 |
| Gesamt | 360 448 |

Es gibt 1 998 Einzel-, 1 332 Zweier- und 222 Dreierfreigaben. Die 356 896 übrigen Fälle enthalten die Stoppzeile. Insgesamt sind 704 Angebote leer und 20 676 überschreiten die Last. Die erste Diagnose mit Lastprüfung und fallender Energie lässt 339 068 durch, darunter 335 516 zusätzliche und keine fehlenden Freigaben. Kleinste Beispiele sind {AA, AB} am leeren Start und AA nach AA. Selbst der Wert von ΔW für AA nach AA und AA nach AA, BB, CC ist gleich, bei entgegengesetztem Soll.

Für die zweite Diagnose gilt

    C − 2mk = Σ [dᵢ(zᵢ−m) + binom(dᵢ,2)] ≥ 0 .

Gleichheit ist für nichtleere lastverträgliche Mengen genau dann erreicht, wenn jede Verwendung einfach und minimal ist. Der zusätzliche Vergleich gibt null Abweichungen. Er setzt den Sollwert voraus. Ein physikalischer Entscheid bleibt UNDEFINED. Die Fallzahlen sind keine Wahrscheinlichkeiten. Nach dem Beschluss prüfte [abgleich.py](abgleich.py) jede Tabellenzelle einzeln gegen die zweite Implementierung.

## N802 · Kann X6 die Auswahl rechtzeitig erzwingen?

Nach AA muss AB scheitern, nach CC gelingen. Die Identität auf den 64 strikten Vorfahren von AB erhält Ordnung, Uhren und Gewichte. Die beiden früheren X liegen ausserhalb dieser Vergangenheit. Die daraus intern berechneten Beiträge sind gleich. Es fehlt ein rechtzeitig transportiertes Materiedatum mit der fehlenden Unterscheidung. Die vollständigen Reaktionen unterscheiden sich innerhalb dieser Menge an den Indizes 78–83. Sie enthalten Nachfolgerbeiträge. Eine am alten Ort nachträglich auslesbare Kraft ist noch kein kausaler Signalweg. Die Lesertests und vorbereiteten Einzelmeldungen in N679–708 und N729 liefern keine laufend erneuerte gemeinsame Freigabe. Bei gleichen lokalen Eingaben kann auch ein stochastisches Gesetz nicht gleichzeitig sichere Ablehnung und sichere Annahme erzeugen.

Nach AA und BB ist {CC, AB} gesperrt. CC allein beendet die Runde, danach ist AB erlaubt. Im hypothetischen gemeinsamen Ende und beim seriellen Einfügen sind z = (2,1,1,1,2,1) und der gesamte zusätzliche Kreuzbeitrag 2β gleich. Der Bündeltest verlangt die Grenze zwischen Anfragen. Die gleiche Endlage belegt keinen gemeinsamen Übergang.

Unabhängig vom lokalen Argument erfüllen am Start alle 511 nichtleeren Mengen die geprüften stationären Kontakt-, Schutz-, Gewichts- und Lastbedingungen mit gehaltenen alten Uhren. N616 erlaubt 33. Unter den 84 Dreiermengen bleiben sechs. Auch {AA, AB, CC} hat eine statische Fortsetzung. Diese Bedingungen erzwingen somit auch kollektiv keine Paarung. Das schliesst andere denkbare kollektive Gesetze nicht aus.

## N803 · STOP

[Separater Beschluss](N803.md) nach Fachprüfung und zweiter exakter Zählung. Die konkrete energetische Sperre ist widerlegt. Eine vorhandene kausale Auswahl ist im festgelegten Bereich nicht begründet.

## N804 · NOT_RUN

Dynamische Unterdrückung gesperrt.

## N805 · NOT_RUN

Autonome Wiederfreigabe gesperrt.

## N806 · NOT_RUN

Robustheitsuntersuchung gesperrt.

## N807 · NOT_RUN

Endverteilungen ohne externen Filter gesperrt.

## N808 · Urteil

Die Rundenregel bleibt eine Zusatzannahme. Ihr algebraisches Kriterium erklärt, welche Information ein Entscheider bräuchte. Eine zeitgerechte Meldung, ein physikalischer Annahme- und Ablehnungsmechanismus und eine autonome Vorschlagsquelle sind offen. Die bedingten Vergleiche N783 und N793 bleiben gültig in ihrem Rahmen. N797 zeigt die Reproduzierbarkeit durch unabhängige vollständige Paarungen. Es gibt hier keine experimentelle Evidenz, keine unbedingte CSG-Deutung, keine neue Phase und keine Variante III. N773 STOP, N774–777 NOT_RUN und P3 HOLD bleiben verbindlich. Die gesonderte [Prüfung der Intervallzahlen](Artefakte.md) betrifft ausschliesslich die früheren Enddaten.
