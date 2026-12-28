# N202–204 · Was kann der Seitenort wissen?

[Prüfung](test.py) · [Ausgabe](Lauf.txt) · [Vorserie N195](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d319a3a19affafc011df8632141c55d3a6e710c6/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/pruefung/struktur/Herleitung.md)

**Versuch.** Variante II enthält bei 77 Orten genau sechs gleichartige Ketten e ≺ f ≺ g mit beiden Elternabständen von e gleich drei. Jede endet zunächst bei g. Ein ausgewähltes Paar erhält ein gemeinsames h über seinen beiden g, dann k über h und ℓ über k. Wir betrachten disjunkte Paare. Ein Seitenort p hat ausschliesslich e als direkte Eltern. Lokal verfügbar sind die Ordnung der strikten Vergangenheit mit den dort gespeicherten Zeiten und Gewichten sowie ausdrücklich zugelassene Präparationsdaten. Eine spätere Auswertung der Gesamtreaktion an einer alten Uhr gehört nicht zum gespeicherten damaligen Protokoll.

## N202 · Eine bedingte Auswahlregel und ihr Preis

Jede Permutation der sechs Ketten erhält die alten Daten. Die 720 Permutationen verteilen eine vollständige Paarung auf 15 Möglichkeiten mit je 48 Urbildern. Ein deterministisches, unter Umbenennung kovariantes Verfahren müsste bei derselben Eingabe unter allen solchen Vertauschungen dieselbe Paarung liefern. Keine Paarung ist invariant. Nach einem gegebenen h bei 78 verbleiben vier austauschbare Ketten und drei Möglichkeiten mit je acht Urbildern. Auch im Versuch mit einem einzigen h und vier Eltern von p ist die Wahl zweier zusätzlicher e aus den vier offenen Ketten nicht eindeutig. Eine invariante Verteilung bei garantierter vollständiger Paarung gibt den 15 bzw. drei Ergebnissen gleiches Gewicht. Sie legt die Chance dieser Garantie nicht fest.

### Kleinste Zahl von Werten für eine einzelne Marke je Zweig

Zusätzlich erhalte jede der n noch offenen Ketten genau eine Marke aus einem gemeinsamen Alphabet. Sonst kommt keine Asymmetrie hinzu. Der Ausgabewert soll eine deterministische, kovariante perfekte Paarung sein. Zwei gleich markierte Zweige lassen sich vertauschen, während alle anderen fest bleiben. Liegen sie in verschiedenen Paaren, ändert die Vertauschung die Paarung. Sie müssen also miteinander gepaart sein. Drei gleiche Marken sind unmöglich. Für sechs Zweige braucht man mindestens drei Werte, für vier mindestens zwei. In beiden Fällen erreicht je eine Doppelbelegung aller Werte die Grenze. Dies ist eine Schranke für dieses Markenschema. Sie gilt weder für beliebige relationale Vorbereitung noch für die Übertragungskosten einer realen Vorrichtung.

Eine mögliche Präparation für die drei h besteht aus drei Markensorten mit je zwei Vorkommen. Die Marken werden bei der Vorbereitung an die Zweige verteilt und den g zugänglich gemacht. Ein möglicher h-Ort akzeptiert ein Paar genau dann, wenn beide g zur Zielklasse gehören und dieselbe Marke tragen. Jede zulässige Paarliste wird einmal angeboten. Ab einem bereits gegebenen h kann eine vorbereitete Kennzeichnung der übrigen vier dieselbe Aufgabe erfüllen. Die Präparation darf keine vergangenen Einträge ergänzen. Geht man erst von einem unmarkierten Stand 78 aus, wäre die koordinierte Auswahl im gesamten aktuellen Zustand eine zusätzliche globale Operation.

| Modell der Auswahl | Sechs Zweige | Vier offene Zweige |
|---|---:|---:|
| Vorgegebene Doppelbelegung, alle Paare angeboten | 1 | 1 |
| Unabhängig gleichverteilt auf drei bzw. zwei Werte | 90/729 = 10/81 | 6/16 = 3/8 |

