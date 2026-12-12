# X6 · CST-DUST · Etappe 2.5 · Mathematischer Nachweis

Stand 12. Dezember 2026. Das Ergebnis gilt für das modifizierte stationäre Modell N25 und N26 der Etappen 2.4.3 bis 2.4.5. Es betrifft eine endliche Zeitprüfung. Die Kennzeichnung «innen» bezeichnet das Bestehen der jeweils genannten Bedingungen. Alle Zeitwerte stehen in Modell­einheiten.

## 1. Messfrage und benutzte Daten

Sei T = N−1 und E die strikte transitive Ordnung. Für y7 > y3 seien

    L = (17 y3 + 15 y7)/32,    B = (15 y3 + 17 y7)/32.

Früh zu prüfen sind y21 ≥ L, y21 ≤ B und y19 < L. Das vollständige Kriterium fordert zusätzlich alle zu 21 unvergleichbaren Zeiten ausserhalb von [L,B] und yj > B für 23 ≤ j < T. Die Referenz rechnet mit den eingeschlossenen Feldern und der Uhr 7. Das externe Messverfahren vergleicht Berichte an 7 und T über die beiden gemeinsamen Marken 3 und 19 gemäss 2.4.5. Im Hauptversuch fallen die Referenzurteile beider Kriterien zusammen. Diese empirische Übereinstimmung ersetzt keine der zusätzlichen Bedingungen.

Die neuen Übertragungen benutzen unveränderte Boxen und Geräte aus dem Originalarchiv. Die Hauptliste enthält 2 080 Einträge. 800 haben feste Felder, davon 160 Referenzen und 640 Anzeigestörungen. 1 094 weitere Zeilen haben eine zertifizierte Neulösung. 186 alte Aufträge blieben ohne verwendbare Feldbox. Die Nachanalyse von 2.4.5 erklärt diese 186 lokal auf den untersuchten Lösungsbögen. Ein globaler Ausschluss folgt daraus nicht. Kein als unzulässig ausgewiesener gelöster Fall liegt vor. Alle 1 894 gültigen Zeilen, einschliesslich der wiederholt verwendeten Felder, werden gewertet. Die 384 Schnitte bei 1/32768 und die zwölf bei 1/4096 bilden zwei separate Wiederholungsgruppen, teils mit bereits untersuchten Lösungen.

## 2. Kausale Reichweite

Die Hasse-Kanten sind die Paare i ≺ j ohne k mit i ≺ k ≺ j. Die Wegsuche liefert in beiden Ordnungen von 2 nach 21 allein

    2 → 15 → 16 → 19 → 21.

Alle Lösungseinschlüsse haben genau die Nullgewichte 15,17,20,22. Die Regel P lässt nur positive Knoten zu. Sie sperrt jede Weitergabe von 2 nach 21. Auch von 0 und 1 existiert kein solcher positiver Weg. Das Ergebnis betrifft Nachrichten auf unmittelbaren Kanten. Es schliesst beispielsweise keine Theorie mit Übertragungen über beliebige vergleichbare Ereignisse aus.

Weder 3 noch 7 ist ein Vorgänger von 21. Das spätere Auslesen beider tatsächlichen Werte kann 21 im gegebenen Netz nicht helfen. Es existiert nicht einmal ein gemeinsamer Nachfolger von 7 und 21. Die externe Auswertung hat keinen Rückkanal.

## 3. Regel S und Speicherbilanz

S ergänzt an 15 ein passives Register. Der Zustand eines Eingangsplatzes ist leer oder ein Paket mit den digitalen Ausgangsdaten und zwei parallel übertragenen Pulsbreiten. Die Belegung nᵢ ist null oder eins. An 2 liegen die von 0 über 1 zu 2 weitergegebenen Zähler und die vorbereiteten Sollwerte vor. Bei 19 kommt allein der lokale Zähler hinzu. Die Uhr von 21 wird beim Auslesen vor Ort ergänzt. Speicherung an 15, 16 und 19 erfolgt bis zum zugehörigen lokalen Ereignis. Bei 21 wird verbraucht. Die Zwischenzustände sind Modellannahmen an den Übertragungselementen. Sie erzeugen keine neuen Elemente der Ordnung.

