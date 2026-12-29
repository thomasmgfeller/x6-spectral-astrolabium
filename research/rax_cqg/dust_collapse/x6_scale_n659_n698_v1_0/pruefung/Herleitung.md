# X6-SCALE N659–N698 · Wer wählt das nächste Paar?

29. Dezember 2026 · Interne Modellprüfung · Variante II · Λ = 0 vorgegeben · P3 HOLD

[Ausgangsrechnung N619–N658](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5945133a3618594f5fc466a2c9f74e136b40190b/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md) · [Prüfplan](Pruefplan.md) · [Entscheidung](Entscheidung.md) · [Nachrechnung](README.md)

Die Blöcke prüfen verschiedene Voraussetzungen. Der Nachrichtenversuch setzt einen Abschluss voraus. Im mechanischen Versuch wird der Eingang vorgegeben. Die Rekonstruktion liest einen fertigen Zustand. Die Wahlrechnung gewährt sogar die gesamte Paarmatrix. Keine dieser Annahmen folgt aus dem jeweiligen Vorgängerversuch. Die Buchstaben A, B, C bezeichnen je drei Zweige pro Seite.

## N659 · Die beiden zulässigen Eingaben

Wir prüfen den nächsten Einzelvorschlag BB für genau zwei Vorgeschichten aus N657. Die Buchstaben bezeichnen die Zweige links und rechts. Bei N616 darf jeder eingesetzte Zweig nur einmal im Vorschlag auftreten und muss auf seiner Seite zu den bisher am seltensten verwendeten gehören. Bei sechs Zählern auf 37 stoppt die Regel. Die Reihenfolge in der Tabelle bezeichnet Einfügungen. Die einzelnen Kontakte X sind untereinander unvergleichbar.

| Geschichte | Kontakte | Einsätze A, B, C je Seite | Nächstes BB |
|---|---|---|---|
| H₄ | AA, BB, CC, AA | 2, 1, 1 | ja |
| H₅ | AA, BB, CC, AA, BB | 2, 2, 1 | nein |

[kanal.py](kanal.py) prüft jede Einfügung und die beiden Antworten mit sechs Zählern. Der ursprüngliche Leser Z sieht in beiden Reihen AA, BB, AA und dieselben C-Anschlüsse. Die Gleichheit der zugehörigen früheren Zeiten und Gewichte folgt aus N657. Die Reaktionen an Vorfahren können spätere Beiträge enthalten und werden hier nicht als Meldung benutzt.

## N660 · Wie kurz kann der zusätzliche Weg sein?

Bei unveränderter Sicht und gleichem Anfangszustand liefert jede deterministische Funktion dieselbe Antwort. Für einen fehlerfreien, abgeschlossenen Empfang braucht der Leser daher mindestens zwei unterscheidbare Fälle. Bei festem Code genügt für dieses Paar ein Nutzbit. In einer fertig vorliegenden Ordnung genügt für die Unterscheidung sogar eine einzige neue direkte Beziehung in H₅. Wir verbinden das bisher ausgelassene zweite BB mit Z. Nun sieht Z zwei BB statt eines. Das zusätzliche X ist maximal vor dem Anfügen von Z, daher kann es kein Zwischenelement auf dieser neuen Kante geben. Eine Änderung um null Kanten bei gleichbleibenden übrigen Daten scheitert. Hier werden neue direkte Kanten bei festem alten Aufbau gezählt. Die Herstellung des passenden Anschlusses bleibt zu erklären.

## N661 · Wer kann das Bit schreiben?

Als bedingte Konstruktion führen wir beim linken B einen Speicher ein, anfangs 0. Jeder angenommene Kontakt an diesem Zweig kippt das Bit genau einmal. Die Reihenfolge der Schreibvorgänge spielt für die Parität keine Rolle. Nach H₄ ist das Bit 1, nach H₅ ist es 0. Unter der Zusage dieser beiden Geschichten bedeutet 1 «BB frei» und 0 «BB belegt». Für die Bedeutung dieser Meldung ist die Zusage entscheidend. Der Speicher benötigt eine tatsächliche Kopplung an jede Annahme. Ein bereits existierender früherer Ort kann spätere Kontakte nicht allein aus seiner Vergangenheit ablesen.

## N662 · Ein Abschluss vor dem Vorschlag

Wir setzen eine einzige, vorbereitete Abfrage mit unverfälschter Zustellung voraus. Die Quelle schliesst die betrachtete Folge ab, sobald alle zu ihr gehörenden B-Schreibvorgänge wirksam sind. Dazu muss etwa das Schreiben Teil der lokalen Annahme sein und derselbe Mechanismus den Abschluss mit den Annahmen serialisieren. Der Schnitt nach H₄ oder H₅ ist vorgegeben. Bis zur Auswertung bleibt die Belegung gesperrt. Die Quelle sendet den gespeicherten Wert mit dem Abschluss in **einer** Meldung. Beide Werte werden aktiv zugestellt. Es gilt in der ergänzten Prozessordnung

    B-Schreibvorgänge ≺ Abschluss und Versand ≺ Empfang ≺ nächster Vorschlag BB.

