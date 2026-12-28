# N229–231 · Was lässt sich an einem Ort ablesen?

[Prüfer](test.py) · [Protokoll](Lauf.txt) · [Ausgangsordnung und Vergleichsregel N221](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/83ce1658bf990412a429af0e40bb20154d72d52c/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/pruefung/lokal)

Die folgenden Regeln sind nach Kenntnis des Doppelwegs konstruiert. Der Prüfer baut die direkte Elternrelation auf, bildet in der Referenz den transitiven Abschluss und gewinnt die Eltern als Maxima der Vergangenheit zurück. Die Namen A, B, e usw. dienen der Konstruktion und dem Sollvergleich.

Ein **Blick der Tiefe d** sieht im unmarkierten Hasse-Diagramm nur den Ort und die über höchstens d direkte Schritte rückwärts erreichbaren Orte mit den dortigen Deckrelationen. Keine Elternzahl ausserhalb des Ausschnitts, keine Zeit, keine Nachfolger, kein Wissen über die Anzahl anderer Zweige. U₀(x) = {x}, Uⱼ₊₁(x) ist die Vereinigung der direkten Eltern aller Orte aus Uⱼ(x). Gezählt werden verschiedene Orte am Ende eines Wegs genau dieser Länge, auch wenn ein anderer Weg kürzer wäre. Die beiden Aussagen über minimale Tiefen gelten ausschliesslich für diesen Informationsbegriff und die angegebenen Auswertungsbereiche.

## N229 · Zwölf Anschlüsse mit einer Bedingung

Am Stand 77 haben alle 18 e je zwei direkte Vorgänger. Die Regel „eine Einheit pro Eingang“ gäbe damit zunächst 36. Die Bedingung

    (|U₁|,…,|U₈|) = (2,2,2,2,2,2,2,1)

wählt unter sämtlichen 77 Orten genau die sechs e mit Eingang von A₇ und B₇. Die zwei gleich langen Arme treffen am achten Schritt im letzten Stammort zusammen. Erst hieraus erhält man 6 · 2 = 12 verschiedene Deckrelationen. Tiefe acht ist minimal. Zum Vergleich hat ein e über A₈ und B₈ bis einschliesslich Tiefe sieben genau den gleichen Ausschnitt, zwei getrennte Ketten zu je sieben Vorgängern.

Die Wahl von acht benutzt Wissen über die Zielgruppe. Ein anderer Zusammenführungsschritt erfasst andere Gruppen. Selbst die volle Vergangenheit eines einzelnen so ausgewählten e enthält keinen Hinweis, ob im Ganzen vier, sechs oder acht Kopien dieses Zweigs vorkommen. Die Zahl zwölf ist eine Summe lokaler Zählungen über den gegebenen Bestand. Eine physische Ausstattung pro Deckrelation, ihre anfängliche Verfügbarkeit, der Transport über f und der spätere Verbrauch sind daraus nicht hergeleitet.

### Welche Trennung ist möglich?

Bei einem e sollen von zwei unterscheidbaren Eingängen je ein ganzer Eingang dem Weg über f und dem Seitenweg zugeordnet werden. Im Referenzgraphen vertauscht eine Spiegelung A und B und spiegelt die ausserhalb der Zielgruppe liegenden Zweige nach der symmetrischen Häufigkeitsmatrix. Sie fixiert alle sechs ausgewählten e und jeden Ort des neuen Aufbaus. Der Prüfer verifiziert die Spiegelung an allen 100 Orten. Keine der 2⁶ = 64 ganzen Zuordnungen bleibt unter ihr fest. Eine deterministische kovariante Auswahl einer solchen Zuordnung ist damit sogar bei Kenntnis der Endordnung unmöglich. Die Spiegelung erhält auch die symmetrischen Armzeiten und die aus den Vergangenheiten berechneten Gewichte.

**Gegenprobe.** Sind die Einheiten nach dem Eingang ununterscheidbar und beide Ausgänge bekannt, ist eine Aufteilung der Anzahl zwei auf zwei gleich versorgte Kanäle ohne Wahl eines Arms möglich. Sind auch Bruchteile zugelassen und die Ein- und Ausgangssummen je eins, erzwingt Spiegelinvarianz der beiden Eingangszeilen genau die 2×2-Matrix mit allen Einträgen 1/2. Weder das Vorhandensein beider Ausgänge noch ihre gleiche Versorgung folgt aus der Spiegelung.

