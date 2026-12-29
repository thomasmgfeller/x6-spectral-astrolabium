# X6-SCALE N749–N758 · Wann erkennt man die Runde?

29. Dezember 2026 · CST-DUST-MC-001 · Variante II mit vorgegebenem Λ = 0 · P3 HOLD

Dieselbe Menge von neun Kontakten kann in zwei verschiedene Systeme von Dreiern zerfallen. Im Zählerprotokoll gibt es zwischen dem zweiten und dem siebten neuen Kontakt Momentaufnahmen, die den Unterschied zeigen. Die fertige Ordnung trägt diese Information im untersuchten Modell nicht. Wir prüfen die Reichweite beider Aussagen.

## N749 · Gleiche Vorbereitung und verschiedene Fragen

Die [Referenz N739–748](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f5dd61689c4d89b02dd0c7d5e39f49d9b8ccd6ad/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/pruefung) wurde vor der neuen Rechnung mit ihrem unveränderten verify.py reproduziert. N747 liefert den Anlass, die zwei Zerlegungen einer vollständig mit Einsen belegten Matrix J zu vergleichen. [Prüfplan](Pruefplan.md)

Ein Zweigpaar ist z. B. AB für A links, B rechts. Eine vollständige Paarung nennt die rechten Partner der linken Zweige A,B,C in dieser Reihenfolge. I = ABC, C = BCA, D = CAB sind gerade. T = ACB, S = BAC, R = CBA sind ungerade. Die Zählmatrix summiert Einsen an den Stellen der gewählten Paare. Ausgehend von zwei symmetrisch präparierten Stämmen ist die erste Paarung I in beiden Versuchen vorgegeben. Die Prüfung erklärt ihre Entstehung nicht.

| Fall | gemeinsame Kontakte | erster Zusatz | zweiter Zusatz | dritter Zusatz |
|---|---|---|---|---|
| H₊ | AA BB CC | AA BB CC | AB BC CA | AC BA CB |
| H₋ | AA BB CC | AA BC CB | AB BA CC | AC BB CA |

Das ergibt I+J mit Zeilen 211, 121, 112. Das Produkt der vier Permutationssignaturen beträgt +1 und −1. Der Index bezeichnet das Rechenergebnis einer vorgeschlagenen Regel. Es wird kein Phasenfaktor in die Wirkung eingesetzt.

Wir unterscheiden die Kausalordnung, ihre Einbettung mit festem Anfang, eine Folge von Zwischenordnungen und die dynamische Erzeugung oder Aufzeichnung einer solchen Folge. Im ersten Fall gelten alle Ordnungsisomorphismen, mit ausgezeichneten Seiten nur seitentreue. Für den Vergleich mit festen Anfangsdaten verlangen wir sogar punktweise Fixierung der 201 alten Orte. Das Festhalten eines dritten oder zweiten Dreiers ist zusätzliche Information. Die Einfügungszahl ist keine physische Uhr. Der [Modellvertrag, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/f5dd61689c4d89b02dd0c7d5e39f49d9b8ccd6ad/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) lässt Historienträger, Mass und relationale Auslese offen. Hier gilt der konkrete endliche Kern mit symmetrischen Zeitdaten und gehaltenen Eltern. Kein makroskopisches Raumgebiet, physisches Zeitintervall oder Verfeinerungsvergleich ist kalibriert.

## N750 · Beide vollständigen Ordnungen mit derselben Präparation

[ordnung.py](ordnung.py) verwendet den unveränderten [Referenzkern](kern.py) und seine symmetrischen Zeitdaten. Die zwei Stämme mit je 99 Orten und die drei Kontakte von I bilden die gemeinsame Präparation mit 201 Orten. Jeder Kontakt hat zwei unmittelbare Vorgänger r, je einen pro Stamm. Seine 64 strikten Vorfahren liegen sämtlich in den Stämmen. Da dort jeder Ort höchstens 31 Vorfahren besitzt, sind die Kontakte in der Ordnung erkennbar. Sie sind paarweise unvergleichbar.