Für jeden Schritt i → j wird das Paket bei yᵢ ausgelesen und der Platz geleert. Bei erfolgreicher Fertigstellung vor yⱼ erhält j das Paket. Bei Verlust oder verpasster Frist wird es ausgebucht. Formal für eine belegte Quelle und einen leeren Zielplatz, unter Einbezug des gerade reisenden Pakets während des Transports,

    nᵢ⁺ = nᵢ⁻ − 1,    nⱼ⁺ = nⱼ⁻ + χ,    D⁺ = D⁻ + (1−χ).

χ ist eins bei rechtzeitiger und vollständiger Zustellung im Übertragungssinn. Die inhaltliche Prüfung am Empfänger ist ein eigener Schritt. D zählt abgeschlossene Verluste und Verwerfungen. Nach jedem Schritt und am Ende gilt

    Σ nᵢ + n_unterwegs + D + n_verbraucht + n_blockiert = 1.

Die Endbilanz wird je Versuch geprüft. Im Verlusttest fällt die Verbindung 15 → 16 aus. Im Verspätungstest erhält 2 → 15 zwei zusätzliche Zeiteinheiten. Eine fehlende Kontrollbreite verhindert die inhaltliche Freigabe. Der Speicher enthält keine Staubladung, w15 bleibt null. Die Gleichung bilanziert Nachrichten. Sie begründet keine Energie-, Impuls- oder Massenbilanz. Das Modell hat keine Rückwirkung auf die stationären Felder. Bei einer solchen Rückwirkung wären die Gleichungen neu zu formulieren und zu lösen.

### Zweite Auslese der Sollstellungen

Die Einstellungen a,b für 3 und 7 werden aus dem vorbereiteten Plan übernommen. An 2 wird vor jeder absichtlichen Vertauschung eine parallele Auslese modelliert. Die nominalen Breiten in Einheiten τ = 2⁻²⁷ sind

    A = 2048 + 2²¹ (a − 19/6),    Bp = 32768 + 2²⁶ (b − 7).

Sie sind auf dem Archivgitter ganzzahlig und positiv. Die erste Breite ist höchstens 3584, die zweite höchstens 50176. Der Ursprung und jede der vier Kanten verändern die jeweilige Breite um höchstens 1/32 Einheit. Simuliert werden reproduzierbare Abweichungen auf einem Gitter von 1/64. Die Übergangsregel ist Wⱼ = Wᵢ + εᵢⱼ. Die Schranke nach vier Kanten beträgt 5/32. Der Empfänger fordert für jede nominale Breite |64 W − 64 W_soll| ≤ 10. Schon eine Abweichung um eine ganze Breiteneinheit kann innerhalb der Schranke nicht verdeckt werden, denn 2 · 5/32 < 1. Damit sind alle verschiedenen Sollpaare im Raster unterscheidbar, sofern die zweite Ablesung intakt bleibt.

Die Breiten sind eine zusätzliche physikalisch interpretierbare Modellgrösse. Ihre Eichung, Stabilität und Unabhängigkeit von Schreibfehlern sind vorausgesetzt. Sie werden aus denselben ursprünglichen Einstellungen gewonnen. Sie bezeugen weder die Realisierung der Sollzeiten am Rand noch die Fehlerfreiheit der Quelle. Beide Signale durchlaufen denselben Weg. Der Test mit gleichzeitig vertauschten Sollwerten und Breiten zeigt genau diese Grenze.

Die parallelen Pulse laufen mit einer Grundverzögerung 2⁻¹² und benötigen nach dem längeren Puls weitere 2⁻¹² zur Prüfung. Die maximale Dauer pro Kante ist

    d_max = 2⁻¹¹ + (50176 + 5/32) · 2⁻²⁷ < 0,000863 < 2⁻¹⁰.

Im Hauptlauf ist der kleinste untere Zeitabstand grösser als 0,1987409 auf 19 → 21. Selbst mit der konservativen Dauer 2⁻¹⁰ bleiben dort über 0,19776 Einheiten. Auf 2 → 15 beträgt die kleinste Reserve nach tatsächlich modellierter Dauer über 0,96463. Die grösste erforderliche Haltezeit an 15 liegt unter 1,00486. Das Archiv protokolliert die Fertigstellungszeit, den Zeitpunkt der lokalen Weitergabe und die zugehörigen Radien. Wartezeiten werden nicht mit Laufzeiten gleichgesetzt.

