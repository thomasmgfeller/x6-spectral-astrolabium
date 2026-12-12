# Etappe 2.10 · Welche Information erreicht die Uhr?

Untersucht wird das stationäre Modell N25/N26 der [Etappe 2.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7b37118bfbd1762ab8b4169906a9056cbf17e369/research/rax_cqg/dust_collapse/p3_entscheidung_v0_1). Die Auswertung bezieht sich auf die dort verankerten 32 Lösungszweige und die unten genannten endlichen Zusätze. Alle Zeiten, Gewichte und Fehlergrenzen sind Modellgrössen.

## 1. Gegenstand und Zulässigkeit

Wir schreiben tᵢ = yᵢ−y₀, t = t₂₁ und u = t₁₉. Dabei gilt t₁ = 1. Die Frage W lautet, ob t im geschlossenen Fenster liegt.

    L = (17t₃ + 15t₇)/32         U = (15t₃ + 17t₇)/32
    W = [L ≤ t ≤ U]            Δ = U−t

Auf den 32 fortgesetzten Zweigen sind t−L > |Δ| und Δ streng steigend in m ∈ [−4,4]. Nur der obere Rand ist kritisch. Für jeden endlichen Zusatz verwenden wir die direkte Fensterentscheidung aus den kontrollierten Feldwerten. Die weitergehenden Kriterien E und V werden nicht extrapoliert.

Die Anfrage besteht aus p, a und b. Mit G = 2ᵖ sind a und b die ganzzahligen Anzeigen an 21 und 19. Innerhalb jeder Erklärung gibt es einen Nullpunkt o und eine Rate g. Eine eventuelle gemeinsame Sollmeldung darf unter H1 beliebig falsch sein. Der Leser erhält weder die Stellung m noch den Fallnamen, die historischen Randdaten oder das wahre W der Anfrage. Die Vorhersagetabelle enthält die Menge der Modellmöglichkeiten mit ihren Urteilen. Wie in 2.9 verlangen die Marken und die Anzeigen zunächst

    |o| ≤ 2,   |o+g−G| ≤ 2,   |a−o−gt| ≤ 2,   |b−o−gu| ≤ 2.

Ein Herkunftsnachweis für eine Einschränkung auf eine Klasse C müsste eine vor der Störung festgelegte Grösse D und eine Annahmeregel A haben. Aus A(D) muss für jede zugelassene Realisierung einschliesslich ihrer Fehler die Zugehörigkeit zu C folgen. D muss ohne spätere Randlösung bestimmbar sein und im Modell rechtzeitig auf einem zulässigen Weg ankommen. Bei einer Intervention am isolierten Ausgang 2→3 dürfen D und sämtliche ausserhalb der Zukunft von 3 liegenden Messungen bei gleichen sonstigen Anfangsdaten und Störungen nicht davon abhängen. Soll eine Aussage für mehrere Klassen gelten, genügt auch Übereinstimmung von W für alle mit dem Eingang verträglichen Erklärungen, sofern die Gesamtabdeckung und die Eichung belegt sind. Ohne diese Belege bleibt die operative Ausgabe offen.

## 2. Warum die Herkunft aus den festen Daten nicht folgt

Die 32 historischen Paare aus 2.5 enthalten jeweils zwei entgegengesetzte W mit genau denselben lokalen Zeiten und Gewichten in der Vergangenheit von 21 einschliesslich 21. Die Gleichheit beruht auf denselben fixierten Unbekannten der Ankerlösung. Eine blosse Überlappung von Fehlerintervallen würde nicht ausreichen. Die beiden veränderten Lösungen lassen alle Indizes über {0,1,2,15,16,17,19,20,21,22} ausserhalb ihrer freien Spalten. Die Konstruktion mit geteiltem Anker ist im Vorarchiv bewiesen. Das neue Programm prüft die Spalten, Zentren, Fensterurteile und den Bezug zum Hintergrund.

Je Hintergrund stimmen ausserdem die festen Zeiten und Gewichte von 0, 1 und 2 sowie die zugrunde liegende positive Ordnung mit dem zugehörigen Zweig aus 2.9 überein. Jede ausschliesslich aus diesen festen Daten gebildete Regel, die diesen Zweig zulässt, lässt daher auch das historische Gegenpaar zu. Eine spezifische Vorfestlegung der Randsteuerung inklusive Kopplung und Auswahl der Lösungskomponente könnte die zulässige Menge begrenzen. Ein unabhängiger Nachweis einer solchen Vorbereitung am Leser liegt nicht vor. Der Dateiname oder die Wahl des Lösers kann ihn nicht liefern.

