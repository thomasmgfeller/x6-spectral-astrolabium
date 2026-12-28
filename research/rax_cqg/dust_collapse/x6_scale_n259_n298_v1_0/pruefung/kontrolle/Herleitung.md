# N289–293 · Zweite interne Rechnung und Grenzen der Summen

[Programm](test.py) · [Rohprotokoll](Lauf.txt) · [Polynomverfahren N255](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n239_n258_v1_0/pruefung/kontrolle/Herleitung.md) · [Zertifikat N218](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d72eebe01bd50fbb79142d223e7d2dae348dea12/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/kontrolle/Herleitung.md)

## N289 · Wie die Nachrechnung die Last ermittelt

Das Kontrollprogramm erzeugt die Ordnungen selbst und verwendet die Methode von N255. Es liest weder Programme noch Daten des ersten Rechenwegs. Die Vorbefunde und die Versuchsanordnung waren bekannt. Beide Rechnungen teilen die Modellannahmen und die gewählte Lösung von N218. Hier wird die Implementierung gegengeprüft. Eine externe Replikation steht aus.

Die Zeitordnung liefert für jeden Ort seine Vergangenheit im Vorwärtslauf und seine Zukunft im Rückwärtslauf. Für i vor j ist n die Mächtigkeit des Schnitts aus Zukunft von i und Vergangenheit von j. Nur für n = 0,1,2,3 gelten die von null verschiedenen Koeffizienten 1,−9,16,−8. Auf einem Gitter der Schrittweite 10⁻⁴⁰ werden zuerst alle Gewichte und die ungekürzte Wirkung mit z = 1062/137, σ = z²/4096 bestimmt.

    Dⱼ = Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²
    wⱼ = z(68,5+Dⱼ)/4096 an freien Orten, 1/8 an den ersten vier Orten jeder Kopie
    S = Σⱼ [1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2]

Verschiebe nur Uhr i um h und führe alle freien Gewichte bei fester Ordnung nach. S(h) ist höchstens quartisch. Die Reaktion folgt ohne Näherung der Ableitung am Gitterpunkt aus

    Rᵢ = [S(−2) − 8S(−1) + 8S(1) − S(2)] / (12σ).

Konstante Summanden fallen heraus. Die vier Argumente dienen nur der Polynomrechnung. An den eigentlichen Prüfpunkten kontrolliert das Programm strikte Zeitordnung, alle Gewichte, jede Reaktion und die exakte Summe null. Für jeden Vergleichsort werden sowohl das Fehlen neuer aktiver Beiträge als auch die identische Ableitung vor und nach dem Anbau geprüft. Der maximale Rest an den Zielen ist kleiner als 10⁻²⁶. Exakte Zielnullen folgen aus den Basisequationen und dem Ausschluss aller späteren direkten Beiträge der Brücken, unabhängig von der Grösse des Gitterrests.

### Fehlergrenzen bei Sollzeiten

Die g-Zeiten werden durch Vorzeichenwechsel auf benachbarte Gitterpunkte eingeschlossen. Für k, ℓ und u₆ gilt der N218-Radius 10⁻²⁴. Der Transport auf uₘ über uₘ(68,5+muₘ²) = u₆(68,5+6u₆²) verstärkt den Fehler um weniger als sieben, da 68,5+18u₆² < 470 und 68,5+3muₘ² ≥ 68,5. Somit genügt ε = 10⁻²³ je Zeit. Alle direkten Abstände übersteigen 0,001. Der Code prüft weniger als 20 Zeitabstand, höchstens 64 aktive Vorgänger und höchstens 128 inzidente aktive Paare pro Ort. Für die getesteten Graphen gilt damit

    Fehler D ≤ 64 · 16 · 82ε < 9 · 10⁻¹⁹
    Fehler R ≤ 128 · 16 · (530 · 2ε + 20 · 9 · 10⁻¹⁹) < 4 · 10⁻¹⁴.

Hier wurde der Paarbeitrag c Δt · 4096w/z für die Fehlergrenze benutzt. Die Gewichte haben am Gitterpunkt über 10⁻⁹ Abstand von den beiden verbotenen Grenzen. Der Fehler der Gesamtwirkung ist unter 5 · 10⁻¹⁴ bei höchstens 13 700 Orten, da die freien Spalten 16−1024w² erfüllen und die vier festen Gewichte je Kopie nur exakte Eingaben berühren. Die Anzeigen sind gerundet. Diese Grenzen beschreiben die Gitterrechnung bei Sollwerten und decken keine zusätzlichen Störungen ab.

## N290 · Einzelstamm vor der Kopplung

Mit einem Seitenort und dem bisherigen Schluss bei 5,50 wird m = 4,6,8,10,12 vollständig nachgerechnet. Nur m = 6 hält hier 25 000 ein. Bei vier Zweigen überschreitet A₆ die Schranke, bei acht bis zwölf A₇. Für zwölf gilt R(A₇) ≈ 45 793,736514 und der Betrag am Schluss ist rund 52 175,40. Beim Weglassen des Schlusses bleibt das Hindernis an A₇, solange die 59 Vergleichswerte erhalten werden. Die Schranke ist eine Testvorgabe.

