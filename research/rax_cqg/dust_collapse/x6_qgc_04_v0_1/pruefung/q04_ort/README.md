# X6-QGC-04 · Ortsdiagnose an drei Ebenen

**Entwurfsprüfung vom 23. Dezember 2026 · NOT_READY · Hardware NOT_RUN · P3 HOLD**

Grundlage sind die [Wegprobe von QGC-02](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/) und die [Nullmodelle von QGC-03](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/). Die nachfolgenden Grenzen und Kontrollen sind eigene Vorschläge für Referenzlicht. Sie erfordern zusätzliche, unabhängig kalibrierte Ortsmessungen. Die vier geplanten Zählkanäle liefern diese Information allein nicht.

## 1 · Was ein Ortsbild widerlegen kann

Wir integrieren die Intensität über die senkrechte Bildrichtung und erhalten ein Profil auf der y-Achse der Testebene vor der Blende. Die y-Koordinaten werden vorab mit einer unabhängigen Referenz vermessen und in Millimeter auf der Objektseite umgerechnet. Die drei Streifen werden vor der Messung festgelegt.

| Streifen | Intervall in mm | Gesuchte Grösse |
|---|---|---|
| Links | [−0,8, 0,8] | untere Leistung L₀ |
| Brücke | [1, 3] | obere Leistung U₂ |
| Rechts | [3,2, 4,8] | untere Leistung L₄ |

Alle drei Grössen stammen aus demselben Zeitfenster, mit gleicher Integrationshöhe, gleicher Leistungsskala und ohne Polarisationsauswahl. Im Idealfall genügen relative Anteile an einer gemeinsamen Gesamtleistung. Der Test gilt auch bei einer anderen gemeinsamen Normierung. Für die Fehlerbilanz müssen registrierungs-, polarisations- und ortsabhängige Effekte, Hintergrund, Dunkelbild, Schärfe und mögliche Doppelbilder in den gleichzeitigen Grenzen enthalten sein. Bei kalibrierter absoluter Messabweichung e pro Streifen kann z.B. L = max(0, Schätzung − e) und U = min(1, Schätzung + e) für konsistente Anteile verwendet werden. Die Gesamtunsicherheit ist unabhängig festzulegen.

### Satz für mögliche Bewegung während einer Belichtung

Angenommen, jedes Momentprofil steigt bis zu einem Maximum monoton an und fällt danach monoton ab. Plateaus sind erlaubt. Lässt sich zu jedem Zeitpunkt ein solches Maximum in einem gemeinsamen Intervall der Länge Δ wählen, dann erfüllen die zeitintegrierten Streifenleistungen F die Ungleichung

    F₂ ≥ max(0, 2b − Δ) min(F₀,F₄) / (2r).

Dabei sind r = 0,8 mm und b = 1 mm die Halbbreiten der äusseren Streifen und der Brücke. Für jeden Punkt der Brücke links vom gesamten Maximalintervall ist die Momentintensität mindestens der Mittelwert über den linken Streifen. Rechts gilt die entsprechende Aussage für den rechten Streifen. Nach Integration über Zeit und Ort liefern diese beiden Stücke zusammen mindestens die angegebene Fläche. Ihre Gesamtlänge beträgt mindestens 2b − Δ. Der Beweis setzt keine feste Strahlbreite, Leistung oder Gaussform voraus. Das Ergebnis betrifft das projizierte Profil in der kalibrierten Testebene.

Damit muss ein Modell mit nur einem solchen Fleck bei min(L₀,L₄) > 0 mindestens folgende Bewegung zulassen.

    Δ_min = max(0, 2b − 2r U₂ / min(L₀,L₄)).

Fehlt eine positive Untergrenze, setzen wir Δ_min = 0 und treffen keine positive Aussage. Nur wenn eine unabhängig abgesicherte obere Bewegungsgrenze strikt unter Δ_min liegt, scheidet die betrachtete Einzelfleckklasse aus. Eine solche Obergrenze könnte aus einer externen schnellen Ortsreferenz samt Schranke für Zwischenzeiten folgen. Eine angenommene ruhige Aufnahme reicht dafür nicht.

