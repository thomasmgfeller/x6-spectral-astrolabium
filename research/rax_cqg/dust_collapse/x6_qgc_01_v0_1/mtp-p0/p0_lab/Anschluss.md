# X6-QGC-01 · Anschlussprüfung für MTP-P0

**Entwurfsprüfung vom 23. Dezember 2026 · Hardware NOT_RUN · Integration NOT_READY · P3 HOLD**

**Befund.** Für zwei räumliche Pfade kann der geplante Polarisationsstrahlteiler PA beide Amplituden bereitstellen. Dazu müssen die beiden Lichtfelder vom Ort der Aufspaltung bis zum gemeinsamen Mischer kohärent bleiben. An den beiden A-Faserenden ist ein externes Modul geometrisch plausibel. Seine Funktion hängt vor allem von der Überlappung der Moden und der Phasenstabilität ab. Beides ist offen. Die alternative Verwendung einer dritten Platte im Arm A ist im kleinen Flächenschema möglich. Die tatsächlichen Halter und die Grundanordnung verhindern derzeit eine Montagefreigabe.

## 1 · Welche Anschlüsse der Plan enthält

Die Bezugsdaten sind ein Layoutszenario auf 800 × 600 mm in 75 mm Strahlhöhe. In der Draufsicht wächst X nach rechts und Y nach oben. Die Pumpe bei 405 nm gelangt über DM von Süden nach Osten zum PBS0. Die Signale bei nominell 810 nm verlassen PBS0 über verschiedene Ports. Die Achsen der Polarisation sind lokal definiert, mit horizontaler Achse $\hat Z \times k$ und vertikaler Achse $\hat Z$. Die Winkel am Drehtisch benötigen daher für jeden Arm eine eigene Kalibrierung.

| Arm | Gemeinsamer Strahlweg | Ausgang ab dem jeweiligen Analysator | Faserbezug (X, Y) in mm |
|---|---|---|---|
| A+ | PBS0 West → DM → L1A → FA → QA → HA → PA | Transmission H nach Westen über L2A+ | (145,556 / 410) |
| A− | gleicher Arm A | Reflexion V nach Süden über L2A− | (220 / 335,556) |
| B+ | PBS0 Süd → DB → L1B → FB → QB → HB → PB | Transmission H nach Süden über L2B+ | (500 / 55,556) |
| B− | gleicher Arm B | Reflexion V nach Osten über L2B− | (594,444 / 150) |

Die vier Weglängen ab PBS0 zu den Faserbezügen betragen rechnerisch je 354,444 mm. Ab PA sind es zweimal 74,444 mm, ab PB zweimal 94,444 mm. Die Unterschiede vor den beiden Analysatoren gleichen sich im geometrischen Modell aus. Daraus folgt weder Gleichheit der optischen Phasen noch der Gruppenlaufzeiten. Die beiden Varianten CW und CCW müssen einschliesslich der spektralen und polarisationsabhängigen Phasen zum gewünschten Zustand beitragen.

Der geeignete Übergabepunkt für einen zunächst unanalysierten Arm liegt **hinter FA vor QA** bzw. **hinter FB vor QB**. Dort läuft jeweils ein räumlicher Strahl mit Polarisation. Die beiden Photonen in A und B erfüllen verschiedene Rollen. Sie bilden kein einzelnes Pfadqubit. Beide Filterpakete sowie die vorgesehenen Pumpenrücklauf- und Dump-Pfade bleiben erhalten. Das vorhandene konservative Szenario leitet aus 3 mW bei 405 nm und der Entwurfszuteilung 100 /s pro Kanal $\log_{10}(P\lambda/(hc\cdot100\,\mathrm{s}^{-1}))=13{,}7865$ für die gesamte Sperrkette ab. Es unterstellt, dass jedes übertragene Pumpquant zählt. Es belegt weder reale Unterdrückung noch Betriebssicherheit.

**Anschluss über die geplanten Fasern.** In der Stückliste gibt es für A+ und A− ausdrücklich je ein separates `FIB-`-Kabel mit 2 m und beidseitigem FC/PC, einmodig bei 810 nm als Anforderung, Status OPEN. Beiden ist eine eigene `COUP-`-Asphäre mit nominell 8 mm Brennweite zugeordnet, Status HOLD. Dasselbe gilt für B+ und B−. `COUP-MNT` enthält vier Fünfachsaufnahmen mit Asphärenaufnahme und FC/PC-Rezeptakel als Anforderung. Steckertypen am realen Koppler, Modenfelddurchmesser, numerische Apertur, Arbeitsabstände, Verluste, Winkel und Hüllkurven sind offen. Unter den 83 Positionen sind 51 HOLD und 32 OPEN. Es gibt keine als Ganzes verifizierte Beschaffungsposition.

