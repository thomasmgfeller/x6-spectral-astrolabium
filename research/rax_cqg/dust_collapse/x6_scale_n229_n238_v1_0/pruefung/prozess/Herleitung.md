# N232, N235, N236 · Wann finden alle einen Partner?

[Programm](test.py) · [Vollständiges Protokoll](Lauf.txt) · [Ausgangspunkt N224–227](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/83ce1658bf990412a429af0e40bb20154d72d52c/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/pruefung/ressource/Herleitung.md)

## N232 · Lokaler Versuch mit beidseitiger Wahl

Ein ungerichteter, endlicher, einfacher Graph beschreibt die **vorgegebenen** möglichen Partner der g-Orte für h. Eine Kante erlaubt eine gemeinsame Anfrage. Sie ist keine Kausalrelation zwischen den g. Jeder Teilnehmer kennt seine Nachbarn und kann Antworten desselben Nachbarn wiedererkennen. Namen oder Nummern werden nie zur Auswahl verwendet. Der vollständige Graph K₆ setzt insbesondere die Erreichbarkeit aller fünf anderen Teilnehmer voraus. Die Konstruktion erzeugt aus der Nachbarschaft Paaranfragen. Sie erklärt die Nachbarschaft selbst noch nicht.

1. Jeder freie Teilnehmer meldet den freien Nachbarn seinen aktuellen Grad, falls der Modus ihn benötigt. Er wählt nach der unten genannten Regel höchstens einen Nachbarn. Isolierte Teilnehmer scheiden unversorgt aus.
2. Er übermittelt für die aktuelle Runde jedem freien Nachbarn ein Ja oder Nein. Die Wahl bleibt für die Runde gesperrt. Zwei gegenseitige Ja bilden ein Paar. Beide Endpunkte markieren den Verbrauch dauerhaft. An der Verbindung wird das gemeinsame Paar als **ein** bestätigter Vorschlag geführt. Wiederholte Zustellung desselben Vorschlags bleibt wirkungslos.
3. Jeder teilt seinen bisherigen Nachbarn mit, ob er noch frei ist. Die nächste Runde beginnt lokal erst nach den nötigen Rückmeldungen aller bisherigen Nachbarn. Bereits ausgeschiedene Teilnehmer werden aus den Listen entfernt. Verspätete Wiederholungen sind durch Runde und Verbindung erkennbar.

Dies erfordert lokale Register, eine anfangs abgestimmte Runde, beidseitige Nachrichten samt Negativantworten, eine Fortschrittsannahme mit zuverlässiger, letztlich vollständiger Zustellung und dauerhafte Behandlung von Wiederholungen. Pro Verbindung und Runde genügt ein gemeinsamer Datensatz für die Paarbestätigung. Eine gemeinsame Geburt aus den beiden Bestätigungen bleibt eine Zusatzannahme. Wer aus jeder der beiden lokalen Bestätigungen einen eigenen Ort erzeugt, erhält bereits zwei. Der Versuch benötigt keinen zentralen Entscheider und keinen zentralen Test auf Vollständigkeit. Ein lokaler Teilnehmer kann dennoch im Allgemeinen nicht feststellen, ob alle anderen versorgt sind.

Die gesperrte Wahl schützt vor gleichzeitiger Doppelnutzung, denn für zwei bestätigte Paare am selben Endpunkt hätte er in einer Runde zweimal Ja senden müssen. Später verhindert der gespeicherte Verbrauch eine erneute Nutzung. Verzögerung ohne Zeitlimit verschiebt den Fortschritt. Die freie Umentscheidung nach einem Zeitlimit kann diese Sicherheit zerstören. Auf dem Dreierpfad 0–1–2 kann die verzögerte Bestätigung 01 mit einer neuen Bestätigung 12 kollidieren, wenn 1 vorzeitig seine Sperre aufhebt. Beim Warten nur auf positive Gegenzusagen blockieren auf dem Dreieck zwei von acht gleichgewichteten Wahlprofilen im Vollzyklus.

**Geltungsbereich.** Dies ist ein Nachrichtenmodell ausserhalb der unveränderten X6-Protokolle. Die Reihenfolge von Nachrichten ist keine Eigenzeit. Nachbarn, die im Ausgangszustand unvergleichbar sind, können sich im reinen X6-Modell nicht direkt austauschen. Bei tatsächlichen kausalen Nachrichten müssten neue Orte, deren Zeiten und die Änderungen aller Intervalle berücksichtigt werden. Siehe dazu den [separaten Einfügeversuch](../kontrolle/Herleitung.md). Das Hilfsverfahren selbst fügt keine Wirkung oder Energie hinzu. Effekte beliebiger physischer Nachrichtenketten sind NOT_RUN. Ein gezogener Partner ersetzt weder die Uhrgleichung für h noch die Prüfung der Folgeorte.

