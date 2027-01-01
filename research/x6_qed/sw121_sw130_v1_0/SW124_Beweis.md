# SW124 · Unabhängiger Beweis über gekoppelte Lesevorgänge

[These T und zugelassene Ausgänge](Pruefplan.md) · [Fehlervertrag SW111](../sw111_sw120_v1_0/Pruefplan.md) · [Verhalten von J](../sw101_sw110_v1_0/Pruefplan.md)

**Behauptung.** Bereits ein festes Paar aus einer erforderlichen intakten Serie A und einer gestörten Serie F genügt für alle Leser der Klasse. Jeder Leser gibt F mit genau derselben Wahrscheinlichkeit frei wie A. Die Wahrscheinlichkeit bezieht sich auf seine eigenen Zufallsentscheidungen bei fest vorgegebenen Versuchsverläufen. Keine Fehlerrate des Bauteils wird vorausgesetzt.

## 1 · Konstruktion vor der Wahl eines Lesers

Verwende den vollständigen Plan 6901 mit der in [SW114](../sw111_sw120_v1_0/serien114.py) ausdrücklich als Kontrolle abgeleiteten START-Folge. Auch ID 25 824 beginnt bei Offset 5 ns. Die 36 000 IDs haben keine Abbrüche und auf allen fünf Leitungen liegen isolierte 3-ns-Impulse bei Offset 5 ns mit mindestens 47 ns Ruhe vor. Dies erfüllt die Pflicht aus [SW61](../sw61_sw70_v1_0/Pruefplan.md) mit mehr als 20 ns Ruhe. Die Durchführung A ist intakt und muss verwendbar sein. Die Nutzbarkeit kommt aus der Spezifikation, unabhängig vom Verhalten des bisherigen Lesers.

Alle Zeiten ab erster ID in ps. Wähle P, Q, R und E nominal, J mit konstanter Phase +16, fehlerfreie Referenzmeldungen innerhalb des Fensters, kein Drift und keine lokalen Zeitfehler. Die 32-µs-Marken samt Schlussmarke erlauben diesen Gang. Die Probenabstände betragen 1000 und die Abweichungen liegen innerhalb ±50. Der Anschluss hat Zeitkonstante 1100000/4023 ps und stationären Pegel 2000000/4023 mV. Für den ersten START von 5000 bis 8000 liefert die Sprungantwort bis zur 250-mV-Schwelle eine steigende Querung zwischen 5191 und 5192, die Entladung eine fallende zwischen 8187 und 8188. Wähle diese nominellen Zeiten am kompensierten D. Für den ersten START gilt damit

| Index i | Anforderung t = 750 + 1000(i−20) | D in A | D in F | P in beiden | J tastet bei |
|---|---:|---:|---:|---:|---:|
| 26 | 6750 | 1 | 0 | 1 | 6766 |
| 23 | 3750 | 0 | 1 | 0 | 3766 |

Jede Zeile bezeichnet einen **eigenen** Verlauf F. Ändere lokal D auf dem offenen Inneren zwischen t−w/2 und t+w/2 zum Gegenpegel für 0 < w < 32, etwa w = 20. Die Wahl an den Intervallenden ist belanglos. Die Anforderung liegt strikt im Inneren. Der fehlerhafte C-Zweig steuert bei dieser Anforderung nach realer Leerung genau die Schiene des Vorwerts an. Der Vorwert ist hier jeweils der korrekte Wiederholungswert in A. Für alle anderen Anforderungen bleibt die Auswahl unverändert. Dieses Verhalten verlangt kein Wissen über den Leser oder die Zukunft. Ein D-Wechsel und eine falsche Auswahl im selben C-Zweig sind ausdrücklich zugelassen. Q hat seinen entkoppelten Ausgang und bleibt nominal.

## 2 · Gleichheit an der ganzen zugänglichen Schnittstelle