## 4. Früher Leser und Ausfallkontrollen

Der eigenständige Leser erhält nach dem simulierten Transport nur das Paket, den lokalen Zähler und die Angabe, ob die Breiten geprüft werden. Letztere ist nur in einer Negativkontrolle ausgeschaltet. Die beiden Kennungen im Paket betreffen Uhrenprotokoll und Sollwort. Der Leser prüft ihre Gleichheit. Er kennt keine Tabelle, die eine Kennung in einen Lösungszweig übersetzt. Das Protokoll ist intern getrennt. Es gibt keine externe Verblindung oder unabhängige Verwahrung.

Die Zähler erfüllen zᵢ = g(yᵢ−y₀)+o+εᵢ mit |εᵢ| ≤ 2, g ≥ 2²⁷ und y₁−y₀ = 1. Für d = z₁−z₀ > 4 und u = zᵢ−z₀ schliessen die vier Werte (u±4)/(d±4) die normierte Zeit ein. Der Kontrollwert p = y₂−y₀ muss im berechneten Intervall liegen. Die Sollzeiten haben Unsicherheit ±2⁻¹⁸. Beide Fensterschwellen erben dank positiver Koeffizienten mit Summe eins dieselbe Unsicherheit. Eine strikte Verletzung genügt zum Ausschluss. Überlappungen ohne Veto lassen die Konjunktion offen. Die Intervalle erlauben Aussagen für den vorgegebenen Fehlervertrag. Die Anzahl entschiedener Fälle hängt von den verwendeten Geräten und Störungen ab.

Die frühe Ausgabe stimmt bei den regulären Messungen vollständig mit der früher lediglich unterstellten Ankunft aus 2.4.5 überein. Bei 897 Fällen lautet sie innen, bei 712 aussen, bei 285 offen. Der spätere Bericht klärt davon 20 als innen und 19 als aussen. Die 246 übrigen bleiben auch extern offen. Die 186 fehlenden Lösungen gehen in keine dieser Zahlen ein.

Verlust, Verspätung, fehlende Eichung, fehlende Breite oder eine um eine Einheit verschobene Breite führen je 160-mal zur Enthaltung. Für 64 gerichtete Vertauschungen aus 32 alten plus/minus-Paaren gilt bei fremder Kennung stets Enthaltung. Mit passender Kennung und abgeschalteter Breitenprüfung entstehen 64 falsche Urteile. Mit intakten Kontrollpulsen werden alle 64 zurückgewiesen. Mit gemeinsam ersetzten Breiten entstehen wieder 64 falsche Urteile. Die nachgelagerte Vergleichsmessung widerspricht allen 64. Diese Kontrollen benutzen die bisherigen Uhrenpaare, getrennt von den neuen Gegenpaaren in Abschnitt 6.

## 5. Nachanalyse der Präparation

Eine Präparation meint hier die vollständige gehashte Randeingabe von 2.4.5 einschliesslich Ordnung, Koeffizienten und gehaltener Werte. Ein neuer Messversuch oder eine zweite Lösung derselben Randeingabe bildet keine neue Präparation. Im Hauptlauf ergeben 1 894 Zeilen 1 254 verschiedene archivierte Feldboxen und 966 verschiedene Randeingaben. Die Sollzeiten a und b liefern nur 281 verschiedene Kombinationen.

Eine dritte parallel übermittelte Breite C = 32768 + 2²⁶(c−7) prüft den am Ursprung geplanten Sollwert c für T. Sie trägt nur die vom Versuchsplan vorgegebene Randänderung. Die spätere Anzeige, ihre künstliche Störung und der gelöste Zustand gehen nicht ein. Die Dauergrenze bleibt gleich. Die drei Breiten unterscheiden 931 Gruppen. Bei gleichem Tripel bleiben 35 Paare verschiedener Randeingaben. Die kleinste Differenz ihrer vorbereiteten Kalibrierwerte p beträgt 597/67108864 > 0,00000889. Wären zwei solche Werte p,q mit derselben frühen Anzeige vereinbar, müsste gelten

    d |p−q| ≤ 8 + 4(|p|+|q|) < 32,    d ≥ 2²⁷−4.