Ohne Empfang wartet der Empfänger. Damit gibt es bei ihm drei unterscheidbare Lagen, «warten», «ja», «nein». Schreibt man sie als feste Binärwörter, erfordern sie zwei Bit einschliesslich der Empfangsbereitschaft. Das eine Nutzbit aus N660 zählt weder diese Steuerung noch Sperre, Abschluss, Kanal und Freigabe nach der Auswertung. Diese Prozessordnung ist eine Zusatzannahme. Die ursprüngliche Versuchsnummer erzeugt keine solche Ordnung.

## N663 · Wann genügt Warten?

Bei zuverlässiger, beliebig spät endender Übertragung und blockierbarem nächsten Versuch entscheidet die Konstruktion nach endlicher Wartezeit korrekt. Jeder zusätzliche Warteschritt lässt den Zustand «warten» unverändert. Ein verlorenes Signal blockiert den Versuch unbegrenzt. Ist der nächste Vorschlag extern terminiert, fehlt ohne obere Laufzeitschranke eine Garantie für rechtzeitige Ankunft. Ein übernommenes altes Gegensymbol erzeugt in beiden Fällen die falsche Antwort. Wiederholter Betrieb benötigt deshalb einen Nachweis der richtigen Zuordnung, etwa durch Entleerung des Kanals vor der Wiederverwendung.

## N664 · Warum Schweigen nicht genügt

Sende versuchsweise nur dann ein Signal, wenn das zweite BB auftritt. Soll der Leser in H₄ nach endlich vielen eigenen Schritten ohne Empfang Ja sagen, kann in H₅ die Zustellung über genau diese Schritte hinaus verzögert werden. Die lokale Sicht bleibt bis zur Antwort gleich. Damit wäre dieses Ja falsch. Für jedes feste Zeitlimit gilt derselbe Einwand. Erst ein bekannter Abschluss der möglichen Erzeugung zusammen mit einer garantierten Zustellfrist und passendem Zeitbezug könnte das Ausbleiben verwertbar machen. Eine solche Frist liegt hier nicht vor.

## N665 · Gegenprobe mit zwei Sendungen

Auch ein ausdrücklich gesendetes Ende kann die Daten überholen. B bezeichnet hier den Versand der zweiten Nutzung, F den Versand des Abschlusses, b und f die zugehörigen Empfänge. Unter B ≺ F, B ≺ b und F ≺ f bleiben genau drei lineare Anordnungen. In BbFf und BFbf liegt die Nutzung beim Abschluss vor. In BFfb lässt der Leser bei f irrtümlich BB zu. Die Aufzählung gibt keine Wahrscheinlichkeiten an. Ein gemeinsamer zuverlässiger Kanal mit erhaltener Sendereihenfolge vermeidet diesen Fehler, sofern der Abschluss selbst hinter allen zugehörigen Sendungen liegt. N662 vermeidet das Überholen durch Zusammenfassung am Ursprung.

## N666 · Reichen beide B-Zähler ausserhalb des Paars?

Bereits nach BB und nach BB, AA, CC steht auf beiden Seiten der B-Zähler auf 1. In der ersten Geschichte sind A und C seltener benutzt und BB ist gesperrt. In der zweiten sind alle Zweige wieder gleichauf und BB ist erlaubt. Hier sieht der Entscheider allein die beiden B-Zähler und den Vorschlag. Eine zusätzliche Information über das lokale Minimum könnte diese beiden Fälle trennen.

## N667 · Scharfe Grenze für diese eingeschränkte Sicht

[kanal.json](kanal.json) gruppiert alle 704 erreichbaren Zustände einschliesslich Stopp nach den beiden B-Zählern. Die Breitensuche benutzt Einzelpaare. Jede erlaubte Mehrfachannahme zerfällt in Einzelpaare, da ihre Zweige verschieden sind und ein noch ausstehender Zweig auf jeder Seite das Minimum festhält. Ablehnungen verändern nichts. Für BB entstehen **112 Zählerpaare**, davon 38 diagonal und 74 mit Differenz eins. Nur bei gleich hohen B-Zählern können beide Seiten gleichzeitig zustimmen. Der Wert 0 auf beiden Seiten erlaubt BB stets, der Wert 37 sperrt BB stets.

Für jedes gleiche Zählerpaar (j,j) mit 1 ≤ j ≤ 36 gibt es zwei Möglichkeiten für das gemeinsame Minimum. Bei Minimum j ist B beidseits verfügbar. Für eine, zwei oder drei verfügbare Positionen je Seite gibt es 1 + 4 + 1 = 6 passende Zustände. Bei Minimum j−1 ist B schon benutzt. Für eine oder zwei verfügbare Positionen bleiben 4 + 1 = 5 Zustände. Somit sind 36 Sichten mehrdeutig. Wer pro Sicht stets die häufigere Antwort gibt, verfehlt genau **180 von 704** Zuständen. Weniger Fehler sind mit einer festen Ja-Nein-Antwort je Sicht unmöglich. Gezählt wird jeder Zustand einmal, unabhängig von seiner tatsächlichen Besuchshäufigkeit.

