# N222, N224–227 · Was eine verbrauchbare Ressource leisten würde

[Programm](test.py) · [Ausgabe](Lauf.txt) · [Zeiten, Gewichte und Referenz N216–217](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/variation/Herleitung.md)

## N222 · Ein Ausschluss für lokale Bilanzen

Versuch mit einer Knotengrösse Q = A + B M + C M² und universellen Koeffizienten. Der gesamte Zufluss eines inneren Ortes soll gleich Q sein, ebenso der gesamte Abfluss zu seinen direkten Kindern. Kein Vorrat oder Verlust am inneren Ort. Darin sind das stationäre Gewicht und der freie Beitrag zur vollständigen lokalen Wirkung als Sonderfälle enthalten. An den einzelnen Verbindungen k → ℓ und q → r ist der Wert an beiden Enden gleich. M ist jeweils verschieden. Somit

    B + C(M_k + M_ℓ) = B + C(M_q + M_r) = 0.

Die Summen liegen in (158,1117, 158,1118) bzw. (145,1449, 145,1450), wie die rationale Intervallrechnung zeigt. Daher gilt B=C=0. Am h mit zwei k, die jeweils nur h als Elternort haben, folgt A=2A, also A=0. Eine nichttriviale Bilanz in dieser Klasse ist unmöglich. Bereits jede streng monotone Funktion von M scheitert an einer Einzelverbindung. Andere Kantengrössen, Reserven oder Quellen sind damit nicht ausgeschlossen. Aus einer Bilanz für alle Kinder folgt allein noch kein kausales Verfahren zu ihrer Auswahl.

## N224 · Zusatzhypothese und Herkunft

Wir untersuchen eine **getrennte Buchführung** zur Durchsetzung einer Obergrenze. Für jeden der m Zielzweige wird vorab eine teilbare Anfangsmenge von zwei Einheiten gesetzt. Eine bleibt für ein Seitenangebot beim e, die andere wird auf dem Weg e → f → g weitergegeben. Der Test beginnt nach der Weitergabe beim Schnitt mit m Seiten- und m Zweigeinheiten. Dies ist eine angenommene Vorbereitung. Weder diese Anfangsmenge noch ihre Aufteilung oder die Zuordnung zu den ausgewählten Zweigen ist aus der Wirkung abgeleitet. Es wird keine nachträgliche Marke in den Uhrprotokollen eingeführt.

Die Einheiten erhalten im Prüfer nur zum Nachweis ihrer Erhaltung unterscheidbare Namen. Die Entscheidung verwendet Mengen von tatsächlichen Vorfahren und deren Gleichheit. Ein Angebot enthält seine direkten Eltern. Sei C(i) die Menge der Ziel-e, die i in der Ordnung vorausgehen, einschliesslich i selbst, falls i ein Ziel-e ist.

1. Bei mehreren Eltern fordert der Kandidat den ganzen noch unbenutzten Bestand jedes Elternorts. Bei einem Elternort fordert er ein bestimmtes vollständiges Paket dieses Orts. Ein leeres oder bereits angefordertes und verbrauchtes Paket kann nicht erneut geliefert werden.
2. Alle benötigten Bestände müssen gleichzeitig verfügbar sein. Prüfung und Übernahme erfolgen unteilbar. Scheitert die Prüfung, bleibt der Bestand unverändert. Am neuen Ort werden Beiträge von Eltern mit gleichem C(i) in einem Paket vereinigt. Verschiedene Mengen ergeben getrennte Pakete.
3. Eine Einheit wechselt nur den Besitzer. Der Prüfer stellt nach jedem Übergang die unveränderte Vereinigungsmenge und die Abwesenheit von Doppelzählung fest. Nicht verbrauchte Einheiten bleiben im Bestand. Nach dem Abschluss ruhen alle Einheiten am Ausgang s.

Der Mehrfachelternfall benötigt im Versuch stets unberührte Eltern. Der Programmcode würde auch einen noch nicht leeren Rest einer früheren Teilentnahme zulassen. Mischungen beider Zugriffsarten an derselben Quelle gehören nicht zur getesteten Angebotsklasse.

Für jedes erfolgreiche Angebot gilt Q_neu = Σ Q_eingehend. Für jeden Elternort gilt Q_anfangs = Q_rest + Σ Q_ausgehend. Am fertigen Aufbau ergeben sich je Ort folgende Bestände bei Erzeugung.