Die ursprünglichen unmittelbaren Kanten mit zwei positiven Enden tragen die Abschnitte 0→1, 1→2, 16→19 und 19→21. Von 2 führt nur 2→15→16→19→21 zu 21. Das Gewicht von 15 ist null. Auch jeder Weg ab 1 führt über einen Nullknoten. Nach Einschränkung der transitiven Ordnung auf positive Ereignisse entsteht die unmittelbare Relation 2→16. Sie gehört nicht zu den ursprünglichen Übertragungen. Der stationäre Koeffizient K₂,₁₆ = −9 liefert kein Nachrichtenprotokoll. Die Zeitschranken der vier vorhandenen Abschnitte übersteigen die angenommene Kopierdauer 1/1024 auf sämtlichen 32 Zweigen. Aus diesen Reserven folgen weder synchronisierte Uhren noch eine Energiebilanz.

Die Ereignisse 16, 19 und 21 sind zu 3 unvergleichbar. Unter einer eindeutigen retardierten Entwicklung mit unveränderten übrigen Eingaben und Störungen ändert ein isolierter Eingriff am Ausgang 2→3 keine der drei lokalen Grössen. Dies folgt durch Induktion über eine lineare Erweiterung der Ordnung. Die Veränderlichkeit entlang stationär neu gelöster Randprobleme ist daher kein kausaler Übertragungsnachweis für diesen Eingriff. Weder eine direkte Zustellung 2→16 noch ein Register an 15 wurde hinzugefügt.

## 3. Lokaler Vergleich ohne vorgegebene Nullmarke

Zwei verschiedene geordnete Werte haben unter der gemeinsamen positiv-affinen Gruppe nur ihren Ordnungstyp. Je zwei solche Paare lassen sich durch genau eine positiv-affine Abbildung verbinden. Bei drei Werten ist

    R = (t₂₁−t₁₉)/(t₂₁−t₁₆)

unter einer gemeinsamen Skala invariant. Unabhängige Nullpunkte oder Raten der drei Geräte würden diesen Schluss aufheben. Werden die drei Zeiten und die Gewichte w₁₆, w₁₉, w₂₁ versuchsweise als gleichartig kalibrierte stationäre Daten betrachtet, ergibt sich eine rein mathematische Trennprüfung.

Im Parameter s = 16m/65 liefern die ganzzahligen Polynome P aus 2.9 eine einheitliche Restschranke r. Für die Ableitung des Restes gilt 200r nach der dortigen komplexen Einschliessung. Für jede Koordinate wird die Ableitung durch P₁ ± (Σⱼ≥₂ j|Pⱼ| + 200r) eingeschlossen. Das Vorzeichen von R′ wird über den Zähler (t′−u′)(t−t₁₆)−(t−u)(t′−t′₁₆) geprüft. Der Nenner ist positiv. Für alle vier Koordinaten und alle Zweige ist die Orientierung strikt. Das Bild eines Teilintervalls liegt somit koordinatenweise zwischen den eingeschlossenen Endwerten.

Für je 11 der 32 historischen Anker liegt der jeweilige Einzelwert strikt zwischen den Endwerten eines Zweiges. Ein übereinstimmender Wert existiert nach dem Zwischenwertsatz. Die übrigen 21 Anker sind im jeweiligen Einzeltest getrennt. Bei gemeinsamen Koordinaten muss dieselbe Stellung alle Werte erklären. Für jeden Anker und jeden Zweig wird das Parameterintervall halbiert, bis auf jedem Teilstück mindestens eine Koordinate sicher getrennt ist. Das Minimum über diese Teilstücke der jeweils grössten gesicherten Lücke ist eine untere Schranke des Abstandes in der Maximumsnorm. Die Norm verwendet die angegebenen Modellzahlen ohne Umgewichtung. Die 1’024 Kombinationen sind für (R,w₁₆,w₁₉,w₂₁) mit Abstand über 8,4·10⁻¹³ getrennt.

**Erkundung nach der Hauptauswertung.** Die Wiederholung mit allein (w₁₉,w₂₁) liefert in allen 1’024 Kombinationen mehr als 7·10⁻¹³ Abstand. Ein symmetrischer zusätzlicher Fehler von höchstens 3,5·10⁻¹³ pro Koordinate und Seite würde für diese Trennung ausreichen. Das ist eine hinreichende Modellgrenze. Ob solche Gewichte überhaupt lokal auslesbar, vorher festgelegt und so genau erfassbar sind, bleibt offen. Die Prüfung bezieht sich nur auf historische Anker gegen die stetigen Zweige. Die beiden W innerhalb jedes historischen Paares teilen auch diese Gewichte. Keine der Zusatzgrössen wird in den Leser eingespeist.