## N668 · Reichweite der Übertragung

Für das bekannte Paar und den festgelegten nächsten Vorschlag ist das Zwei-Symbol-Protokoll unter den genannten Voraussetzungen hinreichend. Ein einzelnes zusätzliches BB in der abgeschlossenen Vergangenheit kann die Unterscheidung in der Ordnung darstellen. Ob die Vergangenheit vollständig gemeldet wurde, ist eine eigene Frage. Die Rechnung über 112 Sichten schliesst lediglich die beiden reinen B-Zähler als allgemeine Entscheidungsgrundlage aus. Die Forderung aus N625 nach 704 unterscheidbaren Gesamtzuständen betrifft beliebige Vorschlagsfolgen samt Stopp ohne externe Zählhilfe. Weder ein vollständiger physikalischer Speicher noch eine selbsttätige Wahl der Partner folgt aus dem Übertragungstest.

## N669 · Wie wirkt ein zusätzlich sichtbares BB?

Wir ändern die Versuchsanordnung aus N657. Alle Kontakte X bleiben bei x★ = (r−9q+32ℓ−16v)/8 mit r = 1,8 wie in N630. Der Leser Z hat die Eltern AA, BB, AA und die beiden r der C-Zweige. Falls der fünfte Kontakt BB entsteht, wird auch dieser sein direkter Vorgänger. CC bleibt unsichtbar. Der Fall e = 0 bezeichnet vier Kontakte, e = 1 fünf. Schon die Wahl der zusätzlichen Verbindung gibt Information vor. Wir testen, was deren mechanische Umsetzung verlangt. Die neue Anordnung stellt keine Widerlegung der identischen Vergangenheiten von N657 dar.

## N670 · Das Vorzeichen am Leser

Für den Abstand D = t_Z − x★ > 0 liefert die Zählung der Zwischenorte wie in N650

    m_Z = 137/2 + (3+e) D² + 2(H₂+H₁₊ₑ+H₀)(x★+D)
        = c + 2bD + aD²,       R_Z = −m_Z (b + aD).

Hier gilt Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−v)² mit C = (1,−9,16,−8) und danach null. Der ältere Einsatz von B erhält beim zweiten BB keine neue Zeit. Stattdessen ändert sich die Zahl der Zwischenorte von B zu Z.

| e | a | b | c | m_Z bei D = 0,1 | R_Z bei D = 0,1 |
|---|---:|---:|---:|---:|---:|
| 0 | 17 | −4,791715 | 35,843756 | 35,055413 | +108,381352 |
| 1 | 52 | +24,662547 | 61,555170 | 67,007679 | −2 001,019968 |

Auf dem ganzen Testintervall 0,05 ≤ D ≤ 0,15 ist die erste Masse fallend, die zweite steigend. Die Randwerte liegen in (0,L) mit L = 280576/531. Die Vorzeichen unterscheiden sich überall. Für e = 1 ist R_Z bei jedem positiven D mit zulässiger Masse strikt negativ. Die Bedingung R_Z = 0 scheitert bereits am Leser. Das Signal wäre eine Kraft an einer Stütze, keine freie Uhr. Ein realer Sensor ist hier nicht enthalten.

## N671 · Welche Last kommt zurück?

Im Folgenden ist D = 0,1 gewählt. Jeder gelesene Kontakt erhält den Beitrag m_Z D, also rund 3,506 bzw. 6,701. CC bleibt unbelastet. Am festen Z lässt sich dieselbe Gegenkraft nicht für beide Fälle verwenden. [mechanik.py](mechanik.py) rechnet alle Reaktionen über die vollständige Ordnung nach. Die 118 geschützten Reaktionen, die 36 Zielreaktionen und die beiden p bleiben unverändert. Die früheren Stützen bleiben erforderlich. [mechanik.json](mechanik.json) enthält die Vektoren in der Reihenfolge der beiden Stämme, der fünf X und des Lesers. Inaktive Reserven stehen mit null im Vektor.

## N672 · Ein Gerät mit zwei Eingängen

Der statische Vergleich entscheidet noch keine Erreichbarkeit. Wir prüfen deshalb eine schwächere, vorbereitete Aufgabe. Beide Versuche starten mit AA, BB, CC, AA. Zwei Reservekoordinaten für X₅ und Z sind bereits vorhanden. Die 204 Zeiten t liegen bei t*, der gemeinsame Anschluss u bei null. Alle ruhen. Zwei interne Wege s₀, s₁ beginnen bei −1. Genau einer startet mit Geschwindigkeit √2, der andere ruht. Die Wahl des bewegten Wegs trägt ein von aussen eingesetztes Bit.

