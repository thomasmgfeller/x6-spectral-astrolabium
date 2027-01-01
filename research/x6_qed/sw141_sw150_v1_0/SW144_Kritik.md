# SW144 · Könnten höhere Verstärkung oder exakte Ankunftszeiten helfen?

[Vorabplan](Pruefplan.md) · [Eigenständige Rechnung](kritik144.py) · [Daten](kritik144.json)

## Prüfpunkt 1 · Ist die Folge trotz fester Last zugelassen?

Wir prüfen beide Thesen mit einem eigenen, stetig differenzierbaren Signal. Bezug ist die [vollständige 5-ns-Pflichtkontrolle](../sw131_sw140_v1_0/SW134.md) mit 36 000 IDs, P nominal und J bei +16 ps. Ändere jeweils nur den ersten START an Adresse 23 oder 26. Zeit x in ps relativ zur ankommenden Anforderung. Die Spannung v₀ ist auf den Logikhub U normiert. Sei b der intakte Wert, 0 bei 23, 1 bei 26. Am [Arbeitspunkt aus SW134](../sw131_sw140_v1_0/SW134_Kritik.md) mit R = 25 Ω und C_D = 40/ln(2) fF gilt auf [−20,20] die Schranke |v₀−b| ≤ 2⁻¹³⁸⁰. Die erste Lage folgt auf Ruhe, die zweite liegt über 1400 ps nach der letzten regulären Querung. Der Rest in der zweiten Lage muss nicht null sein.

Wähle 0 < d ≤ 1/2 ps, r = |x|/d. Für r ≤ 1 setze

    g(x) = (3/4)(1−r)²(1+2r),     v₁(x) = v₀(x) + (1−2b)g(x).

Sonst gilt g = 0 und v₁ = v₀. Es gilt 0 ≤ v₁ ≤ 1, die Spannung bei x = 0 liegt strikt auf der anderen Seite der Schwelle. g und g′ verschwinden an beiden Rändern. Die grösste Steigung im Betrag ist 9/(8d). Der fehlerhafte C-Zweig kann im Modell zur normalen Ansteuerung einen inneren Störstrom

    i = (1−2b) U (C_D dg/dt + g/R)

liefern bzw. aufnehmen, hier t in Sekunden und C_D in Farad. Subtraktion der beiden Knotengleichungen bestätigt v₁ exakt. Der Störstrom ist stetig und für jedes feste d endlich. Weder der nominale Widerstand noch die Kapazität, der äussere Anschluss, die Versorgungsspannung oder die Last eines Melders ändern sich. Der Knoten kehrt exakt zurück. Insbesondere verschiebt sich keine spätere reguläre Querung, auch nicht weit unter der Zeitauflösung.

Die kritische Annahme steht in [SW101](../sw101_sw110_v1_0/Pruefplan.md) und [SW131](../sw131_sw140_v1_0/Pruefplan.md). Die beliebige interne C-Störung umfasst gelieferte D-Verläufe. Die Rechnung beschreibt einen möglichen **Fehlerterm** in dieser Klasse. Sie setzt keine Stromquelle im intakten Aufbau voraus. Bei einer Beschränkung auf einen ausschliesslich über R gespeisten Binärtreiber wäre dieser Zeuge nicht zulässig. Sein Spitzenstrom wächst für d gegen null ohne Grenze. Schon bei d = 1/2 ps beträgt allein der maximale kapazitive Anteil pro Volt Hub rund 130 mA. Die Folge belegt keine technische Erzeugbarkeit beliebig kurzer Pulse in einem konkreten Bauteil. Für eine engere Fehlerklasse wären etwa Strombegrenzung, Rückwirkung auf die Versorgung und deren Überwachung neu zu begründen.

Exakte Integration auf beiden Hälften gibt

    ∫ |v₁−v₀| dx = (3/2)d ∫₀¹ (1−3r²+2r³) dr = 3d/4.

Das ist die gesamte Fläche einschliesslich Erholung. Schon mit der festen Pflichtkontrolle hat sie Infimum null. Die Folge benötigt weder eine unbestimmte Schwellenentscheidung noch einen regulären Übergang nahe der Probe. Das widerlegt A.

## Prüfpunkt 2 · Bleibt die alte Aufzeichnung wirklich gleich?

Der C-Zweig setzt aus 00 die Schiene für b frisch und hält Q unverändert. Das ist eine zweite Wirkung in derselben [Fehlerdomäne](../sw111_sw120_v1_0/Pruefplan.md). Die Zelle wird regulär zurückgestellt, die Quittung von E ist echt. Ein Defekt von E oder einem der Zusatzmelder wäre ein anderer Fall. Ein reiner Schreibfehler bei intaktem D würde in dieser Kontrolle den Vergleich mit Q verletzen. Ein ausbleibendes Setzen scheitert an E. Bei korrekter Übernahme des geänderten D würde hier bereits J widersprechen.

