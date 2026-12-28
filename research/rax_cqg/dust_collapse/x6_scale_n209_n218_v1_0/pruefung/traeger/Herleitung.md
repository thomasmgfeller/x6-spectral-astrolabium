# N212–215 · Ein Abschlusszeuge für alle drei Paare

[Prüfer](test.py) · [Vollständige Ortsbilanz](Lauf.txt) · [Grundgleichungen N199–201](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/174cbc4f778a271a8b4e6ac5151300bef58f7555/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/pruefung/anschluss/Herleitung.md)

**Befund.** Ein Ereignis q kann alle drei Enden sehen und dabei im vorbereiteten Endzustand alle 18 Zielreaktionen verschwinden lassen. Die Gleichungen müssen hierzu vor dem Anbau ab 78 gemeinsam gelöst werden. Die Korrektur an e stammt unverändert von einem getrennten p, das keine Bestätigung erhält. Der neue Versuch liefert ein Existenzbeispiel zur Trennung dieser Aufgaben. Ein autonomer Regelkreis bleibt offen.

## N212 · Zwei Versuche mit unveränderter 87er-Vorbereitung

Im Folgenden bezeichnen kleine Buchstaben auch die Zeitabstände ab 13. Die Gleichungen der Vorserie gelten mit x = 1/64 und t = 1/4. Die sechs e, die drei h und je ein k und ℓ pro Paar gehören zur gleichen Elternkonfiguration wie bei 87 Orten. Die direkte Elternliste von p enthält weiterhin nur die sechs e. Für q über allen drei ℓ ist die Zahl der Zwischenorte ab e,f,g,h,k,ℓ der Reihe nach 5,4,3,2,1,0. Deshalb gilt

    M_q = 137/2 + 3[(q−w)² − 9(q−v)² + 16(q−t)² − 16(q−y)²].
    ΔR_e = ΔR_f = 0,    ΔR_g = −8(q−y) M_q.

Bei positivem M_q wirkt der erste solche Zeuge stets nachteilig auf bereits entlastete g. Jeder weitere Ort streng über q hat auch ab g mindestens vier Zwischenorte und kann diesen Fehler dort nicht berichtigen. Der Satz gilt für festgehaltene Zeiten und ausschliesslich solche weiteren Orte. Andere Seitenverbindungen fallen nicht darunter.

1. Gemeinsames q bei 2,6 sowie r über q bei 2,7. M_q ≈ 19,81049 ist zulässig. Das Folgegewicht scheitert mit M_r ≈ −71,39987. Die zugehörige formale Rechnung im Protokoll ist verworfen.
2. Getrennte qᵢ bei 2,6 je über einem ℓᵢ, dann einzelne rᵢ bei 2,7 je über ihrem qᵢ und s bei 2,8 über allen drei rᵢ. Die 94er-Ordnung ist zulässig. Es gilt M für qᵢ, rᵢ und s ungefähr 52,27016, 21,87338 und 66,69487. Die letzte Stufe kann die drei Abschlüsse bestätigen. Je g bleibt −1066,91451, während alle e und f entlastet bleiben.

## N213 · Lokale Annahme und ihre Grenzen

Die Vorserie erlaubt drei je doppelt vorbereitete Marken an den g. Alternativ nehmen wir hier eine bereits erfolgte Paarwahl als Zusatzdatum. Eine angebotene Gruppe beginnt über zwei passenden g, k folgt auf h, ℓ auf k. Der Korrekturort p ist mit allen diesen Orten unvergleichbar. Er akzeptiert das Angebot der sechs passenden e aus der festgelegten Zweigklasse. Eine Bestätigung q akzeptiert im getesteten Typensystem drei angebotene Enden ℓ genau dann, wenn jedes zwei g in seiner Vergangenheit hat und die Vereinigung sechs g enthält. Diese Mengenregel prüft nur die Rollen und Vorgänger innerhalb der vorgelegten Struktur. Die Rollen sind durch die vorgegebene Bauart festgelegt. Namen und Reihenfolgen spielen keine Rolle. Die Zeit wird je Rolle aus der gemeinsamen Vorbereitung entnommen. Die Ankunftszeiten werden im Ausfalltest nicht zur Ablehnung verwendet.