Auf Weg 0 läuft der Träger bis s₀ = 1 frei und aktiviert dann Z ohne X₅. Auf Weg 1 läuft er bis s₁ = 0 frei, aktiviert zuerst X₅ und anschliessend ab s₁ = 1 den Leser mit X₅. Bei 2 ist der jeweilige Vorgang abgeschlossen. Kein Weg setzt zwischendurch die Energie zurück. Die Anweisung für BB und die Auswahl der Leseranschlüsse haben dieselbe Quelle. Ein unbekanntes früheres BB wird dabei nicht detektiert.

## N673 · Feste Kopplungen und Vorspannung

Für die vier diskreten Lagen base, BB, Z0, Z1 verwenden wir wie in N641 die Potentiale V = −L²S/4096 und F = −∇V(t*). Eine inaktive Reserve hat keine Spalte. Die drei Übergänge sind base → Z0, base → BB und BB → Z1. Ordne ihnen in dieser Reihenfolge die Rampen h(s₀−1), h(s₁), h(s₁−1) zu. Dabei ist h(w) = w³(10−15w+6w²) zwischen 0 und 1 und ausserhalb konstant fortgesetzt. Mit den jeweiligen Differenzen Δ von Ende minus Anfang gilt

    V(t,s) = V_base(t) + Σ hⱼ ΔVⱼ(t),       F(s) = F_base + Σ hⱼ ΔFⱼ,
    a(s) = t* − F(s)/κ,                     κ = 10⁶,
    U = κ ‖t − u·1 − a(s)‖²/2,              W = V + U,
    T = (‖t′‖² + u′² + s₀′² + s₁′²)/2.

Die Bewegung folgt −∇W in der Hilfsvariablen λ. Der ruhende Weg bleibt wegen h′ = 0 in Ruhe. Gleichzeitig bewegte Eingänge sind ausserhalb des Versuchs. Die Zwischenpotentiale haben keine eigene diskrete X6-Ordnung.

## N674 · Grenzen während der Übertragung

Am Sollpunkt liefern die Federn genau −F(s), ihre Summenkraft verschwindet. Somit bleiben t und u unverändert. Auf jedem aktiven Abschnitt ist F eine konvexe Mischung seiner beiden Endvektoren. Die Spitzenlast bleibt durchgehend bei 22 324,012998 in der Reaktionsnorm, unter 25 000. Die maximale negative Kantensumme nach N603 beträgt 212 und κ > 2L·212. Aus (ξᵢ−ξⱼ)² ≤ 2(ξᵢ−δu)²+2(ξⱼ−δu)² folgt für feste Wege positive Krümmung quer zur gemeinsamen Translation. Das garantiert keine Stabilität bei Störungen der Eingänge.

## N675 · Arbeit bis zum Ausgang

Je Rampe sei Fᵢ der Anfangsvektor und f = ΔF. Am Sollpunkt ist U = ‖Fᵢ+hf‖²/(2κ). Die Schaltarbeit und die Beschleunigung des bewegten Wegs sind

    ΔW(h) = αh + βh²,       α = ΔV(t*) + Fᵢ·f/κ,       β = ‖f‖²/(2κ),
    s″ = −h′(α+2βh),        T_aus = T_ein − α − β.

| Rampe | ΔV | α | β | U am Ende | T am Ende |
|---|---:|---:|---:|---:|---:|
| base → Z0 | −783,395923 | −784,978656 | 2,365080 | 3 128,737666 | 783,613576 |
| base → BB | −624,323532 | −626,594441 | 1,696126 | 3 127,380535 | 625,898315 |
| BB → Z1 | +31,890855 | +22,101523 | 9,658279 | 3 127,249482 | 594,138513 |

Beide Wege starten mit U = 3 127,955319 und T = 1. Der Nullpunkt für V ist die gemeinsame Anfangslage. Bei den ersten beiden Tabellenzeilen gilt α+2β < 0, bei der letzten α > 0. Mit 0 ≤ h′ ≤ 15/8 folgt |s″| < 1 500. Die Energie T bleibt mindestens 1. Der Durchgang bis 2 dauert somit höchstens 3/√2 in λ. Die elf Kontrollstellen je Rampe in der Datei enthalten w, U, V−V_base, T und s″. Die Ungleichungen sichern auch die Zwischenwerte.

## N676 · Impuls und Verbleib des Bits

W hat keine explizite λ-Abhängigkeit. Daher ist T+W konstant. Die gemeinsame Translation von t und u erhält Σ tᵢ′ + u′ = 0. Jeder innere Weg kann als Relativkoordinate zweier Massen 2 mit ruhendem Schwerpunkt und Impulsen ±s′ dargestellt werden. Der bewegte Weg verlässt den Schalter bei e = 0 mit Geschwindigkeit über 39, bei e = 1 unter 35. Diese Trennung gilt nur für die berechnete Präparation. Auch der gewählte Weg selbst speichert das Bit. Der Träger läuft weiter. Auslesen, Abbremsen, Löschen und erneutes Laden sind nicht implementiert. Ihre Kosten bleiben offen. Die Endenergien beziehen sich auf die gewählte Energiekonvention der aktivierten Spalten.

