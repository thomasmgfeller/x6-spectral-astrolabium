# Autonomie 7 · Lassen sich die Gewichte bei 16 und 19 kausal bestimmen?

X6 · CST-DUST · 18. Dezember 2026 · Mathematische Prüfung im endlichen Modell · P3 bleibt HOLD

## 1. Zwei verschiedene Fragen

1. **Eindeutigkeit.** Stimmen bei gleichen Vorgängerdaten die Gewichte für alle zulässigen Lösungen überein?
2. **Auswahl.** Könnte eine Regel bei mehreren möglichen Gewichten jeweils eines wählen, mit dem sich wenigstens eine zulässige Lösung fortsetzen lässt?

Beide Fragen haben in der folgenden Informationsklasse eine negative Antwort. Für die zweite Aussage ist wesentlich, welche Präparationen die Regel abdecken soll. Sie muss bei jeder der elf Vorgaben mindestens eine vollständige zulässige Lösung ermöglichen. Ein zusätzliches Gesetz, das einen Teil dieser Vorgaben verbietet oder den Ereignissen weitere Information zuführt, wird hierdurch nicht ausgeschlossen.

## 2. Modell und zugelassene Information

Es gilt die offene Variante A aus Autonomie 5 mit den Ordnungen und den sechs Kopplungsänderungen aus Modell.json. Die genaue Definition und die Herleitung der benötigten Zeitschranken stehen in §§ 1–3 von Nachweis.md im unveränderten Originalarchiv zu #569. Alle Zahlen sind dimensionslos. Setze $s=2^{21}$, $\epsilon=10^{-11}$, $T=N-1$, $A=\{0,1,2\}$, $Z=(15,17,20,22)$ und $B=\{8,9,10,T\}$. Es gelten

$$F_j=19+\sum_{i\prec j} c_{ij}(t_j-t_i)^2,\qquad f_{ij}=c_{ij}w_j(t_j-t_i),\qquad J_i=\sum_{i\prec j}f_{ij}-\sum_{l\prec i}f_{li}.$$

Aus der Zahl r der strikten Zwischenereignisse folgt der Grundkoeffizient mit Index $\min(r,4)$ aus $(1,-9,16,-8,0)$, bei null beginnend. Die vier Korrekturen um $-\epsilon$ betreffen (15,16), (16,18), (17,18), (18,7). Die übrigen sind $-89/8$ bei (22,7) und $+19969/256$ bei (22,21).

- Strikte Ordnung der Zeiten auf jeder Relation. $t_A=(0,1,2+k/s)$, $t_i=\tau_i+(p_i+\sum_{l\in Z}p_l)/K$ auf Z. Dort gilt auch $J_i=p_i$.
- Auf Z sind die Gewichte null, sonst strikt zwischen 0 und 1. Fest sind $w_0=w_1=w_2=w_3=1/8$, $w_7=786361718748578919257229775609/(2\cdot10^{32})$ und $w_T=2^{-20}$.
- $F_j=0$ bei 4,5,6,11,12,13,14,16,18,19,21 und 23 bis T−1. $J_3=s(t_3-19/6)-(W-2048)$ und $J_7=s(t_7-7)$. Die übrigen inneren J ausser A, Z und B verschwinden. In der Hauptprüfung bleiben die drei stationären Reaktionen an A frei. An B gibt es keine F- oder J-Vorgaben.
- Die Zeittabelle hat Reihe H mit $1\le |k|\le32$ oder G mit $1\le |k|\le6$, jeweils ganzzahlig. $0\le W\le4096$, $K\ge s$, $\|p\|_\infty\le10^{-7}$. Für die neuen Gegenbeispiele genügt H mit k = 32. Es wird kein Existenzsatz für andere Zeilen beansprucht.

Beide Ordnungen haben dieselben strikten Vergangenheiten $D_{16}=\{0,1,2,15\}$ und $D_{19}=D_{16}\cup\{16\}$. Sie sind Ketten. Eine Gewichtsregel darf die induzierte Ordnung, die lokalen Kopplungen, alle Zeiten und Gewichte auf der jeweiligen Kette sowie daraus berechenbare innere Beiträge verwenden. Auch die eigene Uhrzeit, der Impuls an 15 und für den Hauptvergleich die identischen Werte von Reihe, k, W und K dürfen gegeben sein. An 19 gehört das tatsächlich bereitgestellte Gewicht an 16 zur Eingabe. Die vollständigen stationären Antworten an A sind hier keine zusätzlichen Anfangswörter.

