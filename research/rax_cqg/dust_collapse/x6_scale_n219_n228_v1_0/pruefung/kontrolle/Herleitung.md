# N228 · Wie viel kann die Endbilanz erkennen?

[Prüfprogramm](test.py) · [Protokoll](Lauf.txt) · [Referenz N218 mit Zeitgitter und Existenznachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/kontrolle)

Die intern getrennte Rechnung führt keine Programme der anderen Versuche aus. Sie übernimmt die Zeitlösung des Doppelwegs aus N218. Die Konstruktionen waren bekannt. Im Verlauf kamen die Umleitung eines ℓ und der Vergleich aller Zerlegungen von acht Zweigen in zwei Vierergruppen hinzu. Keine externe Replikation.

## Methode

Aus den direkten Eltern ermittelt das Programm für jeden Ort seine Vorfahren durch rekursive Suche. Ein Schnitt mit den Nachfahren des früheren Orts zählt alle strikten Zwischenorte n. Für z = 1062/137, c = (1,−9,16,−8,0,…) gilt in der [Einzelwirkung von N144](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/pruefung/geburt/Herleitung.md)

    Dⱼ = Σᵢ≺ⱼ c(nᵢⱼ)(tⱼ−tᵢ)²,    Mⱼ = 137/2 + Dⱼ
    Sⱼ = 1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2.

Ab dem fünften Ort wird wⱼ = zMⱼ/4096 gesetzt, davor wⱼ = 1/8. Der Prüfer berechnet jeden Summanden direkt und kontrolliert zusätzlich für alle freien Gewichte die Identität Sⱼ = 16 − 1024wⱼ². Die Reaktion an i berechnet er aus S bei um +1 bzw. −1 verschobener Zeit tᵢ. Ordnung und Gewichte bleiben für beide Polynomauswertungen fixiert. Die Differenz geteilt durch zwei ist exakt die Ableitung, da der Ausdruck in dieser Zeit höchstens quadratisch ist. Der Zusatz durch stationäre Gewichtsnachführung verschwindet am ursprünglichen Punkt wegen ∂S/∂wⱼ = 0. Die verschobenen Werte müssen selbst keine zulässigen Geburten sein. Zur Vergleichbarkeit mit N218 ist R = (4096/z²) ∂S/∂t. Die Summe der R ist exakt null, einschliesslich der Stammbeiträge. Die äusseren Reaktionen bleiben bei den Vergleichen erhalten. Daraus folgt keine physikalische Energieerhaltung.

Das Protokoll druckt das eigentliche Gewicht, M, Sⱼ und R je Ort. l steht für ℓ. Nach den 18 Ziel- und 23 neuen Orten des Grundfalls nennt es für Kopien sämtliche zusätzlichen Orte und Änderungen an den bisherigen Orten. Die alten Gewichte und Wirkungsbeiträge sind dabei unverändert. Bei einer anderen Elternwahl oder Zeitpräparation nennt es alle veränderten Zeilen. Für acht Zweige stehen alle neuen Orte beider Varianten im Protokoll. Die acht Nachkommastellen sind gerundet.

## Unsichtbare Kopien bei sechs Zweigen

Bei 100 Orten ergeben sich am Gitter 18 Reaktionen mit Betrag unter 10⁻³⁰ und 59 unveränderte alte Reaktionen. Die genauen Nullstellen folgen aus N218. Eine zusätzliche Kopie mit denselben direkten Eltern, Zeit und ohne Nachfolger ist maximal. Kein altes Intervall ändert sich. Alle Kopien im Lauf liegen ausserhalb der Vergangenheit von s. Ihre Reihenfolge in der Programmliste legt keine physikalische Geburtsreihenfolge fest. Sie können bei gleichem Zeitwert wie das Original auftreten. Kopiert werden in kombinierten Versuchen stets Originale mit ihren ursprünglichen Eltern.

