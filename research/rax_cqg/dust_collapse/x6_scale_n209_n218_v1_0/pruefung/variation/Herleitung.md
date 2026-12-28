# N216–217 · Eine gemeinsame Bestätigung nach dem Ausgleich

[Programm](test.py) · [Ausgabe](Lauf.txt) · [Gegenrechnung](../kontrolle/Herleitung.md)

## Geänderte Fortsetzung ab 78

Der 88er-Versuch bestätigt die Ketten getrennt vom Seitenort. Hier verlangen wir mehr. Ein letztes Ereignis s soll sowohl p als auch die abgeschlossenen Gruppen in seiner Vergangenheit enthalten. Kein altes Protokoll wird ergänzt. Alle Zeiten ab h sind als Abstand zu 13 angegeben. Wir setzen an der Vorbereitung aus N208 vor den k an und prüfen eine alternative Ordnung. Diese Konstruktion lässt sich dem fertigen 87er-Zustand nicht nachträglich aufsetzen.

Jedes h über zwei g erhält zwei unvergleichbare k mit Zeit v. Jedes k erhält genau ein eigenes ℓ mit Zeit w. Pro Paar folgt q auf beide ℓ bei 1,7 und r auf q bei 1,8. Ein gemeinsamer Seitenort p folgt nur auf die m ausgewählten e bei u. Ein gemeinsames s folgt bei 5,5 auf p und alle r. Für m = 6 ergeben sich 77 + 3·7 + 2 = 100 Orte. Lokal lässt sich in der Vergangenheit von s prüfen, ob die angegebenen Pfade vorhanden sind, ob die Paare disjunkt sind und genau die e von p abdecken. Eine zusätzliche unvergleichbare Kopie kann s dabei entgehen. Weder die Zuverlässigkeit der Angebote noch die Erzeugung der Doppelwege folgt aus der Aktion.

Von jedem g bis q liegen h, zwei k und zwei ℓ, also fünf Zwischenorte. Deshalb verschwinden sämtliche neuen Beiträge von q, r und s auf e,f,g identisch. Am s liegt zusätzlich p über e. Ab h liegen bereits vier Orte vor q. Am s liegen zwischen k und s jeweils ℓ,q,r. Die beiden parallelen Wege verändern also gezielt den Träger der Ableitungen. Die Verdopplung ist ein konstruktiver Versuch ohne Minimalitätsanspruch.

## Existenz

Wir übernehmen die Bezeichnungen H, K(v), L(v,w), Fₕ, Gₕ, t = 1/4, x = 1/64 und die alte y-Wurzel aus [N199–201](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/main/research/rax_cqg/dust_collapse/x6_scale_n199_n208_v1_0/pruefung/anschluss/Herleitung.md). Das Programm reproduziert die alten Wurzeln durch rationale Halbierung. Die zwei Wege verdoppeln die k- und ℓ-Beiträge, da kein Weg in der Vergangenheit des anderen liegt. Je Zielzweig gilt

    G = Gₕ − 18(v−y)K + 32(w−y)L
    2F+G = 2Fₕ+Gₕ + 2(23v−32x+9y)K − 32(y−x)L
    T = 16vK − 16tH,    E = u(137/2 + m u²) − T.

Auf dem rationalen Rechteck um (1,13025358156932349256429537023698, 1,65467793842674027029298210556638) mit Radien 10⁻²³ und 4·10⁻²³ wechselt G auf den w-Flächen von negativ zu positiv. Da L und L_w positiv sind und w>y ist, wächst G streng in w. Die eindeutige stetige Wurzel w(v) schneidet wegen der entgegengesetzten Vorzeichen von 2F+G auf den v-Flächen eine gemeinsame Nullstelle. T liegt zwischen 942 und 943. Der streng wachsende Seitenbeitrag klammert T bei 3 und 5,5 für alle getesteten m ein. Die Gewichtsgrenzen werden anschliessend intervallweise an der gesamten Ordnung geprüft. Die Dezimalintervalle im Lauf sind gerundete Anzeigen der exakten rationalen Grenzen.

Die alten 59 Reaktionen haben keinen neuen Summanden mit nichtverschwindendem Koeffizienten. Die 18 Nullstellen im Grundversuch folgen aus den Gleichungen. Die Summenregel gilt exakt, da jede Differenz zwei entgegengesetzte Ableitungen liefert. Für m = 6 gibt die Tabelle normierte Endreaktionen an. Die tatsächlichen Modellgewichte sind (1062/137) M / 4096.

| Ort | Anzahl | M | Reaktion je Ort |
|---|---:|---:|---:|
| h | 3 | 69,592389 | −2462,562658 |
| k | 6 | 67,530783 | −7127,950092 |
| ℓ | 6 | 90,580951 | +12450,917565 |
| q | 3 | 62,661111 | −6991,549004 |
| r | 3 | 82,483795 | −734,074334 |
| p | 1 | 200,794655 | −5477,557137 |
| s | 1 | 223,296330 | −15342,119656 |

## N216 · Welche Variationen sind zulässig?

