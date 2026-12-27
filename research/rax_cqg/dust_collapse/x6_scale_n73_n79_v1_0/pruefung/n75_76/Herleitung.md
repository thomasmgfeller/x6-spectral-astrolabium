# N75 und N76 · Wie viele Arme kann eine innere Uhr tragen?

## N75 · Welche Wahl bleibt?

Nach N74 behandeln wir die Geometrie wieder ohne Sonde. Für unendlich lange, schliesslich getrennte reine Ketten mit nach oben beschränkten positiven Lücken und ohne weiteren Austausch gilt aus N66 und N68 für die rechte Reaktionssumme in Skalenzeit P ≤ m Pmax. Bei P > 0 sind also mindestens ⌈P/Pmax⌉ Arme nötig, sofern diese Klasse überhaupt eine Lösung besitzt. Das Argument setzt unbegrenztes Wachstum, den Erhalt der Summe nach dem Austritt aller gemeinsamen inneren Orte und die Form des späten Randes voraus. Es wählt keine Eltern und gibt keine Wahrscheinlichkeit an.

Bei P ≤ Pmax liefert bereits die gleichförmige Familie P(s) = 19s(531−19Hs²)/4096 mit H = 19/3528 durch Stetigkeit auf der steigenden Seite für jedes positive P einen einzelnen Strang. Oberhalb des Maximums lässt N67 bei frei gewähltem Rand und unbeschränkten Lücken reine Ketten zu. Der dortige Grenzbeweis wurde als Vorarbeit übernommen, die technischen Prüfungen wiederholt. Der N62-Fünferstart erlaubt auch endliche Wege, etwa bis Schicht zehn in N67. Diese Beispiele haben unterschiedliche Randdaten. Ein allgemeiner Zwang zur Verzweigung folgt aus der Summe allein nicht.

## N76 · Bedingte Bestimmung der Breite

Wir fragen enger, ob die Freigabe einer **inneren** Uhr eine unbekannte ganze Armzahl bestimmen kann. Verwendet wird die Wirkung aus N73, diesmal mit variablem z = Ha². Fixiere vier linke Zeiten −h, 0, 1, 2 mit Gewichten 1/8. Die Gabeluhr F bei 3 hat freies Gewicht und muss nach dem Anbau ausgeglichen sein. Der Suchraum besteht aus m ≥ 1 direkt anschliessenden Ketten ohne Querkontakte, jeweils ab 4 im Einheitstakt, mit vier offenen Enduhren. Eine räumliche Einbettung geht nicht ein. Die Klasse möglicher Ordnungen und der Takt sind Zusatzannahmen.

    D_F = 109 − 8(3+h)²,   w_F = (531+z D_F)/4096
    R_F bei Geburt = (8h−7) w_F
    W = (531−19z)/4096

Jeder Armort sieht die letzten vier Zeiten in Einheitsabständen. Die Beiträge eines Armes an F sind W mal 1, −18, 48, −32, danach null. Jeder Armort wird nach denselben vier Beiträgen aus seiner eigenen Reaktion W entlassen. Folglich ist

    R_F am Ende = (8h−7)w_F − m W.

Für zulässige Gewichte ist die Armzahl in dieser Klasse eindeutig, falls der Quotient (8h−7)w_F/W eine positive ganze Zahl ist. Andernfalls ist die Freigabe unmöglich. Die letzten vier Reaktionen je Arm sind W mal (32,−16,2,1). Die linke Last ist in der Summe −19mW−R_F. Die Breite ist exakt m, denn die Spitzen bilden eine Antikette und m Ketten überdecken die Ordnung.

**Existenz für jede Breite k ≥ 1.** Setze h = (k+8)/8, B = 8(3+h)²−109 und z = 531/[(k+1)B−19k]. Nun ist B > 19 und 0 < z < 531/19. Es gilt 0 < W < 531/4096 und w_F = kW/(k+1). Damit ist R_F = (k−m)W. Bei k = 2 ergeben sich genau die N68-Vorgaben h = 5/4 und z = 1062/137. Es genügt, m um eins zu ändern, um bei denselben Vorgaben eine Restreaktion vom Betrag W zu erhalten.

Dies ist eine rückwärts konstruierte Familie. Die Präparation wechselt mit k. Der Schluss von einer vorliegenden Präparation auf m gilt innerhalb des genannten Suchraums. Es entsteht weder eine allgemeine Wachstumsregel noch ein physikalischer Raumabstand. Für k = 2 prüft N79 zusätzlich, was passiert, wenn Quervergleiche zugelassen werden.

**Prüfung.** Der Code zählt Zwischenorte aus Vorgängermengen und prüft 32 Breiten und 63 Nachbarzahlen über neun Schichten. Beim ersten Entwurf stand vor 19k im Nenner ein Plus. Schon der erste Test der Geburtsreaktion scheiterte. Die aufgelöste Gleichung oben korrigiert den Vorzeichenfehler. Die Induktion auf beliebige Schichten steht im Text.
