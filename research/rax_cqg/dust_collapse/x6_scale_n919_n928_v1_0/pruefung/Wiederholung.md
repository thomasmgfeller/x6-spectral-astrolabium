# N925–N926 · Reicht die verbleibende Zeit für B?

[Beschluss N923](N923.md) · [Prüfquelle](wiederholung.py) · [Daten](wiederholung.json)

**Keine zweite vollständige Regeneration bis H = 0,010.** Selbst mit idealer Freigabe erreicht kein aktives B die Rampe. Ein freies Ja verliert beim Warten bis H sogar beide Eingangsgrenzen für Lage und Geschwindigkeit. Zur Übergabezeit T hält dasselbe Paar alle Grenzen aus N923 ein.

## N925 · Unveränderter Wandler am Empfänger

Wir setzen bedingt voraus, dass B in seinem Übergabefenster T impulsfrei freigegeben wird. Der eigene Wandler sei wie in N916 vorbereitet, mit unabhängigen Kennwerten und Rampenfehlern, konstantem Potential auf dem mittleren Plateau und einem Wärmespeicher mit Startwert zwischen 0 und 10⁻⁶. Eine reale Verriegelung wird hier nicht vorausberechnet. Diese Prüfung räumt dem Wandler bereits die früheste in N923 eingeschlossene Möglichkeit ein.

Bis H bleiben 0,0001393159 bis 0,0001999806 Modellzeiteinheiten. Aus |q₂(T)| ≤ 2,866113·10⁻⁶ und der frühesten Eintrittsfläche bei 6·10⁻⁶ folgt ein Mindestweg von 3,133887·10⁻⁶. Bis zum ersten Eintritt gilt u′ = −λu mit 398 ≤ λ ≤ 402. Der Betrag fällt, der aktive Weg bleibt somit unter 0,010110001·0,0001999806 < 2,022·10⁻⁶. Ein erster Eintritt vor oder bei H ist ausgeschlossen. Die Geschwindigkeit erreicht zu keinem Zeitpunkt den regenerierten Betrag 0,0198. Das gilt auch für vertauschte aktive Anschlüsse.

Alle neutralen Fälle einschliesslich der Unterbrechung bleiben unter 0,000211 und innerhalb |q₂| < 2,909·10⁻⁶. Die aktive Richtung bleibt erhalten. Mit 1−x ≤ exp(−x) ≤ 1/(1+x) für x ≥ 0 liegt der aktive Betrag bei H in [0,0090949 bis 0,0095789]. Diese Hülle allein entscheidet die Frage der unteren Eingangsgrenze 0,0093 noch nicht.

## N926 · Ein zulässiger Verlust beider Grenzen

Wir verwenden die Matrix 003120210 mit den Kantenpositionen 3, 4, 5 bei Zählung ab null, also C1 frei und direkt. Die Endpunkte sind (1,0), (1,1), (1,1). Die erste Rampe an A hat V = 0,0199. Die beiden B-Körper starten bei (+ε,−ε) mit (+η,−η), ε = 10⁻⁶ und η = 10⁻⁵. Jeweils gleiche Folgerdaten für die beiden Einschalter und für die beiden Ausschalter erzeugen synchrone Pulse. Beide γ sind 0,002. Alle übrigen Fehler können null sein. In der Mitte von B wählen wir λ = 402.

* Die [belastete Taylorrechnung](vorstufe.py) liefert für diesen Fall über den ganzen Horizont Ω₁ > 9,999. Die Marke 0,098012 samt allen Fehlern und beiden Nachläufen erzwingt T < 0,009805.
* Der [Vergleich über die Rampenstrecke](Vergleich.md) ergibt u₁ ≤ 0,019900022. Bei gleichen Pulsen geht die B-Differenz monoton von 2η in Richtung (u₁+2η)/2, weil die Differenz der beiden Schlupfgleichungen dieselbe Dämpfung hat. Sie bleibt nach Kontakt bis T konstant. Also u₂(T) ≤ 0,009960011 und q₂(T) ≥ 2ε+2ηT.
* Bis H gilt u₂(t) ≥ 0,009889999·(1−402·0,0001999806). In wenigstens 0,000195 freier Wandlerzeit folgt q₂(H) ≥ 3,96950·10⁻⁶. Gleichzeitig ist u₂(H) ≤ 0,009960011/(1+402·0,000195) < 0,009237. Damit verletzt **dieselbe Bahn** beide Grenzen.

## Lasten und Energievorrat bis H

Die zusätzlichen Kräfte ±mλu/2 ergeben je weniger als 2,033·10⁻¹⁰ und ändern den jeweiligen Impuls um höchstens 4,064·10⁻¹⁴. Der Gesamtimpuls bleibt erhalten. Beide Geschwindigkeiten bleiben zwischen ihren Werten bei T, daher weiterhin unter 4 im Betrag und die Einzelorte unter 0,041. Nach der Ablösung wirkt keine der neuen Kräfte auf die vorgelagerten Körper oder Rotoren zurück.

Die Abnahme von m u²/4 wird zu Wärme. Der Zuwachs ist unter 4,874·10⁻¹⁶, auch für Null. Das Plateau liefert keine Energie. Die Last- und Speichergrenzen bleiben gewahrt. Der zweite vorbereitete Vorrat bleibt ungenutzt, der erste wird hier nicht zurückgestellt. Es gibt weder eine zweite aktive Ausgabe noch eine gesicherte Möglichkeit, bis H im Eingangsbereich zu warten. Diese Aussagen betreffen die festgelegte Mechanik und den geprüften Horizont.

Reproduktion mit `python3 -IBS wiederholung.py | cmp - wiederholung.json`. Die freigegebenen Hüllen aus N923 sind als nach aussen gerundete Konstanten übernommen. Der engere Rotorwert für den Zeugen wird neu berechnet.
