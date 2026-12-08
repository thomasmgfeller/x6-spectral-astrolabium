# Unabhängige Archiv- und Ordnungsdomänenprüfung

## Auftrag und Quellen

Geprüft werden ausschließlich die 32 vorhandenen Archivfälle N25/N26,
light/heavy und m=20,…,27. Der Anschlussvertrag des veröffentlichten Pakets
`native_mehrgeburtskonsistenz_v0_1` legt den gehaltenen Terminalwert
`T_terminal=T7=2s`, das Terminalgewicht `W=2^(-m)` und
`s=sqrt(2/(19a))`, `a>0`, fest. Es werden keine zusätzlichen Terminalzahlen
gewählt und keine Boxmittelpunkte als Lösungen verwendet.

Die Eingabe ist der unveränderte Snapshot `Stationaritaetsdaten.json.gz`,
SHA-256 `d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
Er enthält 34 Zustände: die zwei N23-Referenzen und die 32 hier ausgewerteten
Fortsetzungen. Der aktuelle Quellenstand des Vorgängerpakets ist PR #461,
`e02a0df9b43ae70808d640923b0e4f65336d8b6c`; das Vorgängerpaket selbst wurde
mit PR #462, `30413d3801a31a9be891152e0d0930e408fb8317`, veröffentlicht.
Der ältere interne Snapshot-Commit `1428bf6467527818a65dff0b421e0d23e530137b`
bleibt separat erkennbar. Kein Herkunftsdatum wird zu einer neuen
Präregistrierung umgedeutet.

Der Prüfer importiert keine andere neue Auditimplementierung. Er verwendet
ausschließlich die Standardbibliothek, rekonstruiert sämtliche Intervalle
aus den vollständigen Ordnungsrelationen und vergleicht die neuen
Koeffizienten zusätzlich mit den archivierten Paargewichten.

## Vollständige Ordnungsdomäne

Jeder neue Zwischenort besitzt dieselben alten Vorgänger:

```text
P = {0,1,2,3,4,5,6,15,16,17,19,20,21,22}.
```

Die maximalen Elemente dieser alten Vorgängermenge sind
`{4,5,6,21}`. Unter sämtlichen alten strikten Ordnungsrelationen ist daher
`y_z>y_i` für jedes `i∈P` äquivalent zu
`y_z>max(y4,y5,y6,y21)`. Diese Reduktion gilt wegen der tatsächlich geprüften
alten Ordnung und nicht wegen der numerischen Reihenfolge der Labels.

| Geometrie | Neue innere Orte | Terminal | Zusätzliche Relationen |
| --- | --- | --- | --- |
| N25 | 23 | 24 | Jeder `i∈P` liegt vor 23 und 24; 23 liegt vor 24 |
| N26 | 23,24 | 25 | Jeder `i∈P` liegt vor 23,24,25; 23 und 24 liegen vor 25 |

In N26 besteht weder `23≺24` noch `24≺23`. Gleiche Zwischenzeiten sind deshalb
mit der strikten Uhrordnung verträglich. Die Vorgänger 0,1,2 liegen außerhalb
des Wirkungssupports K und haben in den neuen Zeilen Koeffizient null; ihre
Ordnungsbedingungen werden trotzdem mitgeprüft. Es existiert keine neue
Relation zu einem anderen alten Ort und keine Relation von einem neuen zu
einem alten Ort.

Der Prüfer kontrolliert die vollständigen alten 161 Relationen sowie alle
29 beziehungsweise 44 neuen Relationen. Insgesamt werden damit 190
Relationen je N25-Archivbox und 205 je N26-Archivbox geprüft. Der alte Block
ist in beiden Fällen ein Anfangsideal; die Einschränkungen der vollständigen
Ordnungen auf die 23 alten Ereignisse stimmen exakt überein.

## Gemeinsame Zwischenzeile und separate Terminalzeilen

Die alten Zwischenkoeffizienten c und die alten Terminalkoeffizienten d sind:

| Alter Ort i | c_i | d_i für N25 | d_i für N26 |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | −8 | 0 | 0 |
| 4 | 1 | −9 | 16 |
| 5 | 1 | −9 | 16 |
| 6 | 1 | −9 | 16 |
| 15 | −8 | 0 | 0 |
| 16 | 16 | −8 | 0 |
| 17 | 16 | −8 | 0 |
| 19 | −9 | 16 | −8 |
| 20 | 16 | −8 | 0 |
| 21 | 1 | −9 | 16 |
| 22 | −9 | 16 | −8 |

Es gilt `sum(c_i)=18`, `sum(d_i)=-28` in N25 und `sum(d_i)=48` in N26.
Jeder neue Zwischenort trägt zusätzlich mit Koeffizient 1 zur Terminalzeile
bei. Alle neuen Zeilen der beiden alten Kernvarianten stimmen an dieser
Stelle tatsächlich überein. Dies setzt die getrennten alten stationären
Probleme nicht gleich.

## Exakte bedingte Lösung in den archivierten Rohuhren

Mit `T=s*y`, `a*s²=2/19` und gehaltenem `tau_y=2` lauten die beiden
inneren Gleichungen für jeden Zwischenort x:

```text
Q(x) = 19 + sum_i c_i (x-y_i)^2
     = 18x² - 2B_y x + C_y + 19 = 0,

