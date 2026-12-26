# N45 · Gleiche Randkräfte, verschiedene Zusammenhangszahlen

## Welche Gleichungen werden hier benutzt?

Wir übertragen den quadratischen Zusatz aus N44 auf die freie Endschicht der unmarkierten Teilordnung von N39. Diese Übertragung ist eine eigene Modellannahme. In Einheiten t=hu mit h²=19/3528 verwenden wir

    I = gD − Σⱼ wⱼ Fⱼ/2 + Σⱼ neu k(wⱼ−b)²/2,
    Fⱼ = 19 + h² Σᵢ cᵢⱼ (uⱼ−uᵢ)²,    D = N − Σᵢⱼ cᵢⱼ.

Die Kopplungen für null bis drei strikt dazwischenliegende Orte sind 1, −9, 16 und −8, danach null. Für unvergleichbare Paare gilt null. Alle alten Gewichte sind b=1/8. Ein Zusatz an diesen alten Orten hätte dort Wert und erste Ableitungen null. Die alten Felder sind festgehalten. Für neue Orte verlangen wir bei k=2048

    wⱼ = b + Fⱼ/(2k),     Jⱼ/h = −wⱼ Σᵢ cᵢⱼ (uⱼ−uᵢ) = 0.

J ist die Uhrableitung von I. Alte Uhren i erfahren den Zuwachs ΔJᵢ/h = Σⱼ neu wⱼ cᵢⱼ (uⱼ−uᵢ). Die Zielwerte dieser Reaktionen sind Vorgaben. Wir prüfen ihre Verträglichkeit. Es gibt keine Wahl einer Lösungswurzel über eine eingehende Randsteigung wie im offenen Kettenmodell.

## Weshalb sich das alte Dreikindbeispiel ändert

Die letzten vier Vorgänger haben Zeiten (17,32,48,56). Bei 64 betragen die Differenzen (47,32,16,8). Mit C=(−8,16,−9,1) verschwinden die gewichtete lineare Summe der Differenzen und die Summe der Koeffizienten. Die quadratische Summe ist −3528. Alle drei Aussagen bleiben bei Verschiebung der neuen Uhr erhalten. Bei genau einer solchen Vorgängerkette je Kind gilt F=0, also w=b. Das gilt auch für die Arme von N39 mit ihren weiter zurückliegenden Vorfahren.

Bei der mittleren Präparation erfordert der alte Zielzuwachs (−94,128,−36,2) je Arm Gewichtssumme 1/4. Dies folgt für variable Zeiten zum Beispiel durch Vergleich der letzten beiden Zielwerte nach Division durch den jeweiligen Koeffizienten und Differenzbildung. Die zwei Arme brauchen also je zwei Kinder. Beide früheren Verteilungen von drei Kindern verfehlen das Ziel. Vier Kinder erfüllen es bei 64 je Kind und ebenso bei 63 und 65 je Paar. Eine freie Endzeit bleibt damit auch bei fester Anzahl möglich.

## Ein neues Gegenbeispiel mit sechs Ketten

Wir geben sechs disjunkte Viererketten gleicher Präparation vor. Jede Kante eines einfachen Graphen auf den sechs Ketten steht für ein neues Ereignis bei 64 mit genau den beiden beteiligten Ketten als strikter Vergangenheit. Die Kinder sind untereinander unvergleichbar. Orte der jeweils anderen Vorgängerkette liegen nicht im Intervall zwischen einem Vorfahren und dem Kind. Beide Koeffizientenfolgen bleiben deshalb intakt.

Jedes Kind erhält den quadratischen Beitrag zweimal und die Konstante 19 einmal. Somit gilt F=−19, w=493/4096 und J=0. Der geometrische Anteil D wächst pro Kind um eins. Der Staubanteil wächst um 19w/2, der Zusatz um k(w−b)²/2. Jede alte Kette mit Grad zwei erfährt denselben Zuwachs

    ΔJ/h = 2w (−376,512,−144,8).

Der Sechserkreis und zwei getrennte Dreiecke haben diese Grade und je sechs Kanten. Daher stimmen beide Wirkungen für beliebiges g und alle alten Reaktionen überein. Die ungerichteten Hasse-Diagramme haben eine beziehungsweise zwei Zusammenhangskomponenten. Die resultierenden Ordnungen sind selbst ohne Namen verschieden. Die Gradänderung der Negativkontrolle erhält zwar den Wert der Wirkung, verfehlt aber die alten Reaktionen.

