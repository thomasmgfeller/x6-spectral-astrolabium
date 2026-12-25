# I1.30 · Woher kommt die Zweigwahl, und wie erreicht sie 21?

**Die Vorgeschichte allein legt die beiden verschiedenen Fortsetzungen nicht eindeutig fest.** Mit einer lokalen Zweigwahl bei 2 kann dieselbe Weitergaberegel beide vorbereiteten Ordnungen bedienen. Unter einer zusätzlichen Beschränkung auf direkte Verbindungen zwischen Orten positiven Gewichts erreicht die Wahl vier Orte jedoch nicht. Wir bestimmen genau, welche einzelne längere Übertragung diese Lücke schliesst.

## 1. Welche Form von Autonomie wird geprüft?

In der offenen Variante A, Modus L, sind $D$ und $a$ wie in I1.21 vor der Wahl bekannt. Die Daten bis einschliesslich der Uhr und des Gewichts bei 2 enthalten weder die Zweigwahl $s$ noch ihre Folgen. Insbesondere sind die spätere Gesamtgrösse, die zweigabhängigen Hilfsuhren, die Zieladresse und die Sollreaktion $j_2$ keine zusätzlichen Eingaben. Das Programm vergleicht die Zeit- und Gewichtsfelder und Eingangspaare von 0, 1, 2, 17, 20, 22 symbolisch für beide Zweige. Von diesen Orten bilden nur 0 und 1 die strikte Vergangenheit von 2. Die übrigen drei unvergleichbaren Orte liefern 2 keine Nachricht. Die Vorgaben $j_0=-0{,}187$, $j_1=3{,}465$ sind gemeinsam. Die freien Lastplätze des Gleichungsgenerators bleiben beim Vergleich der Felder unbesetzt.

Für $d=D-1941$ im Intervall $[0,7/4]$ gilt aus dem Schaltergesetz

$$
j_s(d)=0{,}3585245+0{,}00635995d+s(0{,}0298695+0{,}00004045d).
$$

Wer bei bekanntem $D,a$ ohne $s$ einen einzigen Wert festlegt, hat für mindestens einen Zweig einen Fehler von mindestens der halben Differenz. Der Mittelwert erreicht diese Grenze. Der **optimale grösste Fehler** über den ganzen Bereich beträgt daher exakt $0{,}0299402875$. Ein deterministisches Anfangswertgesetz mit exakt gleichem Eingang kann nicht beide verlangten Ausgaben reproduzieren. Es kann eine davon auswählen. Der Befund schliesst weder eine stochastische Dynamik noch eine bisher unbeobachtete Anfangsvariable aus.

Das Intervall zwischen dem grössten Minuswert und dem kleinsten Pluswert hat Breite $389439/8000000$. Ein lokaler Sollwert mit Fehler kleiner als die halbe Breite lässt sich durch Vergleich mit $1164973/3200000$ sicher einem Zweig zuweisen. Das Zweigbit kann also bereits im Sollwert enthalten sein. Die realisierte Reaktion aus späteren Ausgängen wäre bei 2 als Eingang unzulässig.

## 2. Eine gemeinsame, bedingte Regel

Die beiden Zustände des Schalters sollen unterscheidbar bleiben. Bei festem Eingang braucht man dafür mindestens zwei unterscheidbare Ausgänge. Ein Bit reicht für diese Auswahl. Es gibt hier weder eine vorgegebene Wahrscheinlichkeit noch einen Beweis für die Entstehung des Bits.

1. Bei 0 dieselbe Nachricht wie in I1.26 bilden und bei 1 weitergeben. Bei 2 die lokale Wahl genau einmal treffen. Mit derselben Wahl den Sollwert, die Prognose der Uhr bei 3 und den Gesamtbedarf aus I1.29 berechnen.
2. Auf den zugelassenen Wegen die Wahl unverändert weitergeben. Beim Zusammenlaufen konsistenter Kopien genügt eine davon. Die zeitbedingte Auswahl aus I1.28 betrifft eine andere Frage, nämlich die Rollen von 3 und 15. Der Zweig unterscheidet diese beiden Orte nicht.
3. Am Ort 21 den gewählten Vorzeichenzweig der Zeitgleichung verlangen. Die Zahl der späteren Geschwister mit Elternmenge $\{4,5,6,21\}$ beträgt $(3+s)/2$. Der Generator prüft beide Eigenschaften separat. Diese Angaben sind Sollwerte aus den Ordnungen. Ihre Reproduktion erzeugt die Ordnungen nicht.

Für die 49-Bit-Näherung vor der Wahl prüft das Programm die rationalen Schranken aus I1.26 erneut. Für die feste Mitte des jeweiligen Hilfsuhrenbandes sind $|\Delta j_2|,|\Delta A_3|<10^{-11}$. Wegen der affinen Zeitgleichung hat der daraus prognostizierte Gesamtbedarf einen Fehler unter $10^{-11}/[8(2^{21}+1)]<6\cdot10^{-19}$ in Modelleinheiten. Weitere 578 Auswertungen auf einem Gitter vergleichen direkt mit den beiden Referenzzweigen. Das ist eine Prognose für die ursprüngliche Präparation. Für die Wirkung eines real verstellten Schalters wäre eine neue Lösung nötig.

