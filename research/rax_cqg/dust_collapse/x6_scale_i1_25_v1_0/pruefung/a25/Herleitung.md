# I1.25 · Eine passive Kopie bei verschobenen Reaktionen

## Was geändert wird

Die Ausgangsfrage verlangt nach der geschlossenen Weitergabe auch alle ursprünglichen Reaktionen. Nach I1.24 untersuchen wir, wie viel davon ohne Energieeingang bei 1 erreichbar bleibt. Die einzige Änderung am Übertragungsprinzip von I1.23 ist die Entfernung des Vorrats mit Neuwahl der Zielmasse. Das ist eine alternative Apparatur zum Test der notwendigen Bedingungen, keine Herleitung neuer Freiheitsgrade aus Staub.

Beide Zweige haben u = w = 1/8, A = t₁−t₀, T = t₂−t₁, L = 65537/65536 und den Arbeitspunkt (A,T) = (1,L). In einer Umgebung davon bleiben u und w unabhängig variierbar. L ist fest. Übernommen wird 01 aus I1.22 (im Archiv ref/ref/Mechanik.md). Die Vorbereitung liefert einen ruhenden Sender x, einen leeren Zeiger, die Taktenergie u/2 und das Anfangspotenzial u/2. Eine externe Vorbereitung aus einem energiefreien Ruhezustand müsste also mindestens u liefern. Der mechanische Taktimpuls u muss ebenfalls präpariert werden. Die Entstehung dieses Anfangszustands liefert die Staubwirkung nicht.

## Geschlossener Übergang ab dieser Präparation

In §2 von ref/Uebergabe.md setze den Speicherterm auf null, C = u/2 und
m = μ L² (2u−wL), μ = 969969/2786752.
Die passive Achse r kann man weglassen, sie bleibt in der Rechnung als freier Zuschauer. Das Verhältnis zur Masse in I1.23 beträgt am Arbeitspunkt 65535/65537. Der Potentialwert vor dem Hub ist u/2. Die freie neue Zielachse q startet in der leeren Mulde mit Impuls null. Die bisherige Energie von y wird von einem gemeinsamen Potential und schliesslich vom Ziel übernommen. Ein zusätzlich gespanntes Ziel oder ein vorheriger Energieabzug ist nicht erforderlich.

Für F = f((z−1)/L) gilt ż = 1, |y| = 1, q = Fy und r = 0. Auf der Bahn ist g(y)=y und Dg(y)y=0. Daher verschwindet die Rückkraft auf y. Die Ableitung nach z des kinetischen Ausgleichsterms −m(F′)²/2 hebt sich gegen die Ableitung des linearen Terms −m F″ g·(q−Fg) auf. Die Kraft auf q ist m F″ y. In beiden Schaltfenstern sind die benachbarten Potentiale gleich und die Schaltarbeit am Takt verschwindet. Das System ist autonom und hat im gesamten Hub Energie u/2 + m(F′)²/2 + [u/2−m(F′)²/2] = u. Alle Massen sind positiv. Die quadratische Ergänzung aus I1.23 gibt im aktiven Potential die Untergrenze u/2−0,4275(2u−wL)>0 am Nennpunkt und in einer offenen Umgebung. Die glatten Abschneider und beschränkten Ableitungen von g bleiben erhalten. Damit bleiben die Kräfte beschränkt. Die Masse ist allein durch die Forderung nach gleichem Wirkungswert innerhalb dieser Familie mit festem Profil eindeutig bestimmt.

Der Takt läuft mit mechanischem Impuls u weiter. Der Randterm −u ż lässt seinen kanonischen Impuls verschwinden. Die Zeiger haben an den Übergängen Impuls null, intern hat q den Impuls mF′y. Der interne Drehimpuls bleibt null. Die Achsen sind gerätefest, eine frei bewegliche Halterung ist nicht enthalten. Am Ende sind der erste Zeiger und die Kopie getrennt lesbar. Der Sender bleibt präpariert. Das Verfahren löscht nichts und schliesst keinen Betriebszyklus. Abbremsen des Takts erfordert Aufnahme von u/2 und Impuls u, zusätzlich verbleibt u/2 am Ziel. Beim Löschen muss eine reversible Rückstellung die Information in anderen Freiheitsgraden erhalten.

## Exakte Wirkung und Preis des passiven Betriebs

Weil ∫₀¹(f′)² = 1/(2μ), ist die zweite Wirkung −uT + m/(2μL). Die erste beträgt u(1/2−A). Nach Abzug von −(uA²+wT²)/2 bleibt für den vollständig durchlaufenen Hub

    ΔI = u(A−1)²/2 + w(T−L)²/2 + (wL−u)(T−L).

Am Arbeitspunkt sind Wert und beide Gewichtsantworten exakt erhalten. Nur die Uhrreaktionen verschieben sich um (0,−R,+R) für R=wL−u. Alle weiteren partiellen Ableitungen verschwinden in der Differenz, auch die der Quellimpulse und von W. Die vollständigen Ausgangsgleichungen prüft bestand.zweig vor dieser Änderung. Auf der alten Lösung sind somit j₁−R und j₂+R nötig. Die Veränderung der zweiten Ableitung in t₁ ist u+w. Das ist keine Stabilitätsgleichheit. Ein anderes H auf beiden Teilstrecken verschiebt die Differenz an 0 und 2, kann jedoch an 1 den Fehlbetrag nicht beseitigen, weil dort H−H=0 gilt. Bei unverändertem j₀ und ohne weitere Beiträge ist diese Paarverschiebung zwingend. Dies beweist keine Minimalität unter beliebigen Änderungen der Gesamtwirkung.

## Prüfung und Entscheid

test.py variiert die Wirkung vor dem Einsetzen der Zahlen, prüft die Schaltfenster rational und integriert separat die Kräfte mit dem Programm aus I1.23 und den neuen Konstanten. Ein anfänglicher Querfehler von 10⁻⁶ bei q kostet zusätzlich m·48²·10⁻¹²/2 und verschiebt auch y. Dieser Anfangswertversuch ist keine neue stationäre Lösung. Die Sollkopie bleibt als Energietest für I1.26 nutzbar. Die exakten alten Reaktionen verlangen weiterhin einen offenen Eingang oder eine weitergehende Änderung des Modells. P3 HOLD.
