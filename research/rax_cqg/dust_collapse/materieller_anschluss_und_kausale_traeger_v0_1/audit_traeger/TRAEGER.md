# Bereits positive Träger und die Grenze eines kausalen Lesetriggers

## Ergebnis und Geltungsbereich

Die ursprünglichen endlichen Ordnungen besitzen bereits positive materielle
Träger mit exakten retardierten Testfeldantworten. Für die gemeinsam markierte
Quelle \(s=v21\) liefert die retrospektive Auswahl des letzten positiven
Trägers die normalisierten Koeffizienten **−1, +8 und −18**:

| Endtyp | Bereits positive Orte in \(J^+(s)\cup\{s\}\) | Letzter positiver Ort | \(G_{rs}\) | Stellung zur Quelle | Native Uhr und Gewicht am ausgewählten Ort |
|---|---|---|---:|---|---|
| N23 | v21 | v21 | −1 | Gleichpunkt | beide frei |
| N25 | v21, v23, v24 | v24 | +8 | strikt zukünftig | beide feste Randdaten |
| N26 | v21, v23, v24, v25 | v25 | −18 | strikt zukünftig | beide feste Randdaten |

Die positive Markierung wird für jeden Ort aus den rationalen Gewichtsintervallen
aller 34 archivierten stationären Präparationen geprüft. Sie stellt keine
Herleitung eines Skalarfeld-Geräteterms dar. N23 hat **keinen** bereits
positiven Ort in der strikten Zukunft von v21. Der dortige Diagonaleintrag −1
ist eine lokale Antwort am Sender, kein Ausbreitungssignal. Werden Sende- und
Lesegatter an diesem Ort zusätzlich eingeführt, ist ihre Reihenfolge eine
weitere apparative Festlegung.

Eine terminale Auswahl lässt sich aus der markierten Vergangenheit nicht
allgemein entscheiden. Dagegen trifft eine bedingt vergangenheitslokale Regel
für die **zweite positive Generation nach der Quelle** in N25 auf v24 und in
N26 auf v25. Sie liefert in N23 kein Ereignis. Aus diesem Ausbleiben folgt
ohne zusätzlich vorgegebenen Abschluss kein kausal verfügbarer N23-Lesetrigger.

Die Rechnung ist ein begrenzter Geometrie- und Trägeraudit. Sie verändert weder
die alten Zustände noch die native Wirkung und fügt kein positives Ereignis
hinzu. Die neue Untersuchung des tatsächlich materiellen Anschlusses muss die
fehlende Kopplung und die Unterscheidung zwischen freien Variationen und festen
Randdaten gesondert behandeln.

## Unveränderte, gepinnte Eingaben

Beide Eingaben wurden bytegleich aus dem publizierten Prüfstand übernommen
und per GitHub-Dateiabfrage auf PR460, Commit
`1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3`, mit dem lokalen Git-Blob-Hash
verglichen. [Quellen.json](Quellen.json) enthält Pfad, Commit, Quell-URL,
Dateigröße, SHA-256 und Git-Blob-SHA1.

| Eingabe | Größe | Verwendung |
|---|---:|---|
| [Stationaritaetsdaten.json.gz](eingaben/Stationaritaetsdaten.json.gz) | 30.628 Bytes | ursprüngliche Staubordnungen, alle 34 Präparationen mit exakten Gewichtsintervallen, native freie Variationsmengen und unabhängige skalare Ordnungen |
| [modell.json](eingaben/modell.json) | 122.865 Bytes | sechs ursprüngliche freie Skalarfeldgeometrien mit beiden alten Empfängeranschlüssen und sieben unveränderten Null-Anfangswerten |

Die historischen `source_commit`-Felder innerhalb dieser Dateien bleiben
erhalten; sie sind nicht der Commit dieser Publikation. Der Prüfer benutzt
keinen alten Ergebniswert als Rechenvorgabe. Die alten symmetrischen
`archived_L`-Matrizen und die modifizierten nativen `old_coefficients` werden
nicht für die hier definierte skalare retardierte Antwort eingesetzt.

Die primären GitHub-Quellen sind die gepinnten
[Stationaritätsdaten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_geometrie/eingaben/Stationaritaetsdaten.json.gz)
und das gepinnte
[skalare Modell](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_geometrie/eingaben/modell.json).

## Exakte Antwort aus den ursprünglichen Relationen

Es gilt dieselbe normalisierte skalare Konvention wie im vorherigen Test:

