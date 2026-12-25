# I1.24 · Wer könnte die Energie bei Ereignis 1 liefern?

**Ergebnis.** Im unveränderten Modell findet sich kein nachgewiesener Zufluss. Für eine konkret abgegrenzte Reparatur der Vorladung ist mehr beweisbar. Selbst wenn alle Staubkopplungen neu gewählt werden dürften, verfehlt eine rein quadratische Korrektur bei genau passenden Uhrreaktionen den geforderten Wirkungswert um 1/1 048 576. Eine Änderung der übrigen Dynamik ist damit nicht generell ausgeschlossen.

## 1. Welche Daten liegen vor?

Wir verwenden die offene Variante A von [I1.23](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e158ab0803deef7675f7e2c1969e41785b3ca79/research/rax_cqg/dust_collapse/x6_scale_i1_uebergabe_1_2_v1_0/pruefung/Uebergabe.md), Abschnitte 1, 4 und 5. Die drei Enden heissen T, U und V. In der folgenden Rechnung bezeichnet $T$ als Variable die Dauer der zweiten Strecke. Es gelten

$$
A=t_1-t_0,\quad T=t_2-t_1,\quad L=65537/65536,\quad u=w_1,\quad w=w_2,\quad R=wL-u .
$$

Am Nennpunkt sind $A=1$, $T=L$, $u=w=1/8$ und $R=1/524288$. Bei Gewichtsvariationen bleibt $L$ fest, während $R$ nach der angegebenen Formel mitvariiert. Alle Zahlen stehen in Modelleinheiten.

Der Prüfer liest die gesamte Ordnung aus dem mitgelieferten Gleichungsgenerator von I1.19 über I1.22 ein. Er behält auch die Paare mit verschwindender Kopplung. Bei der Variation werden zuerst alle Uhren und Gewichte unabhängig behandelt. Erst danach setzt er für die offenen Ausgänge 8, 9 und 10 deren gewichtete Uhren ein.

| Bei Ereignis 1 | N25 | N26 |
|---|---:|---:|
| Orte im erweiterten Modell | 27 | 28 |
| Vergleichbare strikte Paare insgesamt | 198 | 213 |
| Vorgänger | nur 0 | nur 0 |
| Unvergleichbar | 17, 20 | 17, 20 |
| Nachfolger | 23 | 24 |
| Davon mit Kopplung null | 11 | 12 |
| Davon mit Kopplung ungleich null und Zielgewicht null | 15 und 22 | 15 und 22 |
| Zahl der verbleibenden Ausgänge | 10 | 10 |
| Direkte Kinder | 2 und 22 | 2 und 22 |

Die zehn wirksamen Beiträge zur Uhrzeile haben die Koeffizienten $+1$ nach 2, $-9$ nach 3, U und V, $+16$ nach 4, 5, 6 und 16 sowie $-8$ nach 18 und 19. Die Liste ist für beide Stämme gleich. Beim Gewicht null verschwindet der Beitrag zur Uhrzeile. Die Ableitung nach dem Gewicht kann dennoch ungleich null sein. Sie bleibt in der Prüfung enthalten.

Die Wirkung enthält als einzige an 1 eingehende Paarwirkung $-uA^2/2$. Der konstante Term $-19u/2$ hat keine Uhrableitung. Die Kopplung 02 überspringt 1 und hat bei festem Koeffizienten ebenfalls keine Ableitung nach $t_1$. Die Quellterme an 15, 17, 20, 22, die Uhrbindungen an 3 und 7 und der W-Term an 3 haben keine explizite $t_1$-Abhängigkeit. Die Endbedingung an U und V bleibt unverändert. Die Last $j_1=3{,}465$ setzt die Ausgangssumme auf $3{,}590$, da der Eingang $1/8$ beträgt. Ein Randwert spezifiziert aber keine Bewegungsenergie oder Dynamik eines Gebers.

Die zehn Ausgänge sind Summanden der stationären Gleichung. Ihre späteren Lösungen sind keine an 1 eintreffenden Zustände. Selbst der schon bekannte Nennwert $wL$ beschreibt den **Bedarf** des Links 12. Eine Reduktion der Belastung eines anderen Ausgangs müsste ihrerseits die Reaktion am anderen Ende und dessen Gewicht erhalten. Einen solchen Liefermechanismus enthält die vorliegende Wirkung nicht explizit. Eine zusätzliche kausale Deutung der Randlast als Energiespeicher bedürfte einer eigenen Prüfung.

## 2. Was müsste ein Geber ausgleichen?

Verglichen werden die variablen Beiträge auf 01 und 12. Alle übrigen Beiträge sind zunächst identisch. Für die vorbereitete offene Mechanik ergibt sich im vollständigen Hubfenster von I1.23

$$
I_{alt}=-(uA^2+wT^2)/2,\qquad
I_{offen}=u(1/2-A)+w(L^2/2-LT).
$$

Die Differenz ist $[u(A-1)^2+w(T-L)^2]/2$. Daher verschwinden Nennwertdifferenz und erste Ableitungen. Die Schaltung übernimmt dabei den schon geladenen Vorrat bei 1.

Wird er zusätzlich ab 0 ruhend mitgeführt, kommt $-RA$ dazu. Eine Reparatur $K$ müsste am Nennpunkt **gleichzeitig** leisten