## N291 · Wachstum des vorbereiteten Pfads

Je Stamm werden 99 Orte mit den N239-Zeiten der Sechserlösung und ohne lokalen Schluss erzeugt. Die vier festen Gewichte werden je Kopie erneut vorgegeben. Für jede Nachbarschaft entsteht bei 4,80 relativ zu 13 eine maximale Brücke über beiden p und allen sechs r. Die Eltern dürfen mehrere Nachfolger haben. Für K = 2,3,4,8,16,32,64,128 enthält das Protokoll vollständige Neuberechnungen. Bei K = 128 umfasst der Pfad 12 799 Orte, 2 304 Zielreaktionen und 7 552 Vergleichsorte. Das Maximum von rund 22 324,013 liegt durchgängig an A₆ und B₆.

Für die Multimenge H(K) aller Paare aus Rolle und Reaktion gilt als zusätzliche Prüfung H(K) − H(2) = (K−2)[H(3) − H(2)] für jedes einzelne Paar nach Häufigkeit. Dieselbe Gleichung gilt für S. Jedes neue Innenglied fügt eine Kopie mit zwei Anschlüssen und eine Brücke hinzu, die beiden Randglieder bleiben als Typen erhalten. Die zugrunde liegenden Ordnungen werden jeweils vorab festgelegt.

## N292 · Ring und Stern

Vier Stämme im Ring halten die Testschranke ein. Der Stern mit vier Stämmen hat exakt dieselbe Wirkung wie der Viererpfad, denn beide ergänzen dieselben vier Kopien um drei voneinander unvergleichbare Brücken mit je identischer Vergangenheit bis auf Umbenennung. Im Stern steigt die maximale Reaktion auf rund 30 449,40 an ℓ. Die Rechnung bestätigt für einen, zwei und drei Kontakte an ℓ gleiche Zuwächse von rund 10 578,94. Das setzt die identischen Anschlusszeiten und Elternlisten voraus.

## N293 · Wann die vollständige Reaktionsverteilung zu wenig sagt

Der Sechserpfad und die getrennte Vereinigung eines Dreierpfads mit einem Dreieck besitzen beide sechs Stämme, fünf Brücken, zwei Stammgrade eins und vier Stammgrade zwei. Jede einzelne Reaktion hängt nur von der lokalen Rolle und dem Grad ab. Auch jede Brücke ist gleich. Daher stimmen S und die vollständige Multimenge der Rollen und Reaktionen exakt überein. Der Test vergleicht sie einschliesslich aller Vielfachheiten auf dem Gitter und wiederholt den Sechserpfad mit umbenannten Orten und umgekehrter Brückenreihenfolge. Beide Beispiele haben 599 Orte und S ≈ −3 609,52677723.

Der zweite Aufbau ist absichtlich unzusammenhängend. Er ist eine Negativkontrolle für den Schluss von Reaktionsstatistiken auf Zusammenhang. Eine explizite Prüfung der Kontaktliste unterscheidet die Fälle. Auch im zusammenhängenden Pfad sind sämtliche Brücken maximal. Aus seiner ungerichteten Verbindung folgt keine gerichtete Weiterleitung.

## Zusatzkontrolle zu N267 · Gemeinsamer Schluss für alle Zielzweige

Je Sechserstamm übernehmen vier unvergleichbare Träger zur Zeit 4,71 dieselben vier Meldungen p, r, r, r. Auf jeder weiteren Stufe folgen bei einem Zeitabstand von 0,1 vier Träger auf die acht Orte zweier Vierergruppen. Nur die letzte Zusammenführung hat einen einzelnen Schlussort. Das Verfahren setzt die Zuordnungen, die identischen Träger und die gemeinsame Zeitbasis voraus.

Für K = 2, 4, 8, 16, 32, 64, 128 prüft das Programm alle 107K − 7 Orte einschliesslich der Rückwirkung auf die Grundordnungen. Das Maximum beträgt jeweils rund 24 199,549693 an ℓ. Oberhalb der ersten Träger bleiben an jedem neuen Ort exakt acht direkte Beiträge. Alle diese Orte haben M = 68,58. Bei d direkten Nachfolgern ist R = (d−8) · 6,858. Die vollständige Ableitungsrechnung bestätigt diese Werte für d = 0, 1 und 4 in den jeweils vorhandenen Klassen.

Alle 18K Zielorte liegen in der strikten Vergangenheit des Schlussortes. Das gilt auch für 19K der 59K Vergleichsorte. Je Stamm liegen A₈, A₉, B₈, B₉ und die zwölf übrigen e/f/g-Folgen ausserhalb. Der Abschluss aller Zielzweige ist daher kein grösstes Element der gesamten Ordnung. Physische Informationsübertragung oder Entstehung der Wiederholungen folgt daraus nicht.
