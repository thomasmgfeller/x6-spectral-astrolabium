# Welche direkten Kopplungen bestimmen die stationären Felder?

## Voraussetzungen

Die Rechnung setzt die von S1 zertifizierten 22 Lösungen mit Radius $R=10^{-64}$ um die archivierten Mittelpunkte voraus. Die Messgrössen dieser inversen Rechnung sind sämtliche Zeiten und Gewichte, einschliesslich der späteren Ausgänge. Die Rechnung ist eine interne Identifikationsprüfung. Diese Felder wurden mit dem S1-Kern erzeugt. Es handelt sich um eine nachträgliche Zerlegung des vorhandenen Archivs, ohne neue Messung oder Verblindung.

Gesucht ist für jede der beiden Ordnungen separat **eine über die Präparationen konstante Matrix**. Alle direkten Links sind zunächst unbekannt. Die übrigen Paare behalten ihre S1-Schichtwerte. Auch die Stellergesetze und die Liste der freien Variationen bleiben fest. Änderungen an diesen Annahmen können den Rang ändern.

Der Aufruf von `inverse.py` erwartet die entpackten Dateien `Modell.json` aus dem Archiv der Anfangsreaktionen und `Zeugen.json` aus Autonomie 7 in dieser Reihenfolge. Das Programm prüft beide SHA-256-Werte. Die Zeilennummern im Ergebnis beginnen bei eins, je Ordnung in der Reihenfolge von `Zeugen.json`.

## Inversion

Für jedes direkte Paar sei $x_{ij}=c_{ij}-1$ und $u_{ij}=t_j-t_i$. Das lineare System $Ax=y$ besteht aus den inneren Gleichungen für die Gewichte und Zeiten. Mit dem unkorrigierten Schichtkern $b$ gilt

$$
 A_{F_k,ij}=[j=k]u_{ij}^2, \qquad
 A_{J_k,ij}=([i=k]-[j=k])w_j u_{ij},
 \qquad y_{F_k}=-F_k(b), \qquad y_{J_k}=J_k^{\rm soll}-J_k(b).
$$

Die eckige Klammer ist der Indikator. Der erste Durchgang lässt die vier Reaktionszeilen der Quellen vollständig weg. Er verwendet weder die Impulse noch ihre Parametrisierung, die Sollzeitentabelle, die Markensteifigkeit oder die sechs Korrekturen zur Gewinnung der Zahlen. Die Stellwerte $W$ und $s$ bleiben gegeben. Im zweiten Durchgang sind die vier Quellzeilen aktiv. Die symmetrische A7-Präparation liefert $p_{15}=p_{22}=0$ und $p_{17}=-p_{20}=K(t_{17}-t_{20})/2$, da die beiden Sollzeiten übereinstimmen.

Je Ordnung werden die ersten drei Fälle des Archivs verwendet, mit $10^6d=1901,2099,1941$. Die übrigen acht Fälle pro Ordnung dienen jeweils zur internen Kontrolle derselben Koeffizienten. Dabei liegen alle absoluten Zeilenreste an den Kontrollzentren unter $10^{-66}$.

## Nullraum und erreichbarer Rang

Zehn Links liefern je eine Nullspalte. An den sechs gerichteten Links mit Ziel in $Z$ verschwindet das Zielgewicht und die Variation dieses Gewichts ist gesperrt. Die übrigen vier sind $(0,1),(1,2),(8,9),(9,10)$. Beide endständigen Zeiten und das Zielgewicht fehlen als Variationsrichtungen. Die Kontrolle mit weiteren inneren stationären Lösungen unter denselben Randbedingungen kann diese vier Spalten ebenfalls nicht sichtbar machen.

In N26 kommen zwei weitere Nullrichtungen hinzu. Für die **gegebenen S1-Lösungen** sind $t_4=t_5=t_6$ und $t_{23}=t_{24}$. In jeder dieser Gruppen haben die ursprünglichen Gleichungen $F_j$ identische Vorgänger und Koeffizienten. Die betreffenden Felder liegen jeweils in demselben engen Intervall. Die Prüfroutine zeigt, dass die Ableitung dort das Vorzeichen beibehält, indem sie für $G_j=F'_j/2$ den Mittelpunktsbetrag mit $2R\sum_i|b_{ij}|$ vergleicht. Damit stimmt die zulässige Nullstelle innerhalb dieses Intervalls überein. Die einzigen Nachfolger von 23 und 24 sind in N26 das gemeinsame Ende mit identischem Linkwert. Die beiden Gleichungen $J_{23}=J_{24}=0$ mit gleichem, von null verschiedenem $G_j$ liefern $w_{23}=w_{24}$.

Für $a=4,5$ verschwinden daher die Matrixbilder von

$$
 e_{a,24}-e_{a,23}-e_{6,24}+e_{6,23}.
$$

Dabei bezeichnet $e_{ij}$ den Einheitsvektor der entsprechenden Linkspalte. Die beiden unabhängigen Nullrichtungen erlauben die Wahl eines Repräsentanten mit $x_{4,24}=x_{5,24}=0$. Alle sechs Einträge dieses Rechtecks bleiben einzeln unbestimmt. Der nachgewiesene Rang 33 in N26 bedeutet somit 29 einzeln bestimmte Links und vier weitere unabhängige Linearkombinationen. In N25 beträgt der Rang 30 bei 30 einzeln bestimmten Links. Kein unbestimmter Eintrag betrifft einen der sechs korrigierten S1-Links.