| Zusatz | Reaktionsänderung an Zielen | ΔS | Verbleibende Zielnullen |
|---|---|---:|---:|
| p | je e +942,861002 | −131,874149 | 12 |
| zwei weitere p | je e +1885,722003 | −263,748297 | 12 |
| k am ersten h | je e −610,615278, f +1204,347860, g −657,430007 des Paars | −0,725979 | 12 |
| q am ersten Paar | keine | +1,599282 | 18 |
| r am ersten Paar | keine | −8,953142 | 18 |
| s | keine | −166,873650 | 18 |

Der Summand von q ist trotz positivem Gewicht positiv. Die additive Konstante je Ereignis verändert hier das Vorzeichen. Beliebig viele zusätzliche maximale s bleiben zulässig, sofern die einzige Gewichtsbeschränkung je Spalte 0 < w < 1 ist und es keine zusätzliche Endlast- oder Anzahlbedingung gibt. Ihr Zuwachs ist streng negativ und linear. Auch die 18 Zielgleichungen und die 59 Erhaltungsbedingungen verbieten diese Folge nicht. Für die konkrete Einzelwirkung ist die Minimierung über diese uneingeschränkte Klasse daher nach unten unbeschränkt. Die Aussage gilt nicht ohne Weiteres bei festem Volumen, weiteren Randanforderungen oder anderen Wirkungstermen.

Eine Kopie hat dieselben lokalen Eingaben, dasselbe Geburtsgewicht und denselben eigenen Wirkungsbeitrag. Die späteren Reaktionen des Originals und der Kopie können jedoch verschieden sein. Beim Original p trägt s zur Endreaktion bei. Beim zweiten p fehlt dieser Beitrag. Eine Regel zur Einzelannahme, die nur die übereinstimmenden lokalen Eingaben auswertet, kann diesen Unterschied bei der Geburt nicht nutzen. Ein fest vorgegebener einmaliger Aufruf derselben Regel oder ein gemeinsamer Zustand für konkurrierende Aufrufe wären zusätzliche Bedingungen.

## Was die Zielgleichungen im Rückblick erzwingen

Fixiere die drei h, die N218-Zeiten, je k genau ein h als direkten Elternort und je ℓ genau ein k. Erlaube variable Anzahlen von k und ℓ je Paar, mit K und L als den jeweiligen M-Werten. Sie sind unabhängig von der Zahl unvergleichbarer Geschwister. Alle p im folgenden Argument haben genau die sechs e als Eltern und dieselbe Zeit. Andere neue Terme dürfen die Zielzeiten nicht enthalten, d. h. deren Schichtkoeffizienten müssen dort verschwinden. Darunter fallen die späteren Meldeorte des Doppelwegs. Schreibe x,y,v,w für die Zeitabstände von f,g,k,ℓ ab 13.

Gegenüber zwei k und zwei ℓ sind die Änderungen an f und g eines Paars linear in den beiden Anzahldifferenzen. Die Spalten der Matrix sind

    K (16(v−x), −9(v−y))ᵀ,    L (−8(w−x), 16(w−y))ᵀ.

Ihre Determinante ist KL [256(v−x)(w−y) − 72(v−y)(w−x)] ≈ 2022558,62. Sie ist streng positiv, denn (v−x)(w−y) − (v−y)(w−x) = (w−v)(y−x) > 0. Für beide Nullbedingungen müssen also beide Anzahldifferenzen null sein. Danach erzwingen die e-Nullbedingungen durch den positiven Beitrag jeder p-Kopie genau ein p. Das ist eine Eindeutigkeit unter vorgegebenen Zielgleichungen und festgelegter Elternklasse. Sie begründet keine lokale Durchsetzung dieser Zahlen. Schon die obigen Kopien von q, r und s entgehen diesem Argument.

