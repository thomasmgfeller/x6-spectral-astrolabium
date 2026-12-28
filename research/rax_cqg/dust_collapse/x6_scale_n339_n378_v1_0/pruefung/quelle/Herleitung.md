# N359–368 · Wie viel Koordination bleibt im Paarvergleich unsichtbar?

28. Dezember 2026 · Variante II · Λ = 0 gesetzt · interne mathematische Prüfung

[Prüfplan](Plan.md) · [Vollzählung](test.py) · [Rohzahlen](Lauf.txt)

## N359 · Was darf die gemeinsame Vergangenheit liefern?

K ≥ 5 Stämme sollen ein zusammenhängendes einfaches Direktnetz mit höchstens zwei Nachbarn je Stamm bilden. Die Gradgrenze stammt aus N263 für die festgelegte Brücke. Für diese Teilrechnung sind alle Paare genau einmal verfügbar. Jede lokale Eingabe besteht aus einer Marke und gegebenenfalls demselben Rundruf. Es gibt keine weiteren unterscheidbaren Rollen der Stämme. Mit K ganzzahligen Werten 0,…,K−1 entscheidet jedes Paar nach der festen Regel |x−y| = 1. Bei K verschiedenen Marken entsteht ein Pfad. Bei einem Gleichstand ist das Vertauschen der zwei gleich markierten Stämme eine Symmetrie. Nach N304 kann eine deterministische umbenennungskovariante Regel daraus keinen Pfad oder Ring bilden. Erfolg bedeutet für die Abstandsregel also genau Kollisionsfreiheit.

Die Aussagen über den maximalen Erfolg gelten in dieser Eingabeklasse. Ein zusätzlich sichtbarer Beziehungsgraph der Vorgeschichte kann die Vertauschung verhindern. Der Prüfer baut alle 3 125 bzw. 46 656 Graphen für K = 5 und K = 6 auf und prüft die Gleichwertigkeit durch Traversieren und Zählen der Nachbarn.

## N360 · Genügt ein gemeinsamer Zufallswert?

Ein Ereignis im gemeinsamen Vergangenheitsbereich erzeugt ein Signal Z. Jeder Stamm liest genau dieselbe Nachricht und wendet dieselbe Funktion an. Ohne private Zusatzdaten sind alle Marken gleich. Die Abstandsregel erzeugt bei beiden geprüften Grössen für jeden Wert null Kanten. Auch ein beliebig umfangreicher gemeinsamer Zufallsstrom ändert bei identischer deterministischer Verarbeitung diese Folgerung nicht. Verschiedene Lesestellen bräuchten eine zusätzliche Auswahlregel.

## N361 · Helfen private Zufallsdaten neben dem Rundruf?

Seien die Stammdaten bedingt auf Z unabhängig und identisch verteilt. Das Gesetz darf von Z abhängen. Die feste symmetrische Paarfunktion darf Z verwenden, ebenso je eine eigene, bedingt unabhängige, identisch verteilte Paarmünze, unabhängig von den Stammdaten bei festem Z. Dann gilt für fast jedes z dieselbe verteilungsfreie Schranke aus N318 und N336. Mitteln über z liefert bei K = 128 wiederum höchstens 0,174047 % Erfolg. Die Mischung kann unbedingte Korrelationen erzeugen, doch die Schranke bleibt bestehen. Das Argument greift weder bei einer koordinierten Zuweisung noch beim Vergleich mit dritten Teilnehmern.

## N362 · Was verraten verteilte Paare?

Wir ändern die Quelle. Jede Marke ist uniform auf K Werten, jedes Paar verschiedener Stämme hat die uniforme gemeinsame Verteilung 1/K² je geordnetem Wertepaar. Damit ist jede einzelne Kante mit Wahrscheinlichkeit 2(K−1)/K² vorhanden. Die erwartete Kantenzahl ist (K−1)²/K. Für die Zahl C der gleich markierten Paare gilt

    E[C] = binom(K,2)/K,     C ≤ binom(K,2) · 1{Misserfolg}.

Daher ist die Erfolgschance höchstens 1−1/K. Lineare Erwartungswerte legen die Vernetzung nicht fest. Dieser Schluss verwendet paarweise Unabhängigkeit der Marken, nicht Unabhängigkeit der Kanten.

## N363 · Lässt sich die obere Schranke erreichen?

Die gemeinsame Quelle verlost mit Wahrscheinlichkeit 1/K einen Rundruf mit einheitlicher uniformer Marke. Sonst vergibt sie eine gleichverteilte Permutation der K Werte ohne Zurücklegen. Für gleiche Werte a,a beträgt die Paarwahrscheinlichkeit (1/K)/K. Für a ≠ b beträgt sie (1−1/K)/(K(K−1)). Beide ergeben 1/K². Die Permutation gewinnt immer, der Rundruf nie. Somit ist 1−1/K scharf. In dieser Konstruktion konzentrieren sich sämtliche Kollisionen auf die seltenen vollständigen Gleichstände.