Bei der unabhängigen Vorschrift entstehen auch fehlende und mehrfach benutzte Zweige. Der Prüfer zählt alle Wörter bis zur kleinsten ausreichenden Alphabetgrösse und testet die Invarianz unter allen Vertauschungen gleicher Marken. Die Tabellenwerte sind bedingte Modellchancen. Eine Entstehungsregel für die Marken fehlt.

Eine weitere Kontrollklasse lässt jedes der 15 möglichen h unabhängig mit derselben Chance q entstehen. Von 32 768 Kantenmengen sind genau 15 perfekte Paarungen. Ihre Gesamtchance beträgt 15 q³(1−q)¹². Das Maximum liegt bei q = 1/5, denn die Ableitung hat im Innern das Vorzeichen von 3−15q. Selbst dort beträgt die Chance nur etwa 0,825 %. Gemeinsame Daten und nacheinander erfolgende, voneinander abhängige Entscheidungen liegen ausserhalb dieser Schranke.

## N203 · Gleiche Vergangenheit und verschiedene Aufgaben

**Konstruktive Vorschrift unter Zusatzannahmen.** Bediene die sechs Zweige vollständig mit der vorbereiteten Paarregel. Gib den Abstand von h zu den e mit 1/4 vor. Jedes h erhält genau ein k und dieses genau ein ℓ nach dem vorgegebenen Zweigprogramm. Die Abstände v und w lassen sich vorab aus den Gleichungen F = G = 0 von N199–201 festlegen. Die Rechnung hängt nur von der gemeinsamen Zweigklasse und dem geplanten Ablauf ab. Für p wird die vollständige Menge der sechs e mit den beiden Elternabständen drei als eine einzige Elternliste angeboten. Die Paarung muss bei p nicht eingelesen werden.

Für r Eltern von p aus dieser Klasse mit r = 4 oder 6 ist der Zusatz an jedem beteiligten e dieselbe Zahl

    Z(u) = u (137/2 + r u²).

Bei garantierter Bedienung aller r Zweige durch vollständige Paare genügt die positive Wurzel Z(u) = T mit T = 8vK − Eₕ und 929 < T < 930 aus der Lastrechnung. Z steigt auf u > 0 streng. Die Wurzel liegt zwischen 4 und 6. Frühere Protokolle müssen für diese Festlegung nicht umgeschrieben werden. Für die Vierergruppe müssen die vier e zuvor ausgewählt sein. Bei nur einem Paar und p über vier e entstehen zwei Zusatzlasten. Im 87er-Fall ist die Menge der sechs e als ganze symmetrisch. Eine Vorschrift, die lokal eine vorgeschlagene Elternliste akzeptiert, erklärt noch nicht, wie genau einmal alle passenden Kandidaten angeboten werden. Die Zeitvorgaben, die Zuverlässigkeit und das Ausbleiben konkurrierender Geburten sind Teil dieser Präparation.

**Gegenprobe.** Die strikte Vergangenheit von p₆ besteht aus 19 gemeinsamen alten Orten und den sechs e. Kein f, g, h, k oder ℓ gehört dazu. Der Test rekonstruiert alle 76 disjunkten Teilpaarungen und vergleicht die Vergangenheiten einschliesslich der gespeicherten Zeiten. Die Gewichte bleiben nach Versuchsregel fest. Für die zeitliche Anordnung der ausserhalb dieser Vergangenheit liegenden Orte reichen rationale Repräsentanten der getrennten Zeitfenster. Die Identität der p-Vergangenheit folgt exakt aus den Elternlisten.

| Vollständig ausgeführte Paare mit h, k und ℓ | Ab 77 | Davon mit festem erstem h |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 15 | 1 |
| 2 | 45 | 6 |
| 3 | 15 | 3 |