| Ort | Eingang | Ausgang bei vollständiger Ausführung |
|---|---:|---|
| e | 2 gesetzt | 1 an f, 1 an einen Seitenort |
| f und g | je 1 | 1 weiter |
| h | 2 von verschiedenen g | zwei getrennte Einheiten |
| k und ℓ | je 1 | 1 weiter |
| q | 2 von zwei ℓ | beide im selben Paket |
| r | 2 | 2 an s |
| p mit b Eltern | b | b an s |
| s | 2m | 2m Endbestand |

**Preis.** Eine atomare Übergabe bei gleichzeitiger Konkurrenz ist ein neues Postulat. Zwei raumartig getrennte Angebote können dessen Umsetzung nicht aus ihrer unveränderlichen Vergangenheit ablesen. Bei mehreren Eltern wird sogar eine gemeinsame Entscheidung aller Beteiligten angenommen. Der Versuch ist ein abstrakter Automat. Weder materielle Träger noch deren Energie oder Rückwirkung sind hier modelliert. Die Buchführung fügt der X6-Wirkung keinen Term hinzu und hat deshalb im Test per Definition keinen eigenen Wirkungsbeitrag. Bei Einbettung in neue Ereignisse müsste die Ordnung neu berechnet werden.

## N225 · Gleiches Verfahren für alle angebotenen Rollen

Die erlaubte Form einer Anfrage folgt dem Doppelweg. h über zwei g, k über h, ℓ über k, q über den Enden der getrennten Wege am selben h, r über q, p über einer angebotenen e-Gruppe und s über der angebotenen vollständigen Sammlung der r und p. Es werden nur solche Anfragen geprüft. Einmalige Ausführung, Paarwahl, Vollständigkeit und Auswahl der Gruppen werden nicht als eigens erzielte Ergebnisse gewertet.

- Bei h haben die beiden g verschiedene e-Vergangenheiten. Es entstehen zwei Pakete. Eine Folge gleichartiger k-Anfragen kann je eines pro Paket erhalten. Die zwei k sind in der projizierten Ordnung Zwillinge. Die Zuordnung der Pakete ist in der Zusatzbuchführung sichtbar.
- Am q stimmen die beiden C(ℓ) überein. Es entsteht nur ein Paket für r. Am k gibt es nur ein Paket für ℓ. Das gemeinsame p benötigt alle angebotenen e-Bestände und eine weitere identische p-Anfrage findet dort nichts mehr vor. Analog verhindern die Entnahmen weitere identische h, q und s.
- Der Code erzeugt k-Anfragen je vorgefundenem Paket und prüft erst anschliessend ihre Anzahl. Vollständige Versorgung beider Pakete ist nötig. Wiederholt man nur die erste Anfrage, bleibt die zweite Einheit liegen.

Für sechs Zweige und die vollständigen Angebote ergeben sich h,k,ℓ,p,q,r,s mit den Anzahlen 3,6,6,1,3,3,1. Die zwölf Anfangseinheiten erreichen s. Die Zahl der verfügbaren Pakete ergibt sich ohne rollenspezifischen Zähler. Das Angebotsschema, das unteilbare Verbrauchen, die Trennung der zwei Eingangskanäle und die Zeitwahl sind zusätzliche Vorgaben. Bei Umbenennung werden sämtliche Mengen und Paketnamen mitgeführt. Eine Priorität nach Speicheradresse findet nicht statt. Eine Reihenfolge konkurrierender Ausführungen ist damit noch nicht bestimmt.

## N226 · Versuche, die Regel zu brechen