Gleichheit in N362 verlangt, dass jede erfolglose Belegung mit positiver Wahrscheinlichkeit alle Paare kollidieren lässt. Die uniforme Verteilung über Permutationen folgt zusätzlich bei Austauschbarkeit der Stämme. Dies beschreibt Aufwand und Struktur der Quelle, keine Ableitung aus der X6-Wirkung.

## N364 · Können dieselben Paarstatistiken immer scheitern?

Eine zweite Quelle wählt mit gleicher Wahrscheinlichkeit die ab- oder aufgerundete Hälfte von K−1 als Zahl r disjunkter Zweiergruppen. Bei ungeradem K fallen beide Wahlen zusammen. Die Zerlegung in r Paare und K−2r Einzelne ist gleichverteilt. Auf die K−r Gruppen verteilt die Quelle verschiedene Werte durch eine uniforme Injektion. Jedes Paar von Stämmen fällt mit Wahrscheinlichkeit E[r]/binom(K,2) = 1/K in dieselbe Gruppe. Die Symmetrie der Werte liefert wieder 1/K² für jedes geordnete Wertepaar. Nun ist bei jeder Belegung mindestens ein Gleichstand vorhanden. Die Erfolgschance ist null. Mischen der beiden Quellen aus N363 und N364 realisiert jeden Zwischenwert. Die Verteilung eines einzelnen Paares gibt daher keinerlei positive Untergrenze.

## N365 · Welche Lücke zeigt die vollständige Zählung?

Der Prüfer gruppiert alle Wörter nach der sortierten Liste ihrer positiven Vielfachheiten. Innerhalb einer Klasse liegen wegen der Symmetrie unter Umbenennung der Stämme und der Werte gleiche Quellwahrscheinlichkeiten vor. Die feste Abstandsregel wird erst nach der Ziehung angewendet. Sie ist unter einem willkürlichen Tausch der Zahlenwerte im Allgemeinen nicht invariant. Aus den Klassenmassen und den gezählten Klassengrössen folgen ganzzahlige Wortgewichte auf gemeinsamem Nenner. Der Prüfer kontrolliert alle Projektionen auf zwei Stellen, bei voller oder dreifacher Unabhängigkeit auf drei Stellen. Die niedrigeren Ordnungen folgen durch Summieren.

| K | Quelle | Wörter mit positiver Masse | Gleichheit der ersten drei | Erwartete Kanten | Erfolg |
|---|---|---:|---:|---:|---:|
| 5 | unabhängig | 3 125 | 1/25 | 16/5 | 24/625 |
| 5 | N363 | 125 | 1/5 | 16/5 | 4/5 |
| 5 | N364 | 900 | 0 | 16/5 | 0 |
| 6 | unabhängig | 46 656 | 1/36 | 25/6 | 5/324 |
| 6 | N363 | 726 | 1/6 | 25/6 | 5/6 |
| 6 | N364 | 18 000 | 0 | 25/6 | 0 |
| 6 | N366 | 2 820 | 1/36 | 25/6 | 4/9 |

Bereits bei K = 6 liefern die letzten vier Zeilen identische Paarverteilungen. Die unabhängige und die letzte Zeile stimmen sogar bei jedem Tripel überein. Die Unterschiede sind exakte Unterschiede zwischen den angenommenen Gesetzen. Es wurden keine Signale gemessen.

## N366 · Wie weit trägt die Kontrolle aller Tripel?

Fordere uniforme unabhängige Marken für je drei verschiedene Stämme. Sei R die Anzahl anderer Stämme mit derselben Marke wie ein fest gewählter Stamm. Dann gilt E[R] = (K−1)/K und E[R(R−1)] = (K−1)(K−2)/K². Auf den nichtnegativen ganzen Zahlen gilt

    1{Misserfolg} ≥ 1{R>0} ≥ R − R(R−1)/2.

Folglich ist P(Erfolg) ≤ 1−(K−1)(K+2)/(2K²). Für durch sechs teilbares K lässt sich der Wert erreichen. Verwende uniforme Zufallspartitionen mit lauter Zweiern mit Wahrscheinlichkeit p = 2(K−1)/K², mit lauter Dreiern mit Wahrscheinlichkeit q = (K−1)(K−2)/(2K²), sonst mit lauter Einzelnen. Vergebe wie in N364 pro Block einen eigenen Wert. R nimmt die Werte 1, 2 und 0 mit genau diesen Mischungsgewichten an. Die Momentgleichungen gelten daher mit Gleichheit.