## 3. Welche Wege stehen zur Verfügung?

Ein Link ist ein striktes Paar ohne Zwischenort. Wir bestimmen die Links durch transitive Reduktion der vollständigen Eingangsordnung. Auch Paare mit Kopplung null bleiben beim Bilden der Ordnung erhalten. Im Hasse-Diagramm gibt es von 2 nach 21 genau den Weg

$$
2\longrightarrow15\longrightarrow16\longrightarrow19\longrightarrow21.
$$

Der Test entfernt jeden der vier Links einzeln und bestätigt jeweils die Unerreichbarkeit. Insbesondere genügt der andere direkte Vorgänger 22 von 21 nicht. Die Ereignisse 2 und 22 sind unvergleichbar.

**Bedingung für die Gegenprobe.** Wir erlauben eine Kopie nur zwischen Orten positiven Gewichts auf einem Link. Die Referenzlösungen haben die vier Nullorte 15, 17, 20 und 22. Die Sperre ist eine Zusatzannahme über einen möglichen Transportmechanismus. Aus der Wirkung allein folgt sie nicht. Beispielsweise trägt 15 nach 16 den Faktor $(1-10^{-11})w_{16}$ trotz $w_{15}=0$.

In beiden Ordnungen bleiben dann unter den positiven Nachfolgern von 2 genau 16, 18, 19 und 21 unerreicht. Getestet wird jede einzelne zusätzliche Übertragung auf einem bereits vorhandenen strikten Nicht-Link-Paar mit von null verschiedener Kopplung und zwei positiven Enden. Es wird keine Ordnungsrelation hinzugefügt.

| Ziel der Prüfung | Alle hinreichenden Einzelübertragungen |
|---|---|
| Nur 21 erreichen | 2 → 16, 2 → 19 oder 2 → 21 |
| Alle positiven Nachfolger von 2 erreichen | ausschliesslich 2 → 16 |

Der zweite Befund folgt bereits aus der Vergangenheit von 16. Unter seinen Vorgängern ist nur 2 selbst zugleich ein möglicher Sender mit positivem Gewicht und Zugriff auf die Wahl bei 2. Das Paar hat $c_{2,16}=-9$. Dieser Koeffizient ist kein Nachweis für einen physikalischen Kanal. Die Reparatur ist hier eine Aussage über **Erreichbarkeit**, einschliesslich einer angenommenen Leitung ohne Verzögerung und Verluste. Ihr Energiebedarf und ihre Rückwirkung sind offen. Eine andere Möglichkeit wäre, an 15 eine informationsführende Rolle trotz Nullgewicht zuzulassen.

## 4. Unabhängigkeit von der Reihenfolge

Die Prüfung zählt für die bereits vorliegenden Ordnungen alle linearen Erweiterungen. Zu jedem nach unten abgeschlossenen Teilzustand werden alle zulässigen nächsten Orte besucht. Das Programm speichert zusätzlich die Menge der Orte, bei denen die Nachricht verfügbar ist. Die Markierung steht für die Anwesenheit der unveränderten Nachricht, unabhängig vom Vorzeichen des Bits. Bei jedem Übergang muss sie exakt der bereits geborenen Teilmenge von 2 und seinen positiven Nachfolgern entsprechen. Die Zählung addiert Fortsetzungen mit ganzzahligen Vielfachheiten. Sie gibt keine Wahrscheinlichkeiten an.

| Stamm mit zwei zusätzlichen Hilfsenden | Orte | Links | Geprüfte längere Paare | Teilzustände | Geburtsfolgen |
|---|---:|---:|---:|---:|---:|
| N25 | 27 | 44 | 66 | 1 402 | 807 683 506 104 |
| N26 | 28 | 49 | 68 | 1 546 | 4 930 101 576 576 |

Die Zählungen gehören zum Drei-Enden-Modell. Sie unterscheiden sich deshalb von denen der ursprünglichen N25/N26-Ordnungen. Die Regel besteht die Reihenfolgeprüfung auf dem gegebenen Graphen mit der zusätzlich zugelassenen Übertragung. Für eine autonome Dynamik fehlen unter anderem die Entstehung der Wahl, die Auswahl der Rollen, der physikalische Träger und die entsprechende Energiequelle. I1.31 prüft als verbleibende, konkret übertragbare Hypothese die unveränderte lokale Gewichtsregel.

## Reproduktion

Im entpackten Paket mit Python 3.12 und Standardbibliothek `python3 -IBS verify.py` ausführen. Die Referenz ist [I1.27 auf main nach PR 627](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0). Relativ zu `ref/` liefern `ref/ref/bestand22/bestand.py` die Felder, `ref/ref/ref/kanal.py` das Schaltergesetz und `a26/test.py` den Codierer. Keine externe Replikation. **P3 HOLD.**