## N230 · Zahl der Kinder oder Auswahl der Kinder?

Eine lokale Vorschrift kann die nachträglich gezählte Zahl **aller direkten Kinder** eines Ortes in der Zielgruppe treffen. Das ist eine andere Aufgabe als in N221, wo die Zahl neuer Orte für eine schon vorliegende Elternliste gesucht war. Hier prüfen wir die Ziel-e, f, g und sämtliche neuen Orte bis s im vollständigen Referenzaufbau.

1. Bei mindestens drei direkten Eltern, von denen mindestens einer genau einen Elternort besitzt, gib null aus.
2. Sonst gib bei (|U₁|,|U₂|,|U₃|) = (2,2,2) zwei aus.
3. Sonst gib eins aus.

Das ergibt zwei für e und h, null für s, sonst eins. Bei p haben alle Eltern zwei Eltern. Bei s gibt es mindestens zwei r mit je einem Elternort sowie mindestens ein p. Bei h bleiben die zwei Ketten rückwärts bis e getrennt, bei q treffen sie nach drei Schritten in h zusammen. Die Rückwärtsausschnitte der Tiefe zwei sind bei h und q isomorph, daher reicht kein kleinerer Blick auf diesem Bereich. Die gemeinsame strikte Vergangenheit der beiden Eltern hat bei h genau 19 Orte mit den beiden Maxima A₇, B₇, bei q genau 26 Orte mit einzigem Maximum h.

**Grenze.** Die übrigen alten e haben ebenfalls zwei getrennte Eingangsketten bis Tiefe drei, aber nur ein direktes Kind. Ein zweites p über denselben sechs e ändert die Kinderzahl jedes dieser e von zwei auf drei, ohne deren Vergangenheit zu ändern. Auch ein Weglassen von s ist an seinen Eltern nicht erkennbar. Die Vorschrift passt die Zahlen einer Familie an. Sie entscheidet weder über das tatsächliche Ende noch über die Identität der Kinder.

Am Stand 77 wirken alle 720 Permutationen der sechs Zielzweige als Automorphismen. Die 15 ungeordneten Paare bilden einen einzigen Orbit, ebenso die 15 vollständigen Paarungen aus je drei Paaren. Eine deterministisch und kovariant gewählte Teilmenge von Paaren muss unter allen Permutationen fest sein. Nur die leere Menge und alle 15 Paare erfüllen dies. Eine einzelne Paarung kann daher aus diesem Stand nicht auf diese Weise gewählt werden. Eine Verteilung über Paarungen oder die Angabe einer Isomorphieklasse ohne konkrete Zuordnung ist eine andere Ausgabe.

## N231 · Wiederholung und Identität

**Ausschluss für wiederholbare Ausgaben.** Betrachte einen deterministischen Erzeuger, der bei jeder Auslösung dasselbe unveränderliche Ideal liest. Jede ausgegebene Gruppe stiftet frische Instanzen, etwa auch dann, wenn keine vorgegebenen Kandidaten einzeln geprüft werden. Ist die Gruppengrösse b, so liegen nach n Auslösungen nb Instanzen vor. Daher sind ein positiver Fortschritt bei einer Auslösung und eine feste Obergrenze für beliebig viele Wiederholungen unvereinbar. Dies gilt auch bei gruppenweiser Gleichzeitigkeit und anschliessender Wiederholung. Die Aussage setzt voraus, dass die erneute Auslösung möglich bleibt. Eine Sperre, ein veränderliches Elternregister oder die Einsicht in die erste Ausführung verändert die Eingabe. Für Zufallsannahmen siehe auch N219. Hier wird keine allgemeine Unmöglichkeit für einmalige Prozesse behauptet.

**Gegenmodell mit anderer Ereignisidentität.** Für eine vorgelegte Elternmenge D wäre der Schlüssel D allein zu grob. Er kollabiert die beiden k über demselben h. Die 23 neuen Orte haben nur 20 verschiedene Elternlisten. Wir erproben folgende Zusatzdefinition.

- Ist D = {y}, sind |U₁| bis |U₄| von y alle zwei und haben beide Orte aus U₃ dieselben zwei direkten Eltern, so erzeuge die Menge der Schlüssel (D,g) für jedes g aus U₁(y).
- Sonst erzeuge nur (D,leer).