## 4. Erweiterung und Sicherung der Feldwerte

Die 416 archivierten Stellungen von 2.9 liegen bereits auf den 32 Zweigen. Hinzu kommen nacheinander 64 historische Gegenbeispiele, 314 weitere Hauptzustände aus 2.8 und die 1’894 geprüften Hauptzeilen aus 2.5. Die 186 Zeilen ohne verwendbare Feldbox bleiben unentschieden. Die erweiterten Randannahmen der Teilserien dienen als Alternativen bei unbekannter Herkunft. Keine Aussage verlangt, dass alle Teilserien genau dieselben Randvorschriften erfüllen. Die Rechnung verwendet ein gemeinsames hypothetisches Messverfahren auf ihren Feldzeiten. Sie spielt die unterschiedlichen Gerätefehler der Vorversuche nicht erneut als Messereignisse ab.

Für 2.8 ist |10²⁴ tᵢ−Tᵢ| < 1 für den gespeicherten ganzzahligen Wert Tᵢ geprüft. Für 2.5 werden die Eingabe- und Feldprüfsummen einzeln verglichen. Wo nötig werden die Felder mit engeren Grenzen ausgewertet. Die 388 betroffenen Zeilen haben geerbte Parameterintervalle. Wir ziehen zunächst die Parametergrenzen aus der ursprünglichen gemeinsamen Lösung und dann die Grenzen der neu gelösten Gleichungen zusammen.

Für einen archivierten Mittelpunkt y, eine eingeschlossene Lösung y+d mit |dᵢ| ≤ hᵢ, freie Spalten X, Parameter P und Zeilen F verwenden wir die ursprünglichen quadratischen Kantengleichungen. Für jede rationale Matrix M und r = max hᵢ folgt aus F(y+d) = 0 die Komponentenabschätzung

    |d_X| ≤ |M F(y)| + |I−M F′_X(y)| h_X + |M F′_P(y)| h_P
                       + |M| 1 · 100 Σ |Kᵢⱼ| r².

Beträge von Matrizen sind komponentenweise gemeint. Die quadratischen Reste enthalten je Kante höchstens |K|·(2r)² oder |K|·2r². Die verwendete grössere Schranke ist damit zulässig. M wird dezimal vorgeschlagen und als rationale Matrix mit Nenner 10⁸⁰ eingesetzt. Ihre Invertierbarkeit wird für diese Ungleichung nicht benötigt. Dreimaliges Schneiden mit der alten Box und Aufrunden der neuen Radien auf 10⁻⁷⁰ verengt eine schon vorhandene Lösung. Es findet keine neue Zweigauswahl statt. Die ursprünglichen Lösungen und die verwendeten Spalten sind im Vorarchiv fixiert. Die Gleichungen der ersten Reduktion lassen die Gewichtszeilen 16, 19 und 21 weg und halten die gemeinsamen Uhren des Ankers fest.

Die Auswertung entfernt nur identische Tupel aus Urteil und beiden abgeschlossenen Zeitintervallen. Von 2’272 Zusatzzeilen bleiben 1’536 unterschiedliche Tupel. Gleiche Zeitdaten mit entgegengesetztem W werden ausdrücklich behalten.

## 5. Ganze Anzeigen und zweite Zählung

Ein fester Zustand mit t > u > 1 lässt genau folgende Eingaben zu. Die Projektion des Nullpunktes und der Rate ist im Vorarchiv hergeleitet.

    (G−4)t ≤ a ≤ (G+4)t
    b ∈ [(G−4)u,(G+4)u]
        ∩ [au/t ± 4]
        ∩ [G+(a−G)(u−1)/(t−1) ± 4]

Die Schreibweise [x ± e] bezeichnet das geschlossene Intervall [x−e,x+e]. Für jedes a werden die Unter- und Obergrenzen über die ganze Zeitbox nach innen und nach aussen bestimmt. Alle ganzzahligen Enden stimmen nach der Nachschärfung überein. Für jedes a und jedes Vorzeichen werden überlappende oder benachbarte Läufe vereinigt. Nur an Stellen mit einem Zusatz ist die bisherige Zählung zu ändern. Bezeichnen A und B die Mengen mit möglichem Minus bzw. Plus, beträgt die Zahl der mehrdeutigen Eingaben |A|+|B|−|A∪B|. Als verloren zählen ausschliesslich zuvor eindeutige Eingaben, für die ein gegenteiliges W hinzukommt.

