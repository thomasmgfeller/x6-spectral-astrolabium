# Integration der reduzierten Verklebungsprüfung

## 1. Ergebnis und Beweisumfang

Die drei getrennten Audits ergeben zusammen **32 ausgeschlossene `pure_BD`-Fälle** und **32 gleichmäßig über die gehaltene Parameterbox existierende reduzierte Lösungen für `archived_pairs`**. Für neun dieser archivierten Fälle lässt sich zusätzlich die eindeutige innere Rekonstruktion auf der **gesamten aktuellen alten Archivbox** in die ursprüngliche vollständige Zertifikatsbox einschließen. Dort sind die reduzierte Lösung eindeutig und die reduzierte Jacobi-Matrix überall auf dieser alten Box regulär. Für die übrigen 23 Fälle trägt die gewählte äußere Intervallschranke diese zusätzliche Einschließung nicht; daraus folgt keine Nichteindeutigkeit.

| Alte Kernvariante | Fälle | Gesichertes Ergebnis |
|---|---:|---|
| `pure_BD` | 32 | Keine reduzierte stationäre Lösung in der jeweiligen aktuellen alten Archivbox; die freie Gewichtsgleichung bei Ort 21 ist strikt negativ. |
| `archived_pairs`, vollständige Bild-Einschließung | 9 | Für jedes gehaltene Parameter-Tupel genau eine reduzierte Lösung auf der gesamten aktuellen alten Archivbox; reduzierte Jacobi-Matrix auf dieser ganzen Box regulär. |
| `archived_pairs`, übrige Fälle | 23 | Für jedes gehaltene Parameter-Tupel reduzierte Existenz in der aktuellen alten Archivbox; Eindeutigkeit und Regularität auf dem Teilbereich mit zulässigem Lift in die ursprüngliche vollständige Box. |

Alle 64 Fallnamen, Residuenstatus, endgültigen Schlussfolgerungen, Geltungsbereiche und Beweisreferenzen stehen einzeln unter `all_64_cases` im [Integrationsregister](Integrationsregister.json). Das Residuenetikett `NOT_EXCLUDED` für `archived_pairs` bleibt erhalten. Die Existenz stammt aus dem vollständigen Zertifikatsreplay und der inneren Elimination, nicht aus einer fehlenden Null-Ausschlusskomponente.

Diese Integration verwendet die eingefrorenen Resultate von [Theorie](audit_theorie/HERLEITUNG.md), [Intervallprüfung](audit_intervalle/INTERVALLE.md) und [Herkunftsprüfung](audit_herkunft/HERKUNFT.md). Ihre eigenen zusätzlichen Rechnungen sind endliche rationale Rekonstruktionen und Einschließungsvergleiche. Sie ersetzt die drei wissenschaftlichen Prüfer nicht.

## 2. Identität, Normierung und Vollständigkeit

Die Eingabe ist der veröffentlichte Snapshot des Commits `5edbfaad828886c1a181a6f34ce89f82b4d56d83`, SHA-256 `d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`. Das Register bindet alle sieben gelesenen Eingabedateien mit relativem Pfad, Bytezahl und SHA-256 ein. Die gemeinsame Quellidentität und sämtliche 32 Fall-Hashes werden abgeglichen.

Die Normierung lautet

\[
Q=-38S=19\sum_j w_j+\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2,
\qquad T=s y,\quad s^2=\frac{2}{19a}.
\]

Der reduzierte Vektor ist der Gradient von \(Q_{\rm eff}\), seine Jacobi-Matrix deren Hesse-Matrix. Die Variablenreihenfolge wird in allen drei Registern abgeglichen:

| Variablengruppe | Orte in Reihenfolge |
|---|---|
| 15 freie alte Uhren | 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 |
| 11 freie alte Gewichte | 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21 |

Die gehaltenen Nullgewichte an 15, 17, 20 und 22 werden nicht zu freien Variablen gemacht. Ihre Uhren bleiben frei. Die ursprünglichen vollständigen Zertifikatszeilen stehen in der Reihenfolge Gewichtsgleichungen, danach Uhrflussgleichungen; diese Uhrzeilen sind die negative Hälfte der entsprechenden Gradientenkomponenten. Die dazugehörigen vollständigen Spaltenordnungen werden ausdrücklich geprüft. Die invertierbaren Zeilen- und Variablentransformationen sowie die native Rücktransformation sind im Theorieaudit bewiesen.