Bei den vorgelegten Listen des Anbaus erfüllt genau der Ursprung h der k diese Sonderbedingung. Für jeden seiner direkten Vorgänger gibt es einen getrennten Schlüssel. Die f über e werden nicht doppelt angelegt, da die beiden Arme von e im vierten Rückwärtsschritt noch getrennt sind. Die Verwendung wirklicher Vorgänger statt einer Sortierung nach Namen macht die Konstruktion kovariant. Mit den neuen Schlüsseln als Eltern der nächsten Stufen ergibt sich ein zum Ziel isomorpher Anbau. Für den Test kann man die beiden k eines h beliebig bijektiv mit seinen beiden g indizieren. Eine rückblickend kanonische Identifizierung eines bestimmten bestehenden k mit einem g folgt daraus nicht. Vertauschen beider k samt ihren ℓ bei festgehaltenen g erhält die unmarkierte Endordnung.

Bei Mengenvereinigung mit dem Bestand erzeugt auch eine dreimal wiederholte Vorlage der Listen nur 23 verschiedene Schlüssel. Die Berechnung eines Schlüssels ist zustandsfrei. Die Identifikation gleicher Ausgaben ist ein eigenes Postulat. Wer wirklich genau einmal eine Nachricht oder eine neue physische Instanz liefern muss, benötigt zusätzlich eine entsprechende Ausführungsregel. Die Listen einschliesslich Paarung, Zeitwahl, Abdeckung und Endbedingung sind vorgegeben. Bereits die Ausgabe der sechs ursprünglichen e aus einer Elternliste gelingt hiermit nicht. Ohne Angebote findet kein Fortschritt statt.

### Scharfe Schranke bei einzeln wiederholbaren Schlüsseln

Für einen **seriellen** Prüfer seien die 23 neuen Ereignisse samt Schlüsseln und Elternrelation fest vorgegeben. Ein Schlüssel darf angeboten werden, sobald alle seine Eltern vorhanden sind, auch beliebig oft nach erfolgreicher Ausführung. Die erste Anfrage muss angenommen werden, alle späteren müssen abgewiesen werden. Der Prüfer liest nur den Schlüssel und seinen eigenen Zustand, ohne zusätzlichen lesbaren Ausführungsbestand.

Die Menge der erfolgten Annahmen ist ein Ordnungsideal der 23er-Ordnung. Jedes Ideal ist durch topologisch geordnete Angebote erreichbar. Pro Paar gibt es das leere Ideal, neun Möglichkeiten ab h mit je null bis zwei Schritten entlang der beiden k–ℓ-Ketten sowie zwei weitere Ideale mit q bzw. q und r. Das ergibt zwölf. Vor s sind die drei Paargruppen und p unabhängig, mit s ist alles vollständig. Insgesamt

    2 · 12³ + 1 = 3457 Zustände.

Zwei verschiedene Ideale trennt eine einzige zulässige Anfrage. Wähle ein minimales Element der symmetrischen Differenz. Seine Eltern liegen in beiden Beständen, das Element selbst nur in einem. Die geforderten Antworten sind verschieden. Die Speicherung des Ideals genügt umgekehrt, folglich sind genau 3457 Zustände oder mindestens zwölf Bits in gemeinsamer fester Binärkodierung erforderlich. Der Prüfer vergleicht sämtliche 5 973 696 Paare. Die zwölf Bits und die zwölf Eingänge aus N229 haben unterschiedliche Bedeutung. N220 behandelte nur vier Präfixquoten. Bei Zugriff auf eine gespeicherte Ordnung kann diese selbst als Speicher dienen. Konkurrenz, Identifikationskosten und Adressierung sind in dieser Schranke nicht enthalten.

### Kontrollen und Grenzen

Der Prüfer testet die Auswahl, die Kinderzahlen, die Schlüssel und eine vollständige Umnummerierung an je einem Aufbau aller 46 Grössenlisten aus N227 sowie allen 35 ungeordneten Viereraufteilungen bei acht Zweigen. Dies sind Strukturtests. Bei 18 Zweigen bleibt das Schlussgewicht der Vorserie unzulässig. Die Hilfsschlüssel und Zählungen ändern keine Zeit, Relation oder Gewicht der Referenz. Eine physische Realisierung der Schlüssel und ein allgemeines Gesetz für beliebige Ordnungen sind NOT_RUN.