**Gegenbeispiel.** Ein Einzelstrahl, der die Hälfte der Zeit bei 0 und die andere Hälfte bei 4 mm verweilt, erzeugt genau dasselbe integrierte Ortsprofil wie zwei gleich helle orthogonal polarisierte Strahlen. Auch ein polarisationsabhängiger Bildteiler kann zwei Zentren vortäuschen. Daher sind Kurzzeitbilder, eine gegenprüfbare unabhängige Abbildung und Einzelortproben für beide Polarisationen erforderlich. Ein einzelner räumlicher Modus mit mehreren Intensitätsmaxima ist ebenfalls möglich. Dieser Satz zählt keine Hilbertraumdimensionen.

### Zahlenbeispiel

Wir nehmen zwei gleich helle, orthogonal polarisierte Gaussfelder mit Intensitätsprofil proportional zu exp(−2(y−y₀)²/w²) an. Wir lassen jeweils bis 0,10 mm physische Abweichung vom Sollort und zusätzlich e = 0,002 als Fehlerspanne je Streifen zu. Die Rechnung verwendet theoretische Streifenanteile als synthetische Schätzwerte. Von der eigenen Seite nehmen wir nur den sicher erfassten Anteil und addieren an der Brücke beide maximalen Beiträge. Die breite Variante verwendet die konservative Radiengrenze aus QGC-02. Für die schmale Variante gilt die zweite symmetrische Lösung im Luftmodell bei x = 227,5 mm. Die angesetzten Fehlerspannen sind noch zu belegen.

| Fall | w in mm | L je Seite mindestens | U₂ höchstens | Δ_min mindestens |
|---|---:|---:|---:|---:|
| Breit | 0,8467592 | 0,46505 | 0,018762 | 1,9354 mm |
| Eng | 0,3306343 | 0,49799 | 0,002001 | 1,9935 mm |

Eine breite Lücke zwischen den Fenstern allein garantiert keine dieser Schranken. Sie folgen aus den tatsächlich einzusetzenden Leistungsgrenzen. Vor Freigabe sind die erwarteten Strahlorte, zwei Dimensionen, Polarisation und Restlicht ausserhalb der Fenster separat zu prüfen.

## 2 · Kann eine polarisationsselektive Blende den Test vortäuschen?

Im normalen Betrieb liegt V bei 0 und H bei 4 mm. Damit sind Ort und Polarisation vollständig gekoppelt. Ein Polarisationsfilter kann dieselbe Auswahl wie eine Ortsblende treffen. Wir benötigen deshalb pro Ort zusätzlich die jeweils andere Polarisation, bevor die Blende erreicht wird. Ein Drehen vor BD1 allein ändert gleichzeitig den Ort. Als Kalibrieroptionen kommen eine unabhängig abgebildete Einzelorteinspeisung oder ein nach BD1 eingeschobener, registrierter Polarisationswechsel infrage. Die Lage und das Profil sind nach jeder Änderung erneut zu belegen. Die benötigte Diagnoseoptik ist im bisherigen Platzmodell offen.

### Zwei Eingaben geben eine einseitige Schranke

Für jede feste Eingabemode und jeden Blendenschritt sei die Leistung am vorgesehenen Ausgangsfenster bezogen auf die unabhängige Eingangsleistung durch einen positiven Operator E auf der zweidimensionalen Polarisation beschrieben, mit E ≤ I. Das setzt einen linearen, passiven Aufbau mit unveränderter Spektral- und räumlicher Mode voraus. Bei Sperrung betrachten wir analog die gesamte weitergeleitete Leistung einschliesslich Fehlleitung und Streuung in möglichen Einkoppelbereichen. Ein ungemessener Teil braucht eine unabhängige Obergrenze.

Bei zwei orthogonalen Eingaben H und V ist die Summe beider Leistungen die Spur. Deshalb gelten für jede Polarisation an demselben Ort

    T_offen ≥ max(0, L_H + L_V − 1)
    T_gesperrt ≤ min(1, U_H + U_V).

Die erste Ungleichung folgt aus der maximalen Eigenzahl von höchstens eins. Für die zweite ist die Spur eine Obergrenze der maximalen Eigenzahl. L und U müssen die wahre orthogonale Bezugsbasis einschliessen. Ungenaue Präparation, Unterschiede der Spektren, Hintergrund und endliche Abbildung gehören in diese Bilanz. Die Grenzen gelten je Ort und je Maske, auch für gemischte Polarisationen, unter den genannten Voraussetzungen.