* Alle Abtastungen des J-Pegelwegs liegen ausserhalb des Eingriffs. Der kleinste Abstand zu t ist 16. Die letzte reguläre Flanke ist bereits bestätigt oder J ist noch im anfänglichen Tief. Die Flankenstufe beginnt eine Gegenprüfung und verwirft sie vor Ablauf von 40. Der nächste reguläre Wechsel ist über 1400 entfernt. Damit sind sogar die Bestätigungszeitpunkte selbst gleich. Der verworfene Kandidat gelangt weder als Alarm noch als zusätzliches Ereignis an den Ausgang.
* Wähle in beiden Verläufen dieselben zulässigen Zeiten der Ausgangstreiber. Die an E anliegenden Schienen sind **zu allen Zeiten** gleich. Sie zeigen 00 zur Leerprüfung bei t−170, wechseln bei t+105 nach 10 bzw. 01 und bei t+565 zurück. Die bestätigten Übergänge liegen bei t+125 und t+585. Kopie und Quittung bei t+275 und t+425 haben echte übereinstimmende Adressen und Werte. Die nächste Leerprüfung folgt 245 nach bestätigter Löschung, gefordert sind 150. Es gibt keinen ausgefallenen Schreibvorgang und keinen Fehler in E.
* A/B und R liegen vor dem isolierten Eingriff. Die externe physikalische Anregung, der Plan, sämtliche übrigen Leitungen, Uhren, Versorgungsfenster und Aufsichtssignale bleiben gleich. Insbesondere müssen überhaupt keine Ereignisse im Transport hinzukommen. Identische Daten und Zeitpunkte erlauben dieselben fehlerfreien Transporte, Bindungen, Fristen und beide Abzüge. Die geöffnete Zuordnung ist ebenfalls dieselbe. Die Schlussbarriere nach frühestens Ende plus 2 µs kann in beiden Fällen eingehalten werden. Nach Abschluss kann der identische reguläre Betrieb beliebig fortgesetzt werden.

Damit stimmen auch die zeitlich aufgelösten Ausgänge vor jeder Leserreaktion überein. Die Behauptung stützt sich auf die Konstruktion und die tatsächlichen Zugangsgrenzen. Der [Vollserienvergleich](../sw111_sw120_v1_0/serien114.json) prüft dazu die gespeicherten Aufzeichnungen. Allein gleiche Prüfsummen oder dieselbe SW16-Wertung würden den Schluss auf die ganze Schnittstelle nicht tragen. Die korrekte elektrische Zuordnung bleibt in diesem Paar erhalten.

## 3 · Belastung und ein möglicher Einwand gegen exakte Zeiten

Im Vertrag sind die am belasteten D gelieferten logischen Intervalle massgeblich. Ein analoger Rest ausserhalb dieses Zugangs darf nicht als zusätzliche Information verwendet werden. Man könnte dennoch einwenden, ein Rest am Kondensator könnte die **nächste** reguläre Querung minimal verschieben. Eine blosse Rundung würde bei zugänglichen exakten Zeiten als Argument nicht genügen.

Hier ist eine separate Realisierung im idealen lokalen Einpolmodell. Wähle 25 Ω, J mit 15 fF, Zelle mit 7,5 fF und Altlast (40/ln 2 − 22,5) fF. Die Zeitkonstante τ ist 1/ln 2 ps, die Halbwertsverzögerung 1 ps wird kompensiert. Die Schienenlasten von je 15 fF an 25 Ω liefern in beiden Läufen dieselbe Verzögerung von 0,375 ln 2 ps, in den gewählten Ausgangszeiten enthalten. Alle Lasten bleiben fest. Für die Rechnung auf D die feste Kompensation bei allen Zeiten gleich zurücknehmen.

Normiere den Gegenpegel auf 1 und den ungestörten Treiber während der betrachteten Pause auf 0, nötigenfalls durch Spiegelung der Spannung. Die gewünschte Gegenphase beginnt bei p und endet bei q = p + w. Sei b der ungestörte normierte Knotenwert bei p, hier praktisch null und jedenfalls kleiner als 1/4. Der Impuls am Treiber beginne bei s und ende bei r mit

    s = p + τ ln(1/2 + b)
    r = q + τ ln((1 + exp(−w/τ))/2).

Dann gilt s < p < r < q. Bei p liegt die Spannung bei b + 1 − exp(−(p−s)/τ) = 1/2. Von diesem Wert steigt sie weiter bis r und fällt anschliessend. Bei q ist sie exp(−(q−r)/τ) − exp(−w/τ)/2 = 1/2. Es gibt genau die beiden geforderten Querungen.

