# Unabhängige Gegenrechnung N819–822

[Prüfplan](Pruefplan.md) · [Code](kontrolle.py) · [Ausgabe](kontrolle.json) · [Referenz N631–658](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md)

Im entpackten Ordner genügt `python3 -IBS kontrolle.py`. Die unabhängige Implementierung verwendet nur die Standardbibliothek. Sie übernimmt das Elternschema, die Zweiggleichungen und die Referenzintervalle für v und ℓ aus [kern.py](kern.py). Sie importiert keinen X6-Rechencode. Die Existenz der zugrunde liegenden Stammlösung ist eine Voraussetzung aus der Referenz. Die Neurechnung schliesst deren erlaubte Unsicherheit mit rationalen Intervallen ein.

## Zählung und Umbenennung

Drei vollständige Paarungen liefern durch Summieren und Entfernen von Duplikaten 55 verschiedene Matrizen. Jede hat Zeilen- und Spaltensummen drei. Umgekehrt besitzt jedes solche ganzzahlige Belegungsschema eine vollständige Paarung im positiven Träger. Jede Gruppe von k linken Zweigen schickt 3k Einsätze an mindestens k rechte Zweige, da rechts jeder Zweig drei Einsätze aufnimmt. Damit gilt die Hall-Bedingung. Nach Abzug einer Paarung gilt dieselbe Überlegung mit zwei Einsätzen, dann mit einem. Die Zerlegungen liefern kein Gewicht.

Je Matrix werden alle 36 ungeordneten Paare physisch verschiedener Kontaktorte durchlaufen, auch wenn die Elternzelle gleich ist. Für jedes Paar prüfen wir dieselbe vollständige Liste von 729 Masken. Die Ziffern 0, 1 und 2 stehen pro Zweig für keinen Zusatz, q bzw. r. Eine Maske mit einem Anschluss an einem bereits vom Paar erreichten Zweig entfällt als Ganzes. Bei s geteilten Eltern bleiben 2+s Zweige verfügbar. Die Ausgabeschlüssel sind die drei Ziffern s, i für die Anzahl q, j für die Anzahl r.

| s | Grundfälle | Einschliesslich Masken mit Zusätzen |
|---:|---:|---:|
| 0 | 1206 | 10 854 |
| 1 | 558 | 15 066 |
| 2 | 216 | 17 496 |
| Gesamt | 1980 | 43 416 |

Zwei benachbarte Vertauschungen links und der Stammtausch erzeugen alle 72 äusseren Umbenennungen. Für jede dieser drei erzeugenden Operationen vergleicht das Programm die Vielfachheit je Matrix, ungeordnetem Elternzellenpaar und Maske vor und nach gemeinsamem Transport. Die Vielfachheit ist das Produkt der beiden Zellbesetzungen bei verschiedenen Zellen bzw. der Binomialkoeffizient aus der Zellbesetzung bei gleicher Zelle. Der Tausch der X und beliebige Vertauschungen identischer Kopien ändern die Gleichungen nicht.

## Direkte Elternrekonstruktion und Lasten

Je Typ (s,i,j) wird ein Graph aus den direkten Eltern neu aufgebaut. Für jedes vergleichbare Paar zählt der Schnitt aus inklusiver Zukunft und inklusiver Vergangenheit abzüglich der beiden Endpunkte die strikten Zwischenorte. Die Links müssen genau die vorgegebenen Kanten ergeben. Die Zahl gemeinsamer Vorfahren beträgt 38+13s. Die beiden gelesenen X erhalten die Indizes 198,199. Die sieben übrigen bleiben bei T. Die zusätzlichen Zweige reichen über q bzw. r in die Vergangenheit. Pro Typ ergeben sich dieselben aktiven Schichten und dieselben Lasten bis auf Vertauschung der Zweigrollen. Ein Zweig mit n gelesenen X trägt weiterhin 3−n ungelesene X bei der Berechnung seiner Reaktion. Der Partner am anderen Stamm verändert die Masse eines X bei identischen Stammprofilen nicht. Die Z-Spalte hängt nur von n und der lokalen Zusatzwahl ab. Kein alter Ort ausserhalb der gleich aufgebauten Zweigenden ist in diesen Spalten aktiv. Diese Reduktion ist eine Aussage über die Gleichungen, keine globale Isomorphie der Ordnungen. Deshalb genügen 31 Vertreter für die unabhängige Analyse der Wurzeln und Lasten.

