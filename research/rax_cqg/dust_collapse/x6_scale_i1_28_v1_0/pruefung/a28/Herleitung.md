# I1.28 · Kann ein Ereignis sein Gewicht aus seiner Vergangenheit bestimmen?

**Für die strikte Vergangenheit lautet die Antwort in N25 und N26 nein.** Bei der Geburt genügt dagegen eine zusätzliche Annahme. Kann das Ereignis schon vor der Gewichtswahl seine eigene Uhr mit den beiden letzten Uhren der Vorgängerkette vergleichen, liefert eine einzelne Regel die Referenzgewichte. Die Referenzrechnung setzt diese Gewichte bereits ein. Die Übereinstimmung ist deshalb eine interne Konsistenzprüfung.

## 1. Welche Daten sind verfügbar?

Wir prüfen die offene Variante A aus I1.27 im Modus L mit W = 2049. Die Nenndaten der Kette sind

$$
t_0=0,\quad t_1=1,\quad t_2=B=2+1/65536,\quad w_2=1/8.
$$

Der Gleichungsgenerator liefert in beiden Zweigen genau zwei Kandidaten mit strikter Vergangenheit {0, 1, 2} und Eingangskopplungen (16, −9, 1) in der Reihenfolge der Kette. Die folgenden Angaben rechts der ersten Spalte gehören zu den Zielereignissen und werden für die erste Prüfung ausgeblendet.

| Ereignis | Eigene Uhr | Gewicht | Rolle in der Wirkung |
|---|---|---|---|
| 3 | 19/6 + Z/2²¹ | 1/8 | Uhrbindung und W-Term |
| 15 | B + 1 | 0 | Quelle mit verschwindendem Quellimpuls |

Der Prüfer liest die Zeitformeln mit symbolischen D, a und Z ein. Er verwendet für die Abschätzungen das ganze Suchintervall −32 ≤ Z ≤ 34 aus I1.20. Es umfasst die dort nachgewiesenen Lösungsbänder. Damit wird kein neuer Existenzbeweis für jeden Wert des Suchintervalls beansprucht.

## 2. Was die Vorgängerdaten ausschliessen

Betrachte das Präfix aus der Kette und den beiden Zielplätzen. Zulässig sind die Ordnung, die Kopplungen zum jeweiligen Platz und beliebige für beide Plätze identische Informationen aus der Vergangenheit, einschliesslich der Zweigwahl. Der Tausch der Plätze lässt alle diese Daten unverändert. Eine deterministische Regel, die beim Umbenennen der Plätze ihre Ausgaben entsprechend vertauscht, muss daher zweimal dasselbe Gewicht q liefern. Das gilt auch für eine gemeinsame Entscheidung über beide Plätze.

Der grösste Einzelfehler ist mindestens 1/16, denn 1/8 ≤ |q−1/8| + |q|. Die Wahl q = 1/16 erreicht diese Grenze und ist bei vorgegebener Summe 1/8 die einzige symmetrische Aufteilung. Ein unter dem Tausch invariantes Zufallsgesetz gibt den beiden möglichen Orientierungen dieselbe Wahrscheinlichkeit. Für eine vorab festgelegte Orientierung beträgt die Trefferwahrscheinlichkeit höchstens 1/2. Bei einer gemeinsam entstandenen, noch unbenannten Rollenverteilung entfällt diese Vorgabe. Wie sich die weiteren Ereignisse an solche Rollen koppeln, wäre eine eigene dynamische Frage.

Die Tauschbarkeit gilt nur für das beschriebene Präfix. Ein vorab bekannter Quellenstatus, eine gekennzeichnete Leitung oder eine auswertbare Reihenfolge der Geburten würde die Daten erweitern. Insbesondere ist die vollständige Wirkung an den beiden Orten verschieden.

## 3. Hilft die Variation der Gewichte?

In der Vorzeichenkonvention der mitgelieferten Wirkung aus I1.22 hängt der variable Beitrag beider Eingangsspalten bei festgehaltenen übrigen Grössen wie folgt von den Gewichten ab.

$$
I=-\tfrac12\left[w_3 F(t_3)+w_{15} F(t_{15})\right],\qquad
F(t)=19+16t^2-9(t-1)^2+(t-B)^2.
$$

Die Quellen und Uhrbindungen enthalten keine dieser Gewichtsvariablen. Auch an ausgehenden Paaren zählt das jeweilige Zielgewicht. Beide Gewichte stehen im Bestand fest. Der Versuch, aus ihnen frei variierbare Grössen zu machen und die zugehörigen Gleichungen F = 0 hinzuzunehmen, scheitert bereits an der quadratischen Ergänzung

