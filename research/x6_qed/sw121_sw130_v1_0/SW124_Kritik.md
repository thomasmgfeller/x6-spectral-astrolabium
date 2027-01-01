# SW124 · Gegenversuche mit einer präzisen Leseruhr

[Vorabplan](Pruefplan.md) · [Unabhängige Gegenrechnung](kritik124.py) · [Daten](kritik124.json) · [Zeitmodell](../sw101_sw110_v1_0/Pruefplan.md) · [Zelle](../sw111_sw120_v1_0/Pruefplan.md)

## Wo könnte ein Gegenleser ansetzen?

Der Vergleich zweier Dateien genügt für T noch nicht. Ein Leser könnte etwa messen, wann der erste bestätigte J-Übergang nach einem kurzen Einbruch verfügbar wird. Eine winzige Verschiebung könnte trotz gleicher gerundeter Zeitmarke auffallen. Für T benötigen wir daher ein Paar mit gleichem zulässigem **zeitlichem Ablauf** aller beobachtbaren Ausgaben. Ein winziger Restfehler allein wäre kein Beweis der Gleichheit.

Wir nehmen die vollständige [5-ns-Pflichtkontrolle](../sw111_sw120_v1_0/serien114.json) mit 36 000 IDs, ohne Abbrüche, mindestens 47 ns Ruhe je Leitung. Die Klausel über isolierte Kontrollen im Toleranzband schliesst J bei konstant +16 ps und P bei 0 ps ein. Die Serie erfüllt auch SW16 mit XY unten 5856 gegenüber höchstens 4174, jeweils von 6000. Eine Regel, die jede solche Phasenlage wegen eines möglichen Problems sperrt, scheitert bereits an der intakten Serie. Wäre nur der Fall synchroner P- und J-Proben nutzungspflichtig, entfiele dieser Schluss.

Wir prüfen den ersten START getrennt bei 3750 und 6750 ps ab ID-Beginn. Gegenpegel von −10 bis +10 ps relativ zur P-Anforderung, P-Wert an der Anforderung jeweils strikt im Innern. Q bleibt am ungestörten Pfad, R am unveränderten Anschluss. J sieht beim nächsten Abtasten bereits seit 6 ps wieder den normalen Pegel. Der laufende 40-ps-Kandidat wird verworfen. Die nächsten regulären Flanken liegen weit ausserhalb dieser Qualifikation. Es gibt keinen internen Kandidaten an der freigegebenen J-Schnittstelle. Zählt ein zusätzlicher Ausgang auch verworfene Kandidaten oder verrät die Abfragedauer diesen internen Zustand, hat sich die Schnittstelle geändert.

In C wird die Schiene entsprechend dem vorherigen Bit frisch gesetzt. Beide geprüften Positionen sind Wiederholungen. Bei 23 ist es Code 01, bei 26 Code 10. Die Flanken bei +105 und +565 ps lassen sich in beiden Verläufen gleich wählen. SW111 schreibt keinen Wert eines von der Fehlursache abhängigen Zeitversatzes vor. E sieht somit auch vor Rundung desselben Belegs dieselben Wechsel. Die Quittung ist echt. E, J, R und die Aufsicht bleiben intakt. Die innere D-Störung und Schienenwahl sind demselben beliebig fehlerhaften C-Zweig zugeordnet. Der Schluss wäre für einen Vertrag mit einem einzelnen vorgeschriebenen Bauteilfehler neu zu prüfen.

## Exakte Zeitgleichheit und die Restladung

SW101 modelliert die gelieferten logischen D-Intervalle nach Kompensation direkt. Der gestörte C-Zweig darf alle regulären D-Querungen genau beibehalten. Damit und mit gleicher Wahl der unabhängigen Umgebungszeiten bleiben auch die ungerundeten Bestätigungszeiten gleich. Die folgende zusätzliche Rechnung prüft, ob ein einfacher Einpol zwingend eine verräterische Verschiebung der nächsten Querung verursacht.

Wir verwenden die zulässige [Lastwahl aus SW114](../sw111_sw120_v1_0/SW114_Kritik.md) mit 25 Ω und insgesamt 40/ln(2) fF. Die Halbwertszeit ist 1 ps. Der gemeinsame Kompensationsbetrag ist in der Zeitkoordinate enthalten. Orientiere die normierte Spannung v so, dass der intakte Plateauwert 1 ist, bei Adresse 23 also durch Spiegelung. Sei X = 2^((t−tᵢ)/ps), mit P bei X = 1. Bei konstantem Antrieb u hat die Einpolantwort die Form v = u + c/X. Vor dem nächsten regulären Treiberwechsel K gilt gesund v = 1−ρ/X, danach v = (K−ρ)/X bis zum folgenden Wechsel.

Für die erste ID liegen die regulären Schwellen bei etwa 5191 und 8188 ps. An 23 startet die Schaltung aus Ruhe. An 26 ist der vorherige Wechsel mehr als 1400 ps entfernt. Der nächste Treiberwechsel liegt in beiden Fällen über 1400 ps in der Zukunft. Es genügen daher die konservativen Grenzen 0 ≤ ρ ≤ 2⁻¹⁴⁰⁰ und K ≥ 2¹⁴⁰⁰.