**Gegenprobe zur Verteilung.** Im ersten Paar folgen nun beide ℓ auf dasselbe k. Das andere k hat kein Kind. q sieht weiterhin zwei ℓ, aber nur ein k. Zwischen g und q liegen h, ein k und zwei ℓ, also bereits vier Orte. q und seine Nachfolger verändern die Zielgleichungen weiterhin nicht. Die 18 Zielnullen bleiben exakt bestehen. Bei unverändertem s-Abstand 5,50 überschreitet wₛ mit 1,00079403 die Grenze. Dieser Fall ist verworfen. Bei einer vor der Geburt von s festgelegten Zeit 5,49 beträgt wₛ dagegen 0,99555479. Alle Gewichte sind zulässig. Die richtige Anzahl ℓ insgesamt erzwingt somit noch keine gleichmässige Verteilung. Eine explizite Forderung nach zwei verschiedenen k in der Vergangenheit von q würde diesen Fall lokal ausschliessen.

## Acht Zweige

Ein p mit b direkten e-Eltern erhält den Abstand uᵦ aus

    uᵦ(137/2 + b uᵦ²) = u₆(137/2 + 6u₆²).

Die linke Seite wächst streng. Für b = 4,8 klammert das Intervall (3, 5,5) die Lösung ein. Jedes e gehört zu genau einem Block. Ab vier Eltern sind die gemeinsamen Armbeiträge identisch null. Für s als Nachfolger aller r und aller p liefert jeder Block genau (5,5−uᵦ)² zu Mₛ. Die Beiträge von s an den Zielzeiten verschwinden wie beim ursprünglichen Doppelweg. Das liefert für alle getesteten Fälle die 24 exakten Zielnullen bei 59 unveränderten Altreaktionen. Es sind alternative Vorbereitungen, keine nachträglichen Eingriffe in eine abgeschlossene Ordnung.

| Gruppierung | Orte | Mₛ | Gesamte Einzelwirkung S |
|---|---:|---:|---:|
| 8 | 113 | 275,41588949 | −796,29126981 |
| 4 + 4 | 114 | 274,14664864 | −838,92682072 |

Für die beiden Viererblöcke gibt es 35 ungeordnete Aufteilungen. Die Gleichheit aller Wirkungen, Gewichte und Reaktionen zwischen diesen 35 Varianten folgt aus den gleichen Blockgrössen, den gleichen Zeitwerten und der einmaligen Beteiligung jedes e. Der Prüfer vergleicht diese Grössen für alle 35 exakt auf dem Gitter. Trotzdem liegen mindestens drei verschiedene Ordnungsformen vor. Bei 3, 24 bzw. 8 Aufteilungen liegen 0, 2 bzw. 4 der ursprünglichen h-Paare in verschiedenen Blöcken. Das ist auch ohne Namen sichtbar. s hat die grösste Vergangenheit, seine direkten Eltern mit vier Eltern sind die p, jene mit einem Elternort sind die r. Über r,q,ℓ,k erreicht man die h und über deren g,f die jeweils zwei e. So kann man die Trennungen im Nachhinein zählen. Die geringere Gesamtwirkung bei 4 + 4 begründet keine lokale Auswahl dieser Gruppierung.

## Zahlenkontrolle und Reichweite

Alle Entscheidungen nutzen ganze Zahlen oder Brüche. Die g-Zeiten werden wie in der Vorserie auf 10⁻⁴⁰ eingegrenzt. Der Prüfer übernimmt für v,w,u₆ die Gitterzentren von N218 mit Radius 10⁻²⁴. Für u₄ und u₈ entsteht durch Halbierung und Übertragung der Unsicherheit von u₆ ein Fehler unter 10⁻²³, da die Ableitung rechts unter 470 und links über 68 liegt. Bei höchstens 114 Orten, Abständen unter 21 und |c| ≤ 16 ist der Fehler in M kleiner als 114·16·42·2·10⁻²³ < 1,6·10⁻¹⁸. Die Gewichtstests haben mindestens 10⁻¹² Abstand zu den zulässigen Grenzen. Wegen |M| < 10⁶ beträgt der Fehler je normierter Reaktion weniger als 2·10⁻¹³. Die vier festen Stammterme haben keinen Eingabefehler. Für die gesamte Wirkung ergibt sich aus 16 − 1024w² je freier Spalte ein Fehler unter 10⁻¹⁴ vor Rundung. Die Konstruktionen testen weder physikalische Stabilität noch externe Datensätze.