Aus den transitiven Quellordnungen werden die geometrischen Koeffizienten mit dem Intervallkardinalitätskern \((1,-9,16,-8)\) erneut rekonstruiert. Beide alten Koeffizientenlisten werden dreifach mit Quelle, Theorie und Intervallregister verglichen. Die sechs Änderungen von `pure_BD` zu `archived_pairs` werden exakt kontrolliert. Die alten Einschränkungen der N25-/N26-Ordnungen und der unveränderte neue Wirkungsblock stimmen überein.

| Vollständigkeitskontrolle | Anzahl |
|---|---:|
| Symbolische reduzierte Gleichungen über vier N/Kern-Familien | 104 |
| Symbolische Jacobi-Einträge über vier Familien | 2.704 |
| Rationale Gradientenintervalle über 64 Fälle | 1.664 |
| Rationale Einträge der vollständigen 26×26-Matrizen über 64 Fälle | 43.264 |
| Unabhängig rekonstruierte freie Gewicht-21-Zeilen, jeweils für beide Kerne | 32 Paare |

Bei allen symbolischen und rationalen Matrizen werden vollständige Form, Symmetrie und der verschwindende 11×11-Gewicht-Gewicht-Block geprüft. Jede angegebene Null-Ausschlusskomponente wird mit ihrem exakten Intervall und Abstand von null abgeglichen.

## 3. Unabhängiger Ausschluss des geometrischen alten Kerns

Die Integrationsprüfung importiert keinen Code des Intervallprüfers. Sie wertet unmittelbar aus den Snapshot-Uhrintervallen und den unabhängig rekonstruierten Koeffizienten aus:

\[
F_{w_{21}}=19+\sum_{i\prec21}\kappa_{i,21}(y_{21}-y_i)^2.
\]

Subtraktion, Quadrat, Multiplikation mit vorzeichenabhängigem Koeffizienten und Summation erfolgen mit exakten rationalen Intervallgrenzen. Es werden keine Eingabeintervalle durch Mittelpunkte ersetzt. Die so unabhängig gewonnenen Intervalle liegen in allen 32 Fällen innerhalb der gespeicherten, nach außen gerundeten 96-Bit-Intervalle des Intervallregisters.

Für `pure_BD` liegt jedes dieser Intervalle strikt unter null. Als gemeinsame rationale äußere Schranke gilt

\[
-\frac{83783563}{10^8}
\le F^{\rm pure}_{w_{21}}
\le-\frac{13297819}{2\cdot10^7}<0,
\]

also das exakte Dezimalintervall \([-0{,}83783563,-0{,}66489095]\). Der gemeinsame strikte Abstand von null beträgt mindestens \(0{,}66489095\).

Die erneut geprüften Koeffizientendifferenzen liefern außerdem die Identität

\[
F^{\rm pure}_{w_{21}}-F^{\rm archived}_{w_{21}}
=-100(y_{21}-y_{22})^2.
\]

Da \(22\prec21\), können dieselben zulässigen alten Uhren nicht beide Gewicht-21-Gleichungen erfüllen. Der Boxausschluss selbst beruht jedoch auf den oben berechneten Intervallen. Er erfasst die vorliegenden alten Archivboxen; er schließt andere `pure_BD`-Lösungen außerhalb dieser Boxen nicht aus. Die ursprünglichen `archived_pairs`-Zertifikate werden nicht auf den geänderten geometrischen Kern übertragen.

## 4. Übertragung des vollständigen Zertifikats

Für jeden Archivfall bezeichnet \(X=X_{\rm old}\times X_{\rm new}\) die ursprüngliche vollständige freie Box und \(P\) die gesamte gehaltene Parameterbox. Die Herkunftsprüfung hat alle 32 ursprünglichen vollständigen Zertifikate erneut mit exakten Brüchen geprüft. Die Integration kontrolliert ihre positiven Radien, Masken, Zeilenordnungen, Fallidentitäten, Quellen und zeilenweisen Schranken; sie wiederholt die aufwendige vollständige Intervallmultiplikation nicht.