Zur Prüfung der ganzen Tripelverteilung genügt hier die Symmetrie. Für drei feste Stämme ist die Chance derselben Marke 1/K², diejenige einer bestimmten Paarübereinstimmung unter Ausschluss des dritten Stamms 1/K−1/K². Der Rest entfällt auf drei verschiedene Werte. Innerhalb jedes Musters sind alle möglichen Wertezuteilungen gleich wahrscheinlich. Division durch K, K(K−1) bzw. K(K−1)(K−2) ergibt stets 1/K³. Bei K = 6 bestätigt der Prüfer alle 4 320 Zellen. Für andere K als Vielfache von sechs wird nur die Schranke beansprucht.

## N367 · Was ändert eine grössere Auswahl an Marken?

Getrennte Gegenrechnung für eine geänderte Regel. K Stämme erhalten unabhängige uniforme Marken aus M Werten. Bei einer Kollision bricht die Regel ab. Sonst verbinden sich im vollständig verglichenen Bestand jeweils zwei in der Sortierfolge benachbarte Werte. Jede Kante hängt nun auch von der Abwesenheit eines Zwischenwerts ab. Der Nachweis setzt Kenntnis des vollständigen Bestands voraus. Die feste Paarregel in N336 hat diesen Zugriff nicht.

Die Anzahl A(i,j) der Wörter der Länge i mit j belegten Werten erfüllt bei A(0,0) = 1 und sonstigen Randwerten null

    A(i,j) = j A(i−1,j) + (M−j+1) A(i−1,j−1).

Der letzte Buchstabe wiederholt einen belegten Wert oder belegt erstmals einen freien Wert. Die Zeilensumme muss M hoch i betragen. Die Diagonale A(K,K) muss binom(M,K) mal K! ergeben. Für K = 128 und M = 65 536 folgt durch ganzzahlige Division

    0,883288022874261 ≤ P(Erfolg) < 0,883288022874262.

Das ist eine Modellwahrscheinlichkeit mit 16 privaten Bits je Stamm und somit 2 048 unabhängigen Eingabebits. Sie ist weder eine Netzwerkmessung noch die Wahrscheinlichkeit unter den Voraussetzungen von N336. Bei K = 512 sinkt sie im gleichen 16-Bit-Modell auf rund 13,516 %.

## N368 · Woher stammt die fehlende Information?

Ein möglicher kausaler Aufbau der Quellen N363, N364 und N366 hat ein gemeinsames früheres Ereignis, das die Mischungswahl, die Gruppierung und die Wertzuweisung erzeugt. Getrennte Ausgänge müssen die richtigen Teilnachrichten an verschiedene Stämme verteilen. Für Blockgrössen mit nₛ Gruppen der Grösse s und b Gruppen insgesamt benötigt die uniforme Wahl über beschriftete Stämme und K Marken folgende Anzahl gleichwahrscheinlicher Möglichkeiten je Form

    K! / (Produkt über s von (s!)^nₛ · nₛ!)  mal  K!/(K−b)!.

Der erste Faktor zählt Partitionen, der zweite Injektionen. Im Erfolgsfall sind es K! Möglichkeiten, entsprechend log₂(K!) Bit bedingter Entropie. Hinzu kommen die Wahl der Form und die Verteilung der Nachrichten. Ein Rundruf einer vollständigen Tabelle löst das Problem nur mit schon vorhandenen verschiedenen Zugriffsschlüsseln. Die zusätzliche Korrelation steckt in der adressierten Vergabe. Die Bezeichnungen der Stämme wählt der Prüfer ausschliesslich für die Zählung.

**Entscheidung.** Gemeinsame Nachrichten mit bedingt unabhängigen Privatdaten reichen in der Klasse N361 nicht aus. Adressierte Quellen demonstrieren den Unterschied zwischen zwei und mehr beteiligten Stämmen. Eine autonome Herkunft der Adressen, der Quelle oder der gemeinsamen Zugriffsrechte ist nicht belegt. Für ihre Träger fehlen Wirkung und Rückwirkungsbilanz. Ein solches gemeinsames Ereignis kann die Vorgeschichte der disjunkten Stämme ändern. Die Gradprüfung der ursprünglichen Brücke liefert deshalb keine Lastgarantie für einen entsprechend erweiterten Kausalverband. Der physikalische Schluss wird hier abgebrochen. Es gab keine Prüfung eines Raumzeitgebiets, einer kalibrierten Zeit oder einer Dichteverfeinerung. P3 bleibt HOLD.