$$
K=R,\quad (K_{t_0},K_{t_1},K_{t_2})=(-R,R,0),\quad
(K_u,K_w)=(-1,L)
$$

und alle anderen ersten Ableitungen müssten verschwinden. Die folgenden Werte sind Differenzen gegenüber der alten Wirkung. Die Zeilen mit Korrektur schliessen die Vorladung ein.

| Variante | Wert | Uhrreaktionen 0, 1, 2 | Gewichtsantworten u, w |
|---|---:|---|---|
| Offener Eingang | 0 | 0, 0, 0 | 0, 0 |
| Vorladung | −R | R, −R, 0 | 1, −L |
| Korrektur $RA^2/2$ | −R/2 | 0, 0, 0 | 1/2, −L/2 |
| Korrektur $R(1+A^2)/2$ | 0 | 0, 0, 0 | 0, 0 |

## 3. Ausschlusssatz für quadratische Änderungen

Erlaubt sei zunächst sogar ein beliebiger Zusatz aus dem Raum der Paarwirkungen

$$
K=-\frac12\sum_{i\prec j}\delta c_{ij}\,w_j(t_j-t_i)^2 .
$$

Die Koeffizienten dürfen von Gewichten und vorbereiteten Parametern abhängen, bei der Uhrvariation aber von keiner Uhr. Alle übrigen Terme bleiben fest. Diese Klasse ist grosszügiger als das tatsächliche Verändern nur noch freier Kanten nach Einbau der Mechanik.

Skaliert man alle Uhrargumente mit demselben Faktor, skaliert K quadratisch. Ableitung bei Faktor eins ergibt $2K=\sum_i t_i K_{t_i}$. Der Zielgradient rechts liefert $R(t_1-t_0)=R$. Damit ist $K=R/2$ zwingend. Der fehlende Rest ist $-R/2$. Diese Rechnung verwendet eine Identität der Wirkungsfunktion vor dem Fixieren der Uhren. Sie setzt keine physisch realisierbare Skalierung der stationären Lösung voraus.

Sind die Koeffizienten auch gewichtsunabhängig, gilt zusätzlich $K=\sum_j w_j K_{w_j}$. Der geforderte Gewichtsgradient liefert $-u+wL=R$. Somit widersprechen sich bereits die beiden Gradientenanforderungen, selbst wenn ein konstanter Wirkungsversatz toleriert würde. Das Resultat gilt bei jedem positiven R in dieser Klasse. Für R gleich null entfällt der Widerspruch. Ein von den Gewichten unabhängiger Energievorrat wäre eine andere Variation.

Die letzte Tabellenzeile zeigt die Grenze des Satzes. Mit einem neuen statischen Anteil $R/2$ und einem quadratischen Anteil $RA^2/2$ gelingt der formale Ausgleich. Dann ist

$$
I_{offen}-RA+K-I_{alt}=w[L(A-1)^2+(T-L)^2]/2.
$$

Die zusätzliche Krümmung gegenüber dem offenen Modell in A beträgt R. Die Formel spezifiziert keine Energiebahn. Ein blosser neuer Randterm $+RA$ wäre ebenfalls nur eine algebraische Aufhebung der Vorladung.

## 4. Dynamische Folgerung und Grenzen

Für autonome mechanische Strecken mit verschwindenden kanonischen Endimpulsen oder kompensierten inneren Impulstermen gilt nach der Randvariation am Anfang $+H$, am Ende $-H$. Soll 01 unverändert reagieren, bringt die **gesamte** erste Strecke die Energie $u$. Link 12 müsste $wL$ tragen. Ein passiv durchlaufendes System ohne weitere Beiträge würde bei 1 die Differenz null statt R erzeugen. Bei 2 läge die Reaktion um R zu hoch. Das gilt unabhängig von der Richtung des Zeigers. Eine nachträgliche Umbenennung eines Anteils von $u$ in Reserve ändert die Gesamtenergie nicht.

Dies schliesst weder eine mitvariierte Stütze noch neue Wechselwirkungen, geänderte Randimpulse oder einen expliziten Austausch mit einem anderen dynamischen Sektor aus. Die hier untersuchten formalen Korrekturen sind keine neuen mechanischen Modelle. Es wird für sie keine Aussage über positive Massen oder beschränkte Kräfte beansprucht. I1.25 muss die gesamte Präparation und eine mögliche Erweiterung getrennt bilanzieren.

## 5. Reproduktion

`python3 -IBS test.py` im Ordner des Prüfers benötigt den benachbarten Ordner `../ref` des Archivs. Das Programm vergleicht 34 und 36 Gleichungen einschliesslich der Endbedingung mit dem Bestand, prüft 411 Paaridentitäten und je fünf Varianten mit 59 bzw. 61 ersten Ableitungen. Dies umfasst alle Uhren, Gewichte, vier Quellimpulse und W. Die ungeänderte Lastvorgabe fällt aus der Differenz heraus. Eine zusätzliche Gleitkommarechnung differenziert die getrennten Wirkungen in 15 Fällen. Sie kontrolliert die Vorzeichen und ersetzt keinen Beweis. Keine neue gestörte Randwertlösung und keine externe Replikation. **P3 HOLD.**