## 2 · Zwei räumliche Pfade über beide A-Ausgänge

1. **Präparation und Zeitbezug.** Im Idealfall liegt nach den Filtern das Singulett $(|HV\rangle-|VH\rangle)/\sqrt2$ vor. Für die Zeile $(a,b)$ des B-Analysators ist der bedingte normierte A-Zustand $(b,-a)^T$. QB bei 45° und HB bei 0° ergeben bei B− den Zustand $|+i\rangle$ und bei B+ den orthogonalen Zustand $|-i\rangle$. Eine Registrierung bei B− wählt das Teilensemble durch Koinzidenzen aus. Dies verlangt keine zeitliche Reihenfolge der Messungen und löst keine nachträgliche Verstellung am bereits gemessenen Photon aus.
2. **Übergang zur Pfadbasis.** QA und HA bei jeweils 0° ergeben in der gewählten Retardanzkonvention zusammen $D(-\pi/2)$ mit $D(t)=\mathrm{diag}(1,e^{it})$. Damit gelangt $|+\rangle$ für B− bzw. $|-\rangle$ für B+ an PA. PA trennt H und V auf zwei Wege. Die beiden A-Fasern führen vor der Detektion zum Modul. Eine Registrierung unmittelbar an PA würde die geplante Rekombination ausschliessen. Ein weiterer Eingangsteiler ist für diese Variante entbehrlich.
3. **Modenanpassung.** Vor der Rekombination müssen beide A-Felder in derselben Hilfsmode vorliegen. Orthogonale Polarisationen an einem polarisationsunabhängigen Mischer mit anschliessend polarisationsunempfindlichen Zählern ergeben für sich keine Interferenz. Pfadabhängige verlustarme Polarisationstransformationen können die zwei Lichtfelder angleichen. Die unterschiedlichen Pfadindizes erhalten die Orthogonalität der Eingangszustände. Ein gemeinsamer Polarisationsfilter wäre eine verlustbehaftete Projektion mit eigenem Erfolgsbudget. Einmodige Fasern bieten keine belegte Polarisationserhaltung. Spektrale Amplituden, Dispersion, Gruppenlaufzeit, räumliche Anpassung und verbleibende Information im B-Arm sind gesondert zu prüfen.
4. **Prüfling und Auslese.** Im logischen Rahmen folgen $D(\phi)$, dann der symmetrische Mischer $H$ in Hadamard-Konvention. Für Z werden beide Ausgänge direkt gelesen. Die hier gerechneten zusätzlichen Y- und X-Analysen verwenden logisch $H D(-\pi/2)$ bzw. $H$ vor der Detektion. Ein realer Koppler mit anderen Reflexionsphasen erfordert dazu passende feste Ein- und Ausgangsphasen. Die logischen Winkel sind keine Stellspannungen. Die beiden Ausgangsleitungen oder gleichwertige direkte Detektoranschlüsse des Zusatzmoduls müssen gesondert vorgesehen werden. Beide A-Patchkabel dienen bereits dem Eingang.
5. **Kanalbindung.** Für den Pfadversuch können die geplanten DET-0 und DET-1 an den beiden Modulausgängen dienen. DET-2 bleibt bei B+ und DET-3 bei B−. Rohkanäle 1–4 des Treibers und logische Indizes 0–3 sind auseinanderzuhalten. Vier Kanäle genügen für diese vier direkten Klickausgänge. Gleichzeitige weitere Wegmonitore, eine unabhängige Messung der Photonenzahl oder ein zusätzlicher Referenzsensor sind darin nicht enthalten. Jede Änderung der Belegung, Laufzeiten und Auswertebasis braucht ein eigenes geprüftes Geräteprofil.

Die idealen bedingten Wahrscheinlichkeiten bei B− sind $p_{0,Z}=(1+\cos\phi)/2$, $p_{0,Y}=(1-\sin\phi)/2$ und $p_{0,X}=1/2$. Bei B+ kehren die Vorzeichen der beiden Oszillationen um. Beide B-Ausgänge getrennt archivieren. Gleiches Zusammenlegen unter idealen Bedingungen beseitigt das Signal. Für eine gezielte Mischung am selben B− kann bei unverändertem QB vorab mit gleicher Wahrscheinlichkeit HB bei 0° oder 45° gewählt werden. Die Gleichgewichtung ist vor dem Versuch festzulegen und unter realen Verlusten zu qualifizieren. Bei der Bestätigung dürfen keine Gewichte aus dem beobachteten Kontrast gewonnen werden. Ein Winkelgegenbeispiel verdeutlicht die Bedeutung der Viertelwellenplatte. QB bei 0° und HB bei 22,5° erzeugen hier bei B− nach QA und HA bei je 0° den Minuszustand.

