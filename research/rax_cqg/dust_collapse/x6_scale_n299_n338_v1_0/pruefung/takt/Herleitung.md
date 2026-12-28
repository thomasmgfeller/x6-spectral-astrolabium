# N319–328 · Wer darf wann ausgeben?

[Prüfplan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · [Intervallkern](../kern.py) · [N296–297](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/auswahl/Herleitung.md)

Variante II, Λ = 0. Alle Zeiten sind Modellwerte. Wir ändern die Zeiten der vorbereiteten binären Staffel aus N266. Die Auswahl direkter Brücken und der Bitkanal der Vorserie bleiben getrennte Versuche. Die vier Termine lassen sich relativ zu einer vorhandenen Zeitdifferenz angeben. Ob jeder Termin genau einmal genutzt wird, folgt daraus nicht.

## N319 · Woher kommt das Zeitfenster?

Das angebotene Viererfeld aus p und drei r eines Sechserstamms sei samt seiner geordneten, zeitmarkierten Vergangenheit lesbar. Der späteste Eingang p ist eindeutig. Seine sechs unmittelbaren Vorgänger sind die Zielorte e. Jeder besitzt in der vereinigten Vergangenheit der drei r genau einen unmittelbaren Nachfolger f. Der Prüfer findet die Orte durch Mengenoperationen und vergleicht alle sechs Differenzen. In jedem Stamm gilt x = t(f) − t(e) = 1/64. Eine Umbenennung ändert weder den Test noch seinen Wert. Bei uneindeutigem Ergebnis ist keine Ausgabe spezifiziert.

Das setzt die gemeinsame Sicht auf vier Eingänge und den Zugriff auf frühere Zeitwerte voraus. p allein sieht f nicht. Die Anfangspräparation legt x bereits fest. Seine Entstehung wird hier nicht erklärt.

## N320 · Welche Zeitregel ist kausal auswertbar?

Setze τ = x/4 und T gleich der spätesten Zeit der angebotenen Eltern. Vier unvergleichbare neue Orte erhalten dieselben Eltern und die Zeiten T + jτ mit j aus {1,2,3,4}. Zuerst sind die Eltern p und die drei r. Je zwei Pakete werden anschliessend mit allen acht Trägern als Eltern übernommen. Am letzten Übergang entsteht nur ein Schlussort bei T + x. Die Ebenen werden durch die vorab bereitgestellten Paarungen und ein gesondertes Schlusssignal bestimmt. Alle Blätter liefern das gleiche x, das über die Vergangenheit weiter lesbar sein muss.

Der Abstand ist positiv und die Regel verträgt eine gemeinsame Verschiebung der Uhren. Vergleiche zwischen Paketen benötigen kompatible Uhrwerte. Weder die Vierteilung noch das Maximum als Trigger oder die Entscheidung zum Schluss wurden aus der Wirkung gewonnen. j ist ein Platz im Zeitfenster, keine Ereignisnummer.

## N321 · Wann ist ein Platz eindeutig?

Der Leser verlangt vier verschiedene Orte mit identischer strikter Vergangenheit und genau einen Wert in jedem offenen Band von Radius τ/2 um T + jτ. T kann er aus der gemeinsamen Vergangenheit rekonstruieren. Für K = 2 wurden die 24 Erzeugungsreihenfolgen des ersten Pakets bei gleichzeitig vertauschter Eingabe am Schluss geprüft. Die Multimengen der Zeit-, Gewichts- und Reaktionsintervalle sowie die Wirkung stimmen auf dem Ausgaberaster 10⁻⁶ überein. Da die Plätze unvergleichbar sind, ist auch algebraisch jede einzelne Spalte von ihrer Einfügereihenfolge unabhängig.

Die Zeitmarken unterscheiden vier bereits erzeugte Orte. Sie teilen vier vorab gleichartige Bewerber keinem Platz einzeln zu. Unter jeder Vertauschung dieser Bewerber müsste eine deterministische, allein von der identischen Eingabe bestimmte Zuweisung unverändert bleiben. Damit wären ihre Plätze gleich. Eine gemeinsame Instanz könnte alle vier Ausgaben als Menge erzeugen, benötigte dafür aber eine Regel zur einmaligen Ausführung.

## N322 · Bleibt die Wirkung zulässig?

Der Prüfer berechnet für jede Spalte mit n strikt dazwischenliegenden Orten und c(n) = 1, −9, 16, −8, danach null,

    M = 68,5 + Σ c(n) Δt²
    L = 280576/531
    w = M/L bei freien Gewichten
    S_frei = 16 − 1024 w²

Die ersten vier Gewichte jedes Stammes sind 1/8. Auch deren Wirkung ist im Gesamtwert enthalten. Für jede Beziehung i vor j geht c(n) Δt Lwⱼ an i und der Gegenwert an j. Die Reaktion ist die partielle normierte Ableitung bei festgehaltenen anderen Zeiten. Die neue Zeitvorschrift dient der Konstruktion, sie ist keine zusätzliche Zwangsbedingung in der Variation.

Bei K = 2 hat der erste örtliche Träger die Zeit 4,699554151, das Gewicht 0,244744557 und nach Anschluss des Schlusses die Reaktion −6 295,580311. Am Schluss ergeben sich 0,129645949 und −11,774098. Sämtliche in [Lauf.txt](Lauf.txt) erfassten Sollversuche haben Gewichte zwischen 0,008 und 0,381. Die neuen Uhren sind nicht sämtlich stationär.

## N323 · Welche Rückwirkung erreicht die Ausgangsordnung?

Der Kontrolllauf prüft alle K = 2^h für h = 1 bis 7. Jeder Zielort ist Vorfahr des Schlusses. Alle nachträglichen Spalten haben zu jedem erreichbaren Ziel und Vergleichsort mindestens vier Zwischenorte. Daher bleiben die Zielnullen der Basiskonstruktion exakt erhalten. Der Kern prüft die Abschirmung und den Vorzeichenwechsel der Basisgleichungen aus N260. Kleine numerische Reste allein würden keinen Existenzbeweis liefern.

| K | Orte | Zielnullen | Altwerte | Gesamtwirkung | Ende |
|---:|---:|---:|---:|---:|---:|
| 2 | 207 | 36 | 118 | −1 327,993003 | 4,726898 |
| 16 | 1 705 | 288 | 944 | −10 683,261196 | 4,773773 |
| 128 | 13 689 | 2 304 | 7 552 | −85 525,406740 | 4,820648 |

Eine ergänzende interne Formelkontrolle prüft die Zahlen bei Sollzeiten. Für dⱼ = t(p) + jτ bezeichne m(dⱼ) die freie Abschlussmasse eines einzelnen Sechserstammes nach N270–271. Die Reaktion bei ℓ steigt um 16 Σⱼ (dⱼ − ℓ)m(dⱼ). Sie erreicht 24 073,922791, die grösste absolute Reaktion aller geprüften Sollaufbauten. Oberhalb der Blätter fallen Beiträge vor den acht Eltern wegen der vier Zwischenorte weg. Damit gilt Mⱼ = 68,5 + 2 Σᵢ ((4 + j − i)τ)² für i = 1 bis 4. Mit F(M) = 16 − 1024(M/L)² ist der gesamte Zuwachs gegenüber K einzelnen Stämmen

    ΔS = K Σⱼ F(m(dⱼ)) + (K−2) Σⱼ F(Mⱼ) + F(M₄).

Diese Rechnung verwendet denselben Basiskern und ist keine externe Replikation.

## N324 · Was übersteht der Takt?

Jede neue Zeit darf unabhängig um ±ε mit ε = 0,0001 vom aus ihren tatsächlichen Eltern berechneten Soll abweichen. Die Stammzeiten bleiben fest. Der kleinste Elternabstand ist mindestens τ − ε. Das Maximum der Eingänge übernimmt höchstens den grössten bisherigen Zeitfehler. Nach m Schritten liegen absolute Fehler daher in ±mε, beide Extreme sind erreichbar. Für die vier Plätze bleiben die absoluten Bänder bis m = 19 getrennt, bei m = 20 überlappen sie über verschiedene Realisierungen hinweg. Im selben lokal bekannten Bezug T genügen weiterhin 2ε < τ. Der implementierte Intervalltest verwirft bei Ungewissheit und deckt hier die sieben Paketebenen ab.

Die Intervallrechnung über alle Orte bis K = 128 liefert |R| ≤ 24 097 und beim grössten Versuch ein Ende in [4,819847, 4,821448]. Für die Frist allein folgt aus t(p) + (h+1)(x+ε) bei h = 50 höchstens 5,497623, bei h = 51 erreicht der späte Rand 5,513348. Die ungünstigste Frist 5,50 lässt folglich h ≤ 50 zu. Für h > 7 wurden keine vollständigen Netze gebaut. Fehler beim Ablesen der Stammuhren oder ein abweichender Gang der Uhren sind nicht eingeschlossen.

## N325 · Erzwingt die Last die richtige Ausgabe?

Bei zwei Stämmen ändern wir das erste Paket und bauen den Schluss zur Diagnose auch bei Leserfehler neu auf. Die übrige Konstruktion bleibt unverändert. Kein bereits entstandener Ort wird gelöscht.

| Plätze | Leser | Spalten und Last |
|---|---|---|
| 1, 2, 3 | Stopp | Ein negatives Gewicht, Minimum −0,259478 |
| 1, 2, 3, 4, 4 | Stopp | Gewichte zulässig, Spitze 30 454,417994 |
| 1, 2, 3, 3 | Stopp | Gewichte zulässig, Spitze 24 073,922791 |

In der letzten Zeile existieren zwei verschiedene Ereignisse zur Zeit des dritten Platzes. Alle Altwerte und Zielnullen bleiben erhalten. Die Wirkung verändert sich auf −1 327,627700. Das Gegenbeispiel widerlegt die Folgerung aus Last und Gewichten auf eine korrekte Belegung. Die Leserprüfung ist eine eigene Vorschrift.

## N326 · Kann eine Kette die Ausgabe zählen?

Der erste Ort des ersten Pakets erhält die vier ursprünglichen Eltern. Jeder nächste Ort erhält allein seinen unmittelbaren Vorgänger. Die vier Zeiten bleiben dieselben. Der Schluss übernimmt wieder alle angebotenen Orte. Die veränderten Zwischenzahlen erzeugen zwei Gewichtsverstösse, das Minimum liegt bei −0,326044. Die seriell angeordnete Ausgabe mit diesen Zeiten scheitert. Wirkung und Reaktionen bei unzulässigen Gewichten sind nur formale Diagnosewerte. Andere Zähler mit zusätzlichem Speicher bleiben offen.

## N327 · Was kostet die Gruppierung?

Innerhalb eines vorgegebenen Paares haben die beiden Pakete disjunkte Vergangenheiten, die vier Mitglieder eines Paketes jeweils dieselbe. Der Prüfer verifiziert diese Eigenschaft bis zur letzten Zusammenführung. Sie dient der Zuordnung im angebotenen Paar, wählt den Partner aber nicht. Unter K gleichartigen Paketen gibt es (K−1)(K−3)⋯1 erste perfekte Paarungen, weil der erste betrachtete Teilnehmer jeden anderen erhalten kann. Bei vier sind es 3, bei acht 105. Soll ein externer Plan jede dieser Paarungen einzeln adressieren, benötigt er bei fester Wortlänge mindestens 2 bzw. 7 Bit für diese Stufe. Das ist keine universelle Speicheruntergrenze für alle Erzeugungsverfahren.

Ein einzelner Empfänger, der beliebige Teilmengen der vier Plätze unterscheiden und Wiederholungen erkennen muss, hat 16 mögliche Belegungen und benötigt vier Bit für eine direkte Maske. Bei verschiedenen Teilmengen kann eine Anfrage zu einem Platz ihrer symmetrischen Differenz verschiedene Antworten erfordern. Ein solcher Speicher erfasst keine unbekannte Paketidentität. Zugriff, Schreibvorgänge, Sperren und Rückstellung sind nicht physisch modelliert.

## N328 · Bleibt die Bilanz von N297 bestehen?

Im Zusatznetz müssen alle benutzten Eingangskanten positive ganze Einheiten tragen. Jeder der vier lokalen Eingänge braucht daher mindestens vier Einheiten. Der Prüfer setzt dieses Minimum an und prüft jede Weitergabe sowie die vollständige Entnahme für jeden Ort ausser dem Schluss. Ein Blattträger erhält vier Einheiten. Je Viererebene verdoppelt sich der Bestand pro Träger, weil acht Eltern jeweils ein Viertel abgeben. Der letzte Ort erhält alles. Bei K = 128 liegen dort 16K = 2 048 Einheiten. Eine feste Kapazität C verlangt K ≤ C/16. Bei beliebiger Teilbarkeit skaliert der Ansatz auf sechs Einheiten pro Stamm mit 3/8 je erster Kante. Ein zweiter Durchlauf ohne Rückführung erfordert neuen Vorrat.

Der Ansatz bilanziert nur den Zusatzfluss ab den bereitgestellten p und r. Die Auffächerung einer Meldung auf vier Empfänger verbraucht vier getrennte Übertragungsanteile. Weder die Quelle dieses Vorrats noch die Energie von Zugriff und Takt folgt aus den signierten Reaktionen. Die Zeitvorschrift ist unter den angegebenen Zugriffsannahmen lokal auswertbar. Der Versuch einer autonomen Herleitung von Paarung, Einmaligkeit und Nachschub endet offen. P3 bleibt HOLD.