- Bei 0 bis 4 wiederholten Angeboten entstehen höchstens ein p bzw. zwei k, wobei die k-Angebote die Pakete abwechselnd anfordern. Fehlt ein Angebot, gibt es keine automatische Nachlieferung. Bei einer fehlenden e-Einheit blockiert die Sechseranfrage ohne Teilverbrauch. Eine Viereranfrage ist noch möglich, der Bestand umfasst insgesamt elf Einheiten.
- Bei zwei Anfragen mit je getrennter Prüfung und späterer Buchung gibt es sechs zeitordnungstreue Reihenfolgen. In vier Fällen lesen beide den freien Bestand und beide buchen. Diese Anzahl ist keine Ausfallwahrscheinlichkeit ohne Verteilung der Reihenfolgen.
- Für vier g und alle sechs Zweierangebote führen die 720 Anordnungen zu drei Paarungen mit je 240 Reihenfolgen. Auf dem Pfad mit den Kanten 01, 12, 23 bleibt nach Wahl von 12 eine Lücke, obwohl 01 und 23 gemeinsam möglich wären. Lokale Sicherheit garantiert keine vollständige Versorgung.
- Unter sechs e und beliebigen Anfragen ab vier Eltern lässt nur eine von 22 möglichen ersten Listen keinen Rest. Bei acht e erlauben 71 von 163 ersten Listen eine volle Nutzung durch ein oder zwei Angebote. Das sind 70 Viererlisten und die volle Liste. Kein zufälliges Mass wird vorausgesetzt. Die Konkurrenzzählung betrifft die Verarbeitung, nicht eine nach Modellzeiten sortierte Geburt.
- Beim um 0,01 später vorbereiteten p mit sechs Eltern bleiben die Ressourcen korrekt und alle Gewichte zulässig. Die e tragen je +4,662298. Das folgt auch aus der Änderung von u(137/2 + 6u²). Der Bestand allein prüft die Zeit nicht.

## N227 · Verschiedene Ordnungen bei gleicher Vorschrift

Wir lassen die übrigen 59 Orte und die Zeiten des Doppelwegs unverändert. Nur die Zahl m der gleichartigen Zweige wird wie in N217 variiert. Die Seitenanfragen sollen die m Ziel-e in disjunkte Gruppen der Breite b ≥ 4 aufteilen. Jede Gruppe erhält ein p. Der letzte Ort s folgt allen p und allen r. Die Zeitabstände von 13 sind v,w für k,ℓ aus N216, a=1,7 für q, b₀=1,8 für r und d=5,5 für s. Für jedes p gilt dieselbe Gleichung

    u_b(137/2 + b u_b²) = T,    T = 16v K(v) − 16tH ≈ 942,861001588.

Die linke Seite wächst streng und klammert T zwischen 3 und 5,5 ein. Das Programm übernimmt die rationalen Flächenprüfungen des Doppelwegs. Die beiden Wege liefern F=G=0 wie in N216. Jeder e erhält genau einmal T. Die vier älteren Armorte sehen ab vier e nur verschwindende Koeffizienten. Die parallelen Wege sichern die Abschirmung vor den Meldungen. Es gilt

    M_s = 137/2 + Σ_p (d−u_b)²
          + (m/2) [(d−b₀)² − 9(d−a)² + 32(d−w)² − 16(d−v)²].

Damit hängen die Zulässigkeit und der Zielausgleich nur von der Liste der Gruppengrössen ab. Das gilt auch, wenn ein h-Paar verschiedene Seitenorte hat. Für jede Grössenliste berechnet das Programm eine vollständige Ordnung und prüft M, die Reaktionen aller freien Terme, die unveränderten Orte, die Summenregel und den Bestand. Die vier vorgegebenen Stammgewichte bleiben fest. Alle neuen Orte in den gültigen vollständigen Fällen tragen Last. Die Protokollzeilen N227 geben untere und obere Grenzen von M_s in Tausendsteln.

| m | Ungeordnete Grössenlisten | Gültig | Zielnullen je gültigem Aufbau |
|---:|---:|---:|---:|
| 4 | 1 | 1 | 12 |
| 6 | 1 | 1 | 18 |
| 8 | 2 | 2 | 24 |
| 10 | 3 | 3 | 30 |
| 12 | 5 | 5 | 36 |
| 14 | 7 | 7 | 42 |
| 16 | 11 | 11 | 48 |
| 18 | 16 | 0 | abgebrochen |

Bei acht Zweigen liefern ein Achteranschluss und zwei Viereranschlüsse dieselben 24 Zielnullen und dieselben 59 geschützten Werte. M_s liegt bei 275,415889 bzw. 274,146649. [N228](../kontrolle/Herleitung.md) prüft auch die einzelnen Zerlegungen. Bei 18 Zweigen liegt sogar der kleinste Wert über 531,68 und damit oberhalb der Zulässigkeitsgrenze 4096·137/1062. s ist dann nur ein verworfener Vorschlag. Die Buchführung des Testkandidaten ist keine erfolgte physikalische Übergabe. Uneingeschränkte Ordnungen, die Erzeugung der Angebote und eine materielle Umsetzung sind NOT_RUN.