$$
F(t)=8\left(t+\frac{9-B}{8}\right)^2+10+B^2-\frac{(9-B)^2}{8}>\frac{63}{8}.
$$

Das gilt für alle reellen Zieluhren bei den gegebenen Vorgängeruhren. Auch bei fester Summe gibt es im Innern keine stationäre Aufteilung für die Referenzuhren. Setzt man die Gewichte auf (1/8−η, η), folgt

$$
\frac{dI}{d\eta}=\frac{(t_3-t_{15})[8(t_3+t_{15})+18-2B]}{2}>5{,}27.
$$

Beide Faktoren sind positiv und wachsen mit der Uhr bei 3. Es genügt daher, die untere Intervallgrenze einzusetzen. **Bei zusätzlich angenommener Minimierung** über 0 ≤ η ≤ 1/8 ist η = 0 das eindeutige Randminimum. Dies verlangt den vorgegebenen Gesamtbetrag, die Nichtnegativität, beide Uhren und die angegebene Vorzeichenkonvention. Ein allgemeines Minimierungsprinzip für die Wirkung wird daraus nicht abgeleitet.

## 4. Eine bedingte Regel am Geburtsort

Bei einer Kette aus genau drei strikten Vorgängern mit dem genannten Eingangsvektor prüft das neue Ereignis j, ob die jüngste Zeitspanne länger ist als die vorherige. Die Indizes 1 und 2 bezeichnen den mittleren und den jüngsten Vorgänger in dieser Kette.

$$
w_j=w_2\,\mathbf{1}\{t_j-t_2>t_2-t_1\}.
$$

Bei Gleichheit ist das Gewicht null. Die Entscheidung braucht weder den anderen Empfänger noch das Zweigbit. Die Differenz der Zeitspannen ist bei 15 genau −1/65536 und bei 3 mindestens 32759/196608. Damit erhält 15 das Gewicht null und 3 das Gewicht 1/8. Eine gemeinsame Verschiebung aller Uhren fällt heraus. Eine gemeinsame positive Streckung multipliziert die Differenz mit einem positiven Faktor und erhält damit die Entscheidung.

Bei Anzeigefehlern von höchstens ε pro Uhr verändert sich die Differenz um höchstens 4ε. In den ursprünglichen Einheiten bleibt die Wahl für ε ≤ 1/262144 richtig. Der Grenzwert ist scharf für unabhängig begrenzte Fehler. Bei 15 können die Fehler an Ziel und mittlerem Vorgänger positiv und der Fehler am jüngsten Vorgänger negativ sein. Bei gleichem Fehlerbetrag oberhalb der Grenze wechselt die Entscheidung. Diese Aussage betrifft die Klassifikation bei exakt bekanntem Gewicht des jüngsten Vorgängers.

Die Regel wurde nach Kenntnis der beiden Referenzen gewählt. Sie setzt am Ziel bereits verfügbare Uhren in gemeinsamer Skala voraus. Im stationären Modell hängt die Berechnung der Uhr bei 3 selbst von der bereits eingesetzten Gewichtszuweisung ab. Das Auslesen der Uhr aus der Lösung und das anschliessende Wiederfinden ihres Gewichts wäre als Entstehungsgesetz zirkulär. Zur Wahl einer ausschliesslichen Verbindung **vor** der Geburt fehlt dem Sender weiterhin das Unterscheidungsmerkmal. Die Kosten einer Zustellung an beide und der Ursprung der Uhren bleiben offen. Die Formel ist auf andere Systemgrössen gesondert zu prüfen.

## 5. Nachrechnung

Das Skript `test.py` verwendet den Referenzordner `ref` im Paket. Relativ dazu stehen die Variation in `ref/ref/bestand22/bestand.py`, der Gleichungsgenerator in `ref/ref/ref/ref/ref/lokal19/lokal.py` und der Suchbereich in `ref/ref/ref/ref/lokal20/Feste_Uhren.md`. Ausgangspunkt ist das [Prüfarchiv zu I1.27](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0).

Je Zweig prüft der Test die ursprünglichen Variationszeilen, die Vertauschung, die beiden Polynomidentitäten und die rationalen Schranken. 120 Umbenennungen des Präfixes, zwei Randwerte, zwei affine Zeitskalen und zwei Ziele ergeben 960 Entscheidungen pro Zweig. Hinzu kommen je 24 Fehlerkombinationen an den Intervallgrenzen und ein Gegenbeispiel oberhalb der Toleranz. Die universellen Aussagen folgen aus den Identitäten und Ungleichungen. Interne Modellprüfung. **P3 HOLD.**