**Bedingung für den Kontrast.** Für einen balancierten reinen Eingang seien $\eta_0,\eta_1$ die Intensitätstransmissionen bis zum idealen Mischer und $g=e^{i(\chi_1-\chi_0)}\langle h_0|h_1\rangle$ der komplexe Überlapp der normierten übrigen Freiheitsgrade mit Restphase. Bei nichtverschwindender Summe gilt für B−

$$
P(\mathrm{Durchlass})=\frac{\eta_0+\eta_1}{2},\qquad
P(0\mid\mathrm{Durchlass})=\frac12+
\frac{\sqrt{\eta_0\eta_1}}{\eta_0+\eta_1}\mathrm{Re}(e^{i\phi}g).
$$

Orthogonale Hilfsmoden, ein vollständig verlorener Weg oder eine gleichverteilte Restphase können eine flache Kurve ergeben. Eine flache Kurve beweist somit keine korrekte Mischpräparation. Die Formel beschreibt den idealen Mischer vor detektorspezifischen Fehlern und behandelt keine Mehrpaar-, Hintergrund- oder Totzeiteffekte. Unbedingte Ereignisraten, Koinzidenzen, ausbleibende Klicks bei gültigem Zeitpartner sowie Mehrfachklicks und zufällige Koinzidenzen brauchen eigene Zählregeln. Schon bei nominell 810 nm entspricht ein Grad optischer Phase 2,25 nm optischer Wegänderung, eine Viertelwelle 202,5 nm. Das sind Skalen ohne zugesicherte Stabilität. Die Phasenreferenz, die Überwachung und zulässige Regelung müssen unabhängig von den Bestätigungsdaten arbeiten.

**Alternative mit nur FC_A+.** Alle vier Platten bei 0° geben für B− ideal H in A, damit A+. Nach diesem ausgewählten Anschluss erzeugt ein zusätzlicher kohärenter 50:50-Eingangsteiler den Pluszustand in zwei neuen Pfaden. Hier entfällt der relative Drift zweier langer Eingangsfasern vor dem Teiler. Die beiden neuen Wege benötigen weiterhin einen stabilen Überlapp. A− bleibt ein eigener verworfener Ausgang, dessen direkte gleichzeitige Überwachung neben beiden Modulausgängen und beiden B-Ports einen fünften Kanal verlangt. Der Einzelport überträgt allein keine ursprüngliche relative Phase zwischen A+ und A−.

## 3 · Bauraum für eine dritte Platte in A

Bei versetzter HB verbleibt in B die Kette FB → QB(45°) → PB. In A folgt auf FA die Reihenfolge QA(45°) → HA($\phi/4$) → HB → PA. Mit $W$ für die Halbwellenplatte und $Q$ für die Viertelwellenplatte gilt im idealen lokalen Polarisationsraum

$$
W(\phi/4)Q(\pi/4)=e^{i(\pi/4-\phi/2)}D(\pi/2)\,H D(\phi)\,D(-\pi/2).
$$

Der Prüfer vergleicht beide Spalten einschliesslich derselben globalen Phase. HB bei 0° oder −22,5° analysiert nach dem Prüfling physisch Z bzw. −X. Das entspricht im festen Ausgangsrahmen logisch Z bzw. Y. HB allein ist damit kein universeller Analysator für zirkulare Polarisation. Die Implementierung liegt auf einem räumlichen Weg und prüft die Polarisationskodierung. Für die fünf ursprünglichen Phasen mit je beiden Analysefragen wären zehn ideale Paare von HA- und HB-Winkeln möglich. Keines dieser zehn Paare steht im CHSH-Treiber. Diese Rechenprobe ist kein vorgeschriebener Messplan.