3, 17, 20 und 22 sind zu beiden Zielereignissen unvergleichbar. Ohne vorgängige Übermittlung sind insbesondere die getrennten Impulse an 17 und 20 nicht zugänglich. Eine vorab bei 0 gespeicherte Differenz dieser Impulse wäre ein erweiterter Zustand. Alle Folgerungen zu fehlender Information beziehen sich auf die angegebene Klasse, nicht auf jede denkbare kausale Präparation.

Die einzige früher vorgegebene Markenuhr ist

$$t_{15}=3+k/s+(2p_{15}+p_{17}+p_{20}+p_{22})/K.$$

Die F-Zeilen bei 16 und 19 bestimmen nacheinander die zulässigen Zeiten aus den Vorgängern. Sie enthalten kein Gewicht. Die für Gewichte relevanten J-Zeilen enthalten ausgehende Flüsse. Aus [Vorgaengerdaten.md](Vorgaengerdaten.md) folgt sogar, dass am jeweiligen abgeschnittenen Ende die isolierte Reaktion $-w_jG_j$ strikt positiv ist. Die unveränderte Forderung $J_j=0$ am geschlossenen Ende scheitert. Dieser Umstand allein würde noch keine Unmöglichkeit anderer örtlicher Regeln belegen.

## 3. Eindeutigkeit bei genau gleicher vollständiger Vorgabe

Der erste Test hält sogar die gesamte Vorgabe $q=(g,k,W,K,p)$ und N fest. An den beiden bekannten Lösungen mit H, k = 32, W = 2048, $K=s$, $p=(0,-10^{-14},10^{-14},0)$ haben die Gleichungen E ohne festgehaltenes $J_A$ Rang 30 bzw. 32 bei 33 bzw. 35 Unbekannten. Für $(E,w_{16},w_{19},J_0)$ ergeben sich volle Ränge 33 bzw. 35.

Die unabhängige ganzzahlige Elimination und eine Kontraktionsschranke ergeben an jedem dieser Lösungspunkte einen Quader tatsächlich realisierbarer Änderungen. Es dürfen gleichzeitig

$$|\Delta w_{16}|\le2\cdot10^{-11},\quad |\Delta w_{19}|\le2\cdot10^{-11},\quad |\Delta J_0|\le1/50$$

frei gewählt werden. Die Zentren beziehen sich auf die jeweilige echte Lösung. Für den Gegenvergleich kann $J_0$ gleich bleiben. An 19 lässt sich auch $\Delta w_{16}=0$ exakt halten. Damit ist eine eindeutige Rekonstruktion beider Gewichte aus ihren jeweiligen Vorgängerdaten ausgeschlossen. Näheres in [Beweis.md](Beweis.md). Diese Mehrdeutigkeit lässt zunächst noch eine Auswahl aus den Lösungen zu.

## 4. Elf Präparationen und 22 echte Lösungen

Der interne [Prüfplan](Plan.json) wurde nach Erkundungen bei W = 2048 und $K=2^{21}$ vor der Berechnung der neuen Beispiele festgehalten. Seine SHA-256-Summe lautet 5d259cd608c68d79b14d5885bd47f7aa273998d1c07c4421a6daba694f74fdf8. Die Registrierung wurde nicht extern zeitgestempelt. Geprüft wird mathematische Konsistenz. Eine experimentelle oder externe Bestätigung steht aus.

Für alle elf neuen Präparationen haben wir $g=H,\ k=32,\ W=2049,\ K=2^{22}$ und

$$p=(0,-\epsilon d/2,+\epsilon d/2,0),\qquad d=(p_{20}-p_{17})/\epsilon.$$

Die Summe der Impulse und $p_{15}$ sind exakt null. Daher bleiben die Vorgängerdaten von 16 einschliesslich $t_{15}$ gleich. Bei vorgegebenem gleichem $w_{16}$ bleiben auch die Vorgängerdaten von 19 genau gleich. Die globalen Impulsvektoren sind verschieden.

| Prüfung | $10^6 d$ | Für den Existenznachweis verwendetes $w_{16}$ | Lösungen nachgewiesen |
|---|---|---:|---:|
| 16, Fall A | 1901 | 0,036 | je eine in N25 und N26 |
| 16, Fall B | 2099 | 0,063 | je eine in N25 und N26 |
| 19 | 1941, 1951, 1961, 1971, 1981, 1991, 2001, 2011, 2021 | jeweils 0,048 | je neun in N25 und N26 |

