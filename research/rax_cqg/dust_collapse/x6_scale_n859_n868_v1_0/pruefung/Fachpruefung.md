# N862 · Gegenprüfung von Referenz und Informationswegen

[Festlegung](Pruefplan.md) · [Rationale Referenz](referenz.py) · [Gleichungen](Algebra.md)

## Welcher Weg bleibt offen?

Ist W der einzige maximale Ort über allen drei U, erreicht jeder strikte Vorgänger von Z die W-Spalte nur über Intervalle mit mindestens vier Zwischenorten. Die am W-Ort wirksame Differenz zu Z hat Koeffizient −8. Die drei Differenzen zu U haben je Koeffizient +1. In der freien Gleichung für W steht das eigene Gewicht von W. Weder die abgeleiteten Gewichte der U noch deren Stützkräfte gehen direkt darin ein. Die U-Gewichte dürfen deshalb zwischen den Profilen verschieden sein. Ihre Rückwirkung auf Z verbleibt in Versuch C. Ein ideal festgehaltener U-Uhrwert ist hier eine wesentliche Voraussetzung.

Bei identischem Z-Verlauf und identischen U-Vorgaben sind die rechte Seite der W-Gleichung und beide Anfangsdaten identisch. Eindeutigkeit beweist die Gleichheit der ganzen W-Bahn im gemeinsamen Existenzbereich. Dies gilt bei jeder der vier Vorgaben und für jeden anderen hinreichend regulären gemeinsamen Verlauf, solange beide Systeme zulässig bleiben. Der Nullversuch allein würde eine versteckte Abhängigkeit der Verstärkung vom Profil nicht ausschliessen.

Für B sind die Testkurven von aussen aufgeprägt. Sie dürfen überall gleich angewendet werden und brauchen eine Steuerkraft. Ein Test nur mit der jeweils passenden Vorgabe könnte die Antwort einspeisen. Der freie Versuch C muss unabhängig davon mit gleicher Anfangsuhr und verschwindenden Anfangsgeschwindigkeiten gelingen. Die Strukturinformation steckt bereits in den Schichten und den daraus berechneten Gewichten. Sobald die gemeinsame Grundbewegung abgezogen wird, ist auch ein kleiner Profilunterschied sichtbar. Das ist eine bedingte Aussage bei vorhandener Referenz und Hilfszeit.

## Weshalb die Referenz genau sein muss

Schreibe ξ für die W-Änderung seit Start bei konstanter Z-Uhr. Die anfänglichen Differenzen zu U und Z sind 0,02 und 0,05. Die unbekannte gemeinsame Stammzeit T fällt heraus. Aus der W-Spalte folgt

    ξ″ = (68,4812 − 0,68 ξ − 5 ξ²)(0,34 + 5 ξ)
       = r₀ + r₁ ξ − 5,1 ξ² − 25 ξ³
    r₀ = 23,283608,   r₁ = 342,1748,   ξ(0) = ξ′(0) = 0.

Eine einzige Referenz ist damit für alle zugelassenen Eingaben verfügbar. Sie ist theoretisch berechenbar, ohne parallel jede Eingabe ein zweites Mal durchlaufen zu lassen. Für das Polynom

    P(λ) = (r₀/2)λ² + (r₀ r₁/24)λ⁴

liegen die Werte am Anfang und Ende des Messfensters gerundet bei 0,000291253 und 0,001167500. Schon die Grundbewegung ist damit deutlich grösser als die im Plan geforderte Mindestabweichung. Der Abzug des quadratischen Terms allein hätte am Ende einen ausgelassenen Term von rund 0,00000332.

## Restfehler ohne vorausgesetzte Bahndaten