Wir nummerieren ab null und innerhalb einer vorgegebenen Paarung nach dem linken Zweig A, B, C. Die folgende Abbildung von H₊ nach H₋ fixiert die Orte 0 bis 200 einzeln. Die sechs eingesetzten Zweige behalten daher ihre Identität.

| Kontakte in H₊ | Indizes in H₊ | Zielindizes in H₋ |
|---|---|---|
| AA, BB, CC | 201, 202, 203 | 201, 208, 206 |
| AB, BC, CA | 204, 205, 206 | 204, 202, 209 |
| AC, BA, CB | 207, 208, 209 | 207, 205, 203 |

Jeder neue Kontakt hat in der Zielordnung genau ein neues Gegenstück mit derselben Vergangenheit. Das Programm prüft die Bijektivität und für jeden der 210 Orte die Gleichheit der abgebildeten strikten Vergangenheit mit der des Zielorts. Dies erfasst beide Richtungen aller 4 474 strikten Relationen. Auch die Intervallgrenzen von Zeit t, Gewicht w und Reaktion R stimmen unter der Abbildung überein, ebenso die der Gesamtwirkung S. Jede der drei neuen Gruppen in H₊ schneidet nach Abbildung jede neue Gruppe in H₋ in genau einem Kontakt. Eine Vertauschung ganzer Runden allein kann diese Abbildung nicht realisieren.

### Welche Grössen unterscheiden eine vorgegebene Zwischenordnung?

Als statische Gegenprobe zählen wir Zweiergruppen von Kontakten mit exakt derselben strikten Vergangenheit. Eine solche Gruppe entspricht einem Eintrag 2 in der Kontaktmatrix. Die Vorgaben II und IT etwa bezeichnen jeweils einen eigenen Rechenfall mit vorgegebenen Kontakten. Eine physische Reihenfolge wird nicht simuliert.

| Vorgabe H₊ / H₋ | Orte | Zweiergruppen H₊ / H₋ | S in beiden Fällen, gerundet |
|---|---:|---:|---:|
| I / I | 201 | 0 / 0 | −932,248229748 |
| II / IT | 204 | 3 / 1 | −904,770622574 |
| IIC / ITS | 207 | 3 / 2 | −877,293015401 |
| IICD / ITSR | 210 | 3 / 3 | −849,815408228 |

Die beiden mittleren Vergleiche trennen sogar die unmarkierten Zwischenordnungen. Gleichzeitig stimmen in jeder Zeile die vollständigen Listen von t, w und R indexweise überein. Diese Übereinstimmung hat einen algebraischen Grund. Schreibe ℓ für die Zeit der l-Orte und v für die Zeit der k-Orte. In jedem Stamm tragen pro angeschlossenem Zweig genau ein r, ein q, zwei l und zwei k zur neuen Spalte bei. Die übrigen Vorfahren haben mindestens vier Zwischenorte. Mit der Kontaktzeit τ gilt in den Konventionen des Kerns

    τ = (r − 9q + 32ℓ − 16v)/8,
    M = 137/2 + 2[(τ−r)² − 9(τ−q)² + 32(τ−ℓ)² − 16(τ−v)²],
    w = M/L,     L = 280576/531,     S_Kontakt = 16 − 1024 w².

Für alle Kontakte gilt also τ ≈ 2,670704591 und w ≈ 0,081734120. Der Reaktionszuwachs am jeweiligen Vorfahren i beträgt M cᵢ (τ−tᵢ) mit cᵢ gleich 1, −9, 16 bzw. −8. Am Kontakt verschwindet die negative Summe dieser Beiträge durch die Formel für τ. Kein früherer Kontakt liegt in der Vergangenheit eines weiteren. Deshalb bleiben sämtliche alten Spalten unverändert, und jeder benutzte Zweig erhält denselben Reaktionsbeitrag unabhängig vom gewählten Partner. Das prüft der Code zusätzlich durch neun getrennte Einzelergänzungen von I. Bei einem vollständigen Dreier wird jeder Zweig genau einmal benutzt. Für m vorgegebene vollständige Dreier ist die Zusatzwirkung gegenüber den leeren Stämmen 3m S_Kontakt.