**Passt die Platte mechanisch?** Im bisherigen Arm A liegen FA, QA, HA, PA bei X = 370, 320, 270, 220 mm. Für eine zusätzliche 26-mm-Reservierung zwischen HA und PA sind bei unveränderten 26-mm-Nachbarn 52 mm Mittenabstand nötig. Es gibt nur 50 mm. Bei QA am bisherigen Ort, HA bei mindestens 272 mm und HB an der Grenzlage 246 mm käme es gerade zur Berührung. Mehr Reserve bietet eine Umverteilung auf die fünf X-Koordinaten **370 / 332,5 / 295 / 257,5 / 220 mm**, jeweils Y = 410 mm und Z = 75 mm.

| Modell der fünf zentrierten Aufstandsflächen | Mindestspanne FA bis PA | Verbleibend bei 150 mm | Beste kleinste Lücke |
|---|---:|---:|---:|
| Nur Zeichnungsquadrate, 26 mm in X | 104 mm | 46 mm | 11,5 mm |
| H01, alle 35 mm in X | 140 mm | 10 mm | 2,5 mm |
| H01, innen 35 mm, beide Enden 50 mm in X | 155 mm | −5 mm | unmöglich |
| H01, alle 50 mm in X | 200 mm | −50 mm | unmöglich |

Die Mindestspanne ist die Summe der drei inneren Breiten und der beiden halben Endbreiten. Nur drei der 32 Orientierungen von fünf achsparallelen H01 lassen eine positive Lücke bei frei platzierbaren Innenpositionen zu. Die dritte Platte verändert die reduzierten optischen Wege in beiden Armen. Mechanisches Versetzen verlangt erneute Rückprojektion, Phasen-, Achsen- und Laufzeitkalibrierung, Portprüfung und für den späteren CHSH-Betrieb einen qualifizierten Rückbau. Eine weitere separate Halbwellenplatte könnte HB im B-Arm belassen. Ihre Beschaffung, Halterung und geänderten Winkel bedürfen einer eigenen Auslegung.

## 4 · Grenzen der Zeichnung und unabhängige Gegenprüfungen

- **Keine freie Standardposition vor den Analysatoren.** Zwischen FA und QA bleiben im Zeichnungsschema 24 mm frei, zwischen FB und QB 14 mm. Ein zusätzlicher 26-mm-Platz passt in keine Lücke. Verschieben oder ein neuer Träger bleibt möglich. Der Prüfer vergleicht jeweils 465 Paare der 31 Symbolflächen vor und nach der beispielhaften Versetzung. Die vier Faserpunkte sind Teil der jeweiligen letzten Kopplergruppe.
- **Bedingte Kabelführung.** FC_A+ liegt 145,556 mm vom Westrand entfernt. FC_A− kann zunächst nach Süden um $d$ und über einen Viertelkreis mit Radius $R$ nach Westen geführt werden. Für einen rein hypothetischen, auf L2A− zentrierten H05 mit 70 mm Länge längs des Strahls reichen dessen Konturen 27 mm über den Faserpunkt hinaus. Für $d>27$ mm, $0<R\le220$ mm und $d+R<335{,}556$ mm ist der anschliessende südwestliche Bereich von den Grundrisssymbolen frei. Die Achslänge bis zum Westrand beträgt $220+d+(\pi/2-1)R<555{,}557$ mm. Die nominalen 2 m genügen für diesen schematischen Teilweg. Unbekannt sind Mindestbiegeradius, Steckerhülle, Zugentlastung, Einhausung, Reserveführung und externer Modulort. Das ist keine Bestätigung von erreichbarer Phasengleichheit oder montagefähigen Kabelwegen.
- **Koppler.** Unter der Annahme zentrierter H05-Rechtecke von 70 × 40 mm entlang beider A-Kopplungsachsen und eines H01 mit 35 mm in X unter PA verbleiben in der jeweiligen Achsprojektion 13,944 und 6,444 mm. H05 ist erst ein Adapter. H02 endet oben mit M4, H04 und H05 benötigen M6. H03 besitzt keine Rotationsfunktion. Die beiden motorisierten und sechs manuellen Halter sind HOLD. Höhen, Stellwege, Werkzeugzugänge, Leitungen, Nullpunkte und tatsächliche Motorhüllen fehlen. Die 75-mm-Höhenkette ist nur für die Entwurfskombination H01, H02 und H03A beschrieben.
- **Kollision in der Grundanordnung.** Für die dokumentierten, zentrierten H01 an O04 und DM bestätigt die Rechnung 2,788 mm Überlappung, bei +10 mm O04-Verschiebung 12,788 mm. Zwischen MP2 und DM gibt es genau 70 mm. Mit drei Sockeln zu je 35 mm in Y bleibt nur beidseitige Berührung bei O04 auf Y = 375 mm. Diese Lage verändert die Pumpenoptik und lässt keinen Stellweg.
- **Weitere bedingte Kollision.** Bei zentrierten H01 unter MP2, DB und L1B haben alle acht Kombinationen der beiden achsparallelen Sockelrichtungen mindestens ein überlappendes Paar. Von MP2 zu DB und L1B sind es jeweils 40 mm in X und weniger als 35 mm in Y. Trennung zu MP2 verlangt bei allen drei Sockeln 35 mm in X. Dann schneiden sich DB und L1B in Y um 4,934 mm. Ein seitlicher Versatz, andere Halter oder ein gemeinsamer Träger können diese Einschränkung ändern. Die Rechnung schliesst keinen allgemeiner angeordneten Aufbau aus.
- **Sammeloptik.** Der Entwurf rechnet mit 250 und 8 mm Brennweite. Zwischen L1 und L2 werden 261,377 mm geometrisch zu 258 mm reduziert, wenn nur der PBS-Glasweg $10(1-1/1{,}51)$ mm als Korrektur berücksichtigt wird. Entfiele PA in einer anderen Variante, lägen die zu dieser 4f-Bedingung passenden X-Werte für L2A+ und FC_A+ bei 156,934 und 148,934 mm. An unveränderten Positionen änderte sich bei dünnen Linsen der Matrixeintrag $C=(d_{12}-f_1-f_2)/(f_1f_2)$ auf etwa 0,001689 /mm. Zwischen der vorderen und der hinteren Brennebene bleibt in diesem Modell $B=0$. Daraus folgt keine gemessene Defokussierung. Dichroika, Filter, reale Wellenplatten, anisotrope Ausbreitung, Hauptflächen, Modenfeld und numerische Apertur fehlen weiterhin. Für die beiden A-Faseroptionen kann PA im Strahlengang bleiben.