## N677 · Gegenversuche

Beginnt der Leser erst nach BB mit T = 1 ohne Übernahme der bisherigen Bewegung, benötigt die letzte Rampe 31,759802 Einheiten. Der Endpunkt ist auf der Sollbahn unerreichbar. Wird bei vorhandener BB-Spalte stattdessen nur die Federänderung der Z0-Rampe verwendet, bleibt am Ende die Differenz der beiden Leserzuwächse als Fehlkraft. Sie trifft 29 Koordinaten mit einem Spitzenbetrag von 2 109,401319 an Z. Dieser Test vergleicht Kräfte an der Sollposition. Die Fehlbewegung wurde nicht simuliert. Bei zwei ruhenden Eingängen startet wegen der flachen Vorläufe keine Aktivierung.

## N678 · Was ist damit übertragen?

Der vorbereitete Schalter führt ein eingesetztes Bit über einen freien Vorlauf bis zu zwei unterscheidbaren Endlagen. Bei korrekter Ausführung stimmt es mit der zusätzlichen Belegung überein. Das ist eine gemeinsame Steuerung von Kontakt und Leser. Ein gescheiterter Kontakt würde die Eingangsanweisung nicht von selbst korrigieren. Der Aufbau erfordert beide Kennlinien, vorab installierte Stützen und Reserven. Er erzeugt weder eine unabhängige Empfangsbestätigung noch einen endogenen Signalweg im ursprünglichen Kausalset. Die Laufzeit in λ begründet keine Frist in physikalischer Zeit.


## N679 · Was könnte der Zweig speichern?

Wir prüfen die Zähler aus N616 für r = 1,8 bei gestützten Stämmen. Alle X haben dieselbe Zeit x★ aus N630, hängen direkt an je einem r links und rechts und sind untereinander unvergleichbar. Zunächst gibt es keine zusätzlichen Leser. Gefragt ist, welche Daten im fertig vorliegenden Zustand die sechs benannten Zähler bestimmen und welche davon einem späteren Entscheider tatsächlich vorliegen. Die Zähler enthalten keine Liste der bisherigen Partner.

## N680 · Zählen in der Ordnung

Wer die vollständige Ordnung samt Zweigzuordnung kennt, zählt an jedem r die unmittelbar darüber liegenden X. Ihre Zahl ist genau die Nutzung n dieses Zweigs. In der Vergangenheit von r ändert sich dadurch nichts. Bei festen alten Zeiten bleiben die Gewichtsgleichungen aller alten Orte gleich. Auch jedes X erhält dasselbe Gewicht M/L. Selbst die vollständige Liste dieser X-Gewichte verrät ohne Zuordnung nur deren Anzahl T. Bei T = 1 sind neun verschiedene Einsätze möglich.

## N681 · Welche Spur hinterlässt ein Kontakt?

Für einen Zweig ist ΔR die Reaktion gegenüber demselben Stamm ohne X. Jeder neue Kontakt liefert an r den Koeffizienten 1 und an q den Koeffizienten −9, denn zwischen q und X liegt nur r. Die übrigen X liegen ausserhalb dieser Intervalle. Mit der skalierten Masse M aus N630 folgt

    ΔRᵣ = n d,   d = M (x★ − r) ≈ 37,603669331
    ΔR_q = −9 n M (x★ − q) ≈ −377,301892665 n.

Das Vorzeichen gilt für die Uhrenreaktion. Die Gegenkraft der Stütze hat das umgekehrte Vorzeichen. Im Zahlenwert von d beschränken die Zeitintervalle von N619 die Abweichung vom gerechneten Mittelpunkt auf weniger als 10⁻¹⁷. [speicher.py](speicher.py) zieht dazu bei den Quadraten die Differenz der Argumente heraus und beschränkt die Summe ihrer Beträge durch vier.

## N682 · Unabhängige Gegenrechnung für N657

Wir bauen jeden Zweig ab der Uhr h auf, zählen die Zwischenorte direkt und summieren die Beiträge von X und Z als rationale Zahlen. Vorfahren vor h haben bereits mindestens vier Zwischenorte zu X oder Z und ändern diese Beiträge nicht. Ihre Werte sind in beiden Geschichten gleich. Die 45 sichtbaren Vorgänger im Ausschnitt stimmen mit allen Kanten, Zeiten und den geprüften Gewichten überein. Das zusätzliche BB liegt ausserhalb der Vergangenheit von Z. Der Entscheid wechselt bei identischer Sicht von Ja auf Nein. Zugleich unterscheidet sich R am linken und rechten B-Ende um genau d.

Die Kontrolle nutzt die Mittelpunkte für v und ℓ aus N619 und die gerundeten Zeiten aus N654 und N656. Für die verschobene Lage bleiben die Beträge von R am Leser und den gelesenen X unter 10⁻⁵. Das ist eine numerische Kontrolle. Die identische Sicht folgt exakt aus den gleichen Vorgängern und Zeiten bei jeder gemeinsamen Wahl der Parameter.