Mit \(D_\rho=\operatorname{diag}(\rho_i)\), dem rationalen Vorkonditionierer \(R\) und der ursprünglichen vollständigen Residuen-Jacobi-Matrix gilt die **gewichtete** Normschranke

\[
\left\|D_\rho^{-1}(I-RJ_{\rm source,full}(X,P))D_\rho\right\|_\infty
\le q<1.
\]

Zusätzlich ist die normalisierte Bildschranke \(b<1\). Die zeilenweisen Bildschranken enthalten sowohl den Kontraktionsterm als auch den mit dem Zeilenradius normierten Zentrumsterm \(RF(z_0,P)\). Über alle 32 Fälle gelten

\[
q\le\frac{7420014988593859}{10^{18}}<1,
\qquad
b\le\frac{22910144994951631}{5\cdot10^{17}}<1.
\]

Die Zentren dienen zur Beschreibung der freien Zertifikatsboxen. Die gehaltenen Parameter bleiben während der vollständigen Residuen- und Jacobi-Auswertung ganze Intervalle. Für jedes feste \(p\in P\) folgt daher genau eine vollständige stationäre Lösung in \(X\). Die gewichtete Normschranke impliziert außerdem die Invertierbarkeit der vollständigen Jacobi-Matrix auf ganz \(X\times P\). Die Integration legt die individuellen Schranken aller 32 Zertifikate unter `full_certificate_bounds` offen.

Die ursprünglichen Quellen verteilen sich auf 8 native, 8 erste Transfer-, 7 weitere Transfer- und 9 Grenzfälle. `N26_heavy_25` gehört durch seine dokumentierte Überschreibung zur letzten Gruppe. Für diese neun Grenzfälle wurden im Herkunftsaudit die fünf bereits archivierten, nach außen gerundeten Bildschnitte samt Erhalt aller Nullstellen erneut geprüft. Die Integrationsprüfung kontrolliert die geschachtelten Radien und die exakte Übereinstimmung der aktuellen Quellboxen mit den letzten Radien. Sie führt keine neuen Bildschnitte aus.

## 5. Neun Einschließungen auf der ganzen aktuellen alten Box

Sei \(A_{\rm old}\) die aktuelle alte freie Archivbox. Der Intervallaudit schließt den eindeutigen zulässigen inneren Zweig \(u^*(z,p)\) gleichmäßig für \((z,p)\in A_{\rm old}\times P\) ein. Dabei werden alle alten Uhr- und Gewichtsintervalle sowie die gehaltenen Parameterintervalle beibehalten.

Die Integration rekonstruiert jede ursprüngliche neue Uhr- und Gewichtsbox unabhängig als gespeichertes Zentrum plus/minus ursprünglicher Radius. Anschließend prüft sie:

| Vergleich | Anzahl |
|---|---:|
| Aktuelle alte freie Koordinaten in ursprünglicher voller Box | 832 = 32×26 |
| Identitäten der gehaltenen alten Koordinaten | 640 = 32×20 |
| Neue Uhr-/Gewichtsabbilder in ursprünglichen neuen Boxen | 96 |

Für genau folgende Fälle liegen alle neuen Komponenten der gleichmäßigen Zweigeinschließung in \(X_{\rm new}\):

| Familie | Exponenten \(m\) mit voller Bild-Einschließung |
|---|---|
| N25 heavy | 26, 27 |
| N25 light | 26, 27 |
| N26 heavy | 25, 26, 27 |
| N26 light | 26, 27 |

Für diese neun Fälle gilt für jedes \(p\in P\): Jede reduzierte Nullstelle in \(A_{\rm old}\) hebt sich mittels \(u^*\) zu einer vollständigen Nullstelle in \(X\). Die vollständige Eindeutigkeit begrenzt ihre Anzahl auf eins; der nachgeprüfte historische Nullstellenerhalt liefert Existenz in \(A_{\rm old}\). Damit existiert dort genau eine reduzierte Nullstelle.

