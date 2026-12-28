# N269–N278 · Vier Träger reichen ein Zeitbit weiter

[Prüfer](test.py) · [Lauf](Lauf.txt) · [Spaltenrechnung](../grad/kern.py)

**Befund.** Ein gerichteter Weg mit einer beobachtbaren Antwort und einer von der Länge unabhängigen Lastgrenze existiert in einer neu präparierten Familie. Vier zeitlich verschiedene Träger verbinden je zwei aufeinanderfolgende Sechserstämme. Die Leserregel, das Taktraster, das Anfangsbit, Zugriff und Vorräte sind Zusatzannahmen. Die Suche nach geeigneten Zeiten und Breiten war explorativ.

## N269 · Reicht die gemeinsame Brücke?

In der statischen Kontrolle verbinden zwei maximale Brücken drei Stämme. Unter den 299 Orten gibt es keinen gerichteten Weg von der ersten zur zweiten Brücke oder vom ersten Seitenort zur zweiten Brücke. Der Prüfer bildet hierzu die vollständige Vergangenheit. Alle lokalen Gleichungen können bestehen, während diese Übertragung unmöglich ist. Deshalb ändern wir die Elternlisten und prüfen die gesamte neue Ordnung.

## N270 · Vorschrift für die gerichtete Ordnung

Wir verwenden K disjunkte N239-Sechserstämme zu 99 Orten mit je vier fixen Anfangsgewichten von 1/8. Kein lokales s. Wir verschieben **alle** Uhren von Stamm j um j/20, beginnend bei j = 0. Bezug ist die bisherige Nullzeit 13. Jeder Stamm hat ein p bei u₆ ≈ 4,695648 sowie drei r bei 1,8 relativ zu seiner e-Zeit. Vier Träger je Stamm haben die lokale Zeit

    dᵢ = 4,701 + 0,001 i + 0,004 β + ηᵢ     i = 0,1,2,3
    β aus {0,1},    |ηᵢ| ≤ 0,0001.

Jeder Träger hat die vier örtlichen Eltern p,r,r,r sowie ab Stamm 1 alle vier Träger der vorigen Stufe als Eltern. Träger innerhalb derselben Stufe sind unvergleichbar. Die späteren Träger bestimmen keine früheren Zeiten. Die Liste hat 103K Orte. Dies ersetzt die maximalen Brücken des statischen Pfads vollständig. Das Starten der nächsten 99er-Präparation liegt zeitlich weit vor der Übergabe. Die Stammgeburt selbst ist damit nicht erklärt.

## N271 · Reagiert die nächste Stufe?

Der Prüfer setzt sämtliche Orte in die Wirkung ein und bilanziert auch alle Reaktionen früherer Orte. Sei m(d) die freie Schluss-Spalte über genau einem Stamm aus N239. Für einen Träger einer Folgestufe gilt

    M(d) = m(d) + Σᵢ (0,05 + d − dᵢ der vorigen Stufe)².

Für jeden alten Vorfahren der vorherigen Träger liegen mindestens diese vier Träger dazwischen. Die vier direkten Beiträge bleiben. Der Test vergleicht die Formel mit der vollständigen Zwischenortzählung und prüft die gerichtete Erreichbarkeit vom Anfang. Ein kontrollierter Eingriff hält den ersten Leser bei 4,701 fest. Ohne Zeitfehler ergibt der Wechsel des vorigen Bits von null auf eins

    ΔM = Σᵢ [(0,05 − 0,001i − 0,004)² − (0,05 − 0,001i)²] = −93/62500.

Das ist eine Wirkung des Eingangs auf die Spalte. Der Leser im Eingriff folgt absichtlich nicht der Kopierregel. Die Weitergabe in N274 benutzt die Elternzeiten. Die Variation leitet diese Regel nicht her.

## N272 · Breitenkontrolle