## Ausschluss und Eindeutigkeit über eine kubische Gleichung

Schreibe T für die ursprüngliche Zeit eines X, M für seinen ursprünglichen positiven Spaltenkoeffizienten und T+z für die Uhr von Z. Jede gelesene Uhr T+hₖ erfüllt in einer freien Lösung

    16(M+16hₖ²)hₖ = mZ(z−hₖ).

Die rechte Seite ist strikt positiv. Bei gegebenem z und mZ ist sie streng fallend in hₖ, die linke Seite streng wachsend. Damit müssen beide Verschiebungen gleich und positiv sein. Bei gehaltenen X ist h = 0 und die positive Zusatzreaktion muss durch eine Stütze aufgenommen werden.

Aus der rekonstruierten Z-Spalte mit den Koeffizienten Cₚ bilde a als Summe aller Koeffizienten, b als Summe von Cₚ(T−tₚ) über die alten Stammorte und c als 137/2 plus die Summe der Cₚ(T−tₚ)² über diese Orte. Die Zeitgleichung lautet az + b − 2h = 0. Für a = 0 ergibt die Rechnung b < 0, also keine Lösung. Sonst gilt

    g = z−h = g₀+g₁h,   g₀ = −b/a,   g₁ = 2/a−1,
    mZ = m₀+m₁h+m₂h²,   (m₀,m₁,m₂) = (c−b²/a, 4b/a, 2−4/a).

Bei negativem g₀ ist in sämtlichen betroffenen Typen g₁ ≤ 0. Dann fehlt für alle h ≥ 0 die strikte Ordnung. Die übrigen drei Typen haben g₀ > 0. Für jeden dieser Typen expandiert der Code

    F(h) = 16(M+16h²)h − mZ g = f₃h³+f₂h²+f₁h+f₀.

Er prüft mit rationalen Intervallen f₃ > 0 und f₁ − f₂²/(3f₃) > 0. Der zweite Ausdruck ist das globale Minimum von F′. Also existiert wegen F(0) < 0 < F(6) genau eine reelle Wurzel. Rationale Halbierung mit striktem Vorzeichen an beiden Grenzen liefert jeweils einen Einschluss schmaler als 10⁻¹⁵. Auch g > 0 wird am Einschluss geprüft. Die Ergebnisse gelten für alle durch die Referenzintervalle erfassten Stammwerte.

Bei den drei Kandidaten berechnet der Code jeweils für h = 0 und die freie Wurzel alle 208 Reaktionen und Gewichte direkt. Er prüft die Zeitordnung, den offenen Gewichtsbereich, die Abschirmung der 118 frühen Orte, der 36 Zielorte und beider p, die Zielreaktionen, die sieben ungelesenen X und die Summe der Reaktionen. Numerische Nullkontrollen verlangen Intervalle, die null enthalten und in (−10⁻⁷,10⁻⁷) liegen. Die stationären Identitäten folgen aus den Gleichungen. Die Spitzenlast wird einschliessend mit 25 000 verglichen.

| Typ | Spitze bei gehaltenen X | Spitze bei freien X | tZ frei | wZ frei |
|---|---:|---:|---:|---:|
| 020 | 52 550,602617 | 43 413,104750 | 9,37568078 | 0,63595405 |
| 102 | 22 324,012998 | 22 324,012998 | 4,04819942 | 0,03042042 |
| 103 | 22 324,012998 | 22 324,012998 | 3,35689054 | 0,02093580 |

## Empfehlung vor N823

**STOP.** Der Hauptfall liefert für keinen der drei Typen eine freie Lösung. Unter den Kontrollen passen 2232 freie Lösungen zur Lastgrenze. Alle haben s = 1. Von den 729 festen Masken ermöglichen 33 mindestens eine solche Lösung, null Masken ermöglichen zwei verschiedene s. Auch bei blosser Gleichheit der Anzahlen i,j gibt es keine Trennung. Die unterschiedlichen zulässigen Ausgaben der Typen 102 und 103 betreffen unterschiedliche Zusatzzahlen bei gleichem s. Diese Rechnung setzt keine physikalische Auswahl oder Erreichbarkeit voraus.