Auf |ξ| ≤ 1/800 beträgt der Betrag des nichtlinearen Rests höchstens 6 ξ². Es gelten |ξ″−r₀| ≤ 343 |ξ| und |ξ″| < 24. Zweimalige Integration gibt |ξ| ≤ 12 λ², bis zum Fensterende also höchstens 0,0012. Ein erster Austritt aus dem genannten Bereich ist ausgeschlossen. Nochmalige Integration der ersten Schranke liefert |ξ−r₀λ²/2| ≤ 343 λ⁴. Somit

    |ξ″−P″| ≤ (342,1748·343 + 6·12²) λ⁴
    |ξ−P| ≤ (342,1748·343 + 6·12²) λ⁶/30 < 4·10⁻⁹.

Die rationale Rechnung [referenz.py](referenz.py) prüft die verwendeten Konstanten und liefert die Polynomkoeffizienten als Brüche.

## Ein hinreichendes Fehlerbudget

Der tatsächliche W-Ablesezeitpunkt λ muss im geplanten geschlossenen Fenster liegen. Die Uhr zur Auswertung der Referenz liefere eine Zeit τ mit |τ−λ| ≤ 3·10⁻⁷ in Hilfszeiteinheiten. Auf [0, 0,0100003] bleibt |P′| < 1/4. Nach dem Mittelwertsatz ist der zusätzliche Fehler höchstens 7,5·10⁻⁸.

| Beitrag | Obergrenze |
|---|---:|
| Rest des Referenzpolynoms | 4·10⁻⁹ |
| Zeitversatz zur Referenz | 7,5·10⁻⁸ |
| Numerische Auswertung und Subtraktion | 1·10⁻⁸ |
| Fehler der gemessenen W-Änderung insgesamt | 1·10⁻⁷ |
| Summe | 1,89·10⁻⁷ |

Die Summe bleibt unter dem geplanten Gesamtbudget 2·10⁻⁷. Für die letzte Einzelposition genügen je 5·10⁻⁸ für Start- und Endablesung. Der Plan verlangt für beide Klassen einen ungestörten Abstand zur Null von strikt mehr als 4·10⁻⁷. Damit bleibt jede Messung innerhalb des Budgets auf der richtigen Seite der neutralen Zone. Der Nullversuch bleibt darin. Die Zeitfehlerschranke bezieht sich auf den Versatz zwischen W-Ablesung und Referenzauswertung. Sie rechtfertigt keine Ablesung ausserhalb des Fensters. Für ein Messgerät wären Synchronisation, Speicherung und Ableseauflösung gesondert zu belegen.

## Prüfung der Hauptrechnung

In [kanal.py](kanal.py) ist die Differenz e der beiden W-Uhren eine eigene Koordinate, d die Z-Änderung gegenüber dem konstanten Start. Der Index 0 bezeichnet den Nullverlauf. Mit g = tW−tZ und f als halber Ableitung der W-Spalte nach tW gilt exakt

    f−f₀ = −5e + 8d
    mW−mW₀ = (f+f₀)e + 8(g+g₀)d
    e″ = −mW(f−f₀) − (mW−mW₀)f₀.

Damit ist die im Programm verwendete Differenzgleichung identisch mit der Subtraktion der Bewegungsgleichungen, obwohl ihre Intervallauswertung enger ausfallen kann. Für d identisch null und gemeinsamen Start folgt e identisch null aus Eindeutigkeit. Die Nullsetzung im Programm ist deshalb für genau diesen Fall zulässig.

Die erste grosse Box jedes Schritts wird durch eine strikte Austrittsschranke gerechtfertigt. Beide nachfolgenden Verfeinerungen verwenden dieselben Schrittanfangsdaten und schliessen jeweils den ganzen Schritt ein. Die Schritte 21 bis 40 mit Länge 1/4000 decken beide Randzeiten und das gesamte Fenster ab. Die nach aussen gerundeten Daten für C in [kanal.json](kanal.json) lassen mindestens 0,0011277324777 Abstand der Z-Änderung und 0,0000011647670 Abstand der W-Differenz von null. Alle vier Vorgaben liefern pro Vorgabe für alle drei Profile dieselben W-Einschlüsse. Den Gleichheitsbeweis liefert die entkoppelte W-Gleichung. Die Maskenkontrolle anhand der Anzahlen verschiedener Eltern pro Seite stimmt an allen 4 620 Positionen überein.
