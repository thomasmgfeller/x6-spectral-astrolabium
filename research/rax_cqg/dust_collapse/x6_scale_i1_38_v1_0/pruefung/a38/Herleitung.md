# I1.38 · Was ein Randterm leisten kann

**Prüfentscheidung.** I1.36 schliesst die Bestimmung aus den dort gleichen Eingaben aus. Wir prüfen deshalb zusätzlich den Fall eines früh bekannten Versatzes. Lässt sich eine vorbereitete Nachricht übertragen und auslesen, ohne den stationären X6-Wert oder die ersten Antworten zu verschieben? Die frühere Wirkung mit festen Gewichten bleibt vollständig erhalten. Wir verwenden ein zusätzliches Register auf den beiden Links vom Schalter durch den Nullort zum Gewichtsempfänger. Die direkte längere Kopplung erlaubt im Modell den Vergleich mit der Anfangsuhr. Dieses Recht zur Auslese und die Wegmarkierung sind Zusatzannahmen.

## Modell und Variation

Schreibe die drei Rollen als A, B, C (im Archiv 2, 15, 16), X und Y für die positiven Zeitabstände, T=X+Y, a und b für die beiden Änderungen einer inneren Koordinate q, d=a+b. Hier bezeichnet a keinen Quellenanteil. Ein dimensionsloses Endregister r ist eine algebraische Auslese. Mit m,k>0 in Modelleinheiten setzen wir

$$
I=I_{X6}+\frac m2\left(\frac{a^2}X+\frac{b^2}Y\right)
-\frac k2(r-d/T)^2-\frac{m d^2}{2T}.
$$

Die ersten Zusatzterme sind die exakten Abschnittswirkungen einer freien Achse. Der dritte ist eine Kopplung bei der Auslese, der letzte eine Funktion beider Randereignisse. Der Empfänger benötigt Anfangslage und Anfangsuhr. Das Modell erlaubt diese Werte als mitgegebene Referenz. Die Achse hat reguläre positive Kinetik mit Masse m auch bei fehlendem Staubgewicht. Das Register ist keine zweite bewegte Achse. Die Formel benutzt nur die geordnete Kette und mittransportierte Rollen. Alle sechs Umbenennungen sind äquivalent. Die Rollen werden dadurch nicht aus der unmarkierten Ordnung gewonnen.

Die Variation in r verlangt r=d/T. Die innere Ortsvariation ergibt a/X=b/Y=v. Auf dieser Bahn ist r=v. Bei früh präpariertem v=η wird also der in I1.37 untersuchte Wert am Ende zugänglich. Dies ist eine konditionale Vorwärtslösung. Die Identität

$$
I-I_{X6}=\frac{m(Ya-Xb)^2}{2XYT}-\frac{k}{2}(r-d/T)^2
$$

zeigt exakt, dass sowohl der Zusatzwert als auch alle ersten Variationen einschliesslich der Endlagen und Uhrreaktionen verschwinden. Gewichte kommen im Zusatz nicht vor. Der Code differenziert den gemeinsamen Zähler vor Einsetzen der Bahn. Der Nenner ist positiv und der Zähler auf der Bahn null. Die innere Krümmung ist m(1/X+1/Y)>0. Die r-Krümmung ist −k. Es folgt kein Minimum der Gesamtwirkung. Der freie Parameter v ist eine Nullrichtung entlang der Lösungsfamilie.

## Wo Energie und Impuls bleiben

Auf beiden Strecken sind p=mv und E=mv²/2 konstant. Die freie Wirkung ist ET, die Randfunktion −ET. Vor Einsetzen der Bahn liefern die freien Terme die Uhrantworten (E,0,−E) und Ortsantworten (−p,0,p). Die Randfunktion hat genau die Gegenwerte. Der Leseterm hat auf der Bahn keine erste Antwort. Abseits davon ist etwa seine r-Antwort −k(r−d/T), die d-Antwort k(r−d/T)/T und die partielle T-Antwort −k(r−d/T)d/T². Die auf der Bahn beobachtete Entkopplung ist keine allgemeine Entkopplung.

| Schnitt | Vorgang | Energie und Impuls der Achse |
|---|---|---|
| A | Einbringung aus Ruhe | +E und +p, Geber benötigt −E und −p als Änderung |
| B | Freier Durchgang | E und p unverändert, keine Ablage |
| C | Ablesen, Achse läuft weiter | E und p verbleiben auf der Achse |
| C bei Stopp | Alternative zur Weitergabe | Aufnehmer muss E und p übernehmen |

Ein Randfunktional verrechnet die Variationen. Es liefert weder eine mechanische Quelle noch einen Aufnehmer. Der Sender muss das Signal bereits kennen. Die Energie der Präparation und gegebenenfalls des Stopps sowie die physikalische Ausführung der Auslese sind im geschlossenen Apparat **offen**. Die Anfangsenergie variiert mit η. Der frühere Fehlbetrag der drei Uhrenpaare in I1.34 bleibt davon unberührt. Kein Paar der Referenz wurde ersetzt. T muss positiv sein, eine reguläre Fortsetzung des Randterms bis T=0 wird nicht beansprucht.

## Zwei Grenzen der Konstruktion

1. Verlangt man für alle d und T in einem offenen Bereich das Verschwinden der ersten Zusatzantworten nach Eliminieren von innerer Lage und r, so hat eine glatte Randfunktion B(d,T) die Ableitungen −md/T und +md²/(2T²). Auf jeder zusammenhängenden Komponente ist B damit bis auf eine Konstante eindeutig. Wer auch den Wert erhält, setzt diese Konstante null. Getrennte reine Endfunktionen B_A(q_A,t_A)+B_C(q_C,t_C) können dies bei unabhängig variablen Endlagen nicht leisten. Ihre gemischte Ortsableitung ist null, die benötigte ist m/T. Fest bekannte Startdaten oder ein mitgeführtes Gedächtnis fallen nicht unter diesen Ausschluss.
2. Dieselben lokalen Anfangsdaten einschliesslich aller Trägerzustände bestimmen in einer eindeutigen deterministischen Vorwärtsdynamik dasselbe Ergebnis. Für die verdeckte Variation aus I1.36 verlangt X6 zwei verschiedene w₁₆. Also scheitert jede derartige Vervollständigung mit unverändertem Ziel für **alle** diese Fortsetzungen. Die gewählte Geschwindigkeit ändert eine Eingabe. Sie bewirkt weder die autonome Wahl von η noch das Schreiben von w₁₆. Die gekoppelte Bedingung r=v erklärt nur die Auslese. Sie beseitigt auch das unabhängige Auswahlproblem 3/15 aus I1.32 und I1.35 nicht.

Die begrenzte positive Konstruktion braucht keine Nachkalibrierung von m und k. Ein geschlossener kausaler Gesamtmechanismus mit durchgehend dynamischer Kinetik aller Geräte bleibt unbewiesen. **P3 HOLD.**