## Reichweite

Der Test bildet für jede der 64 Kindermengen die transitive Hülle neu und zählt die Zwischenorte, auch mit umgekehrter Nummerierung. Je Geometrie stimmen für 720 Reihenfolgen die Summen der Einzelschritte an allen 4 320 nichtleeren Präfixen mit der direkten Rechnung überein. Das ist eine Additivitätsprüfung bei vorgegebener Zuordnung. Einzelne Zwischenmengen erfüllen im Allgemeinen noch nicht die volle Endlast. Sämtliche alten Uhren bleiben als Randdaten verfügbar.

Die Nichtauswahl betrifft diese stationäre Erweiterung mit zugelassenen unzusammenhängenden Ordnungen. Ein Gesetz, das Zusammenhang fordert, würde eines der Beispiele entfernen. Die Rechnung liefert weder eine kausale Bereitstellung der Lasten noch eine dynamische Wahl der Eltern, Wahrscheinlichkeiten oder eine Garantie für weitere Schichten. Die Zahl 30 bezeichnet hier die Ereigniszahl. N45 ist die Studiennummer. P3 bleibt gesperrt.

## Nachtrag · Auch Zusammenhang reicht nicht

Im zweiten Zielproblem bleiben alle sechs alten Ketten unverändert. Wir setzen neun Kinder bei 64 und den Zielzuwachs je Kette auf 3w (−376,512,−144,8). Der vollständige bipartite Graph K₃,₃ und das Dreiecksprisma haben beide Grad drei. Jedes Kind sieht wieder zwei ganze Ketten. Damit gelten dieselben freien Gleichungen wie oben und w=493/4096. Beide Ordnungen haben 33 Ereignisse und ergeben D=27, Staubanteil −48796579/1204224 und Zusatz 3249/16384. Alle alten Zielreaktionen stimmen überein.

Beide ungerichteten Hasse-Diagramme sind zusammenhängend. Aus jeder Ordnung lässt sich der zugehörige Graph ohne Namen rekonstruieren. Man bestimme die maximalen Ereignisse und verbinde je die beiden unmittelbaren Vorgänger eines solchen Ereignisses miteinander. Diese sechs Vorgängerknoten mit neun Kanten bilden den Inzidenzgraphen auf den Kettenspitzen. Ein Ordnungsisomorphismus müsste auch diesen Graphen und damit dessen Dreieckszahl erhalten. K₃,₃ enthält kein Dreieck, das Prisma enthält zwei. Die Dreiecke werden ausschliesslich im rekonstruierten Graphen gezählt.

Der Nachtrag prüft beide vollen Ordnungen und ihre Umbenennungen. Für neun Kinder wurden keine Geburtsreihenfolgen durchlaufen. Eine Einschränkung auf zusammenhängende Endordnungen schliesst diese Mehrdeutigkeit nicht aus. Die gemeinsame Vorgeschichte besteht weiterhin aus sechs getrennten Ketten. Die Möglichkeit einer solchen Präparation durch autonomes Wachstum bleibt offen.

## Gemeinsamer Ursprung

Eine weitere Gegenprobe verbindet bereits die Vorgeschichte. Eine Wurzel bei 0 ist unmittelbarer Vorgänger aller sechs ersten Kettenorte bei 17. Zwischen Wurzel und jedem der neun Kinder liegen acht Orte. Ihr direkter Kopplungskoeffizient ist daher null. Die Reaktionsänderung an der Wurzel verschwindet. Alle anderen Zuwächse bleiben gleich. Beide vollständigen Rechnungen mit 34 Ereignissen liefern D=28, Staubanteil −57155363/1204224 und Zusatz 3249/16384, wieder mit null bzw. zwei Dreiecken. Beide früheren und beide späteren Ordnungen sind zusammenhängend. Auch diese Kontrolle hält die alten Felder fest. Sie prüft die vollen Anschlussordnungen mit Umbenennung, keine Entstehung der Ausgangsdaten oder Zwischenlasten.
