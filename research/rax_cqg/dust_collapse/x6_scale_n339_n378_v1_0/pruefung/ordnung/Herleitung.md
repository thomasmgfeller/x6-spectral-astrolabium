# N349–358 · Kann ein einziger Tausch das Netz trennen?

[Plan](Plan.md) · [Programm](test.py) · [Rohzahlen](Lauf.txt)

Referenz ist die direkte Kontaktwahl aus N304 und N316, Variante II bei gesetztem Λ = 0. Das Experiment betrifft nur die logische Vergabe. Die neue partielle Ordnung ist eine Diagnose der nötigen Zusatzinformation. Sie ist keine aus der X6-Wirkung abgeleitete Geometrie.

## N349 · Wo liegt die Konkurrenz?

Fünf Eingänge A,B,C,D,E tragen die Marken (0,1,1,2,3). Verglichen werden verschiedene Eingänge. Bei Markendifferenz eins ist das Angebot positiv. Die fünf positiven Angebote sind AB, AC, x = BD, y = CD und z = DE. Nur D hat drei Interessenten. Die N316-Sperre akzeptiert das Angebot genau dann, wenn beide Seiten weniger als zwei Zusagen haben. Jede Paarprüfung erfolgt einmal, als unteilbare Operation. Die fünf negativen Vergleiche entfallen in der folgenden Ereignisordnung. Ihre Zeitkosten werden nicht modelliert.

AB und AC sind stets möglich. D weist genau den letzten der drei Bewerber ab. Verliert z, entsteht ein Viererring mit isoliertem E. Sonst liegen alle fünf Eingänge auf einem Pfad. Damit genügt es, den Verlierer zu bestimmen. Zahlen in den Protokollen bezeichnen A bis E mit 0 bis 4 und AB, AC, x, y, z mit 5 bis 9. Sie sind keine Prioritäten.

## N350 · Ergibt eine andere Rechnung die 80 von 120 aus N316?

Im Ankunftsverfahren kommt das Angebot eines Paares beim Eintreffen des späteren Partners an die Reihe. Gleichstände entscheidet die frühere Ankunft des anderen Partners. Für festes D wächst der Sortierschlüssel (spätere, frühere Ankunft) strikt mit der Ankunftsposition seines Partners. Satz für diese Regel: Der letzte unter B, C und E verliert, unabhängig von D. Jeder der drei liegt in 5!/3 = 40 Folgen zuletzt. Somit sind 80 Folgen verbunden und 40 getrennt.

Der Prüfer sortiert die Kanten nach diesen Schlüsseln und vergleicht die tatsächliche Sperre und den Zusammenhang in allen 120 Folgen mit der Formel. Alle stimmen überein. Die 120 Ankunftslisten enthalten bereits eine Priorität. Ob diese Reihenfolge eine physikalische Zeitfolge ist, bleibt offen.

## N351 · Was passiert bei festgehaltener Kausalordnung?

Neue Modellannahme: Jedes der fünf Angebote ist ein eigenes Ereignis, das seine beiden Eingänge voraussetzt. Sonst gibt es in der Grundordnung keine Vorgaben. Die Eingänge sind minimal. Die Angebote sind paarweise unvergleichbar. Das gilt auch für Angebote, die denselben Eingang lesen. Der Rechentest fragt gerade, ob ein seriell geteilter Speicher mit dieser Ordnung verträglich ist. Ein realer Schreibvorgang, dessen Resultat ein zweiter lesen muss, würde zusätzliche Beziehungen erfordern.

Wir wählen rekursiv jedes verfügbare Ereignis genau einmal pro Verzweigung. Jede vollständige Folge besitzt eine eindeutige Folge von Präfixen. Damit enumeriert das Verfahren genau die linearen Erweiterungen. Die Sperre wird nach der Reihenfolge der Angebote ausgewertet.

| Verlierer | Folgen | Zusammenhang |
|---|---:|---|
| x | 13 440 | Ja |
| y | 13 440 | Ja |
| z | 15 680 | Nein |
| Gesamt | 42 560 | 26 880 verbunden |

Alle diese Folgen stellen dieselbe zehnteilige Eingabeordnung dar. Die Reihenfolge als versteckte Schreibpriorität beeinflusst sogar den unbeschrifteten Zusammenhang. Die 42 560 zählen eine andere Menge als die 120 aus N350.