Alle 76 Fälle ergeben dieselbe lokale Eingabe am unmarkierten p₆. Selbst bei gleicher vorbereiteter Paarung bleibt der Ausfall einer ganzen Gruppe bei unveränderten Marken unsichtbar. Jede strikt lokale Entscheidung über die Geburt oder Zeit von p₆ gibt dann in beiden Fällen dasselbe Ergebnis oder dieselbe Verteilung aus. So lässt sich die Bedingung „genau dann, wenn alle drei Gruppen ausgeführt wurden“ ohne weitere Information nicht zuverlässig erkennen.

**Scharfe Fehlerschranke.** Bei einer oder zwei ausgeführten Paargruppen treten vor p₆ sowohl −T als auch 0 unter den sechs e-Reaktionen auf. Nach dem gemeinsamen Anschluss liegen somit Z−T und Z vor. Für jedes Z gilt

    max(|Z−T|, |Z|) ≥ T/2 ≈ 464,826.

Die Differenz der beiden Werte beträgt T. Gleichheit gilt bei Z = T/2. Die zugehörige Zeit liegt zwischen 3 und 4 bei zulässigem Gewicht, wie die Endpunktprüfung zeigt. Dieselbe Schranke gilt für einen Viereranschluss mit nur einem bedienten Paar. Sie gilt auf jeder einzelnen Realisierung der genannten Teilbedienung, auch bei randomisierter Uhr. Sie betrifft ausschliesslich die e-Reaktionen und einen einzelnen gemeinsamen p mit festen alten Daten. Andere Elternlisten, zusätzliche Korrekturorte und bewegliche Zeiten sind offen. Die Halbierung minimiert die grösste e-Abweichung, sie erreicht die sechs Nullwerte nicht.

## N204 · Welche Wachstumsregel lässt Seitenorte zu?

Bei einer einzelnen maximalen Geburt mit unveränderter alter Ordnung ist das gewählte Vorgängerideal I nach unten abgeschlossen. Die direkten Eltern sind Max(I). In allen vorigen Versuchen sind die e Eltern des p, obwohl sie schon f als Kind haben. Das Programm kontrolliert beide Eigenschaften.

Fordert man stattdessen bei jeder Einzelgeburt ausschliesslich Eltern aus den globalen Maxima des alten Zustands, kann ein neu entstandener Ort höchstens ein direktes Kind bekommen. Nach dem ersten Kind verliert er dauerhaft die Maximalität. Von jedem solchen Ort führt daher höchstens ein Weg entlang direkter Nachfolger. Zwei unvergleichbare Nachfolger desselben neu geborenen Ursprungs sind ausgeschlossen. Die N192-Seitenverbindung und die hier geprüften p scheitern an dieser Regel.

Vom leeren Anfang aus ist das Fehlen eines induzierten V mit einem unteren und zwei unvergleichbaren oberen Orten auch hinreichend für die strenge Regel. Hat ein direkter Elternort schon einen anderen Nachfolger, kann dieser weder vor dem neuen Kind liegen (sonst keine direkte Kante) noch danach (maximale Geburt). Das wäre ein V. Bei festgelegter natürlicher Nummerierung wählt jeder Ort i genau einen späteren direkten Nachfolger oder keinen. Für n Orte gibt dies n! Ordnungen, da jede so gewählte Kante mangels Verzweigung direkt bleibt. Der Test zählt alle 4824 natürlich nummerierten Ordnungen mit sechs Orten, davon 720 mit dieser Einschränkung. Die Zählung betrifft keine Isomorphieklassen. Bereits vorhandene Gabelungen und gemeinsame Mehrfachgeburten am selben Schnitt erfordern eine eigene Betrachtung.

**Entscheid.** Das gemeinsame p₆ erspart im vollständig präparierten Versuch die Übermittlung der konkreten Paarung an den Seitenort. Die tatsächliche vollständige Ausführung bleibt lokal unbestätigt. Die Physik der Präparation, eine autonome Geburtsrate, Signalübertragung, Energie und Rückwirkung sind NOT_RUN.
