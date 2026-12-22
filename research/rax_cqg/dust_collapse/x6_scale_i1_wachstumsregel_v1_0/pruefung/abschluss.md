# I1.6 · Endverknüpfung aus lokalen Meldungen

**Ergebnis.** Ein zusätzliches Wachstumsgesetz erzeugt in N25 die Grundform und in N26 die Ergänzung um 11 und 13. Es nutzt die Ordnung der bereits geborenen Ereignisse und das gemeinsame Schalterergebnis aus I1.3. Die Regel braucht weder Gewichte noch Zeiten, Kopplungen oder stationäre Lösungen. Die Nummern dienen ausschliesslich der Zuordnung zum Modell.

## 1. Welche Meldungen entstehen?

Ein Ereignis kennt bei seiner Geburt seine strikte Vergangenheit samt der darin liegenden Schaltermarke $s$ aus $\{-1,+1\}$, soweit vorhanden. Die Anzahl $m=(3+s)/2$ ist die frühe Vorgabe für die gemeinsamen Kinder aus I1.3. Die vorliegende Regel ergänzt diesen Schritt um die Elternwahl des Endereignisses $T$. Sie erzeugt weder das Vorzeichen noch den übrigen Stamm der Ordnung.

Die direkten Eltern eines Ereignisses sind die maximalen Elemente seiner strikten Vergangenheit. Gruppiere sie danach, ob ihre eigenen strikten Vergangenheiten **als Mengen von Ereignissen** übereinstimmen. Eine Gruppe $G$ mit mindestens zwei Mitgliedern ist geeignet, wenn ihre gemeinsame Vergangenheit $K$ die Schaltermarke trägt. Es wird genau die eine bereits eingeführte Marke verwendet.

- **Hauptmeldung.** Gibt es ausserhalb dieser Gruppe unter den direkten Eltern genau ein weiteres Ereignis $b$, meldet der neue Ort die Gruppe $G$, das Ereignis $b$, den gemeinsamen Vorbereich $K$ und die Marke.
- **Reine Meldung.** Bestehen die direkten Eltern ausschliesslich aus einer solchen Gruppe $F$ und gilt $s=+1$, meldet der Ort seine Elternmenge $F$, den Vorbereich $K$ und die Marke.

Die Meldung nennt jeweils auch ihren Ursprungsort. Eltern und Vorbereich lassen sich aus der beim Ursprung bereits abgeschlossenen Vergangenheit bestimmen. Die Grösse der gesamten Ordnung oder die Zahl späterer Kinder ist dazu unbekannt und unerheblich.

## 2. Paarregel als zusätzliche Modellannahme

Für das Endereignis werden $m$ Hauptmeldungen mit derselben Gruppe $G$, demselben weiteren Elternteil $b$, Vorbereich und Schalter zusammengeführt.

**Nur wenn die Hauptmeldungen ein Paar bilden**, fordert die Regel zusätzlich für jede mögliche Mehrfachheit $j=2,\ldots,|G|$ je eine reine Meldung mit $F\subseteq G$ und $|F|=j$ aus demselben Vorbereich und mit derselben Schaltermarke. Die Idee ist, beim Paar alle möglichen Grössen einer direkten Zusammenführung aus der gemeinsamen Gruppe zu berücksichtigen. Für eine einzelne Hauptmeldung entfällt die Paarbedingung.

Sobald ein solcher Satz von Meldungen vollständig ist, darf $T$ entstehen. Die Ursprungsorte der gewählten Meldungen werden verbunden. Ihre Vereinigung mit allen ihren Vorgängern ergibt die strikte Vergangenheit von $T$. In beiden untersuchten Fällen sind die Ursprungsorte paarweise unvergleichbar und somit genau die direkten Eltern von $T$. Jede vollständige Kombination ist ein Angebot. Es wird nie geprüft, ob die Zukunft weitere Meldungen enthalten könnte. Für die beiden untersuchten Ordnungen gibt es genau ein Angebot. Bei einer anderen Struktur wären mehrere oder gar keine Angebote möglich.

Die Regel ist unter Umbenennung kovariant. Jede Umbenennung mit übertragener Marke bildet strikte Vergangenheiten, maximale Elemente und die Gleichheitsklassen der Eltern auf die entsprechenden Mengen ab. Sie wahrt Teilmengenbeziehungen und Anzahlen. Damit werden auch sämtliche zulässigen Meldungskombinationen und ihre unteren Abschlüsse bijektiv übertragen.

## 3. Die zwei Ergebnisse

Die gemeinsame Dreiergruppe ist $G=\{4,5,6\}$, ihr Vorbereich $K=\{0,1,2,3\}$ und der weitere Elternteil $b=21$. Das gemeinsame Schalterereignis ist 2.