Wir verändern die Breite beider Stufen gemeinsam von eins bis fünf, stets mit allen vorhergehenden Trägern als Eltern und fortlaufender Slotnummer ab null. Die unabhängigen Zeitintervalle überdecken beide Bits und den Fehler. Die übrigen Zeiten sind exakt. Die erste Spalte von Stufe zwei wird in den Breiten eins und drei negativ. Bei Breite zwei liegt eine Trägerreaktion unter −35 765. Bei Breite fünf übersteigt eine ℓ-Reaktion 29 812. In den Fällen mit negativen Gewichten werden keine Reaktionswerte als zulässige Lösung gewertet. Nur Breite vier erfüllt alle Bedingungen dieses Tests. Eine globale Minimalität für andere Zeiten oder Elternlisten folgt daraus nicht.

## N273 · Einheitliche Lastschranke

Für vier Träger rechnet das Programm K = 1, 2, 3, 8 und 16 mit einem gemeinsamen Intervall je Slot, das beide Bits samt Fehler umfasst. Alle Gewichte liegen strikt zwischen null und eins. Die berechnete obere Schranke für den Betrag jeder Ortsreaktion ist 24 523,115. Für K = 16 bleiben 944 Vergleichswerte unverändert und 288 Zielreaktionen verschwinden. Die Rechnung benutzt nach aussen gerundete Intervalle und die Vorzeichenprüfung des Kerns. Die exakten Zielnullen folgen aus der N239-Lösung, der gemeinsamen Zeitverschiebung jeder Kopie und der Abschirmung von e,f,g gegen alle neuen Träger.

**Begründung für beliebiges endliches K.** Die Spalte einer späteren Stufe hängt neben dem eigenen Stamm nur von vier Vorgängerzeiten ab. Ein Ort im 99er-Stamm erhält spätere Beiträge nur von den vier eigenen Trägern. Jeder Träger erhält direkte zusätzliche Reaktionen ausschliesslich von vier Trägern der folgenden Stufe, sofern vorhanden. Deren Spalten benötigen ausschliesslich die Zeiten jener beiden Stufen. Jeder mögliche örtliche Fall kommt somit schon bei K = 1, 2 oder 3 vor. Die unabhängigen Zeitintervalle decken auch wechselnde Bits ab. Die Kontrollläufe für acht und sechzehn Stämme testen diese Wiederholung. Die Lastgrenze begrenzt weder die Anzahl der Präparationen noch den Zeitbedarf.

## N274 · Wie der Leser seinen Vorgänger findet

Wir setzen eine gemeinsame Uhrenrate, ein örtlich bekanntes e, sichtbare Trägermeldungen mit präzisen Zeitstempeln und einen Eingang für das erste Bit voraus. Ab Stufe zwei sucht die Regel in den lokalen Zeiten von 4,650 bis 4,660. Eine Meldung der vorigen Stufe liegt zwischen 4,6509 und 4,6581. Alle anderen Stufen liegen ausserhalb. Das ist eine eindeutige **zeitliche** Auswahl im vorbereiteten Angebot unter der Annahme, dass alle Kandidaten rechtzeitig sichtbar sind.

Der Leser fordert genau die vier passenden Slots eines Bits. Die acht erlaubten Bänder um die um 0,05 vorgezogenen Sollzeiten sind paarweise disjunkt. Der kleinste Abstand ihrer Zentren ist 0,001, die Summe zweier Radien 0,0002. Er gibt nur ein vollständig bestimmtes Bit weiter. Die Prüfung umfasst beide Bits, 16 Kombinationen der Fehlerränder und 24 Empfangsreihenfolgen, insgesamt 768 Fälle. Ein gesonderter Durchlauf reicht die Eins über 16 Stufen weiter. Die Ordnung allein erzeugt weder das gemeinsame Raster noch den Zugang zum Angebot. Der Prüfer trägt die so eindeutig beschriebenen Eltern direkt in die Ordnung ein. Ein zusätzliches Such- oder Messgerät mit eigener Wirkung wurde nicht konstruiert.

## N275 · Einmaligkeit und Symmetrie