Im Normalfall sieht q 46 Orte, p nur 25. q belegt drei abgeschlossene disjunkte Paare, aber weder die Existenz von p noch die Abwesenheit weiterer Gruppen. Bei Wiederholung eines Paars als zweite Kette h′,k′,ℓ′ gibt es zwei gültige Angebote. Schon eines davon hat genau die alte Sicht, die zweite Kette ist für dieses Angebot unsichtbar. Das Programm testet die Fälle einer einzigen vorgelegten Liste und beider Listen getrennt. Die erste Auswahl ist ein Ausfallszenario, keine lokal bevorzugte Liste. Eine Garantie für genau ein Angebot, dessen Lieferung, die vorbereiteten Marken und präzisen Zeiten sind zusätzliche Annahmen. Das spätere p kann allein aus seinem grösseren Zeitwert keine Kenntnis von q ableiten. Die alten Protokolle bleiben in allen Fällen unangetastet.

## N214 · Störungen der neuen Präparation

Mit den unten gesicherten neuen Zeiten werden nur zukünftige Geburten variiert. Der vollständige Lauf enthält pro Szenario alle neuen und die 18 ausgewählten Reaktionen. Die 59 unveränderten Altwerte werden einmal ausgegeben. Identische Werte sind zusammengefasst. Die Störung um 1/100 betrifft jeweils die Geburtszeit des angegebenen Orts mit dort stationär gewähltem Gewicht. Das geänderte Ende liegt noch vor q.

| Szenario | Orte | Zielnullen | Beispiel einer verbleibenden Reaktion |
|---|---:|---:|---|
| Vollständig | 88 | 18 | q trägt +26,05301 |
| Eine Gruppe fehlt | 84 | 8 | e dieser Gruppe +938,11057 |
| Nur h der dritten Gruppe | 85 | 8 | e dieser Gruppe +1216,48012 |
| Nur h,k der dritten Gruppe | 86 | 10 | g dieser Gruppe −4681,47391 |
| Ein Paar doppelt, ein Angebot | 91 | 12 | e dieses Paars −938,11057 |
| Ein Paar doppelt, beide Angebote | 92 | 8 | e dieses Paars −938,11057 |
| Ein ℓ später | 88 | 10 | g des Paars +34,27424 |
| q später | 88 | 12 | jedes g +12,59308 |
| q fehlt | 87 | 12 | jedes g +24,13021 |
| q doppelt | 89 | 12 | jedes g −24,13021 |

Alle mehrfach vorkommenden Orte sind verschiedene, parallel angefügte Ereignisse. Beim fehlenden oder unvollständigen Paar gibt es keine zulässige Dreierliste für q. Die Nullenzahlen folgen aus unveränderten Summanden der Nominalgleichungen und den von null getrennten Störwerten. Bei zwei Angeboten erhält das verdoppelte Paar zwei Kopien aller h,k,ℓ,q-Beiträge. Sein f behält daher das Negative der ursprünglichen f-Reaktion, sein g das Negative der ursprünglichen g-Reaktion und sein e nur ein einziges p. Die übrigen g bekommen die zusätzliche q-Last. Diese Beispiele decken keine beliebigen Mehrfachfehler ab.

## N215 · Existenz der 88er-Lösung und vollständige Rechnung

Wir ändern die Präparation vor der Geburt von k,ℓ,p,q. N208 bleibt eine gesonderte Referenz. Als freie Entwurfswahl setzen wir M_q = 1. Dies ist ein kleines positives normiertes Gewicht, kein Naturgesetz. Für die bisherigen Funktionen aus N199–201 ergeben sich fünf Gleichungen

    B(y)=0,    F(y,v,w)=0,    G(y,v,w)−8(q−y) M_q=0,
    M_q−1=0,   E(y,v,u)=16tH−8vK+u(137/2+6u²)=0.