## N352 · Genügt ein einziger legaler Tausch?

Ja. Nach dem Präfix A, B, C, D, E, AB, AC, x trennt die Fortsetzung y,z das Netz. Mit z,y entsteht ein Pfad. Beide Fortsetzungen sind zulässig. Die isolierte Ecke kann durch keine Umbenennung verschwinden.

Der Prüfer untersucht alle ungeordneten Paare von Folgen, die sich in genau einem benachbarten Tausch unvergleichbarer Ereignisse unterscheiden. Gezählt wird jeweils nur die Richtung mit vorher steigenden Ereignisnummern. Von 170 240 Paaren liefern 158 832 dieselben Kanten, 3 472 verschiedene Kanten bei gleichem Zusammenhang und 7 936 einen Wechsel des Zusammenhangs. Genau das Vertauschen der beiden letzten Konkurrenten in unmittelbar benachbarten Positionen ändert die Kanten. Die Zählung kontrolliert für jedes Tauschpaar diese Bedingung gegen die vollständige Neuberechnung.

Allgemein sind lineare Erweiterungen durch solche Tausche verbunden. Dazu verschiebt man das erste gewünschte Ereignis an allen vorherstehenden Ereignissen vorbei. Diese sind unvergleichbar mit ihm, sonst wäre eine der beiden Folgen unzulässig. Dann wiederholt man das Verfahren im Rest. Ein unveränderlicher Endbefund lässt sich deshalb an benachbarten Tauschen prüfen. Nur die Gleichheit des Endbefunds wird so getestet, keine Gleichheit ganzer physikalischer Prozesse.

## N353 · Welche Zusatzordnungen erzwingen einen sicheren Ausgang?

Wir setzen eine beliebige strikte partielle Ordnung R auf x,y,z hinzu und schliessen transitiv. Die anderen sieben Ereignisse bleiben als gemeinsames Präfix A,B,C,D,E,AB,AC zulässig. Somit kommt jede lineare Erweiterung von R vor. Genau die maximalen Elemente von R können zuletzt kommen. Für die Rückrichtung entfernt man ein maximales Element, ordnet den Rest und hängt das entfernte Element an.

Folglich sind genau dann alle Ausgabekanten fest, wenn R ein einziges maximales Element besitzt. Zusammenhang ist für alle Folgen gesichert, wenn und nur wenn z nicht maximal ist. Trennung ist für alle Folgen gesichert, wenn und nur wenn z das einzige maximale Element ist.

Aus den 64 Teilmengen der sechs gerichteten Paare werden die transitiven Relationen ohne Diagonale ausgewählt. Unter den 19 Ordnungen erzwingen neun Zusammenhang, drei Trennung und sieben erlauben beides. Sechs der neun verbindenden Ordnungen erzwingen auch die konkrete Kantenmenge. Dies sind mögliche zusätzliche Geschichten. Ihre ungewichtete Anzahl bestimmt kein Wahrscheinlichkeitsmass.

## N354 · Kann die Symmetrie von B und C erhalten bleiben?

Der Tausch B ↔ C vertauscht x und y sowie AB und AC. Mit dieser Symmetrie sind nur drei R vereinbar. Die Relation x < y würde sonst auch y < x erzwingen. Beziehungen zu z müssen für x und y gleich sein.

| Zusätzliche Bedingungen | Mögliche Verlierer | Ergebnis |
|---|---|---|
| Keine | x, y, z | Zusammenhang wechselt |
| x < z und y < z | z | Trennung |
| z < x und z < y | x, y | Immer Pfad, zwei Kantenmengen |

Im letzten Fall entfallen je 6 400 Folgen auf x und y. Die beiden markierten Pfade sind durch den Tausch von B und C isomorph. Die Regel stabilisiert dort den Isomorphietyp und lässt die Entscheidung für einen bestimmten Nachbarn offen. Sie benötigt schon die Priorität von z. Wie in N304 verbietet die erhaltene Transposition eine deterministische umbenennungskovariante Wahl eines konkreten verbundenen Direktnetzes mit Maximalgrad zwei. Eine Aussage über den Isomorphietyp allein reicht dafür nicht aus.

## N355 · Bestimmt die Ordnung eine Erfolgsquote?