Die untere Schranke widerspricht dieser Bedingung. Zusammen trennen die Grössen alle 966 Randeingaben. Dasselbe kombinatorische Kriterium trennt auch alle 1 152 vorgesehenen Eingaben einschliesslich der 186 ohne Feldbox. Diese 186 erhalten dadurch weder ein Empfangsprotokoll noch ein Fensterurteil. Pro Hauptmessung wurden alle 965 fremden Solltupel mit passender Kennung gegen die unveränderte zusätzliche Auslese geprüft. Alle 1 827 710 Vergleiche wurden verworfen. Diese Zahl zählt abhängige Vergleiche, keine unabhängigen Versuche. Eine fehlende Kennung wird in der zusätzlichen Prüfung als fehlende Übereinstimmung behandelt. Mit gemeinsam ersetzten Daten bleibt die Zuordnung ungesichert.

678 der 966 Randeingaben haben eine archivierte Lösung, 288 haben zwei. «Eine» bezeichnet die Zahl im Archiv und begründet keine Eindeutigkeit. Bei allen 288 Doppelbelegungen ist das Vollurteil entgegengesetzt. Die Zeiteinschlüsse von 21 sind je Paar um mehr als 0,07872 getrennt. Dies folgt aus den entgegengesetzten Reserven B−y21 bei identischem B. Die frühe Messung entscheidet beide Zustände in allen 288 Paaren. Eine Wahl aufgrund der Präparation allein ist damit ausgeschlossen. Eine zusätzliche Messung am realisierten Zustand bleibt möglich. Dieses Ergebnis gilt für das vorliegende Raster und ist eine Nachanalyse.

## 6. Neue endliche Paare mit identischer lokaler Information

**Satz.** Zu jeder der 32 Konfigurationen des zero-Ankers existieren zwei zulässige stationäre Belegungen mit gleicher Ordnung, gleicher Kopplung λ, gleichem Endgewicht wT und identischen Uhren und Gewichten auf U = {0,1,2,15,16,17,19,20,21,22}. Die beiden Belegungen haben entgegengesetzte vollständige Fensterurteile. U ist die abgeschlossene Vergangenheit von 21. Die Belegungen dürfen sich in äusseren Randwerten unterscheiden. Eine Anforderung yT = y7 wird hier nicht erhoben.

**Konstruktion.** Die stationäre Funktion des Archivs lautet

    Q/2 = ½ Σⱼ wⱼ [19 + Σᵢ cᵢⱼ (yⱼ−yᵢ)²],    c₂₂,₂₁ = 1+λ.

Für jede freie Uhr verschwindet die Summe der ausgehenden Beiträge cᵢⱼ wⱼ (yⱼ−yᵢ) abzüglich der eingehenden Beiträge. Für jedes freie Gewicht verschwindet die eckige Klammer. Die gehaltenen Ereignisse sind 0,1,2,3,7,8,9,10,T und zusätzlich die Gewichte an 15,17,20,22. X enthält die 28 bzw. 30 freien Koordinaten. Die beiden neuen Lösungen sind stationär in X. Die während der Konstruktion bestimmten äusseren Randwerte werden danach als Randdaten betrachtet. Für sie werden keine zusätzlichen Variationsgleichungen behauptet.

Zuerst wird jeder Anker im Innern seiner archivierten Box mit einem neuen Radius e = 10⁻⁹⁸ eingeschlossen. Wähle seine tatsächliche stationäre Lösung. Sämtliche lokalen Felder dieser einen Lösung werden für beide Varianten identisch festgehalten. Die drei Gleichungen der Gewichte 16,19,21 hängen nur von lokalen Feldern ab. Sie sind damit bereits erfüllt. Jede Uhrbilanz bleibt in der Rechnung. Die Zeilen R sind X ohne diese drei Gewichtsgleichungen. Als Spalten C dienen alle freien Koordinaten ausserhalb von U sowie w7,w8,w9,w10,y8,yT,y7. Das ergibt quadratische Systeme mit 25 bzw. 27 Gleichungen. Der Parameter y3 ändert sich um ±1/4096. Das Gewicht wT bleibt gleich. Die beiden Enduhren dürfen unabhängig reagieren.

