# N218 · Gegenrechnung mit imaginären Schritten

[Prüfprogramm](test.py) · [Protokoll](Lauf.txt) · [Daten und Zeitnachweis N208](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/174cbc4f778a271a8b4e6ac5151300bef58f7555/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/pruefung/kontrolle)

Die getrennte interne Prüfung verwendet dieselbe Wirkung, die bekannten Eingaben und die vorgeschlagenen Versuchsanordnungen. Sie liest weder die Programme noch die Ergebnisdateien der übrigen Rechnungen ein. Die Auswahl der Versuche war bekannt. Es liegt keine externe Replikation vor.

## Methode

Der Prüfer baut die 77 Orte aus der direkten Adjazenz auf und berechnet die strikte Ordnung R durch den Warshall-Algorithmus. Das gewöhnliche Matrixquadrat (R²)ᵢⱼ zählt Zwischenorte. Für freie Gewichte gilt Mⱼ = 137/2 + Σᵢ c((R²)ᵢⱼ)(tⱼ−tᵢ)², summiert über strikte Vorgänger. Das normierte Gewicht muss 0 < 1062 Mⱼ < 4096·137 erfüllen. Für die vier festen Stammgewichte wird nur der zeitabhängige Teil ab dem fünften Summanden benötigt, wie in N208.

Die normierte reduzierte Wirkung A = −Σ Mⱼ²/4 ist auf fester Ordnung in jeder einzelnen Zeit höchstens quartisch. Schreibe P(b) für ihren Wert bei Verschiebung dieser Koordinate um i b. Dann gilt

    Im P(b) = b A′ − b³ A‴/6
    A′ = [8 Im P(1) − Im P(2)] / 6.

Real- und Imaginärteile werden als skalierte ganze Zahlen verrechnet. Der imaginäre Schritt ist eine Polynomauswertung. Er ändert die Ordnung nicht und ist keine physikalische Variation. Im Protokoll stehen Ort, M und normierte Reaktion, je ein Vertreter pro symmetrischer Klasse. Die Summe der Reaktionen wird am Gitterpunkt mit allen Orten exakt kontrolliert.

## Reichweite und Gegenproben

Pro Paar werden alle 512 Teilmengen seiner neun Orte e, f, g (je zweimal), h, k und ℓ auf Abschluss nach unten getestet. Bei jeder nichtleeren Kombination der drei Paarideale ergänzt der Prüfer die 19 gemeinsamen Vorfahren. Dies erfasst die 6858 geprüften Anschlüsse ohne fremde Nebenzweige. Bei Zeit 16 sind 5255 zulässig, davon 5234 ohne Zusatz an den übrigen 59 alten Orten. Nur 64 Ideale haben an allen sechs e einen strikt positiven Koeffizienten. Diese reine Strukturaussage prüft weder die Grösse der Last noch die übrigen Nullbedingungen.

Bei gleichartigen Anschlüssen an alle drei h mit Zeit des neuen Orts 13,5 ist M ≈ 68,2057 positiv. Der Beitrag an e ist −272,8229. Bis h reicht also ein Beitrag, doch gerade hier hat er das falsche Vorzeichen für den fehlenden Seitenbeitrag. Ab k verschwindet er. Die Zahlen der Stufen e bis h beziehen sich auf Zeit 13,5, jene für k und ℓ auf Zeit 16.

**Ein stärkerer Ausschluss am unveränderten Stand 87.** Fixiere eine Zieluhr g. Es gebe mindestens einen neuen Ort über diesem g. Jeder solche neue Ort folge auch dem zu diesem g gehörenden ℓ. Ein minimaler unter diesen neuen Nachfolgern enthält ab g genau die drei alten Zwischenorte h, k, ℓ. Seine Zusatzreaktion an g ist strikt negativ, denn c(3) = −8, die Zeitdifferenz ist positiv und M > 0. Alle anderen neuen Nachfolger tragen dort null oder ebenfalls negativ bei. Die alten Terme bleiben bei maximalen Geburten und festen alten Daten gleich. Folglich kann keine solche endliche Fortsetzung die Null an diesem g bewahren. Das Argument benötigt keine gleichzeitige Bestätigung aller Paare.

Das Programm testet eine gemeinsame Meldung über allen drei ℓ bei 15,6 und findet je g rund −404,363. Schon der nächste Versuch direkt darüber bei 15,7 ist wegen M ≈ −71,400 unzulässig. Bei drei getrennten Meldungen und je einem Nachfolger zu denselben Zeiten ist die Sammelmeldung über diesen Nachfolgern bei 15,8 zulässig. Die g tragen nun je rund −1066,915. In beiden Fällen bleiben die alten e und f gleich.

