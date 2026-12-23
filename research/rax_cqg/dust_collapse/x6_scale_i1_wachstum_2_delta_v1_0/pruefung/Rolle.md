# I1.18 · Die Einzelrolle vor der Geburt festlegen

**Ereignis 2 kann eine Einzelrolle und zwei gleichartige Paarrollen erzeugen.** Die Rollen gelangen über 3 an die drei neuen Ereignisse. Ihre Zuteilung steuert anschliessend die Elternwahl. Erst in der üblichen Benennung heisst der Träger der Einzelrolle 6. Kein bei 2 bekannter gemeinsamer Zahlenwert wählt aus drei schon benannten, sonst gleichen Plätzen einen bestimmten aus.

Die Konstruktion setzt eine neue Wachstumsregel voraus. Sie präzisiert den Vorschlag aus [I1.6, Abschnitt 6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) und verlegt die gemeinsame Festlegung von 3 nach 2. Die übrigen Stammaufgaben bleiben vorgegeben. Die [Schranke aus I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Symmetrie.md) gilt weiter.

## 1. Was aus den frühen Daten folgt

Sei $C$ die Menge der drei Plätze. Jede Permutation von $C$ fixiert die vier Vorgänger einzeln. Alle drei Plätze haben denselben direkten Vorgänger 3, dieselben Eingangskopplungen und dieselbe Uhr. Die Präparation $h$ bei 2 kann etwa Modus, $D,a,s,W$ und weitere gemeinsame Zahlen enthalten. Für jede Permutation $\pi$ gilt $\pi h=h$.

Ein deterministischer kovarianter Wähler $u(h)\in C$ müsste deshalb

$$
u(h)=u(\pi h)=\pi u(h)
$$

für jede Permutation erfüllen. Die Vertauschung des gewählten Platzes mit einem anderen widerspricht dem. Das gilt bei **jedem festen** $s$, für jede Rechengenauigkeit und auch für einen allen gemeinsamen Zufallswert, der bei Umbenennung fest bleibt und bei jeder Realisierung einen kovarianten Wähler ergeben soll. Eine Nummerierung nach Geburtsrang fügt eine Reihenfolge hinzu, die in der kausalen Ordnung fehlt.

Umgekehrt reicht ein zusätzliches Merkmal, dessen erhaltende Permutationen einen Platz fixieren. Man wählt diesen Platz und transportiert die Wahl unter Umbenennung. Das ist wohldefiniert, weil zwei Umbenennungen zwischen denselben Eingaben sich um eine erhaltende Permutation unterscheiden. Gibt es mehrere Eingabeklassen, wählt man einen solchen Vertreter pro Klasse. Die kleinste Verfeinerung der drei gleichen Plätze besteht somit aus einer Einzelklasse und einem Paar gleichartiger Plätze. Der Tausch der beiden Paarplätze bleibt erlaubt. Zur Angabe der Einzelstelle bei drei vorab adressierbaren Plätzen genügen drei unterscheidbare Muster, entsprechend zwei Bit bei fester binärer Länge. Ein an alle gleich gesendetes Bit liefert diese Verfeinerung nicht.

## 2. Eine Regel mit zwei Darstellungen

**Ohne vorbestehende Adressen.** Bei 2 entsteht die ungeordnete Multimenge $\{E,P,P\}$. Die beiden P stehen für gleichartige, getrennt einlösbare Geburten. 3 übernimmt die drei Aufträge. Jedes entstehende Geschwister trägt seinen Typ ab Geburt. Bis auf Umbenennung ist genau ein markiertes Dreiergebilde festgelegt. Die Vorschrift braucht weder Zufallszahl noch einen einstellbaren Parameter. Sie setzt die Vielfachheiten und die Bedeutung der Typen voraus. Ohne diese Setzung wären auch drei gleiche Typen mit der frühen Symmetrie verträglich.

**Mit vorab adressierbaren Plätzen.** 2 legt gemeinsam vor der Geburt genau ein Muster fest. Für $u\in C$ sei $r_u(u)=E$ und $r_u(i)=P$ für $i\ne u$. Die einzige unter allen Umbenennungen in der Verteilung kovariante Vorschrift mit genau einem E ist