**Existenz für exakt gemeinsame Parameter.** Eine Newtonrechnung mit Dezimalzahlen schlägt Zentren vor. Der Nachweis prüft rationale Schranken an diesen Zentren. Für F auf R und eine gerundete inverse Näherung M sei G = 100 Σ |cᵢⱼ|. Im Einheitswürfel um das geprüfte Zentrum gelten |y| < 11 und |w| < 2. Ein Uhrterm hat Ableitungszeilensumme höchstens (2·2+22)|c|, ein Gewichtsterm höchstens 88|c|. Die Änderung der Ableitungszeilensumme ist pro Kante durch 8|c| mal die maximale Koordinatenänderung beschränkt. G genügt beiden Anforderungen.

Für den Radius r = 10⁻⁴⁹ in den gelösten Koordinaten und e in den lokalen Parametern gilt in der Maximumsnorm samt zugehöriger Matrixnorm

    η = ‖M F₀‖ + ‖M‖ G e,
    ℓ = ‖I − M J₀‖ + ‖M‖ G r,
    η + ℓ r < r.

Dabei ist J₀ die Ableitung nach C. Da e ≤ r, deckt die letzte Ableitungsschranke auch die Parameterunsicherheit ab. Für den Anker wird mit r = 10⁻⁹⁸ und Parameterfehler null gerechnet. Die strikte Selbstabbildung und Kontraktion von x ↦ x−MF liefern die Lösung in der Box. M ist invertierbar, weil ‖I−MJ₀‖ < 1. Die Kontraktion gilt für jedes lokale Parametertupel im Einschluss. Für die drei ausgelassenen Gleichungen wird das tatsächliche Tupel des gemeinsamen Ankers verwendet. Deshalb ist die lokale Gleichheit exakt. Blosse Überlappung zweier separat berechneter Boxen würde nicht genügen.

Der zweite Nachweis verwendet die expandierten Polynome des Vorgängerarchivs. Ganzzahlige zentrale Differenzen liefern bei festem λ die exakte Ableitung der höchstens quadratischen Terme. Eine andere gerundete inverse Näherung und zeilenweise Koeffizientensummen liefern eine zweite strenge Kontraktion. Der zweite Weg verwendet dieselben Zentren und Modellannahmen. Beide prüfen unabhängig die strikte Ordnung, Gewichts- und Abstandsbedingungen und sämtliche Fensterkriterien.

**Befund.** Alle 64 Varianten bestehen beide Prüfungen. Für minus gilt B−y21 < −0,00006445 und für plus B−y21 > 0,00006445. Die übrigen Fensterbedingungen haben eine Reserve über 0,03550. Die Enduhren unterscheiden sich jeweils um weniger als 0,00009180. Diese endlichen Gegenpaare ergänzen den lokalen Ableitungsbefund von 2.4.4 in einer anderen Randfamilie. Sie belegen keine physikalische Wahrscheinlichkeit der Varianten.

**Folgerung.** Jede deterministische binäre Funktion ausschliesslich von Ordnung, λ, wT und den lokalen Feldern in U trifft pro neuem Paar genau einmal. Ein auf dieser Familie fehlerfreier Leser mit Enthaltung muss bei jeder dieser 32 gemeinsamen Eingaben offenlassen. Ein Speicher, dessen Anfangszustand und Übergänge allein von diesen Daten abhängen, kann die Varianten ebenfalls nicht trennen. Das gilt auch für eine gemeinsame Ersetzung aller zusätzlichen Beobachtungen durch die zur Gegenvariante passenden Werte, sofern keine unabhängige Referenz bleibt. Der Nachweis betrifft diese Informationsklasse. Ein dynamisches Gesetz, das eine Variante ausschliesst, oder eine weitere unabhängig vorbereitete Grösse könnte die Voraussetzungen ändern.

## 7. Aussagegrenze

Die Übertragung wurde simuliert. Eine Erzeugung des Speichers durch die Staubdynamik, eine unabhängige Zeitmessung und eine physische Zweigauswahl sind nicht belegt. Für die eigentliche Korrespondenzprüfung fehlen weiterhin eine unabhängige Massenreferenz, Materialmarken, deren Transportregel und die Fläche derselben Materie auf derselben Historie. Alle vier Spalten bleiben auf NA. P3 bleibt auf HOLD. Die acht Pilotradien sind in den 60 offenen Prüfpunkten enthalten.
