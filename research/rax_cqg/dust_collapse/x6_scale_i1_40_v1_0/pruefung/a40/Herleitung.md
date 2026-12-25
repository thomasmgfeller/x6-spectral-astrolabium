# I1.40 · Entscheidung über die Reichweite von X6

## Tragfähige Aussage

Die offene Variante A im Modus L mit den beiden Hilfsenden lässt sich auf den zertifizierten Zeitästen als stationäres Randwertproblem verwenden. I1.36 liefert im zulässigen Bereich für jeden festen Satz von Eingaben eine eindeutige Lösung. Der Versuch, **alle** diese Lösungen nach einer freien und bei 16 unbekannten Wahl des Versatzes mit identischem lokalem Zustand bereits bei 16 zu treffen, scheitert. Der Ausschluss bleibt bestehen, wenn ein Gerät nach I1.38 seine eigenen ersten Reaktionen rechnerisch aufhebt, aber keine zusätzliche Information erhält.

Das ist ein Widerspruch zwischen Anforderungen an einen Generator. Ein Randwertproblem vergleicht ganze Verläufe. Der Vergleich verschiedener Lösungen begründet kein rückwärts laufendes Signal. Eine frühe gemeinsame Ursache, eine physikalisch abgeleitete Einschränkung der Enden oder eine andere Zielwirkung sind logisch getrennte Möglichkeiten.

## Zusatztest für lokale Zufallswahl

Sei bei festen übrigen Eingaben f(η) das in I1.36 bestimmte Gewicht an 16 mit f′ > L > 0. Der Generator darf eine zufällige Ausgabe Z verwenden, deren bedingte Verteilung bei allen η gleich bleibt. Er darf keine späteren Verläufe verwerfen. Für gleich wahrscheinliche Endpunkte gilt unabhängig von der Wahl der Ausgabe

$$
\frac{\mathbb E|Z-f(-1)|+\mathbb E|Z-f(1)|}{2}
\ge\frac{f(1)-f(-1)}{2}>L.
$$

Die beiden Erfolgsintervalle mit Radius ε = 10⁻¹¹ sind disjunkt. Im Mittel ist die Erfolgswahrscheinlichkeit höchstens 1/2. Bei stetig gleichverteiltem η statt zweier Endpunkte hat die Urbildmenge eines jeden solchen Intervalls höchstens die Länge 2ε/L. Mittelung über die unabhängige Ausgabe liefert eine Trefferwahrscheinlichkeit höchstens ε/L, in beiden Fällen kleiner als 0,00237 %. Die beiden Verteilungen sind hypothetische Testannahmen. Sie sind keine Messdaten und kein abgeleitetes Wahrscheinlichkeitsgesetz. Eine Korrelation zwischen Z und dem späteren Versatz würde die Unabhängigkeitsannahme ändern. Der Code prüft die numerischen Grenzen aus den erneut zertifizierten Ableitungen.

## Welche Schritte änderten sich?

| Schritt | Geprüft | Konsequenz |
|---|---|---|
| I1.36 | Volle Systeme, identische Eingaben bei 16, Variation nur innerhalb je eines Zweigs | Ein früher deterministischer Wert trifft nicht beide Enden. Bei 19 unterscheidet sich der Eingang, wenn 16 sichtbar ist. |
| I1.37 | Bekannter Quellenanteil und getrennt der Fall zweier verdeckter Parameter | Die zweite Rechnung wurde ergänzt, weil der Schluss aus 16 die Kenntnis des Quellenanteils voraussetzt. Die Bitzahlen beziehen sich auf verschiedene Eingaben und dürfen nicht addiert werden. |
| I1.38 | Ergänzende freie Achse mit Auslese und Randfunktion | Ein vorab bekannter Wert lässt sich bedingt transportieren. Der Ausgleich erster Variationen liefert keine mechanische Energiequelle. |
| I1.39 | Präfixvergleich auf den vier Stämmen und zwei eigenständige positive Staubmodelle | Ohne vollständige Vorwärtsregel endet der erste Versuch an der nachgewiesenen Abweichung. Die neuen Modelle belegen eine eingeschränkte Existenz. Sie validieren den offenen Apparat nicht. |

## Entscheidung

Wir behalten die unveränderte stationäre Referenz. Für eine autonome Interpretation müsste eine frühe Vorschrift den Versatz samt Quelleninformation bestimmen und dabei die später zulässigen Bedingungen tatsächlich einschränken. Alternativ müsste eine geänderte Wirkung aus gleichen Anfangsdaten andere, im Voraus prüfbare Ziele ableiten. Die bisherigen Ergebnisse erzwingen keine allgemeine Revision aller X6-Wirkungen.

**Kein Übergang zu I2 als Folgerung aus autonomer Gravitation.** Eine rein geometrische Untersuchung festgehaltener Lösungen wäre logisch möglich. Sie würde die offene Dynamikfrage nicht entscheiden. Dieser Block endet mit I1.40. P3 bleibt HOLD. Sämtliche Rechnungen sind interne mathematische Modellprüfungen. Eine externe Replikation und eine experimentell bestätigte physikalische Realisierung fehlen.