**Drei Lösungen sind für diesen vollen Rang je Ordnung minimal.** Man ändere die drei Links von 4 nach 11, 13 und 23 um freie Zahlen und die entsprechenden drei von 5 um deren Negative. Durch $t_4=t_5$ heben sich die Änderungen in allen Zielzeilen auf. Es bleibt pro Lösung höchstens eine Bedingung, denn die beiden Quellzeilen bei 4 und 5 liefern entgegengesetzte Änderungen. Mit höchstens zwei Lösungen überlebt mindestens ein von null verschiedener Vektor. Er ist auch unabhängig von den beiden N26-Nullrichtungen, weil er keine Spalte nach 24 benutzt. Für den Nachweis einzelner Korrekturen kann weniger Information ausreichen.

## Zertifikat und Zahlenwerte

Nach Entfernen der Nullspalten und der beiden genannten Koordinaten in N26 wird eine quadratische Teilmatrix ausgewählt. Die jeweiligen Zeilen stehen in `chosen_rows`. Für die ausgewählte Matrix am Zentrum $A_0$, die zentrale rechte Seite $y_0$ und eine rationale Näherungsinverse $B$ prüft das Programm mit exakten Brüchen in der Maximumsnorm und der zugehörigen Zeilensummennorm

$$
 \beta=\|B\|_\infty,\quad
 \eta=\|I-BA_0\|_\infty,\quad
 q=\eta+\beta\,10^4R <1 .
$$

Am Mittelpunkt gelten $|u|<64$, $|w|<1$. Über die ganze Box ändert sich ein Zeitquadrat um höchstens $257R$, ein Flussfaktor um höchstens $67R$. Es gibt höchstens 25 Summanden je Zeile mit $|b|\le16$. Der zusätzliche Beitrag der Steller oder Quellen ist bis $2^{22}R$ begrenzt. Daher sind $\|A-A_0\|_\infty\le10^4R$ und $\|y-y_0\|_\infty\le10^7R$. Aus $q<1$ folgt die Invertierbarkeit für die ganze Box. Zusammen mit den Nullrichtungen liefert dies den exakten Rang. Für einen rationalen Vorschlag $x_*$ folgt

$$
 \|x-x_*\|_\infty\le
 \frac{\beta}{1-q}
 \left(\|A_0x_*-y_0\|_\infty+10^7R+10^4R\|x_*\|_\infty\right).
$$

Die Vorschläge entstehen aus $By_0$ durch rationale Näherung mit Nenner bis $10^{12}$. Die Schranke für reelle Koeffizienten setzt keinen rationalen Nenner voraus. Jeder einzelne ausgegebene Bruch ist der einzige mit Nenner bis zu dieser Grenze in seinem Intervall, da zwei verschiedene solche Brüche mindestens $10^{-24}$ auseinanderliegen. Für die bereits bekannten S1-Lösungen erlaubt der Vergleich mit dem ursprünglichen, nachweislich passenden Kern und dem Nullraum die exakte Identifikation der bestimmbaren Koordinaten.

| Ordnung | Rang / Links | Radius ohne Quellreaktionen | Radius mit Quellreaktionen |
|---|---:|---:|---:|
| N25 | 30 / 40 | $1{,}571\cdot10^{-35}$ | $3{,}194\cdot10^{-50}$ |
| N26 | 33 / 45 | $1{,}571\cdot10^{-35}$ | $2{,}244\cdot10^{-50}$ |

In beiden Ordnungen und beiden Verfahren haben dieselben sechs bestimmbaren Zusätze einen von null verschiedenen Mittelpunkt. Auf $(15,16),(16,18),(17,18),(18,7)$ lautet er $-10^{-11}$, auf $(22,7)$ ist er $-89/8$ und auf $(22,21)$ ist er $19969/256$.

## Empfindlichkeit der Zuordnung 17 und 20

Für $v=e_{17,18}-e_{20,18}$ gilt ohne Quellreaktionen in allen elf Fällen je Ordnung

$$
 \|Av\|_\infty=
 |t_{20}-t_{17}|\max(2t_{18}-t_{17}-t_{20},w_{18})<1{,}456\cdot10^{-21}
$$

je einzelne Lösung und damit auch gestapelt. Jede Linksinverse der reduzierten Gesamtmatrix hat dann Norm grösser als $6{,}86\cdot10^{20}$. Mit Quellreaktionen ergibt bereits die Zeile an 17 einen Betrag über $1{,}8\cdot10^{-3}$. Das Vertauschen der beiden Kopplungswerte ändert die Gleichungsreste bei festgehaltenen Feldern daher ohne Quellzeilen um weniger als $1{,}456\cdot10^{-32}$ und mit ihnen um mehr als $1{,}8\cdot10^{-14}$. Diese Werte sind dimensionslos. Sie illustrieren, wie sehr die sichere Rekonstruktion von der verfügbaren Genauigkeit und vom Satz der geprüften Gleichungen abhängt.