## Zwei Grenzen des Ausschlusses

Bei **neuer Planung ab 78** darf die Zeitwahl für die noch nicht geborenen Orte von der N208-Wahl abweichen. Der Prüfer findet zwei Wege mit 18 Zielnullen und unveränderten übrigen 59 Reaktionen.

- 88 Orte. Ein gemeinsames q über allen drei ℓ mit M_q = 1 wird vorab mitgerechnet. Die g waren vor q anders belastet. Ein zuvor ausgeglichener Stand 87 wird hier nicht fortgesetzt. Das p liegt ausserhalb der Vergangenheit von q.
- 100 Orte. Ab jedem h entstehen zwei parallele Folgen k, ℓ. Ein q führt beide ℓ zusammen, ein r folgt diesem q. Die relativen Zeiten ab 13 sind 1,7 und 1,8. Ein s folgt allen drei r und p bei 5,5. Ab jedem g liegen vor dem zugehörigen q bereits fünf Zwischenorte. Keine der späteren Meldungen trifft eine der 18 Zielzeiten. Alle 23 neuen Orte gegenüber 77 tragen eine Last, an s rund −15342,120. Der Prüfer rechnet alle 100 Reaktionen nach.

Die Zertifikate betreffen vorbereitete Ordnungen. Sie belegen keine autonome Bereitstellung, keine Erkennung ausgebliebener Geburten und keine dynamische Stabilität.

## Existenzprüfung beider neuen Lösungen

Das Gitter hat Schrittweite 10⁻⁴⁰. Die alten g-Zeiten liegen durch Bisektion der Reaktion an e zwischen zwei benachbarten Gitterpunkten, die Eindeutigkeit im Ausgangsintervall folgt aus N208. Für die unveränderte Referenz übernimmt der Prüfer die dort zertifizierten Zeitmitten von k, ℓ, p mit Kürzung auf das Gitter und einem gesamten Fehler unter 2·10⁻³³. Die beiden neuen Lösungen werden unabhängig gesucht.

Die relativen Zeiten der k, ℓ und gegebenenfalls q lösen die Gleichungen für f, g und gegebenenfalls M_q − 1. Sechs gerundete Newton-Schritte liefern Kandidaten. Dann wird die Zeit von p aus der Reaktion an e durch Halbierung gesucht. Die Zeilen „Gitter“ nennen die Mittelpunkte in Einheiten 10⁻⁴⁰ ab 13 in der Reihenfolge k, ℓ, gegebenenfalls q, p. Zur Zertifizierung wird die vollständige Gleichungsmenge F einschliesslich e verwendet. Jede Gleichung ist in jeder Verschiebung höchstens kubisch. Die Jacobi-Matrix am Gitterzentrum wird über die Werte zu −2, −1, 1, 2 mit Faktoren (1, −8, 8, −1)/12 exakt bestimmt. Die maximale Zeilensumme ‖C‖∞ der inversen Matrix C ist kleiner als eins.

Im Würfel um das Zentrum a mit Radius ρ = 10⁻²⁴, einschliesslich der alten Zeitfehler, sind die vergleichbaren Abstände strikt zwischen 0 und 21. Bei höchstens 100 Orten und |c| ≤ 16 sind |M| < 10⁶, |∂M| < 70000 und |∂²M| < 4000 für jede einzelne Koordinate. Für A folgen daraus je Eintrag |∂²A| < 10¹² und |∂³A| < 10¹¹. Die Zeitgruppen sind disjunkt. Die Änderung einer Gleichung durch die alten Zeitunsicherheiten ist höchstens 10¹⁴·10⁻⁴⁰, die Änderung einer Zeile der Jacobi-Matrix in Summennorm höchstens 10¹⁵ρ. Der Prüfer sichert damit für jede zulässige alte Wurzel

    ‖C F(a)‖∞ < ρ/10
    ‖I − C F′(x)‖∞ < 1/10.

Somit bildet x ↦ x − C F(x) den Würfel kontrahierend in sich ab. Die eindeutige Nullstelle im Würfel liefert durch Symmetrie die 18 Zielnullen. Die übrigen 59 Orte kommen in keinem neuen Term mit nichtverschwindendem Koeffizienten vor. Der maximale Fehler in M ist höchstens 7·10⁶ρ. Für die konkrete Zulässigkeit wird daher zusätzlich der grössere Sicherheitsabstand 10⁻¹⁵ verlangt. Reaktionsfehler durch den Würfel bleiben unter 10⁻¹⁰. Gerundete Protokollzahlen dienen der Übersicht.