## N235 · Drei Regeln auf denselben Graphen

- **D** wählt den einzigen Nachbarn mit minimalem Grad unter den freien Nachbarn. Bei Gleichstand wartet der Teilnehmer.
- **U** wählt unabhängig und gleichverteilt unter allen freien Nachbarn.
- **H** wählt wie D, löst Gleichstände aber durch eine unabhängige Gleichverteilung unter den Nachbarn mit minimalem Grad.

In U und H werden bei jeder Wiederholung neue Lose gezogen. Unterscheidbare Nachbarn werden durch die Gleichverteilung absichtlich gleich behandelt. Die Gleichverteilung auf einem symmetrischen Orbit ist durch Umbenennungsinvarianz bedingt. Die gleiche Behandlung verschiedener Orbits in U, die Priorität bei H und die Unabhängigkeit sind zusätzliche Entscheidungen. Keine dieser Regeln wird aus der X6-Wirkung abgeleitet.

Sei M die Menge der gegenseitigen Wahlen, G−M der Graph nach **Löschen der Endpunkte** dieser Paare, und p(M) die Zahl der zu M führenden Wahlprofile geteilt durch die Gesamtzahl. Für jeden Knoten ist ein bestimmter endlicher Satz gleichwahrscheinlicher Ausgaben festgelegt. Das Produkt dieser lokalen Verteilungen ist normiert und das Abbild auf M erhält die Gesamtmasse. Für p(∅) kleiner als eins gilt

    T(G) = [1 + Σ über M≠∅ p(M) T(G−M)] / [1−p(∅)].

Für die Verteilung der endgültigen Paarungen entfällt die Eins im Zähler. Zu jeder möglichen Restpaarung werden die Paare M hinzugenommen. Ein kantenloser Graph benötigt keine weitere Runde. Unversorgte isolierte Knoten sind ein endgültiger Fehlschlag für die Vollpaarung. Bei D und p(∅)=1 ist der Zustand eine dauerhafte Blockade. Das Protokoll zählt dann die Zeit bis zum Eintritt in diesen Zustand, bei anfänglicher Blockade also null. Die Wartezeit bis zur Vollpaarung ist bei der Blockade unendlich.

Bei U und H gibt es in jedem Graphen mit Kanten eine positive Fortschrittschance. Wähle zum Beweis eine Kante mit minimaler Summe beider Endpunktgrade. Jeder Endpunkt zählt zu den Nachbarn kleinsten Grades seines Partners. Andernfalls hätte eine angrenzende Kante eine kleinere Summe. Damit können sich die beiden unter beiden Regeln gegenseitig wählen. Der geometrische Aufenthalt in einem festen Zustand hat endlichen Erwartungswert. Nach jedem Fortschritt sinkt die Zahl freier Teilnehmer um mindestens zwei. Auf jedem endlichen Graphen endet das Verfahren daher fast sicher und mit endlicher mittlerer Rundenzahl in einer maximalen Paarung. Eine vollständige Paarung kann trotzdem verfehlt werden.

### Vollständige Nachbarschaft

Für n freie Teilnehmer ist die Zahl der Mengen von k disjunkten Paaren

    B(n,k) = n! / [2^k k! (n−2k)!].

Fixiere k ausgezeichnete gegenseitige Paare. Alle übrigen n−2k Teilnehmer wählen noch beliebig. Ein Profil mit j gegenseitigen Paaren wird dabei binom(j,k) Mal gezählt. Die Zahl A(n,k) der Profile mit genau k Paaren folgt absteigend aus

    A(n,k) = B(n,k)(n−1)^(n−2k) − Σ über j>k binom(j,k) A(n,j).

Der Prüfer vergleicht die Rekursion mit der direkten Aufzählung bei sechs Teilnehmern. Unter 15 625 Profilen haben 7 360, 7 170, 1 080 und 15 jeweils null, eins, zwei und drei Paare. D blockiert auf K₆. U und H sind auf vollständigen Graphen identisch verteilt. Bei geradem n ist jede maximale Paarung vollständig. Bei ungeradem n bleibt genau ein Teilnehmer übrig. Die Verteilung ist invariant unter allen Permutationen. Weil diese auf vollständigen Paarungen transitiv operieren, hat jede der 15 Paarungen bei n=6 Wahrscheinlichkeit 1/15. Dies ist eine Verteilung auf **Zuordnungen der sechs Teilnehmer**, keine Aussage über 15 verschiedene unmarkierte X6-Ordnungen.