B_y = sum_i c_i y_i,
C_y = sum_i c_i y_i²,
w (18x-B_y) = W (tau_y-x).
```

Die zweite Gleichung enthält den Beitrag der vollständigen Terminalzeile.
Es werden keine unverbundenen Einzelgeburten anstelle des Mehrgeburtsblocks
gerechnet. In N26 gibt es zwei gleichartige Gleichungspaare mit demselben
gehaltenen Terminal und ohne direkte 23–24-Wechselwirkung.

Im offenen positiven Vertrag gilt `W>0`, `w>0` und `x<tau_y`. Also ist
`18x-B_y>0`. Für

```text
D_y = B_y² - 18(C_y+19)
```

ist deshalb ausschließlich der obere Wurzelast zulässig:

```text
r_y = (B_y + sqrt(D_y))/18,
w   = W (tau_y-r_y)/sqrt(D_y).
```

Eine zulässige Lösung existiert genau dann, wenn `D_y>0` und
`max(y4,y5,y6,y21)<r_y<tau_y` bei gültiger alter Uhrordnung. Sie ist dann
eindeutig. Bei `D_y<0` fehlt eine reelle Wurzel. Bei `D_y=0` kann die
ungeteilte Uhrgleichung wegen `W(tau_y-x)>0` nicht erfüllt sein. Der untere
Ast bei `D_y>0` besitzt den falschen Vorzeichenfaktor für ein positives
Gewicht. Der Randfall `x=tau_y` ist vom strikten Ordnungsvertrag ausgeschlossen.

Die Normierung wird nicht durch Weglassen von Skalenfaktoren vereinfacht:

```text
B_T = s B_y,  C_T = s² C_y,
D_T = B_T² - 18(C_T+2/a) = s² D_y,
r_T = s r_y.
```

Da `s>0`, stimmen die Vorzeichen- und Ordnungsbedingungen beider
Koordinatenfassungen überein. Das Gewicht ist invariant unter dieser
algebraischen Normierungsbrücke. Es wird kein a numerisch kalibriert.

## Rationale Intervalle und Quantoren

`archiv_pruefen.py` übernimmt sämtliche rationalen Endpunkte unverändert.
Summen, Produkte, Quadrate und Quotienten verwenden exakte `Fraction`-
Arithmetik. Vor jeder Division wird geprüft, dass das Nennerintervall null
nicht enthält. Für positive Radikanden werden nach außen gerundete dyadische
Schranken mit Nenner `2^100` durch ganzzahlige Quadratwurzel und exakten
Quadratvergleich konstruiert. Diese Rechengenauigkeit ist eine
Zertifikatsdarstellung, kein physischer Parameter.

Für **jede der 32 alten Uhrboxen** sind folgende Aussagen uniform bewiesen:

1. Jede alte Uhrbelegung der Box erfüllt sämtliche alten strikten Relationen.
2. Das gesamte Discriminantenintervall liegt strikt über null.
3. Der komplette eingeschlossene obere Ast liegt oberhalb sämtlicher alter
   Vorgänger und unterhalb des ursprünglichen Terminals 2.
4. Das vollständige eingeschlossene neue Gewicht ist strikt positiv.

Damit besitzt **jede alte Uhrbelegung innerhalb jeder dieser Boxen** genau
eine bedingte neue positive Lösung bei den jeweiligen ursprünglichen
Terminaldaten. Die Behauptung setzt keine alte Stationarität voraus. Eine
beliebige alte Belegung aus der Box muss die alten freien Gleichungen nicht
erfüllen. Die neuen Lösungspaare in N26 stimmen untereinander überein;
dies folgt aus der globalen Eindeutigkeit der identischen Zwischenprobleme.

Die Registerwerte liefern unter anderem folgende konservative gemeinsame
Einschließungen in Rohkoordinaten; die exakten rationalen Endpunkte stehen
vollständig in `Archivregister.json`:

| Größe über sämtliche 32 Fälle | Gemeinsame äußere Schranke |
| --- | --- |
| D_y | `339.58659 < D_y < 365.63286` |
| Neuer oberer Uhrast r_y | `1.19177898 < r_y < 1.33044136` |
| Neues Zwischengewicht | `2.83954e-10 < w < 4.18269e-8` |
| Abstand zum Terminal | `tau_y-r_y > 0.66955864` |
| Abstand zu jedem alten Vorgänger | `r_y-y_i > 1.03899628` |
| Jede ursprüngliche vollständige Archiv-Ordnungsrelation | Abstand `>0.02081256` |

`SUMMARY.json` enthält zusätzlich exakte gemeinsame Einschließungen für
`D_raw`, `r_y-L`, `tau_y-r_y`, `w/W` und `pi15/W`, sowohl über alle 32
Fälle als auch getrennt für N25/N26 und light/heavy. Neben den vollständigen
rationalen Endpunkten stehen jeweils konservative rationale äußere Schranken
mit einem Nenner, der `10^8` teilt. Diese Kurzschranken sind im Register
inklusive Einschließungen; jede Rundung wird gegen die vollständigen
Brüche geprüft. Die dort genannten Fälle kennzeichnen, welches
Intervallende die jeweilige gemeinsame Schranke bestimmt, keinen
exakten Extremalzustand der physikalischen Lösungen.

## Was der Archivvergleich zusätzlich prüft

Alle 48 neuen Uhr-/Gewichtspaare der 32 Fälle werden mit ihren ursprünglichen
Archivboxen verglichen. Die abgeleiteten Uhr- und Gewichtseinschließungen
überlappen jeweils die archivierten Koordinatenintervalle. Auch die direkt
aus den unveränderten vollständigen Archivboxen gebildeten Dichte- und
Uhrresiduenintervalle enthalten null. Die ursprünglichen neuen
Gewichtsuntergrenzen und alle vollständigen Uhrabstände bleiben strikt
positiv.

**Diese einzelnen Überlappungen sind nur notwendige Kompatibilitätsprüfungen.**
Sie beweisen weder, dass jede alte Boxbelegung in sämtliche neuen
Archivintervalle abgebildet wird, noch dass alle Koordinatenüberlappungen
gleichzeitig realisiert werden, noch die Existenz einer gemeinsamen Lösung
der alten und neuen stationären Gleichungen. Insbesondere werden die
komponentenweisen Archivboxen nicht als voneinander unabhängige exakte
stationäre Zustände interpretiert. Eine solche stärkere Aussage wird nicht
aus einem Intervallresiduum mit null darin abgeleitet.

## Vollständiger bedingter Randkovektor

Sei J die Zahl der Zwischenorte: J=1 für N25, J=2 für N26. Auf dem eindeutigen
Ast definiert das Register für jeden alten Ort k∈K

```text
pi_k = J*w*c_k*(y_k-r_y) + W*d_k*(y_k-tau_y),
p_T,k = pi_k/(19*s),
p_y,k = pi_k/19.
```

Dies ist exakt die vorgegebene Orientierung `p=-d DeltaS`. Die 352
Komponentenintervalle umfassen sämtliche elf alten Uhrkomponenten in allen
32 Fällen. Außerhalb K und in allen alten Gewichtsrichtungen ist der
Zusatzkovektor null. Die Komponenten an v3 und v15 sind in allen Fällen
strikt positiv eingeschlossen. v3 bleibt dabei ein gehaltener alter Ort;
das Register erhebt dort keine neue freie Nullgleichung.

Eine symbolische Heldatenfamilie liefert hier nur eine mathematische
bedingte Antwort. `p_T` wird nicht als gemessener physischer Impuls bezeichnet.

## Reproduktion und Abschluss

```sh
python3 -B archiv_pruefen.py
python3 -B archiv_pruefen.py --check --source ../quellen/Stationaritaetsdaten.json.gz
```

Der Standardaufruf und sein Alias `--check` rekonstruieren beide Register und
vergleichen deren Bytes mit `Archivregister.json` und `SUMMARY.json`.
`--source` kann einen expliziten Pfad zum unveränderten Snapshot angeben;
auch dann bleibt der Quellenhash verbindlich. `--write` dient ausschließlich
dem erstmaligen Aufbau der Ergebnisregister. Im integrierten Paket liegt dieser Prüfer in
`audit_archiv/` und benutzt den unveränderten Snapshot in `../quellen/`.
Die eigenständige Arbeitskopie erlaubt denselben Snapshot in `quellen/`;
in beiden Fällen ist die SHA-256-Identität zwingend.

Das Audit umfasst **32 uniforme eindeutige bedingte Zweige**, **48 neue
Uhr-/Gewichtspaare**, **352 Kovektorkomponenten**, **6 320 vollständige
Archiv-Ordnungsrelationen** und **5 152 alte Box-Ordnungsrelationen**.
Es verwendet keine Mittelwerte und keinen Parameterfit.

Eine neue gemeinsame stationäre Lösung des alten und neuen Blocks ist durch
dieses Intervallaudit **NOT_PROVED**. Physische Anfangspräparation,
Materietransfer, Masse und Arealradius bleiben offen. **P3 HOLD; acht
Pilotradien und 60 Prüfpunkte NOT_RUN.**
