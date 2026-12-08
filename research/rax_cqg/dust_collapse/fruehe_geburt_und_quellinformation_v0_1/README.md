# CST-DUST · Frühe Geburt und Information an der Präparationsquelle

**Der in PR #457 festgelegte frühe Geburtsversuch ist ausgeführt.** Eine Geburt
vor dem N23-Stamm unterscheidet die drei Anfangsideale statistisch. Ihr Record
liegt beim hier gewählten Anschluss vor allen 18 Stellplätzen. Auch die
vollständige Kenntnis des frühen Ausgangs genügt jedoch in keinem der 224
geprüften Fälle für gemeinsame, vorab bestimmte Quellen- und Haltekraftbefehle
bei unbekannter Fortsetzung N23/N25/N26.

Ein begrenzter positiver Befund ist als Leser umgesetzt: Einige intrinsische
Geburtssignaturen bestimmen den Anfangscode eindeutig; bei den übrigen enthält
sich der Leser. Im Referenzmodell sind im Mittel **19/96** der Läufe eindeutig
auswertbar. Dies identifiziert eine Präparation, keine spätere Staubgeometrie.

[Vollständiger Bericht](CST_DUST_Fruehe_Geburt_und_Quellinformation.html) ·
[Prüfplan](Pruefplan.txt) · [Ergebnisse](Pruefregister.json) ·
[Unabhängige Gegenrechnung](Gegenregister.json) ·
[Staub- und Skalarzertifikate](stationaer/STATIONARITAET_README.md) ·
[Nächster physikalischer Prüfvertrag](Anschlussvertrag.md) ·
[Offline-Prüfpaket](../packages/CST_DUST_Fruehe_Geburt_und_Quellinformation_Pruefpaket.zip)

## Ausgeführte Schritte

| Prüfung | Umfang | Ergebnis |
| --- | ---: | --- |
| Alle Geburten aus drei sechselementigen Anfangsidealen | 11 + 10 + 11 = 32 | Exakte Normierung; unabhängig als Mengen und Bitmasken gezählt |
| Früher Anschluss und späte Nullkontrolle | 32 × 3 = 96 Geometrien | Früh alle 18 Quellen erreichbar; spät keine alte Quelle erreichbar |
| Änderungen der alten freien Staubgleichungen | 32 × 34 = 1 088 | Alle Änderungen exakt null bei fester Frühpräparation |
| Skalarbefehle für bekannte Fortsetzung | 32 × 3 × 7 = 672 | Alle lösbar, jeweils für beide Empfängeranschlüsse zugleich |
| Vorab bestimmte Befehle bei unbekannter Fortsetzung | 32 × 7 = 224 | Alle ausgeschlossen, jeweils durch rationalen linken Nullzeugen |
| Bedingte Zielgewichte ab erweitertem N23-Stamm | Alle 32 Frühpräfixe | Identische Pfadprofile und Vielfachheiten; keine Code-Auswahl von N23/N25/N26 |

Die 672 bzw. 224 Skalarprobleme sind exakte lineare Rechnungen. Die Nachprüfung
baut die Geometrien neu auf, setzt die Lösungen direkt in beide
Empfängergleichungen ein und rekonstruiert die gemeinsamen linearen Systeme
unabhängig vom ursprünglichen Assembler. Für jeden Ausschluss gilt
`yᵀA = 0`, `yᵀb = 1`.

## Wie viel Information entsteht?

`k=1,2,3` bezeichnet die Wurzelvalenz; die zugehörigen Codes sind `1,2,0`.
`B` bezeichnet ausschliesslich das Ja/Nein-Ereignis, dass die Geburt genau zwei
kettenförmige Vorfahren hat. `Z=(r,m)` zählt sämtliche strikten Vorfahren und
deren maximale Elemente. Beide Beobachtungen beziehen sich auf ein im
Kontrollversuch ausgezeichnetes Ereignis; seine physische relationale
Auszeichnung ist noch nicht hergeleitet.

| Gemeinsame Wachstumsregel | Trefferwahrscheinlichkeiten für k=1,2,3 | Optimaler Erfolg nur aus B | Optimaler Erfolg aus Z | Sichere Entscheidung aus Z mit Enthaltung |
| --- | --- | ---: | ---: | ---: |
| Transitive Perkolation p=1/2 | 1/32, 1/16, 3/32 | 17/48 | 9/16 | 19/96 |
| Transitive Perkolation p=1/3 | 16/243, 32/243, 16/81 | 275/729 | 137/243 | 118/729 |
| Kopplungen tᵢ=1/(i+1) | 35/762, 35/381, 35/254 | 416/1143 | 3214/5715 | 1036/5715 |