Diese Gleichheiten gelten für die symmetrischen Eingaben unabhängig von der Ausgaberundung. In der Wirkung fehlt hier ein Term, der den gemeinsamen Vollzug bestimmter Kontakte als Dreier erfasst. Die [Rechendaten](ordnung.json) belegen weder eine Uhr für die Einfügungsschritte noch eine Aufzeichnung der unterschiedlichen Zwischenordnungen.

## N751 · Welche Einbettungen und Symmetrien gibt es?

Als Einbettung einer gemeinsamen Vergangenheit verlangen wir ein nach unten abgeschlossenes Bild. Jeder Vorgänger eines Bildortes gehört also zum Bild. Damit bleibt die Zahl der strikten Vorfahren erhalten. Die drei Kontakte des Anfangs sind an je 64 Vorfahren erkennbar. Die übrigen 198 Orte haben jeweils höchstens 31 Vorfahren. Sie müssen folglich genau auf die beiden vollständigen Stämme abgebildet werden. Auf einer Seite erkennt man die drei benutzten r-Orte als unmittelbare Eltern der Kontakte. Die zulässigen Bilder der drei Anfangskontakte sind genau die vollständigen Paarungen aus den zwölf Endkontakten. Die Daten t und w bleiben dabei erhalten. Reaktionen auf einem Anfangsideal werden vor dem Hinzufügen weiterer Kontakte berechnet. Eine am Anfang gemessene Reaktion muss ihren Wert im Abschluss nicht behalten.

**Symmetrien der Stämme.** Pro Stamm gibt es sechs unabhängig vertauschbare Paare alter gleich gebauter e-f-g-Ketten. Dazu kommen je drei Vertauschungen der beiden e-f-g-Ketten eines Zweigs und der beiden k-ℓ-Wege. Auch der Tausch der zwei alten Arme mit passender Zuordnung der anhängenden Ketten ist möglich. Die zwölf unabhängigen Paartausche liefern 2¹² Möglichkeiten. Der Armtausch verdoppelt diese Zahl, denn er bewegt die Arme selbst. Alle lassen die drei r-Orte fest. Beide Stämme zusammen liefern somit K = 2²⁶ innere Symmetrien. Laufende Indizes, die Namen alter Arme und Listenpositionen in der Software sind keine Zusatzfarben.

**Einwirkung auf die Kontakte.** Von 36 unabhängigen Zweigumbenennungen erhalten sechs die Anfangsmatrix I. Auch I+J erlaubt genau die sechs simultanen Umbenennungen, denn die doppelt belegten Paare sind die Diagonale. Die drei doppelten Kontakte dürfen unabhängig ihre Plätze tauschen. Alle beschriebenen Abbildungen lassen sich auf die Stämme und ihre Zweigbündel ausdehnen. Ohne Seitenmarken kommt jeweils der Austausch der Stämme hinzu.

| Ordnung | Seiten unterschieden | Seitentausch zugelassen |
|---|---:|---:|
| Anfang mit 201 Orten | 6 K | 12 K |
| Abschluss mit 210 Orten | 48 K | 96 K |