\[
A\phi=j,\qquad A=-I+L,\qquad
L_{xy}=\begin{cases}
c_{|I(y,x)|},&y\prec x,\ |I(y,x)|<4,\\
0,&\text{sonst},
\end{cases}
\qquad (c_0,c_1,c_2,c_3)=(1,-9,16,-8).
\]

Die Relation wird zunächst unabhängig auf Azyklizität und transitive
Vollständigkeit geprüft. `traeger_pruefen.py` invertiert die daraus gebildeten
Matrizen durch rationale Gauß-Jordan-Elimination und prüft beide Identitäten

\[
AG=GA=I.
\]

Da \(L\) auf einer endlichen Ordnung nilpotent ist, gilt zusätzlich

\[
G=A^{-1}=-(I+L+L^2+\dots+L^{n-1}).
\]

Dies liefert eine kurze unabhängige Herleitung der drei terminalen Werte. In
N23 ist nur der Längen-null-Beitrag am Gleichpunkt vorhanden. In N25 ist der
direkte Koeffizient von v21 nach v24 gleich −9; zusätzlich gibt es den Pfad
v21→v23→v24 mit Produkt +1. In N26 ist der direkte Koeffizient nach v25 gleich
+16; die beiden Pfade über v23 und v24 tragen je +1 bei. Damit:

\[
G^{23}_{21,21}=-1,\qquad
G^{25}_{24,21}=-(-9+1)=8,\qquad
G^{26}_{25,21}=-(16+1+1)=-18.
\]

Die Zwischenpunkte dieser drei Zukunftskegel sind sämtlich positiv. Die
Ermittlung geht dennoch von der vollständigen Ordnung aus und entfernt keine
Nullgewichtspunkte aus den Intervallzählungen. Für einen dimensionsbehafteten
Operator \(B=aA\) ist die entsprechende Inverse \(B^{-1}=G/a\); die hier
ausgewiesenen Zahlen sind normalisiert.

Die beiden alten Empfängeranschlüsse r11 und r13 verändern diese Werte nicht.
Keiner der skalaren Hilfspunkte b, c oder r liegt in der Vergangenheit eines
nativen Staubpunkts. Sowohl der native A-Block als auch der native G-Block sind
deshalb identisch mit der eigenständigen Rechnung auf der Staubordnung. Die
drei alten Anfangsideale können ebenfalls keinen Punkt in ein Intervall
zwischen zwei freien Punkten einfügen. Ihre sieben Feldwerte bleiben null;
alle 18 Kombinationen aus Anfangsideal und freier Geometrie werden geprüft.

## Vollständige erreichbare positive Empfänger

Für jede Quelle wurde der gesamte positive Bestand geprüft. Die folgende
Tabelle nennt alle koinzidenten und strikt zukünftigen positiven Empfänger;
alle übrigen positiven Orte haben Antwort null.

| Endtyp | Testquelle | Koinzidente Antwort | Sämtliche strikt zukünftigen positiven Antworten |
|---|---|---|---|
| N23 | v21 | v21: −1 | keine |
| N25 | v21 | v21: −1 | v23: −1; v24: +8 |
| N25 | v23 | v23: −1 | v24: −1 |
| N25 | v24 | v24: −1 | keine |
| N26 | v21 | v21: −1 | v23: −1; v24: −1; v25: −18 |
| N26 | v23 | v23: −1 | v25: −1 |
| N26 | v24 | v24: −1 | v25: −1 |
| N26 | v25 | v25: −1 | keine |

Insbesondere antwortet v24 in N26 nicht auf v23: Beide Ereignisse sind
unvergleichbar. Für jede der acht strikt zukünftigen Antworten verschwindet
die rückwärts vertauschte Antwort exakt. Nullquellen bleiben null; die
Umkehr des Vorzeichens eines Testpulses kehrt die gesamte Antwort um.

Die Quelle v21 bleibt für die gemeinsame Anschlussfrage fest. Die übrigen
Quellen dienen der verlangten Prüfung der späten positiven Materialorte und
werden nicht als Optimierung eines Senders ausgewählt.

### Positivität und freie Variationen

Der gemeinsame positive Bestand der N23-Präparationen ist

\[
M_{23}=\{v0,\ldots,v14,v16,v18,v19,v21\}.
\]

N25 ergänzt v23 und v24, N26 ergänzt v23, v24 und v25. Die vier Punkte
v15, v17, v20 und v22 tragen in allen 34 Präparationen exakt null Gewicht.
Der Prüfer kontrolliert 862 rationale Gewichtsintervalle: 726 besitzen eine
strikt positive untere Grenze, 136 sind exakt \([0,0]\). Zu jedem Ort werden
zusätzlich die rationalen Hüllgrenzen über alle Präparationen mit ihren
Zeugen gespeichert; diese Hülle wird nicht als neuer physikalischer Zustand
interpretiert.

