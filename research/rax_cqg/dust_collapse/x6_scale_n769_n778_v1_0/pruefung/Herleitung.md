# X6-SCALE N769–N778 · Ein Tausch als Test der Kovarianz

29. Dezember 2026 · CST-DUST-MC-001 v0.1.0 · Variante II · Λ = 0 vorgegeben · P3 HOLD

**Befund.** Für dasselbe erreichbare Ende darf eine klassische Wachstumsregel nach Rideout und Sorkin den einen natürlichen Weg dorthin nicht positiv gewichten und einen anderen ausschliessen. Schon vier zusätzliche Kontakte zeigen, wo die strikte Übernahme des X6-Zählers als solche Regel scheitert.

[Vorab festgelegter Prüfplan](Pruefplan.md) · [Reproduktion der Vorläufer](Referenzen.md) · [Entscheidung](N773.md) · [Nachrechnen](README.md)

## N769 · Was wird verglichen?

Der [Modellvertrag §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/260ea71d9a1c132382de91fbb5b644ddb3e90991/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) lässt Historienträger, Mass und relationale Auslese offen. Geprüft wird die endliche Konstruktion N750. Zwei symmetrische Stämme haben je 99 Orte und drei Zweige A, B, C. AB bezeichnet einen Kontakt von A links mit B rechts. Die Präparation I enthält bereits AA, BB, CC und damit 201 Orte. Hinzu kommt je ein neues Exemplar aller neun Paare (Matrix J). Der ältere und der neue AA-Kontakt sind verschiedene Orte. Die neun neuen Orte sind maximal und paarweise unvergleichbar. Ihre unmittelbaren Eltern liegen in den Stämmen.

| Daten | Gleichheitskriterium über der Präparation |
|---|---|
| Fertige Ordnung | Bijektion erhält und reflektiert die Kausalrelation und respektiert die festgelegte Anfangseinbettung. |
| Mit Materie- und Randdaten | Dieselbe Abbildung transportiert zusätzlich Zeiten, Gewichte, Kopplungen, Reaktionen und zugelassene Randangaben. |
| Wort | Zugleich muss jede der neun Positionen ihrem Gegenstück entsprechen. |
| Zusatzgliederung | Die drei Kontaktmengen müssen einzeln oder als ungeordnete Familie erhalten bleiben. |
| Physische Aufzeichnung | Eine im Modell erzeugte, kausal verfügbare Grösse müsste die behauptete Unterscheidung tragen. Hier ist keine solche Aufzeichnung vorausgesetzt. |

**Geltungsbereich.** Eine Fortsetzung beginnt erst nach der vollständig fixierten Präparation. Wir untersuchen keine Durchmischungen mit älteren Orten. Das ist ein notwendiger lokaler Test für eine postulierte globale Regel. Kein makroskopisches Gebiet, keine physische Dauer, keine Verfeinerung oder Messung.

## N770 · Welche Information bleibt?

Bei punktweise festgehaltenem Anfang ordnet man jedem neuen Ereignis das Ereignis mit demselben Elternpaar zu. Diese Zuordnung ist eindeutig. Alle 4 474 strikten Relationen und alle transportierten Enddaten stimmen nach N750 und N768 überein. Die Wirkung hat dieselben Summanden. Folglich gibt es im Ausschnitt **eine fertige Datenklasse**. Eine andere Nummerierung liefert keine neue Uhr. Alle zwölf Kontakte teilen den Zeitwert, keiner liegt in der strikten Vergangenheit eines weiteren Ortes.