Am nächsten regulären Wechsel des Treibers von 0 nach 1 liege der Knoten in A bei a und in F bei a+δ. Die Ruhe nach q von über 1400 ps macht beide Werte kleiner als 1/4 und δ ist positiv. Verzögere diesen einen Treiberwechsel innerhalb des gestörten C-Ausgangs um h = τ ln(1+δ). In diesem Zeitraum liegt A bei 1−(1−a)exp(−u/τ), F bei (a+δ)exp(−u/τ) für 0 ≤ u ≤ h. Bei h stimmen die Werte exakt überein, beide noch unter 1/2. Ab dort sind Zustand und Ansteuerung identisch. Es folgt dieselbe reguläre Querung. Die Grössenordnung der Idealisierung lässt sich direkt begrenzen. Wegen δ < 2⁻¹⁴⁰⁰ gilt h < τ·2⁻¹⁴⁰⁰ < 10⁻⁴²⁰ ps. Dies ist eine mögliche interne Verlaufsform des beliebig gestörten Zweigs. Sie verlangt idealisierte stetige Zeiten und beansprucht keine erreichbare Stellgenauigkeit im Labor. Im direkten Modell gelieferter D-Intervalle ist diese Zusatzrechnung entbehrlich.

## 4 · Leser mit Speicher, Interaktion und Zufall

Fixiere dieselbe erlaubte unabhängige Umgebung und denselben Anfangszustand auf Leserseite. Kopple zwei Ausführungen durch dieselbe Folge privater Zufallswerte. Die Störung ist bereits festgelegt und hängt von keinem dieser Werte ab.

Zu Beginn stimmen alle zugänglichen Historien überein. Bei gleicher Historie bis zu einem Schritt entstehen dieselben internen Rechnungen, Anfragen und Weckzeiten. Die Zeitentwicklung zwischen Ereignissen bekommt dieselbe zeitabhängige Eingabe. Ein ohne Rückwirkung abgefragter Ausgang antwortet auf dieselbe Anfrage zur selben Zeit mit demselben Inhalt. Dies gilt auch für die Abwesenheit einer Meldung bis zu einem Timeout. Gleichzeitige Ereignisse erhalten dieselbe zulässige Behandlung. Die Eindeutigkeit des Ablaufs und die ausgeschlossene Häufung unendlich vieler Aktionen auf einem endlichen Zeitintervall tragen die Induktion bis zu jeder endlichen Entscheidung. Die Argumentation umfasst interne Rückkopplung, zusätzliche Speicher, beliebig genaue Uhren und spätere Quittungen.

Für jede gemeinsame Zufallsfolge gilt deshalb entweder keine korrekte rechtzeitige Nutzung von A oder Freigabe auch von F bei falschem gespeichertem Originalbit. Unbegrenztes Warten auf A fällt unter die erste Möglichkeit. Bei messbaren Entscheidungen haben die gekoppelten Ausführungen die richtigen Randverteilungen, da der Leser in beiden dieselbe unabhängige Zufallsquelle besitzt. Bezeichne mit p die Wahrscheinlichkeit korrekter rechtzeitiger Nutzung von A. Die Wahrscheinlichkeit einer Fehlfreigabe von F ist mindestens p. Infolgedessen beträgt die Summe der beiden Verletzungswahrscheinlichkeiten mindestens eins. Das schliesst auch gleichzeitige Garantien mit Wahrscheinlichkeit eins aus, ohne einen Wahrscheinlichkeitsraum über alle möglichen Störungsverläufe einzuführen.

Der Schluss verwendet nur ein Paar. Er erfordert weder ausschliesslich passive interne Rechenschritte noch eine Begrenzung der Rechenleistung. Eine neue Messung vor der Auswahl, ein Einfluss auf den Sensor, ein veröffentlichter unbestätigter J-Kandidat oder ein fehlerkorrelierter Seitenkanal würden die geprüfte Schnittstelle ändern. Für solche Systeme liefert der Beweis keine Aussage. Frühere Architekturen tragen ihre eigenen Fehlerverträge. Aus deren Einzelbefunden allein folgt diese Behauptung nicht.