[Die unabhängige Schrankenprüfung](symmetrie.py) beginnt ohne Farben. Jeder Ort erhält wiederholt eine Farbe aus seiner bisherigen Farbe und den beiden Multimengen der Farben seiner strikten Vorgänger und Nachfolger. Ein Automorphismus erhält jede so gebildete Klasse. Nun wird jeweils ein Ort einzeln markiert und erneut verfeinert. Die Grösse seiner Klasse unmittelbar vor der Markierung beschränkt seine Bahngrösse unter allen bisherigen Punktfixierungen nach oben. Sobald alle Klassen einelementig sind, ist das Produkt dieser Schranken eine Obergrenze der Gruppenordnung. Die Hilfsmarken dienen ausschliesslich der Beweisführung. Die [Zertifikate](symmetrie.json) geben je Schritt den nullbasierten Index und die Klassengrösse an. Die Obergrenzen stimmen mit den konstruierten Gruppen einschliesslich Seitentausch überein. Alle Generatoren und die Vertreter auf den Kontakten erhalten auch die Intervallgrenzen von t, w und R auf der jeweiligen gesamten Ordnung. Diese Werte verkleinern die Gruppen hier nicht.

**Bilder der Vergangenheit.** Sei d die Zahl der gewählten Anfangskontakte, deren Elternpaar im Abschluss doppelt vorkommt. Bei jeder benutzten Doppelstelle stehen zwei einzelne Kontakte zur Wahl. Die Enumerierung aller 220 Dreiermengen liefert genau 16 Bilder des Anfangsideals. Jede Tabellenzeile bildet eine Bahn, auch ohne Seitentausch. Die drei Typen entsprechen Identität, Transposition und Dreierzyklus relativ zur Doppelbelegung.

| d | Bilder | Stabilisator des Bildes als Menge, seitentreu | Stabilisator bei punktweiser Fixierung |
|---:|---:|---:|---:|
| 3 | 8 | 6 K | 1 |
| 1 | 6 | 8 K | 4 |
| 0 | 2 | 24 K | 8 |

Jedes Bild lässt 6 K seitentreue Identifizierungen des Anfangs zu, insgesamt also 16 · 6 K Einbettungen. Erlaubt man den Seitentausch, verdoppeln sich die Anzahl der Identifizierungen und die Mengenstabilisatoren. Punktweise Fixierung lässt nur die Vertauschung der beiden Kontakte an jeder der 3−d unbenutzten Doppelstellen zu. Die beiden untersuchten Folgen haben dasselbe konkrete Bild mit d = 3. Bei fixierten 201 Anfangsorten gibt es zwischen ihren Enden somit genau eine passende Bijektion. Umbenennungen und interne Stammsymmetrien erzeugen keine zusätzlichen beobachtbaren Abläufe.

## N752 · Die Parität gehört zur Gruppierung

Die folgende Tafel listet jeden neuen Kontakt einmal auf. Die Zeilen sind die positiven Dreier, die Spalten die negativen.

| | T | S | R |
|---|---|---|---|
| I | AA | CC | BB |
| C | BC | AB | CA |
| D | CB | BA | AC |

Jede gerade Paarung hat mit jeder ungeraden genau einen Kontakt gemeinsam. Zwei verschiedene Paarungen gleicher Parität haben keinen gemeinsamen Kontakt. Das folgt daraus, dass die relative Permutation im ersten Fall eine Transposition, im zweiten ein Dreierzyklus ist. Für eine Zerlegung von J in drei disjunkte Paarungen muss man deshalb alle drei Zeilen oder alle drei Spalten wählen. Dies liefert exakt zwei ungeordnete Zerlegungen, sechs Reihenfolgen pro Zerlegung. Der Tausch ganzer Dreier lässt das Produkt unverändert. Der Wechsel von Zeilen zu Spalten ist eine Neugruppierung aller neun Kontakte.

Unter linken und rechten Umbenennungen r,c ändert sich jede Paarung p in c p r⁻¹. Für vier Schritte verschwindet der gemeinsame Vorzeichenfaktor in der vierten Potenz. Beim Seitentausch bleibt die Signatur der inversen Paarung gleich. Das volle Wort hat somit eine unter Umbenennung invariante Signatur. Es gibt aber keine Funktion der Endordnung mit punktweise fixiertem Anfang, die beiden Wörtern ihre verschiedenen Zeichen zuweist. N750 identifiziert genau diese Eingaben. Ein Labelwechsel und das Vergessen der Gruppierung sind verschiedene Operationen.