Die Zeiten v,w,q,u liegen bei 2,399775458144, 2,540561460777, 3,064834437856 und 4,685421363748. Der Ausgleich an g berücksichtigt q im Voraus. Das vorbereitete p trägt an jedem e rund +938,110568 bei. Die vollständigen Endwerte an h,k,ℓ liegen je Paar bei −2542,866240, +154,830234 und −2226,570509. An p und q bleiben −5628,663408 und +26,053010. Kein Gesamtgleichgewicht.

### Nachweis

Die Funktion D der fünf Gleichungen ist kubisch oder von geringerem Grad. Am rationalen Zentrum a aus certify() ermittelt das Programm die exakte Jacobi-Matrix J durch symmetrische Polynomdifferenzen mit Schritt 1 und 2. Es prüft mit Brüchen ‖J⁻¹‖∞ < 1 und ‖D(a)‖∞ < 10⁻³³. Auf dem abgeschlossenen Würfel um a mit Radius ρ = 10⁻²⁴ liegt der Betrag jeder zweiten partiellen Ableitung unter 10¹². Zur Kontrolle genügen in jeder Zeile höchstens 100 Terme der Form α d M oder α M mit |α| ≤ 100, d eine affine Zeitdifferenz vom Betrag unter 21, erste Ableitungen höchstens eins. Jedes M hat höchstens 100 Quadrate mit Koeffizientenbetrag höchstens 100. Damit sind |∂M| ≤ 420000 und |∂²M| ≤ 20000, woraus die angegebene Schranke durch die Produktregel folgt.

Die Abbildung z ↦ z − J⁻¹D(z) hat Lipschitzkonstante höchstens 25·10¹²ρ < 1/2 und verschiebt das Zentrum um weniger als ρ/2. Sie bildet den Würfel kontrahierend in sich ab. Der Fixpunktsatz sichert genau eine Lösung darin. Die y-Gleichung hat die bereits von N199 gesicherte eindeutige Wurzel im alten Intervall. Die alten Zeiten werden daher exakt beibehalten. Das Zertifikat behauptet keine globale Eindeutigkeit.

### Lesart der Ortsbilanz

Der Prüfer bildet die transitiven Vergangenheiten aus der gesamten Variante II. Er zählt für jeden Vorgänger alle strikten Zwischenorte, berechnet M und die entgegengesetzten Reaktionsanteile an beiden Enden. Freie Gewichte sind wⱼ = 1062 Mⱼ/(137·4096). Die vier vorgegebenen Stammgewichte werden mit einem Strich markiert. R bezeichnet den Beitrag der freien Wirkungsterme in der Normierung der Vorserie. Bei festem Stamm sind nur die Änderungen massgeblich. Alle M vor dem Anbau bleiben identisch. Die Summe sämtlicher Reaktionsänderungen inklusive neuer Orte ist durch die Paarform exakt null, auch relativ zu 78. Dies ist keine physikalische Energiebilanz.

Das Programm prüft Zahlen am rationalen Zentrum auf dem Gitter 10⁻⁴¹. Für die übrigen Anfangszeiten wird die alte Gleichung bis zu einer Gittereinheit eingeschlossen. Für den Referenzzweig gelten die Zeitboxen aus N208. Alle Zeitfehler sind höchstens ρ. Für weniger als 100 Orte, |c| ≤ 16 und Abstände unter 21 ist |M| < 710000. Die M-Fehler sind kleiner als 150000ρ. Je Reaktion entstehen weniger als 200 Summanden mit Fehler höchstens 16(2·710000 + 21·150000)ρ. Damit ist der Reaktionsfehler kleiner als 2·10⁻¹⁴ vor Dezimalausgabe. Für die auf acht Nachkommastellen gedruckten M und R genügt jeweils ein Radius 10⁻⁷. Sämtliche geprüften Gewichtsgrenzen haben ausreichenden Abstand. Die negativen und positiven gedruckten Nullen sind Rundungsreste. Der Existenznachweis beruht auf den Gleichungen und der Kontraktion.

Die Messung von Energie, ein Mechanismus zur erzeugenden Auswahl der Angebote, ein autonomes Zeitgesetz und Langzeitstabilität sind NOT_RUN.