## 5 · Prüfbarkeit und Aussagegrenze

Der Ordner `quellen` enthält 14 unveränderte Belege einschliesslich Lizenz und Hinweisen. Das [Quellenverzeichnis](quellen/Quellen.json) führt Originalpfade und SHA-256 je Datei für [Commit abf3249](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4). Für die Optik sind [Entwurf §§ 3–7](quellen/ENTWURF.md), [Koordinaten](quellen/koordinaten.csv), [Eingaben](quellen/eingaben.json), [Polarisations- und Filterspezifikation](quellen/Spezifikation.json) und [Stückliste](quellen/BOM_und_RFQ_Daten.json) massgeblich. Die mechanische Gegenprobe nutzt [Halterhinweise](quellen/Halter.txt), [Bauteile](quellen/Bauteile.json) und [Kollisionsprüfung](quellen/Kollisionspruefung.json). Zur Kanalbindung dienen [Referenzvertrag](quellen/Referenzvertrag.json) und die beiden Konstanten CHANNELS und ANGLES aus dem Treiber. Der [P0-Vertrag](quellen/P0.json) enthält die fünf idealen Z-Paare und die Mischkontrolle. Zusätzliche Messbasen und mechanische Varianten sind hier eigene Prüfannahmen.

Im Verzeichnis dieser Datei mit Python 3.10 oder neuer und Standardbibliothek ausführen.

~~~sh
python3 -IBS anschluss.py
python3 -IBS anschluss.py --json
~~~

Mit `--repo /pfad/zum/arbeitsbaum` prüft das Programm zusätzlich die Dateien am Originalpfad. Es importiert und startet keine Gerätetreiber. Der erste Aufruf vergleicht die Ergebnisse mit [Anschluss.json](Anschluss.json), der zweite gibt die Neuberechnung aus. Gleitkommaprüfungen verwenden $10^{-10}$ als absolute Rechenschwelle. Die JSON-Zahlen werden auf neun Dezimalstellen gerundet. Diese Angaben sind keine Messunsicherheiten. Die Jones-Proben von 0° bis 360° im 1°-Raster einschliesslich beider Endpunkte dienen der numerischen Gegenkontrolle. Sie ersetzen keine Gerätecharakterisierung.

**Freigabe bleibt offen.** Erforderlich sind tatsächliche Bauteilhüllen und Justagereserven, geschlossene Sammeloptik, unabhängig belegte Präparation, Pfad- und Phasenübertragung, Verlust- und Zeitbudget sowie eine vor dem Bestätigungslauf festgelegte Auswertung mit unabhängigen Kontrollen. Eine ideale Interferenzkurve allein belegt weder Einzelphotonencharakter noch CHSH-Verletzung oder CST-Dynamik.