### Welche Vertauschungen sind erlaubt?

Ohne Zählerbedingung sind alle 9! = 362 880 Nachordnungen der neun maximalen Orte bei fertig vorgegebener Präparation möglich. Benachbarte Tausche verbinden sie alle, denn die betreffenden Orte sind unvergleichbar. Die Mehrzahl dieser Folgen verletzt das zusätzlich aufgesetzte Protokoll.

[Die Regel N616](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/f5dd61689c4d89b02dd0c7d5e39f49d9b8ccd6ad/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md) akzeptiert auf beiden Seiten nur unbenutzte Zweige des aktuellen Minimalstands, je Zweig höchstens einmal im Vorschlag. Ab Gleichstand erzwingt sie in drei erfolgreichen Einzelkontakten je einen Einsatz jedes Zweigs. Die nächsten drei beginnen wieder bei Gleichstand. Von den freien Folgen bleiben 12 · (3!)³ = 2 592. Hier und im Folgenden zählen wir ausschliesslich Erfolge, bedingt auf genau die neun verschiedenen Paare von J. Abgelehnte Vorschläge und andere Enden sind ausgeschlossen.

Ein Nachbartausch innerhalb eines Dreiers ist immer erlaubt. An der Grenze müsste der von hinten einspringende Kontakt genau dieselben beiden Lücken wie der verdrängte schliessen. Er müsste also dasselbe Paar sein. Das kommt unter den neun zusätzlichen Kontakten nicht vor. Daher zerfällt der Graph erlaubter Einzelvertauschungen in zwölf Komponenten zu je 216 Wörtern. Erlaubt man zusätzlich Tausche benachbarter ganzer Dreier, bleiben zwei Komponenten zu je 1 296 Wörtern. [kontrolle.py](kontrolle.py) prüft sämtliche Nachbarn der 2 592 Folgen und bestimmt die Komponenten durch Graphsuche.

### Mehrere Kontakte pro Vorschlag

Die Grenze des Gleichstands lässt sich auch durch einen Mehrfachvorschlag nicht überspringen. Nur die verbliebenen Minimalzweige stehen zur Verfügung. Für einen feststehenden Dreier gibt es genau eine ungeteilte Annahme, sechs geordnete Aufteilungen in zwei Teile und sechs Folgen von Einern. Innerhalb eines gleichzeitigen Vorschlags zählt keine Reihenfolge. Die Zahl der Verläufe mit b erfolgreichen Vorschlägen ist der Koeffizient von z hoch b in

    12 (z + 6z² + 6z³)³.

[runden.py](runden.py) prüft das Polynom durch eine Rekursion über die noch freien Zellen mit direktem Zählertest. Es ergeben sich 26 364 Verläufe einschliesslich der Einzelfolgen. Die Zahlen sind weder Gewichte noch Wahrscheinlichkeiten. Sie dürfen nicht zusätzlich zu den Einzelfolgen aufsummiert werden.

## N753 · Entscheidung über die physikalische Gruppierung

Drei Aussagen müssen getrennt werden.

**Definierbarkeit.** Die drei neuen Kontakte, deren Elternpaare schon im Anfang vorkamen, lassen sich bei eingebettetem I erkennen. Wie viele davon pro Dreier vorkommen, ergibt sortiert (3,0,0) oder (1,1,1). Beide ungeordneten Zerlegungen sind damit einzeln charakterisierbar. Alle sechs gleichzeitigen Zweigumbenennungen erhalten jede als Menge. Diese Tatsache widerlegt die zu starke Behauptung, Symmetrie verbiete schon die Definition eines Dreiers. Ohne Einbettung fehlt überdies die Identifikation der alten Kopie an jeder Doppelstelle.