| Zweig | Hauptmeldungen | Reine Meldungen | Direkte Eltern von T |
| --- | --- | --- | --- |
| N25, $s=-1$ | 23 | keine erforderlich | 23 |
| N26, $s=+1$ | 23 und 24 | 11 mit Eltern 4 und 5, 13 mit Eltern 4, 5 und 6 | 11, 13, 23 und 24 |

Die Eltern von 12 sind 6 und 11. Ihre Vorgeschichten unterscheiden sich, sodass 12 keine reine Meldung erzeugt. Auch 18 besitzt zwei Eltern mit gleicher Vergangenheit und 22 sogar drei. Deren gemeinsame Vergangenheit besteht jeweils nur aus 0 und trägt die erforderliche Schaltermarke nicht. Die Vorbereiche der Zusatzorte 11 und 13 liegen bereits unter den Hauptkindern. Deshalb kommen in N26 genau zwei neue Relationen hinzu.

**Alternative.** Ohne die Paarbedingung genügen die Hauptmeldungen in beiden Zweigen. Diese ebenfalls lokale und umbenennungskovariante Grundregel führt in N26 nur zu den Eltern 23 und 24. Beide Varianten erfüllen die graphischen Vorgaben. Die Paarregel ist daher eine unabhängige Wahl. Die stationäre Verträglichkeit wird getrennt geprüft. Aus dem lokalen Auswahlverfahren allein folgt keine Entstehung der stationären Gewichte.

## 4. Vollständigkeit und Geburtsreihenfolge

Der Prüfcode liest ausschliesslich die Ordnungsrelationen aus der über SHA-256 geprüften Modelldatei. Er entfernt den ausgezeichneten Zielort im Prüfaufbau, damit keine seiner späteren Beziehungen in die Meldungen eingeht. Anschliessend untersucht er unabhängig alle $2^9=512$ Ergänzungen je Grösse. Genau 18 ergeben pro Grösse ein Vorgängerideal, also eine unter Vorgängern abgeschlossene Menge. Für die Kopplungen aus dem Ideal bis 19 zählt das Programm die Zwischenereignisse zum Ziel neu und wendet den Schichtkern $(1,-9,16,-8,0)$ mit dem letzten Wert für alle Anzahlen ab vier an. Keine der sechs Sonderkorrekturen betrifft das Endereignis. Alle anderen alten Intervalle bleiben unverändert. Sieben Varianten in N25 und vierzehn in N26 bewahren diese Kopplungen. Jeweils genau eine entspricht der Paarregel.

Für jede mögliche Teilordnung der bereits geborenen Ereignisse, also jedes Ordnungsideal $I$ vor der Geburt von $T$, vergleicht der Prüfer die aus den vorhandenen Meldungen gebildeten Angebote mit der Sollvergangenheit von $T$. Ein Angebot liegt genau dann vor, wenn diese Vorgänger alle in $I$ liegen. Die Sollvergangenheit wird nur zur Prüfung verwendet. Bei jeder zulässigen Fortsetzung kann die nächste Geburt jedes Element sein, dessen strikte Vergangenheit bereits vollständig vorliegt. Die Summe der Fortsetzungszahlen über diese Elemente zählt alle natürlichen Geburtsfolgen. Die volle Menge hat genau eine leere Fortsetzung. Die Speicherung nach Idealen fasst gleichwertige Rechnungen zusammen.

| Regel und Grösse | Ideale einschliesslich derjenigen mit T | Geburtsfolgen mit zulässigem Aufschub von T | Davon bei sofortiger Geburt von T |
| --- | ---: | ---: | ---: |
| Paarregel und Grundregel, je N25 | 470 | 2’139’988’236 | 666’029’784 |
| Paarregel, N26 | 498 | 11’594’604’192 | 4’279’976’472 |
| Grundregel, N26 | 506 | 11’713’528’128 | 4’279’976’472 |

Gezählt werden lineare Erweiterungen mit unterscheidbaren Ereignissen. Die beiden Hauptkinder in N26 dürfen ihre Reihenfolge vertauschen. Die Projektion auf 11, 13, 21 und die Hauptkinder hat zwölf mögliche Reihenfolgen in N25 und vierzig in N26. Einzig 21 muss vor seinen Hauptkindern liegen. Insbesondere können 11 und 13 bereits vor 21 geboren werden oder erst nach den Hauptkindern. Die Regel setzt die Nummernfolge der Ereignisse nirgends als Geburtsfolge voraus. Weitere 100 Umbenennungen je Grösse kontrollieren die Zuordnung zum Modell.

## Nachrechnung

Im entpackten Paket mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS abschluss.py
~~~

Die Modellquelle liegt unter `ref/ref/old/i13/Modell.json`. Die Prüfung erzeugt keine Dateien.