$$
\Pr(r=r_u\mid h)=\tfrac13\qquad(u\in C).
$$

Denn $\pi r_u=r_{\pi u}$ und jede Stelle lässt sich in jede andere überführen. Die drei Wahrscheinlichkeiten sind daher gleich und summieren sich zu eins. Der gemeinsame Zufallsentscheid ist hier eine zusätzliche Ressource. Er hat bedingt auf $h$ die Entropie $\log_2 3$ Bit. Er wird einmal getroffen und zusammen mit seiner Zuordnung über 3 weitergegeben. Wenn die Adressen erst bei 3 entstehen, kann 2 schon die ungeordnete Vorgabe liefern. Das Anbinden an externe Adressen erfolgt dann erst bei deren Bereitstellung.

Die Indikatoren $X_i$ der Einzelrolle erfüllen $\mathbb E(X_i\mid h)=1/3$ und $\operatorname{Cov}(X_i,X_j\mid h)=-1/9$ für $i\ne j$, da niemals zwei Stellen zugleich E tragen. Bei drei unabhängigen Ziehungen mit gleichem Einzelanteil $p$ beträgt die Wahrscheinlichkeit für genau eine Einzelrolle $3p(1-p)^2\le 4/9$. Das Maximum liegt bei $p=1/3$. Die koordinierte Zuteilung macht den Erfolg sicher. Eine von der Ziehung unabhängige, später extern vorgegebene Einzelstelle würde sie nur mit Wahrscheinlichkeit $1/3$ treffen.

## 3. Wie die Anschlüsse entstehen

Die Typen dienen als Nachrichten an die nachfolgenden Aufgaben. Jeder Auftrag wird genau einmal ausgeführt, sobald seine Eltern vorliegen oder zu einem späteren zulässigen Schritt. Für die Wahl der Eltern genügen eingetroffene Nachrichten.

| Aufgabe | Nötige Eltern |
|---|---|
| Drei Geschwister | jeweils 3 mit eigenem Auftrag |
| 11 | beide P |
| 12 | E und 11 |
| 13 | beide P und E |
| Gemeinsame Kinder ab 23 | beide P, E und 21, wobei 21 die Anzahl $(3+s)/2$ anfordert |

11 darf bereits vor E entstehen. Zwei eingetroffene P genügen. Kein Schritt muss das Ausbleiben einer Meldung feststellen. Für den Vergleich mit der festen Referenz aktiviert die [Paarregel aus I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.py) anschliessend aus positiven Meldungen zwei getrennte Endereignisse mit derselben Elternmenge. Die Erzeugung der Einzelrolle benutzt weder die Paarregel noch die entstehenden Enddaten.

Jede Umbenennung transportiert die Typen und folglich alle genannten Elternmengen. Die übrigen Aufgaben bleiben fest. Die Paarregel vergleicht Vorgängermengen, Mehrfachheiten und die Schaltermarke, die unter diesem Transport erhalten bleiben. Somit induziert jede Umbenennung einen Isomorphismus der entstehenden Ordnungen. Insbesondere führt jede der drei Zuteilungen durch Benennen von E als 6 und der beiden P als 4 und 5 zur Referenz. Genau zwei der sechs Geschwisterpermutationen erhalten eine bestimmte Zuteilung. Auch die Kopplungen werden transportiert, da die Zahlen der Zwischenereignisse gleich bleiben und die Sonderkanten keine der drei Stellen verwenden.

Bei fester Zuteilung haben alle möglichen Geburten dieselben direkten Eltern, sobald sie aktiviert werden. Für die beiden Enden prüft das Programm die Eindeutigkeit der gemeldeten Eltern in allen erreichbaren Zuständen. Zwei gleichzeitig mögliche Schritte können einander weder sperren noch die benötigten Eltern verändern. Nach beiden Schritten liegen dieselben Meldungen vor, unabhängig von ihrer Reihenfolge. Durch Vertauschung benachbarter unvergleichbarer Schritte lässt sich jede lineare Erweiterung in jede andere überführen. Dazu zieht man jeweils das nächste gewünschte Element an den Anfang der verbleibenden Folge. Alle dabei überholten Elemente sind mit ihm unvergleichbar. Damit sind Endzustand und Zuordnung von der Reihenfolge unabhängig.