Der zweite Weg setzt δ = g−G. Alle Nullpunktintervalle mit Zentren zᵢ−Gtᵢ−δtᵢ und Radien eᵢ haben genau dann einen gemeinsamen Punkt, wenn sich alle Paare schneiden. Für jedes Paar ergibt sich eine einzelne Intervallbedingung an δ. Die Marken haben Radius 2. Die beiden übrigen Radien werden am Mittelpunkt der Zeitbox um (G+4) mal den maximalen Zeitfehler verkleinert bzw. vergrössert. Geprüft werden beide Enden jeder nichtleeren Zeile und beide direkten Nachbarn ausserhalb. Bei einer leeren Zeile prüft der Algorithmus die ganze mögliche b-Spanne. Die Projektion des konvexen Eichpolygons ist ein Intervall. Die Endtests reichen daher aus. Der alternative Zähler verwendet explizite Mengen von ganzen b-Werten. Für die historischen Zeugen wird zusätzlich der Schnitt der Randgeraden kontrolliert.

Die Summen zählen Tripel (p,a,b). Über alle vier Raten steigen die erreichbaren Eingaben von 469’205’356 auf 470’639’713 und die mehrdeutigen von 39’883 auf 203’287. Von den vorher eindeutigen Eingaben verlieren 10’524 ihre Eindeutigkeit. Dies sind keine Häufigkeiten einer Wahrscheinlichkeitsverteilung. Die 13 scheinbaren historischen Treffer aus 2.9 waren bedingte Einzelurteile bei fälschlich vorausgesetzter Klassenzugehörigkeit. Das erweiterte Modell hält alle 128 historischen Anfragen offen.

## 6. Festes Gegenpaar und zwei unabhängige Fehlerarten

Zuerst werden die beiden Zeugen von 2.9 für N25_heavy_24 mit m = −2 und m = −5009/2500 reproduziert. Bei p = 37 ist (715096179272, 664843535022) die gerundete Anfrage der ersten Stellung. Die zweite kann sie mit o = 1 und g−G = 1/4 ebenfalls erzeugen. Das andere Paar (715096179272, 664843535020) ist bei o = 0 und g = G für beide möglich. W ist entgegengesetzt. Beide sind Existenzbeispiele, die minimierende gemeinsame Anzeige kann davon abweichen.

Jetzt erhalten beide Anzeigen eine veränderliche Toleranz ε. Bei festem Nullpunkt und |g−G| ≤ r ist der nötige Radius für einen Zustand gleich

    max(0, |a−Gt|−rt, |b−Gu|−ru, |ua−tb|/(t+u)).

Beim ursprünglichen Markenmodell bleiben beide Markentoleranzen 2. In der Reihenfolge der zulässigen Projektionen lautet der kleinste Radius

    max(0, |a−Gt|−2(2t−1), |b−Gu|−2(2u−1),
        (|ua−tb|−2(t−u))/(t+u),
        (|(u−1)(a−G)−(t−1)(b−G)|−2(t−u))/(t+u−2)).

Zum Beweis schreibe o und o+g−G als unabhängige Markenfehler im Intervall [−2,2]. Die Verschiebungen von (Gt,Gu) sind Linearkombinationen der Vektoren (1−t,1−u) und (t,u) mit diesen Fehlern. Die Ablesetoleranz addiert ein achsenparalleles Quadrat. Die Kanten der entstehenden konvexen Figur sind parallel zu den Erzeugern. Die Projektionen auf die beiden Koordinatenachsen und auf die Normalen der beiden Erzeuger geben genau die vier Bedingungen. Bei fester Nullmarke bleibt nur der Erzeuger (t,u). Die Formeln gelten durch Abschluss auch für verschwindende Fehler.

Für jede gemeinsame ganze Anzeige wird das Maximum der Kosten beider Erklärungen genommen, danach das Minimum über die Gitterpunkte. Den beiden Erklärungen dürfen innerhalb desselben Modells verschiedene unbekannte Eichparameter zugrunde liegen. Für ε ≤ 2 und die Marken ist |g−G| ≤ 4 und |o| ≤ 2. Damit genügt die Suche im Schnitt der Koordinatenintervalle [(G−4)tᵢ−4,(G+4)tᵢ+4] beider Zustände, mit der entsprechenden Schranke r bei festem Nullpunkt. Die Suche am Mittelpunkt der Zeitboxen findet in jedem Fall ein Minimum unter zwei. Die Verschiebung der minimal nötigen Ablesetoleranz durch die Zeitfehler ist höchstens (G+4) mal der maximale Zeitfehler. Dies folgt schon für jeden festen Satz von Eichparametern und bleibt unter Maximum und Minimum erhalten. Die gespeicherten Schranken haben weniger als 6·10⁻¹³ Takte Abstand. Eine zweite Rechnung schneidet die δ-Intervalle am gefundenen Minimum und knapp darunter. Als absolute Untergrenze gilt null. Bei exakter Skala kontrolliert die Rundung der beiden Koordinatenmittelpunkte das Minimum nochmals.