**Auswahl.** Ein deterministischer, umbenennungskovarianter Erzeuger aus den bisherigen Paarungen müsste am jeweiligen Eingang einen unter dessen Symmetrien fixen nächsten Dreier finden. Selbst wenn man ihm die ganze geordnete Folge der bisherigen Dreier gewährt, ist dies hier nicht durchgängig möglich. Nach I wirken alle sechs Umbenennungen durch Konjugation. Die Möglichkeiten bilden Bahnen der Grösse 1 (I), 2 (C,D) und 3 (T,S,R). Nur I ist einzeln fixiert. Nach II wirkt dieselbe Gruppe. Für den vorgegebenen Rest sind dann nur C oder D möglich, und beide werden vertauscht. Bei H₋ bricht die Eindeutigkeit schon beim ersten Zusatz. [runden.json](runden.json) prüft alle zwölf Reihenfolgen mit den jeweiligen Stabilisatoren. Das ist eine notwendige Bedingung für diesen deterministischen Test. Stochastische Wahl, gleichzeitige ungeordnete Mengen und zusätzliche asymmetrische Daten sind davon nicht ausgeschlossen.

**Vollzug.** Im Kern aus N750 sind die neuen Kontakte unvergleichbar und gleich datiert. Ihre Einzelbeiträge sind additiv. Derselbe Enddatensatz lässt beide Einteilungen zu. Die Zwischenordnungen sind als Vorgaben verschieden, aber ihre Verwendung als physisch realisierte Schnitte ist nicht begründet. N616 liefert bei vorgegebener Folge eine Grenze durch den erneuten Gleichstand und setzt dazu Zähler sowie Vorschläge voraus. Es gibt im untersuchten Kern keine Gleichung, die aus den symmetrischen Eingangsdaten einen der beiden Vollzüge herstellt oder seine Einteilung als zusätzliche Spur festhält.

**Stopp.** Die erforderliche physische Grundlage fehlt. Die Entscheidung beruht gemeinsam auf dem Isomorphismus, der Struktur der Einzelbeiträge und der fehlenden Regel für einen realisierten Zwischenstand. Sie entscheidet keine allgemeine Frage über die Existenz alternativer Kausalgeschichten.

## N754 · Physischer Verlauf — NOT_RUN

Es gibt keinen hergeleiteten zeitlichen Antrieb für diese Folge. Die statischen Gegenvergleiche in N750 berechnen neu vorgegebene Ordnungen. Sie sind keine Messreihe und keine Simulation des Übergangs zwischen ihnen.

## N755 · Physisch ausgelesene Invariante — NOT_RUN

Ein Zwischenstand oder die gemeinsame Zugehörigkeit zweier Kontakte zu einem Dreier wäre zusätzliche Information. Es werden weder eine künstliche Marke gesetzt noch ihre Abrufbarkeit unterstellt. Die mathematische Auswertung vorgegebener Teilmengen folgt getrennt in N757.

## N756 · Dynamische Phase — NOT_RUN

Das unterschiedliche Produkt der Signaturen gilt für gruppierte Wörter. Als einzelwertige skalare Eigenschaft des gemeinsamen Endes mit Präparation scheitert es an N750. Eine allgemein wegabhängige Amplitude wäre eine andere Modellfrage. Weder die Konstruktion einer solchen Phase noch eine Interferenzprognose ist hier gedeckt.

## N757 · Unabhängige Gegenprobe mit einem künstlichen Schnitt

Wir fragen unabhängig von einer Realisierung, welche Daten bei bekanntem Versuchsaufbau ausreichen würden. Bedingung sind genau die regelkonformen Einzelfolgen ab I bis I+J. Wir betrachten eine Momentaufnahme nach k neuen Kontakten. Die Position eines solchen Schnittes ist von aussen festgelegt. Ein gleichzeitiger Mehrfachvorschlag besitzt nicht zwingend jeden dieser Zwischenstände.