## 4. Vollständige Zählung

[rolle.py](rolle.py) behandelt alle drei Muster mit exakten Brüchen und testet alle sechs Umbenennungen für beide Schalterwerte. Der Lauf baut ausgehend von der leeren Menge alle erreichbaren Ordnungsideale auf. Ein Ideal enthält mit jedem Ereignis alle seine Vorgänger. Bei jedem Übergang werden die direkten Eltern, die gesamte strikte Vergangenheit und die versandte Meldung mit allen anderen Vorkommen desselben Ereignisses verglichen. Ein Rückvergleich prüft auch, dass bei jedem Ideal genau die nach der erzeugten Ordnung zulässigen Schritte angeboten wurden. Erst zur Kontrolle der Kopplungen wird die [I1.15-Referenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/auswahl.py) mit der verdoppelten Endspalte aus [I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/sieben.py) herangezogen.

Die Tabelle zählt **pro fester Zuteilung** die linearen Erweiterungen mit unterscheidbaren Ereignisnamen. Die Zweigbezeichnungen N25 und N26 bleiben beim Aufteilen des ursprünglichen Endes in zwei Ereignisse erhalten.

| Zweig | Ideale | Schritte | Folgen | E zuerst | E an zweiter Stelle | E zuletzt | 11 vor E |
|---|---:|---:|---:|---:|---:|---:|---:|
| N25 | 506 | 1 563 | 11 713 528 128 | 3 223 243 584 | 3 223 243 584 | 5 267 040 960 | 2 043 797 376 |
| N26 | 518 | 1 591 | 55 299 285 696 | 15 270 482 400 | 15 270 482 400 | 24 758 320 896 | 9 487 838 496 |

Die Ränge beziehen sich auf die drei Geschwister. Die Zahl der Wege zu einem Ideal ergibt sich durch Addition über seine unmittelbaren Vorgänger. Rückwärts erhält man analog die Zahl der möglichen Fortsetzungen. Für eine Kante, auf der E geboren wird, ist das Produkt aus der Zahl der Wege bis vor die Kante und der Fortsetzungen nach ihr die Anzahl vollständiger Folgen über diese Kante. Jede vollständige Folge enthält genau eine solche Kante.

**Warum kommt E an letzter Stelle häufiger vor?** Falls 11 erst nach allen Geschwistern entsteht, dürfen deren drei Namen in den drei Geburtspositionen beliebig permutiert werden. Alle sechs Möglichkeiten bleiben zulässig. Falls 11 vorher entsteht, sind beide P schon da und E kommt zwingend zuletzt. Genau die letzte Tabellenspalte erklärt deshalb den Überschuss beim dritten Rang. Selbst eine Gleichverteilung über alle zulässigen linearen Erweiterungen ergäbe keine Gleichverteilung des Ranges. Die gleichverteilte Wahl der Adresse bei 2 und der beobachtete Geburtsrang sind verschiedene Grössen.

## 5. Reichweite

Liegen die zwei Beträge $x,y$ bereits vor, darf jedes P den Wert $x$ und E den Wert $y$ übernehmen. Das ist eine kovariante Zuteilung und legt die Anschlüsse selbst im Sonderfall $x=y$ eindeutig bis auf Umbenennung fest. Die Regel liefert keine Gleichung für die Beträge. Insbesondere bleiben die [beiden Fortsetzungen aus I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Paar.md) bei freier Endwahl auch mit gleichen Rollen verschieden. Der Nachweis betrifft die Erzeugung der Rollen unter der angenommenen Wachstumsregel. Ihre physikalische Begründung bleibt offen.

Nachrechnung im entpackten Hauptverzeichnis mit Python 3.12 und Standardbibliothek

~~~sh
python3 -IBS rolle.py
~~~