Dagegen kann eine mitgeführte Zerlegung der neun Paare in drei vollständige Paarungen auch bei Umbenennung unterscheidbar bleiben. Bei H₊ enthalten die drei Gruppen sortiert 3, 0, 0 Diagonalpaare, bei H₋ je eines. Eine Gruppierung zu vergessen entfernt Information. Ob eine Gruppierung realisiert wurde, bleibt offen. Die Existenz einer vergangenheitsabgeschlossenen Teilordnung bestimmt keine Nummer, bei der sie aufgetreten sein soll. Vgl. [Brightwell et al., §§2–3, 7](https://arxiv.org/pdf/gr-qc/0210061), insbesondere die Unterscheidung von kovarianten Fragen und Einschränkungen der Dynamik.

## N771 · Klassen aller Nachordnungen

Für alle 9! Wörter bilden wir aus den Plätzen 1–3, 4–6, 7–9 zunächst beliebige Dreier. Eine Zeile der Tabelle legt die erlaubten Umbenennungen fest. In der mittleren Zahl entfällt die innere Reihenfolge jedes Dreiers, rechts zusätzlich die Reihenfolge der Dreier. Die Zahlen beziehen sich auf die Darstellungen im Prüfplan. Sie definieren kein physikalisches Mass.

| Anfang und Seiten | Wörter | Geordnete Dreier | Ungeordnete Dreier |
|---|---:|---:|---:|
| Alle, Anfang punktweise fest | 362 880 | 1 680 | 280 |
| Alle, simultane Zweigumbenennung | 60 480 | 282 | 58 |
| Alle, zusätzlich Seitentausch | 30 240 | 153 | 33 |
| N616-Einzelerfolge, punktweise fest | 2 592 | 12 | 2 |
| N616-Einzelerfolge, simultane Umbenennung | 432 | 4 | 2 |
| N616-Einzelerfolge, zusätzlich Seitentausch | 216 | 4 | 2 |

Die letzten beiden Randkonventionen je Teil erhalten I als Menge. Links und rechts muss dieselbe Umbenennung wirken, sonst verschiebt sich die Diagonale. Seitentausch transponiert alle Paare. Die internen Symmetrien der Stämme aus N751 wirken trivial auf den neun Zellen. Für vollständige Wörter fixiert nur die Identität der **effektiven** Zellabbildungen alle Positionen. Für Dreier gibt es dagegen unterschiedliche Bahngrössen. Die 1 680 geordneten Dreier ergeben sich aus 9!/(3!)³. Für die 280 ungeordneten wird nochmals durch 3! geteilt. Nur 12 bzw. 2 dieser beiden Mengen sind ausschliesslich aus Bijektionen aufgebaut.

**Zwei Rechenwege.** [pfade.py](pfade.py) durchläuft alle Wörter in lexikographischer Reihenfolge. Pro Wort wählt es die jeweils kleinste Bildfolge. Es gruppiert Dreier durch Bitmengen und wertet ihre Bilder mit und ohne Blocksortierung aus. In [pfade.json](pfade.json) ist je Klassengrösse in ursprünglichen Wörtern die Zahl der Klassen angegeben. Das Zertifikat hasht pro Wort je neun Bytes der drei kanonischen Wörter, dann ein Byte für die erste Ablehnungsposition (0 für Erfolg). Zellen 0 bis 8 in Zeilenfolge. [kontrolle.py](kontrolle.py) zählt unabhängig Fixpunkte der Färbungen mit drei Farben zu je drei Zellen, für ungeordnete Dreier auch unter Farbpermutationen. Das Mittel der Fixpunktzahlen zählt jede Bahn einmal, da die Summe der Stabilisatorgrössen pro Bahn gleich der Gruppengrösse ist. Alle 18 Anzahlen stimmen überein.

**Nachbartausche.** Ohne Filter verbinden benachbarte Vertauschungen alle Wörter, denn jede Permutation lässt sich so sortieren. Im gefilterten Graphen gibt es bei festem Anfang 12 Komponenten zu je 216 Wörtern. Mit zusätzlichen Tauschen ganzer benachbarter Dreier bleiben 2 zu je 1 296. Komponenten messen Erreichbarkeit durch erlaubte Züge. Die obigen Bahnen messen Gleichheit unter Abbildungen.

## N772 · Warum der Filter die Pfade trennt

[N616–617](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/260ea71d9a1c132382de91fbb5b644ddb3e90991/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md) zählt bisherige Einsätze pro Zweig. Mit I starten beide Seiten bei (1,1,1). Ein gemeinsamer Offset ändert die Minimalstellen nicht. Ein Einzelvorschlag wird nur akzeptiert, wenn beide betroffenen Zweige auf ihrer Seite minimal sind. Nach drei Erfolgen ist wieder Gleichstand erreicht. Unter der Vorgabe aus N757 (nur erfolgreiche Einzelschritte, jede neue Zelle genau einmal) ist daher jeder Dreier eine Bijektion. Die erste hat sechs Möglichkeiten, die zweite ist relativ dazu einer der zwei fixpunktfreien Dreierzyklen, die dritte folgt. Jede der 12 Folgen erlaubt 6³ innere Anordnungen. Das ergibt 2 592. Der Anteil 1/140 ist ein Zählverhältnis.

| Erster abgelehnter Schritt beim Test eines Wortes | 2 | 3 | 5 | 6 | keiner |
|---|---:|---:|---:|---:|---:|
| Wörter | 181 440 | 155 520 | 10 368 | 12 960 | 2 592 |

Die vollständige Suche und die rekursive Erzeugung stimmen überein. In jedem gültigen Wort scheitern genau die Tausche über 3/4 und 6/7. Nach zwei Einsätzen im Dreier bleibt genau ein Paar aus den beiden fehlenden Zweigen. Das vorgezogene Paar kann dieses Paar wegen der Einmaligkeit nicht sein. Jeder innere Tausch ist möglich. Das erklärt die Komponenten unabhängig von der Graphsuche.

### Ein gemeinsames Ende bereits bei 205 Orten

| Neue Einzelkontakte | Nach AA, BB | Doppelte Elternpaare nach drei | Nach vier |
|---|---|---:|---|
| AA BB CC AB | CC zugelassen | 3 | I plus AA, BB, CC, AB |
| AA BB AB CC | AB abgelehnt | 2 | dieselbe formal vorgegebene Ordnung |

Nach AA, BB stehen beide Seiten auf (2,2,1). Nur C ist jeweils minimal. Die zweite Zeile ist als natürliche Nummerierung möglich. Sie beschreibt keinen erfolgreich durchlaufenen Zweig des Protokolls. Die unterschiedlichen Doppelzahlen kennzeichnen selbst unmarkiert verschiedene Zwischenordnungen. Der identische Rest BC CA AC BA CB verlängert beide Ordnungspfade bis 210. Die erste Folge durchläuft dabei den Filter.

### Drei verschiedene Gewichte

1. **Versuche.** N616–617 hat ein Vorschlagsgesetz. Für jedes zulässige t gilt pro benanntem Einzelvorschlag p = (1/3)(2/3)⁸ = 256/19683. Die Summe über neun Einzelvorschläge ist 768/6561. Die übrige Masse gehört zu anderen Vorschlagsgrössen. Nur die Verteilung bei Grösse drei wird variiert. Die vier unmittelbar erfolgreichen Einzelversuche der ersten Zeile haben Wahrscheinlichkeit p⁴, die entsprechenden vier sofortigen Erfolge der zweiten null. Die Vorschlagsfolge selbst kann in beiden Fällen gezogen werden. Ablehnungen belassen den Zustand, Sammelvorschläge können mehrere Kontakte zugleich ergänzen.
2. **Bedingte Auswahl.** Die Liste N757 enthält nur erfolgreiche Einzelwörter zur vorgegebenen Paarmenge. Sie legt keine unbedingten Pfadgewichte auf allen Ordnungen fest. Warteversuche einzuschieben macht AB beim unveränderten Zählerstand nicht akzeptabel. Ein Mehrfacherfolg legt keine innere Geburtsfolge fest.
3. **Klassisches sequentielles Wachstum (CSG).** Für einen erreichbaren Elternzustand muss die Summe aller Einzelübergänge eins sein. Fasst man Übergänge zum selben unmarkierten Kind zusammen, gilt mit Multiplizität m und Einzelgewicht q die Gleichung Σ m q = 1. Das spezifische Pfadprodukt verwendet q je konkreter Übergangsalternative. Multiplizitäten können einen verschwindenden Faktor nicht reparieren. Eine Umnormierung allein auf zugelassene Schritte behebt den Unterschied im Träger nicht.

## N773 · Entscheidung

[Rideout und Sorkin, S. 9–10](https://arxiv.org/pdf/gr-qc/9904062) fordern Pfadgleichheit. [Varadarajan und Rideout, § II A–B und Fn. 3](https://arxiv.org/pdf/gr-qc/0504066) präzisieren Einbettungsalternativen, Nullgewichte und Normierung.

**Bedingter Ausschluss.** Gegeben sei ein positiver gemeinsamer Präfix bis I und eine hypothetische CSG-Regel auf der blossen Ordnung, die den harten Einzelzulässigkeitsfilter übernimmt. Hat das Ende I+J über I positives spezifisches Gewicht, müssen alle natürlichen Pfade dorthin dasselbe positive Produkt haben. Der Pfad mit AB an dritter Stelle hat einen Nullfaktor. Widerspruch. Gleichwertig genügt für das kürzere Beispiel bereits ein positiver Weg zur genannten 205er-Ordnung. Ist das Präfix unerreichbar, darf man es nicht kürzen. Sind alle Produkte zum Ende null, liefert der Vergleich keinen positiven Verlauf.

**STOP.** Dies schliesst die beschriebene Interpretation bei positivem Endgewicht aus. Aus dem Versuchsmodell allein fehlt eine begründete Übertragung auf ein normiertes CSG-Gesetz. Der Test ist keine Widerlegung sämtlicher kovarianter Dynamiken oder der bedingten Zählung. [Protokoll der Entscheidung](N773.md).

## N774 · Physikalischer Quotient

NOT_RUN. Die Klassifikation N771 gibt keine physikalische Identifikation vor.

## N775 · Automorphismen und Gewichtungsmass

NOT_RUN. Kein abgeleitetes Mass auf dem abhängigen Zweig.

## N776 · Stem-Observablen für die beiden Familien

NOT_RUN. Keine Auswertung auf dem gestoppten Zweig.

## N777 · Dekohärenzfunktional

NOT_RUN. Keine Phasenregel und keine Interferenzprognose.

## N778 · Schluss und Vorschlag für §2

Eine Variante III ist weder erzwungen noch ausgeschlossen. Der Konflikt entsteht bereits durch die Forderung, das Auswahlprotokoll als hartes unbedingtes Einzelwachstum zu lesen. Wer nur die bestehende Zählung verwendet, braucht dafür keine zusätzlichen Links. Wer physische Runden postuliert, muss deren Informationsgehalt und kausale Entstehung gesondert begründen. N763 STOP bleibt bestehen. P3 HOLD, Pilotradien und Kontrollpunkte NOT_RUN.

**Vorschlag für CST-DUST-MC-001, ohne Änderung des gültigen Vertrags.** Lege vor der Gewichtung den Historienträger, die Randdaten und die zugelassenen Isomorphismen fest. Physische Fragen müssen unter den zulässigen Umnummerierungen invariant sein. Begründe zusätzliche Gruppierungsdaten durch eine Modellstruktur oder einen kausalen Prozess. Weise bei beanspruchtem klassischem Einzelwachstum gleiche spezifische Pfadprodukte einschliesslich der Nullfälle und die Normierung mit Übergangsmultiplizitäten nach. Kennzeichne Auswahlbedingungen und das zugrunde liegende Mass getrennt.