**Gegenprobe.** Hat E in allen vier Matrixeinträgen den Wert 0,008, sehen H und V je nur 0,8 % Durchlass. Diagonale Polarisation lässt 1,6 % durch. Die Einzelwerte unter 1 % wären zu schwach. Das Verfahren erkennt ausserdem keine verlustfreie Polarisationsdrehung oder Phasenänderung. Dafür sind getrennte Stokes- und Phasenprüfungen erforderlich.

### Geometrische Probe der Kante

Der nominelle Schnitt bei 2 mm darf im Beispiel um 0,10 mm verschoben sein. Zusammen mit der Strahlverschiebung verbleiben 1,8 mm Abstand. Für eine ideale Trennkante im Gaussmodell ist der Anteil jenseits der Kante höchstens erfc(√2·1,8/w)/2. Mit je ±1,5 mm breitem Auswertefenster um den Sollort, mindestens 0,999 Durchlass auf der freien und höchstens 0,001 auf der gesperrten Seite und je 0,0005 absoluter Messspanne liefern die Spurgrenzen im breiten Fall

- mindestens 0,99589 im eigenen Fenster bei offenem Weg,
- höchstens 0,003022 weitergeleitete Leistung bei gesperrtem Weg.

Alle Zahlen sind Planungsannahmen der Bildebene. Insbesondere sind Beugung, Reflexionen und erneute Faserkopplung damit noch nicht erfasst. Ein Intensitätsverhältnis von 1 % zwischen unerwünschtem und gewünschtem orthogonalem Zweig kann im kohärenten Fall den normierten reinen Zustand um den Spurabstand √(0,01/1,01) ≈ 0,09950 verschieben. Eine solche Leckage darf nicht pauschal als Fehler von einem Prozentpunkt in eine andere Messung übertragen werden.

## 3 · Umkehrkontrolle an BD2

Nach BD1 ist jeder Eingang einzeln zu messen. In Stellung SWAP tauscht die Folge Q(+45°), W(45°), Q(−45°) die Polarisation bei Sollphase 0. In Stellung IDENTITY ergibt Q(+45°), W(45°), Q(+45°) im Ideal die Identität, weil sich die Verzögerungen auf derselben Achse zu 2π addieren. Die zweite Stellung verlangt ausdrücklich eine nachweisbar rückstellbare letzte Platte oder eine separate Prüfung der Baugruppe. Der bisherige Entwurf sieht dort einen fixierbaren Halter vor. Die Kontrolle ist nur bei nachgewiesener Platz- und Austrittsfreiheit aller drei Orte zulässig.

| Einzelweg | Nach BD1 | BD2 mit Tausch | BD2 ohne Tausch |
|---|---|---|---|
| V | 0, V | 4, H | 0, V |
| H | 4, H | 4, V | 8, H |

Orte in Millimetern. Drei feste Auswertebereiche und der gesamte ausserhalb erfasste Anteil bleiben für beide Messungen unverändert. Auch bei gleicher Zielmitte sind Einzelfeldformen, Leistung, Neigung und Wellenfront zu prüfen. Der Test erfasst eine Verschiebung der Einzelbeiträge zum gemeinsamen Ausgang. Er beweist keine Interferenz oder Einphotonennatur.

### Gleicher Schwerpunkt genügt für die Überlagerung nicht

Zwei ansonsten gleiche skalare Gaussfelder mit gemeinsamer Taille w₀, parallelem Versatz s und Winkelunterschied θ in der Taillenebene haben im paraxialen Modell den Betragsüberlapp

    |γ| = exp[−s²/(2w₀²) − (π w₀ θ/λ)²/2].

Dies folgt durch Integration des Produkts der verschobenen Gaussamplituden mit der linearen Phasenrampe. Bei gleicher Leistung, idealer globaler Phase und Integration über die ganze Querschnittsfläche ist der maximale Beitrag zum Ausgangsfehler (1−|γ|)/2. Für 0,04823 Prozentpunkte aus dem gerundeten QGC-03-Restbudget ergibt sich folgende Sensitivität, wenn jeweils nur ein Fehler wirksam ist.