**Mit festem Anfang.** In der Tafel von N752 liegen die ersten zwei neuen Kontakte in einer gemeinsamen Zeile oder in einer gemeinsamen Spalte. Zwei verschiedene Felder können nicht beides teilen. Bei drei Kontakten liegt eine ganze Linie vor. Bei vier reichen eine ganze Linie und ein einzelnes Feld nicht aus, zugleich eine vollständige Querlinie zu bilden. Für fünf bis sieben gilt das Komplementargument mit den letzten vier bis zwei Kontakten. Bei null, einem, acht und neun bleibt die Zuordnung dagegen mehrdeutig.

**Ohne ausgezeichnete alte Kontakte.** Aus der gesamten Zwischenordnung rekonstruiert man die Matrix M über die Elternpaare wie in N750. Auch ohne Kennzeichnung der ersten drei Kontakte und ohne Seitennamen genügt in diesem Versuch folgende Multimenge über alle neun Zellen, einschliesslich leerer Zellen. Seien a und b die zugehörige Zeilen- und Spaltensumme. Verwende pro Zelle das Tripel

    (Mᵢⱼ, min(a,b), max(a,b)).

In [schnitt.py](schnitt.py) werden die Dreier in jeder Reihenfolge ergänzt und gegebenenfalls ein Teil des nächsten Dreiers aufgenommen. Die Multimenge klassifiziert die hier auftretenden Zwischenmatrizen genauso fein wie die direkte Minimierung über 36 Umbenennungen und den Seitentausch. Die freie Ordnung behält also in diesem begrenzten Vergleich genug Information. Die folgende Tabelle zählt verschiedene Möglichkeiten, keine Pfadgewichte.

| k | neue Teilmengen mit festen Namen, beide Gruppen zusammen | freie Klassen H₊ | freie Klassen H₋ | gemeinsame freie Klassen | verschiedene Zählerstände |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 9 | 2 | 2 | 2 | 9 |
| 2 | 18 | 2 | 2 | 0 | 9 |
| 3 | 6 | 2 | 1 | 0 | 1 |
| 4 | 36 | 3 | 2 | 0 | 9 |
| 5 | 36 | 3 | 2 | 0 | 9 |
| 6 | 6 | 2 | 1 | 0 | 1 |
| 7 | 18 | 2 | 2 | 0 | 9 |
| 8 | 9 | 2 | 2 | 2 | 9 |
| 9 | 1 | 1 | 1 | 1 | 1 |

**Zählerkontrolle.** Jeder einzelne beobachtete Vektor der sechs Zweigzähler tritt bei beiden Gruppierungen auf. Bei k = 2 etwa liefern AA und BB beziehungsweise AB und BA dieselben Zähler, aber die erste Teilmenge ist positiv und die zweite negativ gruppiert. Bei Verlaufskontrolle wäre das anders. Die Differenz zweier benachbarter Stände zeigt bei Einzelschritten beide Endpunkte. Eine lückenlose gespeicherte Folge ist mehr Information als ein Schnappschuss. Der Befund gilt für die vorgegebenen Anfangs- und Endbedingungen. Eine beliebige Teilmenge des Endes als tatsächlichen Zwischenstand zu wählen wäre ein Zirkelschluss.

## N758 · Schlussurteil

Der untersuchte Dreier hat im Zählerprotokoll einen klaren Sinn als Abschnitt zwischen zwei Gleichständen. Dieselben Kontakte erlauben zwei Gruppierungen, die sich an künstlich festgehaltenen Zwischenordnungen unterscheiden lassen. Eine aus dem symmetrischen Kern hervorgehende Wahl oder physische Aufzeichnung wurde nicht nachgewiesen. Daher gibt es hier keine abgeleitete relative Phase. [Entscheidung und Abbruchgrenzen](Entscheidung.md) · [Reproduktion](README.md)