* Die gesamte zusätzliche Flankenaktivität dauert höchstens 2d ≤ 1 ps. Sie hinterlässt keine Bestätigung nach 40 ps, keinen laufenden F-Hinweis ab 2 ps und keine Abweichung am J-Abgriff bei +16 ps.
* Selbst für sämtliche erlaubten Fensterlagen betragen die zusätzlichen Mittelwertabweichungen höchstens 3/64 bei V und 3/256 bei L und beim 32-ps-Betragsfenster. Mit gesundem Rest und ±0,02 bzw. ±0,01 bleiben diese Werte strikt unter 1/4 bzw. 1/16. Die ausgegebenen Codes bleiben gleich. Der Bezug auf das durch P benannte Plateau ergibt wegen 0 ≤ v ≤ 1 entweder v oder 1−v als Integrand. Eine zweite unabhängige Information über das wahre Bit entsteht dadurch nicht.
* Wie in [SW124](../sw121_sw130_v1_0/SW124_Kritik.md) können beide Schienenereignisse bei +105 und +565 ps, alle Abfragen von E und alle Meldertermine identisch liegen. Ein heimlicher Zugang zu laufenden, später verworfenen Flankenkandidaten wäre eine Änderung der Schnittstelle. Alle anderen Proben liegen ausserhalb der lokalen Störung. Es gibt keine Änderung der elektrischen Belegung oder des Plans.

## Prüfpunkt 3 · Beliebige endliche Bank im Sinne von SW141

Die Bank wird **zuerst** festgelegt. Für Ausgang j sei Mⱼ die endliche Betragsgrenze des Gewichts einschliesslich etwaiger Normierung, εⱼ > 0 der Fehlerradius. Für die ungestörte und gestörte ideale Anzeige z gilt

    |z₁ⱼ−z₀ⱼ| ≤ Mⱼ · 3d/4.

Die umgekehrte Dreiecksungleichung liefert das auch für den Betragsabstand zu jeder gemeinsamen Referenz. Vorzeichenwechsel im Gewicht, abgeschnittene Fenster und eine beliebige endliche Verstärkung sind zugelassen. Die Referenz ist bei beiden Eingaben gleich, weil sie nur auf gemeinsamen Vorgaben beruht. Auch der tatsächlich gespeicherte Wert ist gleich.

Wähle d so klein, dass für jedes Mⱼ > 0 die rechte Seite strikt kleiner als εⱼ ist. Endlichkeit der Bank genügt, selbst wenn sie sämtliche Adressen der Vollserie umfasst. Bei Mⱼ = 0 ist keine Anpassung nötig. Setze den intakten Anzeigefehler auf null und im gestörten Verlauf je Fehler auf z₀ⱼ−z₁ⱼ. Dies ist **eine gemeinsame zulässige Wahl** nach dem kartesischen Fehlervertrag. Die Fehler sind Messunsicherheiten innerhalb der Grenzen intakter Geräte. Kein zusätzlicher Komponentenausfall, keine Behauptung einer typischen Fehlerverteilung. Die Anzeigewerte stimmen bereits vor jeder Codierung exakt überein, auch am Rand eines Quantisierungsintervalls.

Damit stimmen alle Ausgaben bis zur Entscheidung einschliesslich Lieferung, Alarmen, Fristen, Bindung und Rücklesung überein. SW16 erhält in beiden Fällen dieselben 36 000 Ergebnisse. Die intakte Serie muss nutzbar sein, die Freigabe der gestörten würde das falsche Bit zulassen. Dieselbe zulässige Beobachtung erzwingt widersprechende Entscheidungen. Das widerlegt T für jede solche Bank.

Die Reihenfolge der Quantoren ist wesentlich. Für eine einzelne bekannte Pulsdauer könnte man die Verstärkung erhöhen. Hier gibt es **für jede feste Bank** ein passendes Paar. Null Messfehler als zwingende Bedingung, exakt gemeinsame additive Fehler mit fehlerfreier Differenz, eine ideale Punktprobe, zusätzliche unbeschränkte Ereignisinformation oder Strommessung am Defekt gehören nicht zum Beweis. Ein L¹-Abstand mit Infimum null allein wäre für T ungenügend.

## Unabhängige Kontrollen

Das Programm prüft mit rationaler Arithmetik die Stammfunktion gegen die stückweise exakte Simpson-Regel, die Fenster- und Fehlerränder für beide Polaritäten sowie fünf Banken bis zur Gewichtsschranke 10⁴⁰ bei Fehlerradius 10⁻⁴⁰. Letztere sind mathematische Belastungsfälle. Auch dort lässt sich die Anzeige mit 3/8 des Fehlerradius oder weniger angleichen. Ohne zugelassenen Fehler würde bereits das exakte volle Integral diese einzelnen Pulse trennen. Die lokalen Kontrollen ergänzen den separaten Vollserienversuch.

```sh
python3 -IBS kritik144.py | cmp - kritik144.json
```