| Modell | Taille | Parallelversatz | Kippung um Taille |
|---|---:|---:|---:|
| Breit | 825,06 µm | 36,25 µm | 0,01373 mrad |
| Eng | 94,61 µm | 4,16 µm | 0,11973 mrad |

Die Werte sind gerundete Rechenbeispiele. Eine kleinere Taille erhöht die Empfindlichkeit auf Parallelversatz und vermindert sie für reine Kippung um die Taille. Die beiden Grenzen sind nicht gleichzeitig ausschöpfbar. An einer anderen Ebene ist der Versatz zur Taille zurückzutransportieren. Einmodenfasern projizieren auf eine ausgewählte Mode, deren komplexe Kopplung ist separat zu bestimmen. Ein niedriger Koppelwirkungsgrad kann mit hohem bedingtem Kontrast einhergehen. Die Restreserve ist gemeinsam mit allen übrigen unmodellierten Beiträgen zu verwalten.

## 4 · Daten und Sperrbedingungen

[Die 44 Zeilen](Folge.csv) beschreiben 22 Einstellungen in Hin- und Rückfolge. FWD und REV meinen die Reihenfolge der Diagnose, keine umgekehrte Lichtausbreitung. Die Blenden O, H, V und C öffnen beide Orte, nur 4, nur 0 oder keinen. OUT bedeutet Referenz ohne Blende. NONE bezeichnet das dunkle Sollbild. PLUS und MINUS bezeichnen die Eingangspräparation vor BD1. Die übrigen Polarisationen sind am angegebenen Einzelort zu kontrollieren.

Jede Zeile steht für eine Messgruppe. Referenz-, Dunkel-, Leer-, Polarisations- und Wiederholungsbilder sowie unabhängige Prüfungen vor und nach Umbauten kommen hinzu. Hin- und Rückfolge helfen, Hysterese zu entdecken. Sie begrenzen keine Drift zwischen Ablesungen. Eine Bestätigungsserie braucht einen vorab gebundenen Block- und Zufallsplan.

| Satz | Minimaler Inhalt |
|---|---|
| Lauf | Kennung, Geräteserien, Aufbauzeichnung, optische Konfiguration, eingefrorene Fenster und Grenzen, Referenz- und Prüfsummenverzeichnis |
| Bild | Lauf, Einstellungs-ID, Ebene, Bildnummer, Zeitbasis, Start und Ende der Aufnahme, Zeilenauslese, Belichtung, Verstärkung, Schaltzustand, Referenzleistung, Rohdatei und Prüfsumme |
| Kalibrierung | Pixelabbildung, Auflösung, Verzerrung, Dunkelbild, Linearität, spektrale Empfindlichkeit, Polarisationsbezug, Fremdlicht, Bewegungsschranke und Unsicherheitsmodell |
| Bilanz | Leistung je Fenster und ausserhalb, simultane Intervalle, Gesamtleistung, fehlende Leistung, Zentren und Breiten, Stokes-Daten, Zustands- und Qualitätskennzeichen |

Die Streifen einer Ebene müssen gleichzeitig erfasst oder über eine abgesicherte zeitliche Zuordnung vergleichbar sein. Nacheinander eingebrachte Kameras zeigen nur verschiedene Versuchskonfigurationen. Die Rückkehr zur Signalkonfiguration und deren Übertrag bleiben zu belegen. Eine reine Referenzmessung ist keine Ortsmessung im B−-selektierten Ensemble. Bei Sättigung, unvollständiger Bilanz, fehlenden Kontrollbildern, Ausfällen, unklarer Bewegung oder nicht belegtem Übertrag ist eine positive Bestätigung gesperrt. Für eine Gesamtaussage müssen sämtliche simultanen Unsicherheiten und statistischen Fehlerraten vor der Bestätigung erfasst sein.

## Reproduktion

Im Verzeichnis mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS ort.py
python3 -IBS ort.py --csv
~~~

Der erste Aufruf vergleicht die Tabelle, prüft die örtlichen Gegenbeispiele und gibt [Lauf.txt](Lauf.txt) aus. Optional prüft das Argument `--repo PFAD` vier übernommene Bezugsdateien im Projekt anhand ihrer SHA-256-Werte. Der zweite Aufruf erzeugt die Tabelle auf der Standardausgabe. Die Prüfungen sind synthetisch und enthalten keine Gerätedaten.