Bei p = 37 liegt die Schwelle mit exakter Skala bei rund 1,933111 Takten, mit festem Nullpunkt und r = 1/4 bei 0,723768 und mit beiden fehlertoleranten Marken bei 0,514659. Die Werte beziehen sich auf dieses feste Gegenpaar. Bei genau einem halben Takt ist es bei p = 37 in allen sieben untersuchten Varianten getrennt.

## 7. Warum die stetigen Zweige dennoch mehrdeutig bleiben

Die folgende Zählung gilt für die ursprünglichen 32 stetigen Zweige bei exakter Skala. Sie bezieht die endlichen Zusatzfälle nicht ein. Auf einem Zweig bezeichnet m* die eindeutige Null von Δ. Sind dieselben ganzen Anzeigen bei m₋ < m* und m₊ ≥ m* möglich, liegen die Werte Gt(m*) und Gu(m*) wegen strenger Monotonie ebenfalls in den beiden Toleranzintervallen. Damit müssen die gemeinsamen Gitterpunkte im geschlossenen Quadrat um diesen Übergang liegen.

Für ε = 1/2, 1, 3/2 und 2 schliesst die Intervallprüfung in allen 512 Fällen Gitterpunkte direkt auf dem Rand dieses Quadrats aus. Umgekehrt ist deshalb jedes enthaltene ganze Paar auch auf beiden Seiten möglich. Beide Seiten werden an zwei zertifizierten Parameterwerten kontrolliert. Die getrennten Zeitbereiche der Zweige aus 2.9 verhindern Doppelzählung zwischen Hintergründen. Bei jeder Rate gibt es folglich 32·(2ε)² gemeinsame Paare, also 32, 128, 288 oder 512. Insbesondere lässt gewöhnliches Runden auf ganze Takte bei jeder untersuchten Rate eine Mehrdeutigkeit auf jedem Zweig zu. Über beliebige andere Raten oder unendlich genaue reelle Messungen wird damit nichts behauptet.

Grenzen.json enthält zusätzlich die Breite im Stellparameter m, in der mindestens eine mehrdeutige Anzeige möglich ist. Für 2ε ≥ 1 überdecken benachbarte Gitterintervalle lückenlos die Strecke zwischen den äussersten Enden. Die Urbilder beider Koordinaten sind Intervalle. Ihre Schnittgrenzen folgen aus zertifizierter Bisektion mit gerichteter Rundung, begrenzt durch [−4,4]. Die möglichen Anzeigen werden mit «mindestens eine» quantifiziert. Eine konkret gerundete Anfrage innerhalb der Zone kann trotzdem eindeutig sein.

## 8. Test und Geltungsgrenzen

Der Leser läuft in einem eigenen Python-Prozess mit den beiden Leserprogrammen, den anonymisierten Zusatzboxen samt Fensterklassifikation und dem Modell der stetigen Zweige. Erst nach der Ausgabe werden die Referenzen mit den Vorhersagen verglichen. Der Versuch kontrolliert die Schnittstelle. Er ist keine statistisch unabhängige Stichprobe aus einer unbekannten Grundgesamtheit. Beide Rechenwege verwenden gemeinsame Ausgangsdaten und teilweise denselben Code.

Je Rate gibt es 672 übernommene und 256 neu festgelegte Anfragen aus den 32 Zweigen. Hinzu kommen 32 historische Gegenpaaranzeigen. Unter den 928 regulären Abfragen pro Rate liefert der erweiterte Leser 515, 913, 921 bzw. 927 eindeutige Urteile, alle mit der Referenz vereinbar. Bei p = 37 waren sämtliche 256 neuen Eingaben eindeutig. Die einzige offene reguläre Anfrage gehört zu N25_heavy_24 bei m = −2. Ein leeres oder widersprüchliches Ergebnis bleibt offen. Ohne belegte Abdeckung und Eichung bleibt jede der 3’840 operativen Ausgaben offen.

Für die physikalische Prüfung fehlen weiterhin die vier eigenständigen Nachweise zur Gravitationsmasse, den Materialmarken, dem bilanzierten Fluss und der geeichten Fläche auf derselben gekoppelten Historie. P3 bleibt HOLD. Die acht Pilotradien und 60 Prüfpunkte sind NOT_RUN.