Gefordert seien zwei zusätzliche Halbwertsquerungen L < 1 < U im Abstand von jeweils höchstens 40 ps zur Probe. Also L ≥ 2⁻⁴⁰ und U ≤ 2⁴⁰. Wähle den Puls am Treiber und den nächsten Wechsel wie folgt.

| X des Wechsels | Antrieb danach | Spannung danach bis zum nächsten Wechsel |
|---|---:|---|
| A = ρ + L/2 | 0 | L/(2X) |
| B = (L+U)/2 | 1 | 1−U/(2X) |
| H = K−ρ+U/2 | 0 | (K−ρ)/X |

Einsetzen an A, B und H zeigt Stetigkeit. Es gilt 2ρ < A < L < B < U < K < H < 2(K−ρ). Die ersten beiden Stücke schneiden 1/2 genau bei L und U. Ab H ist die Spannung exakt die gesunde, noch vor der nächsten regulären Querung bei 2(K−ρ). Ohne die kleine Verschiebung von K auf H läge diese Querung bei 2K−U, tatsächlich etwas früher. Der Ausgleich erfolgt innerhalb des Treibers in C. Er erfordert weder einen Eingriff in die unabhängigen Beobachter noch eine Änderung der Last.

Dies ist ein Existenzbeispiel mit frei wählbaren reellen Zeiten im Modell. Es sagt nichts über die praktische Einstellbarkeit eines derart kleinen Ausgleichs. Mit anderer Beschränkung der Ansteuerung oder direktem Zugriff auf analoge Restgrössen wäre die Anwendbarkeit neu zu zeigen. Die exakte elektronische Abstimmung ist für den Vertrag über gelieferte logische Intervalle keine Zusatzforderung.

## Abfragen und Zufall

Auch ein adaptiver Leser könnte das Paar nur bei einer ersten abweichenden Antwort oder Ankunftszeit trennen. Wähle dieselben erlaubten Anschlussdaten, gespeicherten Daten, Uhren, Antworten nach dem Ausgang und äusseren Bedingungen in beiden Welten. Jede bis dahin gleiche Historie und derselbe interne Zufall erzeugen dieselbe nächste Abfrage oder Wartezeit. Auch Schweigen bis zu einer Frist ist identisch. Rücklesen derselben gespeicherten Daten ergibt dieselbe Antwort. Es gibt folglich keinen ersten Unterschied, auch wenn sich der Leser beliebig viele endliche Schritte Zeit lässt. Endloses Warten verletzt die Pflicht in der gesunden Welt.

Für einen randomisierten Leser sind die zwei konkreten Eingangswelten unabhängig vom Zufallsband festgelegt. Die gemeinsame Wahl desselben Bandes ist eine Kopplung zweier Ausführungen mit unveränderten Randverteilungen. Ist p die Wahrscheinlichkeit rechtzeitiger korrekter Freigabe im intakten Fall, so ist die Wahrscheinlichkeit der Fehlfreigabe im gestörten Fall mindestens p. Ein Erfolg mit Wahrscheinlichkeit eins auf der Kontrolle erzwingt damit Fehlfreigabe mit Wahrscheinlichkeit eins auf der Variante. Die Argumentation braucht keine gemeinsame Ausnahmemenge über alle möglichen Verläufe.

## Numerische Gegenproben

Im Studienordner mit Python 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS kritik124.py | cmp - kritik124.json
```

Das Programm importiert keinen früheren Leser. Es prüft die Stetigkeit und die exakte Wiedervereinigung der Spannungen mit Brüchen an 3200 Parameterpunkten. Davon getrennt prüft es lokal je Polarität alle Zusatzintervalle von −a bis b mit a,b ganzzahlig von 1 bis 40 ps. Die Tabelle zählt zuerst den Pegelunterschied und erst bei gleichem Pegel den Flankenunterschied. Proben genau auf einer Flanke werden getrennt ausgewiesen.

| J relativ zu P | Gleichstand an einer Flanke | Pegel abweichend | Nur Flanken abweichend | Lokal unsichtbar |
|---|---:|---:|---:|---:|
| −16 ps | 40 | 960 | 135 | 465 |
| 0 ps | 0 | 1600 | 0 | 0 |
| +16 ps | 40 | 960 | 135 | 465 |

Bei +16 ist b < 16 und a+b < 40 nötig für strikte Unsichtbarkeit. Die Summe von 39−b für b von 1 bis 15 ist 465. Bei −16 vertauschen sich a und b. Jede der unsichtbaren Varianten hat zur P-Probe einen laufenden internen Kandidaten. Dessen Offenlegung würde diese Beispiele unterscheiden. Auch die synchrone Gegenprobe trennt die Verläufe, erbringt aber keine Garantie über alle erlaubten Phasen. Die Zählung ist weder eine Fehlerrate noch der Beweis für beliebige Leser. Den Vollserienvergleich führt die separate Integration durch.