Die Belegungen an 16 in A und B wurden zur Konstruktion der Beispiele gewählt. Die unten stehenden Schranken für 16 benötigen diese Werte nicht. Die Vorgabe 0,048 für den zweiten Test dient der exakten Gleichheit der Eingaben von 19. Sie geht als zusätzliche Hypothese in diesen Test ein.

Für jeden Existenznachweis werden neben $w_{16}$ zwei offene Ausgangszeiten $t_9,t_{10}$ auf rationale Werte gesetzt. Das liefert ein quadratisches System U mit 30 bzw. 32 Unbekannten. Eine Lösung dieses engeren Systems löst die offene Aufgabe. Die Ausgangszeiten werden nicht als frühe Eingaben verwendet. Die allgemeine Trennung in Abschnitt 5 lässt alle offenen Ausgänge frei.

Die optionale Suche führt für vorläufige Zeiten ein lineares Problem in den Gewichten und den Produkten an den Ausgängen ein. Ein Newton-Verfahren liefert Kandidaten. Das eigentliche Zertifikat prüft am rationalen Zentrum z mit Testmatrix M und Radius $r=10^{-28}$

$$e=\|MU(z)\|_\infty,\quad \lambda=\max_i\left(\sum_j|(I-MU'(z))_{ij}|+r\sum_j |M_{ij}|H_j\right).$$

Die Hesse-Zeilensummen $H_j$ sind durch $8|c|$ je Zeitquadrat und $4|c|$ je Fluss beschränkt. Für die skalierte Differenzzeile 20 genügt 4. Es gelten $e<10^{-60}$, $\lambda<10^{-8}$ und $e+\lambda r<r$. Die Abbildung $x\mapsto x-MU(x)$ kontrahiert den Würfel in sich, und M ist invertierbar. Alle Ungleichungen bleiben strikt. Die Rechnung bestätigt bereits am Zentrum die exakte Äquivalenz der Differenzzeile. Ein zweiter Prüfer verwendet getrennte Originalzeilen an 17 und 20 und bestätigt alle 22 Lösungen auf wesentlich kleineren Quadern. Siehe [Zeugenbeweis.md](Zeugenbeweis.md). Es wird keine globale Eindeutigkeit behauptet.

## 5. Trennung über sämtliche zulässigen Lösungen

Schreibe $x=w_{16},\ y=w_{19}$. Für die Menge aller zulässigen Lösungen zu einem vorgegebenen d werden notwendige lineare Ungleichungen über x und y nachgewiesen. Die Lösungen aus Abschnitt 4 dienen ausschliesslich dem Nachweis der Nichtleere.

### 5.1 Zertifikat

Aus den Gleichungen an 17 und 20 folgt wie in #569

$$d=w_{18}(t_{18}-t_{17})-\alpha\sum_j c_{20,j}w_j,\qquad \alpha=d/K.$$

Für die hier untersuchten d gilt unmittelbar $0\le\alpha\le1/(5s)$. Für jede Ordnung und jedes der beiden W-Intervalle [2048,2049] und [0,4096] liegen vier Multiplikatorensätze vor. Die ersten beiden richten sich auf die Unter- bzw. Obergrenze von x, die anderen auf y bei gegebenem x. Die 16 Datensätze in Streifen.json haben jeweils einen Vektor Y mit $Y_A=Y_B=0$ und Zahlen a, b, m. Setze

$$D_j=\sum_{i\prec j}c_{ij}(Y_i-Y_j)(t_j-t_i)
+m\left[\mathbf1_{j=18}(t_{18}-t_{17})-\alpha c_{20,j}\right]
+a\mathbf1_{j=16}+b\mathbf1_{j=19}.$$

Eine fehlende Kopplung zählt als null. Aus der orientierten Flusssumme folgt exakt

$$a x+b y +m d=\sum_j w_j D_j-Y_3[s(t_3-19/6)-(W-2048)]-Y_7s(t_7-7)-\sum_{i\in Z}Y_ip_i.$$

Die Zeitgrenzen aus #569 werden neu berechnet. Ein getrennter Weg überprüft vier Zeitquader in 40 Teilintervallen über Vorzeichen der Zeitpolynome. Die offenen Ausgangszeiten haben nur untere Hilfswerte, 6,9966 an 8,9,10 und 6,35 an T. Alle Nachfolger eines Ausgangs sind selbst Ausgänge. Weil die Multiplikatoren dort null sind, erreichen diese Zeiten andere Spalten ausser der eigenen nur mit Koeffizient null. Alle 64 eigenen Steigungen sind positiv.

Die 248 Spalten freier positiver Gewichte sind strikt positiv. Ihr Beitrag darf für eine Untergrenze entfallen. Auf Z verschwindet das Gewicht. Die übrigen Beiträge werden mit den Quelltermen gemeinsam als affine Funktion der eingeschlossenen Variablen minimiert. Rationale Intervallrechnung und ein zweiter Weg mit ganzzahligen Skalen liefern für jede Zeile dasselbe abgerundete L und damit

$$a x+b y+m d>L.$$

Für $b=0$ ist $a=\pm1$, sonst $b=\pm1$. Auflösen ergibt je zwei äussere Grenzen für x und für y. Die Bänder enthalten alle Lösungen. Sie behaupten keine Realisierbarkeit jedes einzelnen eingeschlossenen Wertes.

### 5.2 Ereignis 16

Für das engere W-Intervall liefern die Grenzen über beide Ordnungen nach aussen gerundet

| Präparation | Notwendige Bedingung für jede Lösung |
|---|---:|
| A mit d = 0,001901 | $w_{16}<0{,}045879$ |
| B mit d = 0,002099 | $w_{16}>0{,}059621$ |

Damit beträgt der Abstand mehr als 0,013742. Jeder gemeinsame Schätzwert verfehlt wenigstens einen Fall um mehr als 0,006871. Über das volle Intervall $0\le W\le4096$ bleibt mit den ungerundeten Zertifikaten ein Abstand über 0,006349. Die Existenz wird für die geplante Wahl W = 2049 belegt.

### 5.3 Ereignis 19

Bei exakt $x=0{,}048$ und den neun mittleren Präparationen sind die 18 Bänder der beiden Ordnungen paarweise disjunkt. Für jede Präparation ist ihre zulässige Menge in der Vereinigung der zugehörigen zwei Bänder enthalten. Die zwei Bänder dürfen nicht durch das ganze Intervall zwischen ihren Extremen ersetzt werden. Die kleinste Distanz zwischen zwei Bändern ist bei $2048\le W\le2049$ grösser als $6{,}7949\cdot10^{-7}$, über das volle W-Intervall grösser als $6{,}7341\cdot10^{-7}$. Die [Tabelle](Grenzen.csv) und [Bilanz](Bilanz.json) geben die ganzzahligen Grenzen an.

Die vorab festgelegte Kontrollregel $x=0{,}048,\ y=5x/36=1/150$ scheitert bereits an 16 in A und B und an 19 in allen neun übrigen Fällen. Sie war eine Näherung aus der Erkundung ohne eigene physikalische Begründung. Der allgemeine Ausschluss ist unabhängig von der Wahl dieser Regel.

## 6. Verstärkung nach Auswertung und Informationsgrenze

Die folgenden Aussagen sind nachträgliche mathematische Folgerungen.

Für alle elf geprüften d ergibt sich $0<x<0{,}1$ aus der Modellpositivität und den oberen Schranken. Für festes x sind die y-Bänder geordnet nach zuerst N25, dann N26, innerhalb einer Ordnung nach wachsendem d. Die Differenz der unteren Grenze eines späteren und der oberen Grenze eines früheren Bandes ist affin in x. Auf $[0,0{,}1]$ genügt die Prüfung beider Endpunkte. Alle 231 Vergleiche für die 22 Bänder bestehen in beiden W-Bereichen. Über das volle W-Intervall bleibt für gemeinsames x eine Lücke von mehr als $6{,}4486\cdot10^{-7}$. Der Prüfer vergleich.py verwendet hierbei die ungerundeten rationalen Koeffizienten der gespeicherten Schranken.

Angenommen, zwei verschiedene Präparationen erhielten aus den gleichen lokalen Eingaben ein gemeinsames x und danach ein gemeinsames y. Beide müssten vollständige Lösungen mit diesem Paar besitzen. Da die y-Bänder bei diesem x disjunkt sind, ist dies unmöglich. Eine deterministische Folge örtlicher Regeln kann folglich **höchstens eine der elf Präparationen** abdecken. Selbst ein nachträglicher Wechsel der Ordnung rettet kein gemeinsames Paar.

Wenn alle elf Präparationen weiterhin zugelassen sein sollen und ein zusätzliches Anfangsregister die einzige neue Informationsquelle ist, muss es mindestens elf unterscheidbare Zustände liefern. Denn jeder Registerwert führt bei sonst gleichen lokalen Daten zu höchstens einem Paar. Bei einem binären Wort fester Länge sind mindestens vier Bit nötig. An 19 allein mit $x=0{,}048$ sind es für die neun Fälle mindestens neun Zustände und ebenfalls vier Bit. Das ist eine untere Schranke für fehlerfreie Auswahl in dieser Familie. Sie ist weder eine Entropiemessung noch eine Herleitung eines physikalischen Registers. Für eine andere Verteilung der Information zwischen den Ereignissen ist der gemeinsame Informationsgehalt entscheidend.

Unabhängige Zufallsentscheidungen, die bei allen identischen Eingaben dieselbe Verteilung der Paare erzeugen, können nicht in allen Fällen sicher richtig sein. Bei gleichgewichteter Ziehung der elf Vorgaben ist auch die mittlere Erfolgswahrscheinlichkeit höchstens $1/11$, da die elf zulässigen Paarmengen disjunkt sind. Dieselbe Schranke erhält man mit den messbaren äusseren Bändern. Vorausgesetzt sind dabei keine versteckten Korrelationen zwischen Zufallszustand und Präparation. Dies ist kein Satz über quantale Amplituden.

### Kontinuierliche Ergänzung

Für $d,e\in[0{,}001941,0{,}002021]$ mit $|d-e|\ge10^{-5}$ genügt zur Kontrolle der affinen Banddifferenzen die Auswertung der Eckpunkte des Dreiecks $d\le e-10^{-5}$ innerhalb des Quadrats. Die vertauschte Reihenfolge folgt durch Umbenennung. Für verschiedene Ordnungen genügt das ganze Quadrat. Zusätzlich wird x jeweils an beiden Endpunkten geprüft. Die Beträge der Steigungen der y-Bänder in x liegen unter 0,025. Für beliebige zwei vorhandene Lösungen der betreffenden Vorgaben folgt daher

$$|\Delta y|+0{,}025|\Delta x|>6{,}4486\cdot10^{-7},\qquad
\max(|\Delta x|,|\Delta y|)>6{,}2913\cdot10^{-7}.$$

Diese Folgerung aus folgerung.py belegt keine Existenz für jeden Zwischenwert.

## 7. Fest vorgegebene Anfangsreaktionen und physikalische Grenze

Die Hauptrechnung behandelt die drei stationären Antworten als freie Randgrössen. Die Zusatzprüfung in [Nachweis_Gewichte.md](Nachweis_Gewichte.md) hält dagegen je Ordnung das zugehörige Ankertripel fest. Bei gleichem vollständigem Impulsvektor und gleicher Steifigkeit zeigen die ganzzahligen Stellungen 2048 und 2049 einen Unterschied von mehr als $3{,}049\cdot10^{-6}$ bei 16. Nur wenn W erst an 3 frei gesetzt wird, ist dies ein Vergleich mit gleicher verfügbarer Eingabe. Für 19 wären die ungleichen Gewichte bei 16 ein unterscheidendes Merkmal. Deshalb wurden sechs weitere Paare mit exakt festem $w_{16}$ geprüft. Sie trennen die Antworten an 19 bei je unterschiedlichen, detailliert angegebenen Informationsklassen.

Bei festem vollständigem q, festem N und vollständig vorgeschriebenem $J_A$ gilt an den alten Ankern lokale Eindeutigkeit. Sie ist kein Beweis für eine selbständige kausale Berechnung. Falls sämtliche Impulse und K bereits im gemeinsamen Anfangszustand verfügbar sind, darf insbesondere d ausgewertet werden. Der Ausschluss der Auswahl für elf ununterscheidbare Vorgaben greift dann nicht. Die Nicht-Eindeutigkeit aus Abschnitt 3 bei freiem $J_A$ bleibt bestehen.

Aus globalen Stationaritätsbedingungen folgt keine physikalische Signalübertragung aus der Zukunft. Zusätzliche präparierte Freiheitsgrade, eine begründete Einschränkung der zulässigen Impulse, eine andere Randdynamik oder eine Theorie mit mehreren Fortsetzungen bleiben offene Möglichkeiten. Ein Identitätsnachweis mit der Eigenzeit des Staubs fehlt. **P3 bleibt HOLD.**

## Quellen

- [Autonomie 5, Voraussetzungen der Variante A](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/35544bd4caef1b414285a481b32e2264c08a85cc/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md)
- [Trennung der Anfangsreaktionen, Originalnachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/35544bd4caef1b414285a481b32e2264c08a85cc/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md)
- [Autonomie 6, Vorgängergewichte als offene Frage](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/35544bd4caef1b414285a481b32e2264c08a85cc/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/pruefung/Nachweis.md)