Genaue Wiederholungen derselben markierten Meldung sind im Leser idempotent. Widersprüche führen zum Stopp. Der Test fügt jeder der 768 Eingaben einmal ein identisches und separat ein widersprüchliches Signal hinzu. Ein zusätzlich angenommenes atomisches Register je Ausgangsslot verbraucht das Recht beim ersten erfolgreichen Abruf. Alle 16 vierstelligen Abruffolgen mit zwei Slotnummern werden kontrolliert. Bei Mehrfachaufrufen ohne dieses Register fehlt die Einmaligkeitsgarantie. Physisch verschiedene, gleichzeitig und identisch markierte Kopien sind so nicht unterscheidbar.

Warum die neue Präparation wesentlich ist, zeigt die symmetrische Gegenklasse. Identische isolierte Stämme ohne unterscheidende Zeitversätze oder Herkunftsmarken erlauben alle Permutationen. Jede gerichtete Verbindung zwischen verschiedenen Stämmen hätte dann bei deterministischer umbenennungskovarianter Wahl alle gerichteten Paare als Bahn. Ein einzelner gerichteter Pfad lässt sich daraus für K ≥ 2 nicht auswählen.

## N276 · Fristen und Kosten

Das späteste örtliche p liegt vor 4,6957. Bis zum frühesten Ausgang bei 4,7009 bleiben mehr als 0,0052. Ab Ende des Empfangsfensters bleiben mindestens 0,0409. Diese Reserven sind Anforderungen an eine mögliche Zustellung und Verarbeitung, keine gemessenen Laufzeiten. Für das Beispiel einer globalen Frist 5,50 gilt

    spätestes Ende = 4,7081 + (K − 1)/20.

K = 16 erreicht 5,4581. K = 17 erreicht 5,5081 und verfehlt selbst mit dem frühesten letzten Slot 4,7039 + 0,8 die Frist. Die Freigabe des Kettenendes für beliebige K benötigt mitwachsendes Zeitbudget.

## N277 · Ressourcenbilanz unter expliziter Flussregel

Wir setzen die Bilanzgrenze an den vier örtlichen Eingängen p,r,r,r. Bei B verfügbaren Einheiten je Stamm speist jeder dieser vier Orte B/4 ein. Jede ausgehende direkte Kante von Eingängen oder Trägern trägt B/16. Die erste Stufe sendet den Eingang vollständig weiter, jede innere Stufe entnimmt den früheren Bestand und reicht den Betrag B weiter. Die letzte Stufe entnimmt alles. Der Prüfer bilanziert jede Trägerposition und prüft die Gesamtentnahme KB. Für K = 1 entfällt die Weitergabe.

Vier mal vier örtliche Eingangskanten fordern bei strikt positiven ganzen Einheiten mindestens 16 je Stamm. Der Ansatz erreicht 16. B = 6 benötigt bei gleicher Aufteilung 3/8 je Kante. Es gibt weder zusätzliche Einheiten aus Wiederholung noch eine Identifikation dieser Flüsse mit den signierten Reaktionen. Eingangsvorräte und Entnahmen sind deklariert, ihre physische Entstehung und Energie bleiben offen.

## N278 · Ausfallgrenze und Entscheidung

Bei einer oder zwei fehlenden Eingangsmeldungen stoppt der Leser. Dies wird für sämtliche Auswahlen bei Bit null getestet. Die gleiche Bedingung folgt unmittelbar für Bit eins. Als Gegenprobe entstehen in einer neuen Zweistufenordnung der letzte oder die letzten zwei Träger der ersten Stufe gar nicht. Werden die vier nachfolgenden Träger dennoch mit den übrigen Eltern erzeugt, wird bei einem Ausfall das erste Folgegewicht negativ. Bei zwei Ausfällen steigt eine ℓ-Reaktion über 61 462. Das Löschen geborener Orte oder eine dynamische Reparatur ist damit nicht modelliert.

**Entscheidung.** Der gerichtete Zeitkanal mit vollständiger Trägerwirkung besteht unter den offengelegten Bedingungen. Bei unvollständiger Eingabe bricht er ab. Die Entstehung der Präparation, eine physische Ausführung der Leser- und Sperrregel und ein aus der Wirkung gewählter Takt bleiben offen. Keine Freigabe einer physikalischen Kinetik oder von P3.