v21 besitzt in sämtlichen drei Endtypen freie Uhr- und Gewichtsvariationen.
v23 besitzt diese Freiheit in N25 und N26; auch v24 ist in N26 frei.
Demgegenüber sind die terminale Uhr und das terminale Gewicht in N25 an v24
und in N26 an v25 feste Randdaten. Eine zusätzliche materielle Wechselwirkung
muss an freien Orten die betreffenden Variationsgleichungen erfüllen; an
gehaltenen Randorten sind mögliche Randreaktionen gesondert auszuweisen.
Ein fehlender freier Variationsparameter ist kein Beweis eines lastfreien
Geräts.

## Welche Auswahl ist aus der Vergangenheit verfügbar?

Die folgenden Definitionen benutzen einen bereits markierten Sender \(s\)
und eine bereits verfügbare positive Markierung \(M\). Dass die archivierten
stationären Lösungen eine solche Markierung besitzen, beweist noch keine
kausale Herstellung dieser Markierung durch eine native Entwicklung.

### 1. Terminale Auswahl auf einem abgeschlossenen Poset

Mit

\[
R_s=M\cap\bigl(J^+(s)\cup\{s\}\bigr)
\]

wählt die terminale Regel die maximalen Elemente von \(R_s\). In den drei
konkreten Ordnungen ist dies jeweils ein Punkt: v21, v24 beziehungsweise v25.
Die Bedingung fragt aber nach der Abwesenheit späterer positiver Punkte.

Der vorhandene Bestand liefert einen genauen Unentscheidbarkeitszeugen für
Regeln, deren Eingabe ausschließlich die markierte Vergangenheit ist. Die
inklusive Vergangenheit von v21 besteht in allen drei Endtypen aus denselben
zehn Punkten:

\[
\{v0,v1,v2,v15,v16,v17,v19,v20,v21,v22\}.
\]

Die Identitätsabbildung erhält Relation, Positivmarken, freie Uhr- und
Gewichtsmarken sowie Sender und Betrachtungsort. Trotzdem ist v21 nur in N23
terminal. Kein isomorphieinvarianter Test dieser Eingaben kann am Punkt v21
zugleich „terminal in N23“ und „nicht terminal in N25/N26“ entscheiden.

Dieser Zeuge behauptet **keine Gleichheit der numerischen stationären
Uhr- oder Gewichtswerte**. Solche Zahlen werden nicht als Farben in die
Isomorphieprüfung aufgenommen und nicht als gemeinsame retardierte
Materialvorgeschichte ausgegeben. Der Schluss betrifft genau die angegebene
geometrische Auswahlregel und ihre angegebenen Eingaben.

Auch die Erweiterungsstabilität fehlt: Hängt man geometrisch einen neuen
maximalen positiv markierten Punkt über dem bisherigen terminalen Ort an,
bleibt dessen gesamte Vergangenheit unverändert, während er seinen terminalen
Status verliert. Der Prüfer konstruiert diesen Gegenzeugen für jeden Endtyp.
Das angehängte positive Etikett ist ausschließlich ein kinematischer
Gegenzeuge; seine Zulässigkeit als Lösung der nativen Materialgleichungen
steht ausdrücklich auf `NOT_DERIVED`.

### 2. Erste positive Generation nach der Quelle

Diese Regel wählt die minimalen Punkte von \(M\cap J^+(s)\). Äquivalent muss

\[
x\in M,\quad s\prec x,\quad
\nexists z\in M:\ s\prec z\prec x
\]

gelten. Sie ergibt keine Auswahl in N23, v23 in N25 und das Paar v23/v24 in
N26. Alle ausgewählten Antworten sind −1. Die Vertauschung von v23 und v24
ist eine Automorphie der gesamten markierten N26-Geometrie, einschließlich
Sender und freier Randmarken. Innerhalb dieser Eingaben kann keine relationale
Regel genau einen der beiden Punkte bevorzugen. Wiederum wird keine
Automorphie der numerischen stationären Materialwerte behauptet.

### 3. Zweite positive Generation nach der Quelle

Definiere zunächst die positiven Nachfolger mit mindestens einem positiven
Zwischenpunkt:

\[
E_s=\{x\in M:\ s\prec x\ \land\
\exists z\in M:\ s\prec z\prec x\}.
\]