## N683 · Fünf Messorte genügen

Für T von 0 bis 111 verteilen wir auf jeder Seite T Einsätze so gleichmässig wie möglich. Jede Permutation ist durch vollständige Runden und anschliessendes Paaren der zusätzlichen Zweige erreichbar. Alle Paare von Profilen mit demselben T ergeben zusammen 704 Zustände. Fünf beliebige benannte r-Reaktionen mit bekannter Grundlast genügen, weil eine vollständige Seite die Summe T liefert. Der fehlende Zähler ist die Differenz zur Teilsumme der anderen Seite. Eine externe Gesamtzahl ist dabei entbehrlich.

## N684 · Vier Messorte reichen in dieser Klasse nie

Fehlt auf jeder Seite ein Zweig, kann genau das Paar der beiden verborgenen Zweige belegt oder die ganze Anordnung leer sein. Fehlen zwei auf derselben Seite, kann ein fester Zweig gegenüber wahlweise den einen oder den anderen nutzen. Damit scheitert jede feste Viererauswahl bereits vor der zweiten Annahme. Der vollständige Vergleich aller 64 Teilmengen gibt unabhängig von der konkreten Auswahl folgende Anzahlen verschiedener Messvektoren.

| Zahl fester r-Messorte | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Verschiedene Ausgaben | 1 | 38 | 112 | 260 | 482 | 704 | 704 |

Die Untergrenze gilt für feste Einzelabfragen der benannten r-Reaktionen ohne weitere Zustandsdaten. Ohne Zweignamen bleiben bei sortierten Profilen selbst mit sechs Werten nur 112 Fälle.

## N685 · Eine verteilte Kurzform

Links genügt ein voller Zähler a zusammen mit den beiden übrigen Resten modulo drei. Jeder zugehörige Wert liegt in {a−1, a, a+1}, wo alle Reste verschieden sind. Die linke Summe bestimmt m = ⌊T/3⌋. Rechts liegt jeder Wert in {m, m+1}. Zwei Paritäten bestimmen daher zwei Zähler, der dritte folgt aus T. Das funktioniert auch beim Stopp. Die fünf getrennten Ausgaben brauchen bei fester binärer Länge 6 + 2 + 2 + 1 + 1 = 12 Bit. Der Rundlauf rekonstruiert alle 704 Zustände. Er belegt keine optimale verteilte Bitzahl. Lokale Umrechnung, Adressierung und Zusammenführung sind vorausgesetzt.

## N686 · Wie gross darf ein Ablesefehler sein?

Bei exakt bekanntem d und Gesamtfehler pro Differenzwert strikt unter d/2 ≈ 18,801834665 in Modelleinheiten rekonstruiert Runden jeden gelesenen Zähler. Bei Gleichheit kann der Vektor genau zwischen der leeren Belegung und einer Einzelbelegung liegen. Dann ist auch mit sechs Messorten keine sichere Unterscheidung möglich. Dies gilt für unabhängig begrenzte additive Fehler im Maximumsnorm-Sinn. Für einen positiven Schätzwert d′ genügt die Bedingung |Fehler| + 37 |d′−d| < d′/2. Darin muss die Unsicherheit der Grundlast enthalten sein. Eine physikalische Messgenauigkeit wurde nicht bestimmt.

## N687 · Der Leser verändert das Signal

In N657 liegt zwischen jedem B-Ende und Z genau ein sichtbares X. Z fügt deshalb −9 mZ (tZ−r) zur Reaktion an diesem Ende hinzu. Bei den Zeiten aus N654 sind das rund −357,80, nach N656 rund −358,31. Das übersteigt neun einfache Zählschritte im Betrag. Die Differenz zwischen den beiden Geschichten bleibt d, weil der gemeinsame Leser gleich beiträgt. Die absolute Kalibrierung aus N681 ist nach dem Anschluss unbrauchbar, sofern man die zusätzliche Last und allfällige Zeitverschiebungen ignoriert.

## N688 · Grenze der Rekonstruktion

Die Nachfolgerzahl und die vollständige Reaktion verraten im vorgegebenen Zustand dieselben sechs Zähler. Beide Grössen hängen von Nachfolgern ab. Ein Leser mit der Vergangenheit aus N657 kann sie daraus nicht berechnen. Auch die an einer Stütze verfügbare Gegenkraft müsste ein physischer Träger erfassen, den richtigen Zweigen und demselben abgeschlossenen Stand zuordnen und rechtzeitig melden. Diese Übertragung samt Rückwirkung bleibt offen. Die Zahlen in [speicher.json](speicher.json) prüfen die Rekonstruktion und die Gegenbeispiele, keine autonome Fortschreibung.

## N689 · Prüfen und Wählen sind verschiedene Aufgaben