1. **Bei der Geburt.** Alte Zeiten sind fest. Bei vollständig ausgeführten Wegen dürfen q, r und s je um bis zu 0,001 unabhängig abweichen. Die Ordnung bleibt streng zeitgeordnet. Der Prüfer schliesst die drei Gewichte mit rationalen Intervallen ein. Die 18 Zielnullen sind gegen diese Zeitfehler geschützt. Bereits R_s liegt aber ganz zwischen −15500 und −15185. Die Wirkung ist gegenüber der freien letzten Uhr nicht stationär. Ein Fehler bei p hat dagegen die lineare Empfindlichkeit 137/2 + 3m u² je e. Die Ableitung des s-Terms nach e ist weiterhin null.
2. **Als statischer Test der Präparation.** Auf einer festen Ordnung werden die 3m Zielzeiten um ihre Sollwerte variiert. Nur freie Gewichte folgen stationär, alle anderen Zeiten bleiben fest. Die strikten Zeit- und Gewichtslücken erlauben kleine Variationen beider Vorzeichen. Sie beschreiben benachbarte Eingaben, keine nachträglichen Änderungen. Für eine Differenz mit Gradient a und Wert d addiert das Programm −M c aaᵀ sowie je Ort −2bbᵀ mit b = Σ c d a. Rationale Schurkomplemente mit nach aussen erweiterten Intervallen schliessen Null bei jedem Pivot aus. Die Trägheit folgt durch Kongruenz.
3. **Ohne Auszeichnung eines einzelnen Zweigs.** Invarianz unter Paarvertauschung und Zweigtausch innerhalb jedes Paares erzwingt bei symmetrischer Vorbereitung je eine gemeinsame Verschiebung aller e, f und g. Die eingeschränkte Matrix ist das Produkt mit den drei Spalten aus Zweigindikatoren, also die Summe der jeweiligen Blöcke. Für sechs Zweige bleiben zwei negative und eine positive Richtung. Beide isolierten f-Richtungen eines Paars sind diesmal negativ. Die zwei Richtungen aus N208 allein würden also den Sattel verfehlen. Keine dieser statischen Aussagen liefert eine Kinetik.

## N217 · Übertragung

Nur die Zahl m der gleichartigen Ketten an A₇,B₇ ändert sich. Die übrigen zwölf Ketten und alle Arme bleiben gleich. Jeder Vergleich verwendet den Ausgangsstand der jeweiligen Breite. Ein bijektiver Tausch der Zweige bildet jede vollständige Paarung auf die getestete ab. v,w und die Zeiten der Meldungen sind fest, u folgt immer derselben Gleichung aus der lokal sichtbaren Elternzahl. Es gibt keine Einzelanpassung. Trägheiten stehen als negativ/positiv.

| m | Orte | u | M bei s | alle Zielzeiten | symmetrisch |
|---:|---:|---:|---:|---:|---:|
| 4 | 87 | 5,261060 | 171,32 | 8/4 | 2/1 |
| 6 | 100 | 4,695648 | 223,30 | 12/6 | 2/1 |
| 8 | 113 | 4,323809 | 275,42 | 16/8 | 2/1 |
| 10 | 126 | 4,052023 | 327,51 | 20/10 | 2/1 |
| 12 | 139 | 3,840573 | 379,55 | 24/12 | 2/1 |
| 14 | 152 | 3,669107 | 431,53 | 29/13 | 3/0 |
| 16 | 165 | 3,525892 | 483,46 | 33/15 | 3/0 |
| 18 | 178 geplant | 3,403590 | 535,34 | abgebrochen | abgebrochen |

Bei 14 und 16 Zweigen besteht im symmetrischen Raum ein striktes lokales Maximum, im vollen Zielraum jeweils ein Sattel. Für d=5,5 und die Zeiten a=1,7 und b=1,8 von q und r gilt

    M_s = 137/2 + (d−u)² + (m/2)[(d−b)² − 9(d−a)² + 32(d−w)² − 16(d−v)²].

Die Klammer ist positiv und u fällt mit m. Ab 18 verletzt s die obere Gewichtsgrenze 4096·137/1062 für dieses Programm. Beim Kontrollversuch mit nur einem Weg je h und unveränderten Zeitvorgaben wird M_s bei sechs Zweigen negativ. In beiden Fällen entfallen die Trägheitsprüfungen. Andere Meldezeiten, andere Topologien und dynamische Stabilität bleiben offen.

## Was selbst s nicht bestätigen kann

Im 101er-Test entsteht zusätzlich ein zweites p mit denselben sechs e, derselben Uhr und demselben Gewicht. s erhält wie im Normalfall nur das erste p als Elternort. Diese eine angebotene Liste ist eine mögliche Ausführung. Die strikte Vergangenheit von s enthält in beiden Fällen dieselben 59 Orte (19 gemeinsame Vorfahren, 18 Zielorte, 21 Gruppenorte und ein p). Diese 59 sind eine andere Menge als die 59 geschützten Altorte. Kein bestehender Summand wird geändert. Die zusätzliche Kopie trägt −6T, jedes e erhält +T, alle f und g bleiben entlastet. Das sichtbare Zeugnis kann somit trotz sechs fehlerhafter e vorliegen. Eine lokale Regel, die jedes gültige Angebot akzeptiert, kann auch ein zweites s auslösen. Jedes einzelne s sieht weiterhin nur ein p. Die Einmaligkeit der Angebote bleibt eine eigene Voraussetzung.
