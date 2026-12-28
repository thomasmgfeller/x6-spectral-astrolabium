# N294–298 · Welche Kontakte entstehen?

[Prüfung](test.py) · [Protokoll](Lauf.txt) · [Gradgrenze](../grad/Herleitung.md) · [Transport](../transport/Herleitung.md)

## N294 · Exaktes Baumensemble

Gleichverteilung über alle beschrifteten ungerichteten Bäume auf K Stämmen, K≥2, bei direkter Brücke aus N262. Die Prüfer-Codierung streicht jeweils das kleinste Blatt und notiert seinen Nachbarn bis zwei Knoten verbleiben. Das jeweils kleinste im Restwort fehlende Label ist beim Rückbau das nächste Blatt. So entspricht jedem Wort der Länge K−2 genau ein Baum und jedem Label sein Grad minus eins als Häufigkeit. Alle K^(K−2) Wörter haben dasselbe Gewicht. Nur Wörter ohne Wiederholung bestehen N263. Es gibt K!/2 solche Wörter. Vollständige Zählung bis K=8. Dort bestehen 20 160 von 262 144 Bäumen. Das Verhältnis aufeinanderfolgender Erfolgsanteile ist (K/(K+1))^(K−2), der Anteil geht gegen null. Die Verteilung ist eine Prüfannahme. Sie folgt weder aus der Wirkung noch aus einem physikalischen Zufallsprozess.

## N295 · Auswahl mit und ohne zusätzliche Daten

Bei K≥4 identischen Stämmen wirkt die volle Permutationsgruppe transitiv auf den ungeordneten Paaren. Jede deterministische, unter Umbenennung kovariante Wahl auf dieser Eingabe enthält daher keine oder alle Kanten. Die erste Wahl ist getrennt, die zweite verletzt N263. Zufall oder asymmetrische Daten ändern die Voraussetzungen.

Gegenkontrolle mit expliziten verschiedenen Marken. Verbinde Nachbarn der sortierten Liste. Bei K=6 erzeugen alle 720 Rangfolgen 360 Pfade je zweimal. Der Test benennt zu jeder Rangfolge die Stämme mit ihren Marken um. Bei sechs unabhängigen gleichverteilten Marken aus sechs Werten wären nur 720 der 46 656 Listen kollisionsfrei. Bei Kollision wird keine Reihenfolge behauptet. Vollständige Listen und Leserechte sind externe Eingaben. Eine Realisierung ihrer Ermittlung durch zusätzliche X6-Orte steht aus.

## N296 · Lokales ODER mit einem gemeinsamen Zielabschluss

Neue Zusatzregel auf der Staffel N266. Jedes Blatt erhält ein Eingabebit. Die vier örtlichen Träger haben die Sollzeit 4,706 + 0,004 Bit. Der Leser eines Elternpaketpaars verwendet die acht Zeitwerte relativ zur Sollbasis der vorigen Ebene. Bei mindestens einer Überschreitung von 0,002 sendet er eins, sonst null. Die Basis steigt je Ebene um 0,1. Für jeden Träger und den einzelnen Endort sind unabhängige Abweichungen bis ±0,0001 erlaubt. Alle übrigen Uhren bleiben exakt. Alle Eltern liegen früher. Die minimale Reserve vor dem örtlichen Träger beträgt über 0,010 und zwischen Ebenen mindestens 0,0958. Die Eingänge müssen rechtzeitig vollständig zugänglich sein.

Die beiden Zeitbänder werden strikt getrennt. Induktiv sendet jede Vierergruppe das logische ODER ihrer Blätter und der gemeinsame Schluss das ODER aller Eingänge. Die lokale Stammrechnung über die ganze Hülle beider Zeitbänder liefert vor späteren Beiträgen Beträge unter 24 618. Pro örtlichem Träger kommen höchstens 4·0,1042·69 hinzu. Bei höheren Orten gilt M ≤ 68,5 + 8·0,1042² < 69, |R| < 87. Die 59 Vergleichswerte und 18 Zielnullen je Stamm bleiben durch die Zwischenorte geschützt. Der Prüfer baut alle vier Wörter bei K=2, alle 16 bei K=4 und zwei bei K=8 als vollständige Intervallordnungen. Grössere Wörter folgen aus der Induktion. Die Zahl 128 in N267 betrifft den statischen Versuch.

Die vier Ausgaben einer Gruppe sind getrennte Ereignisse. Vier vorgegebene Ausgaberechte und acht getrennt registrierte Vorläufer werden vorausgesetzt. Der Leser prüft ein vorgegebenes vollständiges Paket, keine unmarkierten Kopien. Die Schwelle, der Takt und die Erzeugung der Kontakte sind Zusatzstruktur. Der Schluss speichert nur ein Bit und rekonstruiert keine Einzelwörter.

## N297 · Fluss- und Fristgrenze der Staffel

Jeder der vier lokalen Eingänge p,r,r,r sendet vier ganze Einheiten zu insgesamt vier örtlichen Trägern, je eine pro Kante. Jeder örtliche Träger hält vier Einheiten. Zwischen Viererstufen teilt jeder seinen Bestand auf vier Ausgänge, jeder Nachfolger erhält von acht Vorgängern. Dadurch verdoppelt sich der Bestand pro Ort. Der einzelne Schluss erhält alles von seinen acht Eltern. Das Verfahren braucht unter dieser strikt positiven Ganzzahligkeitsforderung anfangs mindestens 16 Einheiten pro Stamm und erreicht diesen Wert. Bei sechs Einheiten und beliebiger Teilbarkeit erhält jede Eingangskante 3/8. Die Rechnung setzt keine Speicherungskapazität am Ende durch. Dort liegen 16K Einheiten. Eine feste Kapazität C würde K ≤ C/16 erzwingen. Dieses Flussmodell ist ein zusätzliches Buchhaltungsgesetz. Die Schranke für R begrenzt den Bestand nicht.

Bei K = 2^h liegt die späteste Schlusszeit bei 4,7101 + 0,1h. Die Beispielgrenze 5,50 lässt sieben Stufen zu. Bei K=128 ergibt sich 5,4101 und ein Bestand von 2 048. Bei K=256 ergeben sich 5,5101 und 4 096. Diese Fristrechnung baut keine zusätzliche 256er-Vollordnung.

## N298 · Entscheidung

Die gemeinsamen Prüfungen tragen zwei eingeschränkte Ergebnisse. Für die direkte Kopplung ist der Maximalgrad entscheidend. Für vorgegebene Vierergruppen ist eine gerichtete Übergabe mit begrenzten Reaktionen möglich. Eine rein aus symmetrischen Kopien deterministisch gewählte direkte Pfadverbindung scheitert. Keine der alternativen Regeln erzeugt die vollen eigenen Voraussetzungen aus X6. Die Freigabe für autonomes skalierendes Wachstum bleibt offen. Die Prüfung endet hier. [Gesamtentscheidung](../Entscheidung.md).