Die Regel N616 erhält einen Vorschlag. Wir untersuchen nun einen Erzeuger, der selbst eine zulässige Paarung wählen soll. Er darf versuchsweise sogar die gesamte 3×3-Matrix M der bisherigen Einsätze sehen. Der Eintrag Mᵢⱼ zählt die Kontakte zwischen i links und j rechts. Die Zeilen- und Spaltensummen geben die sechs Zähler wieder. Die Matrix ist ein stärkerer Eingang als diese Zähler. Wir gewähren ihn als obere Grenze dessen, was ein Auswerter dieser Inzidenzen wissen kann. Ein kausaler Kanal dafür wurde nicht konstruiert.

## N690 · Symmetrie als Entscheidungstest

Beide Seiten sind unterscheidbar. Auf jeder Seite dürfen die drei Zweige unabhängig umbenannt werden. Zusätzliche Uhren, Zufallsbits, zeitliche Reihenfolge, Startmarken und externe Partnerlisten stehen dem Erzeuger nicht zur Verfügung. Eine deterministische Regel muss unter Umbenennung dieselbe Umbenennung der Ausgabe liefern. Die 36 Paare von Permutationen (r,c) wirken auf die Einträge durch (i,j) ↦ (r(i),c(j)). Hier bezeichnet r eine Umbenennung, keine Zweigzeit.

Nach m ganzen Runden haben alle Summen den Wert m. Ein kompletter Vorschlag ist die Permutation p mit Kanten (i,p(i)). Er ist genau dann als äquivariante Wahl am Zustand M möglich, wenn für jede M erhaltende Umbenennung

    p(r(i)) = c(p(i))   für alle i.

Die Bedingung ist notwendig, weil der Eingang gleich bleibt. Sie genügt, weil man die Wahl von einem Repräsentanten durch Umbenennung übertragen kann. Zwei Wege zum selben Eingang unterscheiden sich um eine erhaltende Symmetrie. Wir nennen solche Wahlen invariant am gegebenen Zustand. Bei mehreren Möglichkeiten legt erst eine zusätzliche Regel fest, welche verwendet wird.

## N691 · Warum Teilvorschläge keinen Ausweg garantieren

Jede deterministisch gewählte Teilmenge muss ebenfalls unter allen Symmetrien des Eingangs fest bleiben. Das Addieren dieser Teilmenge bewahrt jede dieser Symmetrien. Bei mehreren Schritten gilt dies induktiv, also auch für deren Vereinigung bis zum Rundenende. Diese Vereinigung ist eine vollständige Paarung, denn jeder Zweig muss genau einmal vorkommen. Fehlt eine invariante vollständige Paarung, ist auch der Abschluss über Teilvorschläge unmöglich. Umgekehrt erlaubt N616 einen ganzen Dreier auf einmal. Die Aussage betrifft das Erreichen des Rundenendes. Ein einzelner Zwischenschritt kann trotzdem möglich sein.

## N692 · Ein scharfes Kriterium für die nächste Runde

Zwei identische Zeilen erlauben ihren Austausch bei unveränderten Spalten. Das widerspricht der Injektivität von p. Entsprechend scheitern gleiche Spalten. Sind alle Zeilen und alle Spalten jeweils verschieden, sind beide Projektionen der Symmetriegruppe in S₃ injektiv. Ihre Bilder sind durch (r,c) ↦ r beziehungsweise c isomorph. Jede solche Zuordnung ist durch eine Umbenennung p realisierbar. Bei Ordnung 1 ist die Wahl frei, bei 2 ordnet man die getauschten Paare und die Fixpunkte einander zu, bei 3 wählt man die passende Orientierung des Dreierzyklus. Bei 6 werden die drei Transpositionen permutiert. Konjugation durch S₃ realisiert alle sechs Permutationen dieser drei Erzeuger. Damit gilt c = p r p⁻¹. Dies beweist die Umkehrung für drei Zweige je Seite. [wahl.py](wahl.py) kontrolliert sie für jede geprüfte nichtterminale Klasse.

## N693 · Leerer Start und präparierte Folge

Am leeren Start bilden alle neun Kanten einen einzigen Orbit. Die einzige nichtleere invariante Menge enthält alle neun und ist unzulässig. Selbst bei Kenntnis aller Inzidenzen entsteht so kein erster Kontakt. Dagegen hat M = mP für m > 0 mit einer beliebigen Permutationsmatrix P genau eine invariante vollständige Paarung, P selbst. Denn nach Umbenennung ist M ein Vielfaches der Einheitsmatrix. Nur die Identität kommutiert mit allen Permutationen von drei Elementen. In allen sechs Startfällen mit m = 1 führt diese eine Regel über 36 weitere Dreierannahmen bis zum Stopp. Die erste Zuordnung ist hierbei bereits gegeben. Es werden 108 zusätzliche Kontakte rechnerisch zugeordnet. Kein Takt und keine mechanische Erzeugung dieser Orte sind damit gewonnen.

## N694 · Zwei Möglichkeiten nach H₄

