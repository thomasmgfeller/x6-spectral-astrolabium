# N7 · Wann ist dieselbe Oberfläche wiedererkennbar?

**Die Aussenkante der positiven Materieverteilung lässt sich im radialen Kontrollnetz rückblickend finden. Für die ersten zwei Ablesungen kommt diese Information zu spät.** Eine eindeutige Bahn jedes Teilchens wäre dafür eine stärkere Forderung als nötig.

## 1. Erhaltung und Identität auf den Schnitten von N2

Wir übernehmen exakt den [Zusatzstrom von N2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n2/Herleitung.md). Der Betrag auf einer Kante ist die Gesamtmenge, nicht der Anteil einer bestimmten markierten Teilmenge. Die Teilordnung der positiven Orte, der Strom und die Ideale werden im Prüflauf neu erzeugt. Die Gleichteilung setzt bekannte Nachfolger voraus. Der Strom hat keine unabhängige Masseneichung.

Ein aktiver Schnitt ist ein nach unten abgeschlossener Bereich mit 16 und ohne 10. Auf beiden Pfaden von 16 nach 10 gibt es jeweils genau eine austretende Kante. Vor der Vereinigung bei 7 unterscheiden sie sich. Danach stimmen die Kanten überein. Wir legen die ganze markierte Menge 1/16 auf den Weg über 18 oder auf den über 19. Die unbezeichnete Restmenge bleibt auf jeder Kante nichtnegativ. Die Anteile beider Farben summieren sich zum selben Gesamtstrom.

| Stamm mit Hilfsenden | Alle Ideale | Aktive Schnitte | Verschiedene Kanten | Gleiche Kante |
|---|---:|---:|---:|---:|
| N25 | 1 402 | 960 | 912 | 48 |
| N26 | 1 546 | 1 096 | 1 024 | 72 |

Die Summen über die Schnittkanten ergeben stets dieselbe markierte Menge. Die Zahl der Schnitte ist keine zeitliche Dauer oder Wahrscheinlichkeit. Die Unterschiede betreffen strukturell verschiedene Zweige. 18 hat in der vollen Ordnung drei unmittelbare Vorgänger, 19 nur einen.

**Gegenkontrolle.** Die Durchlassgrenzen sind 1/8 und 1/16. Sobald genau 3/16 von 16 vollständig bei 10 ankommen müssen, erzwingt die Sättigung beide Beiträge. Dieser aggregierte Träger ist auf jedem aktiven Schnitt festgelegt. Eine andere Menge oder ein offenes Ziel ändert die Aufgabe. Weder die Sättigung noch das Zusammenlaufen bei 7 definiert schon eine räumliche Aussenfläche.

## 2. Ortsnamenfreie Auslese auf der gemeinsamen N6-Historie

Im [radialen Kontrollgenerator](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n6/praeparieren.py) liegen die Zellen auf einer Seite einer Kette von Spuren. Die erste leere Nachbarspur ist konstruktionsgemäss der mitbewegte Rand und trägt selbst keine Zellenladung. **Diese geometrische Zuordnung setzen wir zusätzlich voraus.** Aus leeren Messplätzen allein folgt sie nicht. Insbesondere würde eine Ladung unterhalb der Auflösung die Trägerauswahl verfälschen.

Der Versuch gibt dem Leser je einen vollständigen Anfangsabschnitt der Historie. Die Auswahl des Abschnitts besorgt die Versuchsanordnung. Der Leser erhält die strikte Kausalrelation und die Menge der an bereits beobachteten positiven Übertragungen beteiligten Ereignisse. Die Spurnummern, Radien, Oberflächenmarke, Uhren, Ladungshöhen und Sondenrollen werden zurückgehalten.

1. Die Höhe eines minimalen Ereignisses ist null. Sonst ist sie eins plus die maximale Vorgängerhöhe. Paare im Abstand einer Höhenstufe bilden hier unverzweigte Ketten. Das folgt aus den Längskanten mit Abstand eins und den Querkanten mit Abstand sieben. Der Code prüft die Ketteneigenschaft erneut.
2. Bilde die Menge aller leeren Ketten, von denen aus irgendein Paar zu einer beladenen Kette vergleichbar ist. Ab Höhe sieben überspannen die Querkanten nur die benachbarte Spur. Zwei Querungen erforderten mindestens 14 Stufen. Damit findet diese Regel im vorliegenden Fenster genau eine Kette, sobald die Verbindungen sichtbar sind.
3. Im Vakuum bleibt die Auswahl leer. Auf allen Präfixen kontrolliert der Prüfer die Ladungskonstanz und das Ergebnis nach einer Umbenennung durch verschiedene Bytefolgen. Höhen und Vergleichbarkeit sind invariant unter jeder Umbenennung.

## 3. Wann wird der Unterschied sichtbar?

| Letzte Höhe des Präfixes | Mögliche leere Randspuren bei positivem Profil | Befund |
|---|---:|---|
| 1 bis 6 | 13 | Jede Vertauschung zweier leerer Ketten gleicher Länge erhält die Eingabe. |
| 7 und 8 | 1 | Die so gefundene Kette stimmt an jedem enthaltenen Ort mit dem zurückgehaltenen Rand überein. |

Dies gilt im Test für Eichung und Archivtransfer auf 16 und 32 Zellen. Der Code prüft zusätzlich beide Vakuumfälle. Die Kettenvertauschung zeigt eine Unmöglichkeit für alle eindeutigen, umbenennungskovarianten Leser der frühen Eingabe. Gäbe es eine fest ausgezeichnete leere Kette, müsste sie auch unter einem Tausch mit der nächsten fest bleiben. Ohne die positive Trägermenge erhält selbst nach Höhe sieben die Spiegelung der gesamten Kette die Ordnung und versetzt den Rand.

**Folgerung für N9 und N10.** Die ersten beiden Anzeigen bei 0 und 1/8 lassen sich im untersuchten Kanal frühestens bei 7/8 nachträglich der Randspur zuordnen, falls man sie für alle Kandidaten gespeichert hat. Eine operative Prognose bereits bei 1/8 müsste die Spur zuvor markieren, andere Messdaten liefern oder mit sämtlichen Kandidaten arbeiten. Eine auf dem vollständigen Verlauf gefundene Spur als frühe Eingabe zu verwenden würde spätere Information einschleusen. Der Befund gilt für die endlichen Testnetze und ihre Randkonvention. Die X6-Wirkung erzeugt dadurch weder ein solches Netz noch eine physische Oberfläche.

[Prüfplan](Plan.md) · [Rechnung](test.py) · [Ausgabe](Lauf.txt) · Offline-Quellen unter `ref/n2` und `ref/n6` im Gesamtpaket.