Das Theorieaudit identifiziert die reduzierte Jacobi-Matrix mit dem tatsächlichen Schur-Komplement des vollständigen Systems. Der innere Zweiblock hat Determinante \(-4D\), bei N26 die direkte Summe mit Determinante \(16D^2\); \(D>0\) gilt auf allen geprüften alten Boxen. Zusammen mit der vollständigen Jacobi-Invertierbarkeit und den invertierbaren Normierungs- und Ordnungswechseln folgt die Regularität der reduzierten Jacobi-Matrix auf ganz \(A_{\rm old}\times P\) in den neun Fällen.

Für alle 32 Fälle gilt dieser Regularitäts- und Eindeutigkeitsschluss zumindest auf

\[
U_{\rm red}(p)=\{z\in A_{\rm old}:u^*(z,p)\in X_{\rm new}\},
\]

insbesondere an den zertifizierten reduzierten Lösungen. Die 23 übrigen Einschließungszeilen heißen `NOT_CERTIFIED_BY_THIS_ENCLOSURE`. Ein äußeres Intervall kann über \(X_{\rm new}\) hinausragen, obwohl das wahre Bild darin liegt; die fehlende Einschließung behauptet deshalb weder einen tatsächlichen Bildaustritt noch Nichteindeutigkeit. Sämtliche 32 komponentenweisen Vergleichszeilen sind unter `inner_image_comparisons` enthalten.

## 6. Gemeinsame gehaltene Randdaten und offene physikalische Aussagen

Innerhalb jeder Präparation stimmen die 20 gehaltenen alten Koordinaten in allen 16 N25-/N26-Fällen und Exponenten exakt überein. Heavy besitzt neun, light sieben nichtentartete gehaltene Parameterintervalle. Die beiden terminalen Daten sind pro Fall exakt \(\tau=2\) und \(W=2^{-m}\). Für einen gemeinsamen alten Parameterpunkt \(p\) existieren somit die jeweiligen freien Lösungen aller 16 Fälle derselben Präparation. Das setzt die vollständigen alten freien Lösungen dieser Fälle nicht gleich.

Der gehaltene Uhrkragen besteht aus \(\{0,1,2,3,7,8,9,10\}\). Er ist kein Anfangsideal: Die später gehaltenen Orte 7, 8, 9 und 10 haben freie Vorgänger, beispielsweise Ort 4. Nur \(\{0,1,2,3\}\) bildet hier ein Anfangsideal. Der bewiesene gemeinsame Parameterkragen beschreibt ein stationäres Randproblem. Eine physikalische kausale Anfangspräparation, ein physikalischer Randimpuls oder Materialtransfer werden daraus nicht abgeleitet.

`P3=HOLD`, `pilot_radii=8 NOT_RUN` und `P3_checkpoints=60 NOT_RUN` bleiben unverändert. Es gibt keinen neuen Wurzelsucher, keine neue Intervallunterteilung und keine zusätzliche physikalische Parameterwahl.

## 7. Reproduktion und Schreibverhalten

Im Studienverzeichnis genügt Python mit Standardbibliothek:

```bash
python3 -B integration_pruefen.py --check
```

Ohne Argumente gilt ebenfalls der lesende Prüfmodus. Er rekonstruiert das vollständige Register deterministisch, vergleicht es bytegenau und verändert keine Ausgabedatei. Optimierte Python-Aufrufe mit deaktivierten Assertions werden abgewiesen; alle eigentlichen Sicherheitsprüfungen sind zudem explizite Fehlerprüfungen.

Zur erstmaligen Erzeugung oder ausdrücklich gewünschten Neuschreibung dient:

```bash
python3 -B integration_pruefen.py --write
```

`--study-root PFAD` wählt ein anderes Verzeichnis für die sieben Eingaben. Die Ausgabe `Integrationsregister.json` bleibt neben dem ausgeführten Skript. Das Integrationsergebnis setzt die separaten erfolgreichen Theorie-, Intervall- und Herkunftsprüfungen voraus; deren Prüfer werden hier weder importiert noch erneut ausgeführt. Im Register sind ausschließlich relative Studienpfade gespeichert, sodass die Ausgabe beim Kopieren der vollständigen Studie unverändert reproduzierbar bleibt.