Nach AA, BB, CC, AA sind nur B und C je Seite frei. Die vollständige Wiederholung BB und CC sowie der Tausch BC und CB sind beide invariant. N616 erlaubt beide. Wiederholung führt zu 2I und damit zur Fortsetzung aus N693. Beim Tausch werden die Zeilen B und C identisch. Die zweite Runde ist erfüllt, die dritte kann mit der untersuchten Sicht nicht mehr abgeschlossen werden. Nach H₅ bleibt nur CC und die Wiederholung ist gesichert. Hier dient die gesamte Inzidenz als Annahme. Der Leser mit der ursprünglichen Teilvergangenheit kann noch nicht einmal H₄ und H₅ unterscheiden.

## N695 · Wenn die einzige Wahl die Fortsetzung verhindert

Auch ein eindeutiger nächster Schritt genügt nicht. Seien J die Einsmatrix mit neun Einsen und I die Einheitsmatrix. Die zwei zyklischen Paarungen AB, BC, CA und AC, BA, CB ergeben M = J−I. Nur I ist unter den gemeinsamen Umbenennungen invariant. Nach Annahme erhält man J. Nun sind sämtliche Zeilen identisch. Der Verlust der Unterscheidbarkeit entsteht durch das Hinzufügen der fehlenden Kontakte. Er betrifft die Matrix ohne Rundenmarkierung. Eine aufgezeichnete Reihenfolge wäre zusätzliche Information.

## N696 · Vollständige Zählung an den Rundengrenzen

Wir starten bei null und addieren in jeder Schicht versuchsweise jede der sechs Permutationsmatrizen, einschliesslich extern gewählter. Für jede Spaltenpermutation sortieren wir die Zeilen und behalten die lexikographisch kleinste Tabelle. So werden genau Umbenennungen zusammengefasst. Als Kontrolle zählen wir die beschrifteten Matrizen je Klasse durch 36 geteilt durch die Grösse ihrer Symmetriegruppe. Die Summe pro Schicht stimmt mit einer zweiten Zählung überein. Für zwei Zeilen mit Summe m gibt es zunächst binom(m+2,2)² Möglichkeiten. Die dritte ist durch die Spaltensummen bestimmt. Höchstens eine Spalte kann überlaufen. Daher sind abzuziehen

    3 Σ (m−a+1)(m−b+1)   über 0 ≤ a,b ≤ m mit a+b > m.

Jede Matrix mit diesen Summen ist mit externer Wahl erreichbar. Für m > 0 schicken k Zeilen insgesamt km Einheiten in mindestens k Spalten. Nach dem Heiratssatz existiert eine vollständige Paarung in den positiven Einträgen. Subtraktion und Induktion liefern die Zerlegung. Die Rekursion erfasst somit auch Startlagen, die ein autonomer Erzeuger vom leeren Zustand aus nie erzeugen könnte.

## N697 · Vom Stopp zurückrechnen

Alle Klassen bei m = 37 sind bereits fertig. Für m von 36 bis 0 ist eine Klasse genau dann fortsetzbar, wenn mindestens eine invariante Paarung in eine fortsetzbare Klasse führt. Diese Rückwärtsrechnung konstruiert eine mögliche Politik auf den Klassen. Sie benötigt keine Kenntnis zukünftiger Ereignisse, setzt aber eine Auswahlvorschrift und den vollständigen aktuellen Eingang voraus. [wahl.json](wahl.json) dokumentiert die Schichten.

| Zustand der Klasse | Anzahl |
|---|---:|
| Keine invariante vollständige nächste Runde | 775 |
| Nächste Runde möglich, Stopp unerreichbar | 203 |
| Stopp aus früherer Runde erreichbar | 57 229 |
| Bereits am Stopp | 7 885 |
| Gesamte Klassen über m = 0 bis 37 | 66 092 |

Die 2 258 074 beschrifteten Matrizen sind weder Historien noch gleich wahrscheinliche Entwicklungen. Die Klassen unterscheiden sich von den 704 Zuständen zur Prüfung gegebener Vorschläge. Gezählt werden hier Inzidenzen an vollen Rundengrenzen einschliesslich aller zulässigen Präparationen.

## N698 · Entscheidung über den autonomen Versuch

Den geschlossenen physikalischen Folgelauf brechen wir vor der Simulation ab. Am leeren symmetrischen Start fehlt schon die erste deterministische Wahl in der geprüften Klasse. Bei präparierter Zuordnung fehlt der nachgewiesene Transport des benötigten Zustands. Die Schaltbahn N672 setzt das Bit voraus und hat keinen Mechanismus, der eine tatsächliche Annahme bestätigt. Eine erneute Vorgabe pro Kontakt würde die Fragestellung ändern. Die Rechnung auf Matrizen ist als bedingte Folge ausgeführt. Stochastische Erzeuger, Anlagen mit dynamisch unterscheidbaren Zweigen und zusätzliche verteilte Gedächtnisse bleiben offen. Der nächste physikalische Test müsste einen ausgefallenen BB-Kontakt bei unverändertem Startbefehl anhand eines kausal erzeugten Rücksignals erkennen und die Reaktion des Sensors mitbilanzieren.