Die Entscheidungskennzahlen verwenden ausdrücklich den Vergleichsprior
`P(k)=1/3`. Sie sind weder gemessene Häufigkeiten noch eine hergeleitete
Verteilung spontan erzeugter Präparationen. Im Referenzmodell beträgt der
optimale Erfolg aus B rund 35,42 %, aus Z 56,25 %. Die eindeutigen Fälle
machen rund 19,79 % aus; die übrigen 80,21 % erhalten `HOLD`.

| Eindeutig identifizierter Code | Exklusive Signaturen (r,m) |
| --- | --- |
| 1 | (5,3) |
| 2 | (4,1), (5,2) |
| 0 | (4,3), (5,1) |

Die Aussagen gelten innerhalb der drei deklarierten Eingabepräparationen und
bei exakter Signaturauslese. Derselbe Record an 18 Orten bleibt eine einzige
Zufallsbeobachtung. Der Zugriff auf das vollständige frühe Poset wäre eine
reichere Beobachtung und wird den beiden Decodern nicht zugestanden.

Für beliebige gemeinsame endliche nichtnegative Kopplungen mit `t₀=1` gelten
sogar die strikten Supremumsgrenzen `P_MAP(B)<4/9` und
`P_MAP(Z)<28/45`. Die Koeffizientenzertifikate stehen im Haupt- und Gegenregister.
Sie beschränken genau diese Records, nicht jede denkbare Auslese eines Posets.

## Bedeutung des Quellenausschlusses

Im stationären Kontrollvertrag darf der Befehl beliebig vom ganzen frühen
Präfix, Stellplatz und bekannten Skalarparameter abhängen. Er muss für die
drei weiterhin möglichen Fortsetzungen numerisch derselbe bleiben. Genau
dieses gemeinsame Vorabkommando scheitert in allen 224 Fällen. Ein weniger
informativer früher Record kann die leere Lösungsmenge nicht vergrössern.

Die sieben unverändert übernommenen Skalarparameter sind
`0, 1/2, 1, 33/2, 35/2, 64, 256`. Eine spätere lokale Rückkopplung ist in
diesem Vertrag nicht enthalten. Sie benötigt eine neue zulässige
Anfangswert-/Randaufgabe und kausal erreichbare Stellereignisse. Die erst nach
N23 entstehenden Staubereignisse liegen vor keinem der 18 alten Orte.

Die Frühpräparation bleibt fest vorgegeben. Erhaltene alte Residuen sind keine
neue Lösung aller frühen und späten Staubgleichungen. Ebenso ist der
verwendete symmetrische Intervall-Laplace-Operator kein retardierter Propagator.

**P3 bleibt HOLD. Acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.**

## Reproduktion

Python ab 3.10; für den stationären Teil SymPy 1.14. Geprüft mit Python 3.12.16
und SymPy 1.14.0. Das Paket ist eigenständig und benötigt während der Prüfung
keinen Netzwerkzugriff.

```sh
python3 -B alles_pruefen.py
```

Die einzelnen Prüfungen und ein Beispiel des neuen Lesers:

```sh
python3 -B pruefen.py
python3 -B unabhaengig_pruefen.py
python3 -B record_pruefen.py
python3 -B stationaer/stationaritaet_pruefen.py
python3 -B record_auslesen.py Beispiel_Record.json --ereignis 6
```

Die ursprünglichen linearen Lösungen können zusätzlich mit
`python3 -B stationaer/stationaritaet_pruefen.py --solve` wiederholt werden.
Die Standardprüfung kontrolliert bereits alle 896 Lösungs-/Unlösbarkeitszeugnisse.

## Herkunft und wissenschaftlicher Status

Ausgangspunkt ist Repository-Commit
`1428bf6467527818a65dff0b421e0d23e530137b` (PR #457).
[Herkunft der Ordnungsdaten](Herkunft.json) und
[Herkunft der stationären Daten](stationaer/Stationaritaet_Provenienz.json)
enthalten Quellpfade und SHA-256-Werte. Die sechs Ordnungsdateien sowie die
übernommenen Methoden sind identisch mit den dokumentierten Quellen.

Der Plan wurde nach ersten explorativen Gegenrechnungen und vor dem
integrierten Hauptlauf fixiert. Die Hashes sichern Dateiintegrität; sie machen
aus der Rechnung keinen empirischen Blindtest. Theorie, unabhängige Numerik
und stationäre Anschlussprüfung wurden getrennt gegengeprüft.

Die CSG-Regel stammt aus Rideout und Sorkin,
*Classical sequential growth dynamics for causal sets*, Phys. Rev. D 61,
024002 (2000), [arXiv:gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062),
[DOI:10.1103/PhysRevD.61.024002](https://doi.org/10.1103/PhysRevD.61.024002).
Die hier berichteten Informations- und Quellenbefunde sind endliche
Projektresultate unter den ausdrücklich angegebenen Bedingungen.