Alle vollständigen Folgen gleich zu gewichten ergibt in der Grundordnung 26 880 / 42 560 = 12/19. Wer dagegen bei jedem Schritt gleichverteilt unter den verfügbaren Ereignissen wählt, erhält exakt 2/3. Beide Verfahren behandeln Umbenennungen symmetrisch. Die Gleichwahl im einzelnen Schritt gewichtet eine Folge mit dem Produkt der Kehrwerte der jeweils verfügbaren Anzahlen. Diese Produkte müssen nicht für alle Folgen gleich sein.

Gegenrechnung mit Zuständen (I, L) aus bereits verarbeiteter Ereignismenge und letztem Konkurrenten. Im Endzustand erhält der Verlierer L den Einheitsvektor. Ansonsten summieren wir die Vektoren aller zulässigen Folgezustände für die Zählung und mitteln ihre Wahrscheinlichkeitsvektoren für die schrittweise Wahl. Bei jeder Erweiterung wird L nur für x,y,z ersetzt. Exakte Brüche und die Wahl jedes zulässigen Folgezustands ergeben die Werte für alle 19 Ordnungen in Lauf.txt. Die Zählung stimmt in der Grundordnung mit N351 überein. Die Übereinstimmung der zweiten Quote mit N350 rechtfertigt keinen allgemeinen Masswechsel. Keine der Quoten ist eine physikalische Vorhersage.

## N356 · Wann versteckt sich eine Priorität im Namen?

Für alle 120 Umbenennungen und alle 120 Ankunftsfolgen werden Marken und Ankunftsfolge gemeinsam transportiert. Die 14 400 Vergleiche bestätigen, dass die umbenannten Kanten die Ausgabe der umbenannten Eingabe sind. Diese Gleichheit folgt auch direkt aus der Verwendung von Markendifferenz, Ankunftsposition und Belegungszahl. N350 zeigt dennoch eine Abhängigkeit von der mitgeführten Reihenfolge.

Negativkontrolle: Reserviere z und akzeptiere für den zweiten Platz den Eingang mit Marke 1 und kleinerer Nummer. Dies liefert stets einen Pfad. In 60 von 120 Umbenennungen dreht sich die Nummernordnung der beiden Kandidaten um. Genau dann misslingt der Transport der Ausgabe. Ein fester Rechenablauf kann deshalb eine fehlende Symmetrie verdecken.

## N357 · Was ändert ein explizites Los?

Ein zentraler Entscheider an D reserviert z und zieht gleichverteilt einen der zwei verschiedenen Bewerber mit Marke 1. Die beiden möglichen Pfade erhalten je Gewicht 1/2. Alle 120 Umbenennungen transportieren diese Verteilung korrekt, weil sie die Menge der Bewerber bijektiv transportieren. Das ist eine genaue Aufzählung zweier Ausgänge ohne Stichprobe.

Im Einzelfall muss der Entscheider beide Anschlüsse unterscheiden, die vollständige Auswahl erkennen und einen zufälligen Ausgang einem Anschluss zuordnen. Ein bloss gemeinsam sichtbares skalares Bit ohne eine solche Zuordnung bewahrt die Symmetrie. Das Los ist eine neue Zufallsregel mit Zugriff auf beide Kandidaten. Es fällt weder unter eine deterministische Wahl aus den alten Daten noch unter die unveränderlichen unabhängigen Paarentscheidungen aus N336. Seine physikalische Realisierung ist offen.

## N358 · Wie weit reicht die Kovarianzaussage?

Die Sperre scheitert schon an einer einzelnen Vertauschung in derselben Eingabeordnung. Wer aus der tatsächlichen Schreibreihenfolge neue kausale Beziehungen macht, erhält eine andere Historie. Wer sie als reine Bearbeitungsreihenfolge behandelt, muss zeigen, welche Resultate unter allen Darstellungen gleich bleiben. Für die konkurrierenden Angebote sind feste Kanten, fester Isomorphietyp und eine kovariante Verteilung getrennte Anforderungen.

Damit endet der Versuch, aus dem Umbenennungstest allgemeine physikalische Kovarianz abzuleiten. Es fehlen insbesondere eine kausale Erzeugung der Prioritäten, eine Bilanz ihrer physischen Träger und ein begründetes Mass über Historien. Weder eine neue Wirkung noch ein Raumzeitgebiet, ein kalibriertes Zeitintervall oder eine Dichteverfeinerung wurden hier getestet. CST-DUST-MC-001 v0.1 bleibt unberührt. P3 HOLD.