| Rundenfrist auf K₆ | Vollpaarung bis zur Frist | Noch aktiv |
|---|---:|---:|
| 1 | 0,096 % | 99,904 % |
| 2 | 8,753 % | 91,247 % |
| 3 | 40,653 % | 59,347 % |
| 6 | 90,564 % | 9,436 % |

Die mittlere Rundenzahl ist 118459/28101 ≈ 4,21547. Bei jeder endlichen Frist bleibt wegen möglicher aufeinanderfolgender Leerrunden eine positive Restchance. Ein Abbruch an der Frist verwirft diese Masse nicht rechnerisch. Der Prüfer führt bereits bestätigte Paare und die übrigen Teilnehmer bis zur Frist weiter. Die Rundenzahl sagt nichts über die verfügbare physikalische Zeit aus.

### Andere Nachbarschaften und ein gescheiterter Verbesserungsversuch

| Graph | D vollständig | U vollständig | H vollständig |
|---|---:|---:|---:|
| K₆ | 0, blockiert | 1 | 1 |
| Pfad mit 4 Knoten | 1 | 3/4 | 1 |
| Pfad mit 6 Knoten | 1 | 17/32 | 1 |
| Pfad mit 8 Knoten | 1 | 381/1024 | 3/4 |
| Pfad mit 10 Knoten | 1 | 34125/131072 | 9/16 |
| G₆ unten | 0 | 973/1521 | 0 |

D entfernt bei geraden Pfaden ab vier Knoten genau die beiden äusseren Paare. Der eventuelle Rest mit zwei Knoten liefert ein weiteres Paar. Deshalb gelingt die Vollpaarung auf allen geraden Pfaden. Die Vermutung, H erhalte diesen Erfolg, scheiterte im Test. Auf dem Achterpfad 0–…–7 wählt das mittlere Paar 34 sich mit Wahrscheinlichkeit 1/4. Zusammen mit 01 und 67 isoliert es 2 und 5.

G₆ besteht aus allen Paaren auf 0 bis 5 ausser 05, 13, 14, 23, 24. Die Knoten 0 und 5 haben Grad vier, alle übrigen Grad drei. 12 und 34 sind zwingende gegenseitige Wahlen unter D und H. Übrig bleiben 0 und 5 ohne Kante. Dabei wäre 01, 25, 34 eine Vollpaarung. Die bisherige Mindestgradregel ist daher selbst bei vorhandener Lösung nicht zuverlässig. Die Ausdehnung auf 2 bis 18 Teilnehmer bei K und auf 4 bis 10 bei Pfaden betrifft die Partnerauswahl allein.

## N236 · Was beim Vertauschen gleich bleibt

Bei fixierten Wahlprofilen entscheiden zwei Gegenmeldungen je Verbindung. Die Ergebnismenge hängt von den Meldungen ab, nicht vom Eintreffen der einen vor der anderen. Die Löschungen an verschiedenen bestätigten Paaren wirken auf disjunkten Teilnehmermengen und kommutieren. Mit vollständigen Nachbarmeldungen beginnt jeder Teilnehmer die nächste logische Runde mit derselben lokalen Nachbarschaft wie im synchronen Vergleich. Induktion liefert dasselbe Ergebnis für dieselben lokalen Zufallsfolgen und damit dieselbe Verteilung unter jeder zulässigen Zustellreihenfolge. Dies setzt verlässliche Rundenkennungen, keine Änderungen nach Sicht fremder Wahlen und keine vorzeitige Freigabe voraus.

Der Prüfer zählt für den Viererpfad 2 880 Wahl- und Zustellkombinationen. Ferner prüft er auf K₆, dem Sechserpfad und G₆ insgesamt 4 015 Anordnungen doppelter Bestätigungen über die möglichen Ergebnisse und Modi. Direktes serielles Annehmen noch freier Kanten ist ein anderes Verfahren. Auf dem Viererpfad liefern vier von sechs Reihenfolgen eine Vollpaarung. Bei gleichverteilter Reihenfolge ergibt das 2/3 gegenüber 3/4 bei U. Die Ausführungsregel ändert die Verteilung.

Für feste direkte Eltern und Zeiten ändern vertauschte Geburten unvergleichbarer h weder ihre Vorgängerideale noch die Anzahl der Zwischenorte in einem der beiden Ideale. Bei identischer Endordnung und unveränderten Zeiten und Gewichten sind daher auch die Wirkungsableitungen identisch. Verschiedene Paarungen auf K₆ lassen sich bei vollständig symmetrischen Zweigen durch Umbenennung ineinander überführen, sofern auch alle Folgedaten mitgeführt werden. Für verschieden markierte Zweige, nachrichtenabhängige Zeiten oder eine andere Endordnung folgt Lastengleichheit daraus nicht. Eine universelle Ordnungsunabhängigkeit der Gesamtentwicklung ist NOT_RUN.