Die Regel wählt die minimalen Elemente von \(E_s\). Sie ergibt:

| Endtyp | Zweite positive Generation | Normalisierte Antwort auf v21 |
|---|---|---:|
| N23 | leer | kein Leseereignis |
| N25 | v24 | +8 |
| N26 | v25 | −18 |

Die Prüfung einer Kandidatin x benötigt nur ihre Vergangenheit, ihren eigenen
Positivstatus und die Sendermarkierung. Ob ein früherer Punkt bereits zu
\(E_s\) gehört, lässt sich ebenfalls vollständig innerhalb dieser
Vergangenheit bestimmen. Neue Geburten in der Zukunft ändern diesen Befund
an alten Punkten nicht, sofern weder neue Vorgänger alter Punkte eingefügt
noch alte Positiv- oder Sendermarken geändert werden. Das gilt strukturell
für beide Generationenregeln und wird an den drei expliziten Erweiterungen
zusätzlich geprüft.

Die Regel ist auf diesen N25-/N26-Ordnungen eindeutig. Für beliebige andere
Ordnungen ist eine eindeutige Auswahl nicht bewiesen: Weitere unvergleichbare
Kandidaten bleiben möglich. Zudem erlaubt die Regel keinen terminalen
Rückfall auf v21 in N23. Für einen solchen Rückfall wäre ein unabhängig
festgelegter Abschluss oder ein anderes physisches Signal erforderlich.

Die Isomorphieprüfung umfasst alle acht inklusiven Vergangenheiten der
positiven Empfänger im Zukunftskegel der gemeinsamen Quelle: 28 Paarvergleiche
mit sechs exakten Isomorphien. Darunter liegen die zwei Konflikte der
terminalen Auswahl. Beide Generationenregeln respektieren sämtliche gefundenen
Isomorphien und einen zusätzlichen bijektiven Umbenennungstest je Endtyp.

## Reproduzierbarkeit und Anschluss

Der unabhängige Prüfer benötigt nur Python 3 mit Standardbibliothek:

```bash
python audit_traeger/traeger_pruefen.py --check
```

Der Aufruf ist relativ zum Wurzelordner dieses neuen Prüfpakets gezeigt.
Mit einem absoluten Skriptpfad kann er von jedem Arbeitsverzeichnis ausgeführt
werden. `--check` schreibt keine Dateien. Ohne Option werden ausschließlich
die deterministischen Register in diesem Auditordner erzeugt. Es werden
keine Netzwerkzugriffe und keine alten vollständigen Modellläufe gestartet.

[Traeger_Ergebnisse.json](Traeger_Ergebnisse.json) enthält alle positiven
Empfängerkoeffizienten, die drei nativen A/G-Matrizen, sechs ursprüngliche
freie A/G-Geometrien **ohne r_star**, genaue Variationsmengen, alle
Vergangenheitszeugen, die drei rein geometrischen Erweiterungstests sowie
die Eingangspins. Unter `original_free_geometries` stehen `nodes`,
`relations`, `A`, `G` und `selected_nodes` direkt für die getrennte Prüfung
einer zusätzlich postulierten kanonischen Apparatur bereit.

| Prüfung | Anzahl |
|---|---:|
| Stationäre Präparationen / Gewichtsintervalle | 34 / 862 |
| Native G-Matrixeinträge | 1.830 |
| Freie Geometrien / freie G-Matrixeinträge | 6 / 4.602 |
| Positive Quell-/Empfängerkoeffizienten | 170 |
| Davon strikt zukünftig / koinzident / außerhalb des Zukunftskegels | 8 / 8 / 154 |
| Abgleich positiver Koeffizienten mit beiden alten Anschlüssen | 340 |
| Verbotene native / freie Matrixeinträge, sämtlich null | 1.200 / 3.060 |
| Anfangsideal-/Geometriekombinationen | 18 |
| Paarweise Vergangenheitsisomorphieprüfungen | 28 |

Ein konkreter nächster Anschluss kann daher die **bereits positiven Orte der
zweiten Generation** in N25/N26 für eine ausdrücklich bedingte apparative
Rechnung verwenden. Das umgeht keine native Gleichung: Der Staub-Geräteterm,
seine reziproken Lasten und die Behandlung der festen Endranddaten bleiben
separate Herleitungsaufgaben. Der funktionierende kanonische Zusatzapparat
wird dadurch gezielt an vorhandenen Trägern geprüft, ohne aus Positivität
allein seine materielle Einbettung oder einen robusten N23-Leseabschluss
abzuleiten.
