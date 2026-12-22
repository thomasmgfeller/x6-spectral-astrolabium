# I1.11 · Was das Integrieren über zwei Enduhren bewirkt

**Ergebnis.** In zwei stationären N26-Familien mit demselben vollständigen Eingang liefern Vertauschungssymmetrie und eine gemeinsame Normierung keine Erhaltungsgarantie für die frühen Antworten. Eine bedingte Normierung nach Wahl eines bereits feststehenden Zweigs hat eine andere Bedeutung.

## 1. Die freie Zeitdifferenz in S1

Für die [dimensionslose S1-Arbeitswirkung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) betrachten wir den Staubsektor ohne zusätzlichen äusseren Term. Ausgangspunkt ist eine Lösung mit Endgewicht $w_*=2^{-20}$, Uhr $T$ und Vergangenheit $P$. Zwei unvergleichbare Kopien haben dieselbe Vergangenheit, je halbes Gewicht und Uhren $T\pm u$. Die strikte Ordnung verlangt

$$|u|<a_P=T-\max_{i\in P}t_i.$$

Die beiden Beiträge zu jeder alten Reaktion addieren sich für alle u zum ursprünglichen. Alle Kopplungen innerhalb des Stamms bleiben erhalten. Die Enduhren sind offene Randdaten. Damit ist die ganze Familie stationär für die vorgeschriebenen inneren Variationen.

Setze $C_P=\sum_{i\in P}c_{iT}$. Keine Sonderkopplung betrifft das Ende. Der Geometrieterm wächst um $g_D(1-C_P)$. Beim Mitteln der zwei Endquadrate verschwindet der lineare Term in u. Somit gilt exakt

$$
\mathcal I_2(u)-\mathcal I_1=g_D(1-C_P)-\tfrac12 w_*C_P u^2.
$$

| Stamm und direkte Eltern je Ende | $C_P$ | $1-C_P$ | Halbbreite $a_P$ |
|---|---:|---:|---|
| N25 mit 23 | −27 | 28 | $(4{,}402,\ 4{,}497)$ |
| N26 Paarregel mit 11, 13, 23, 24 | −4 | 5 | $(1{,}947,\ 2{,}001)$ |
| N26 Grundform mit 23, 24 | 50 | −49 | $(1{,}947,\ 2{,}001)$ |

Bei $g_D>0$ ist der Wirkungsunterschied in keiner Zeile null. Eine zusätzliche Forderung nach positivem zweiten Differential im relativen Modus würde die N26-Grundform in diesem Vergleich ausschliessen. Aus S1 folgt keine solche Stabilitätsregel für eine offene Uhr. Die zulässigen Intervalle sind beschränkt. Ein Divergenztest durch Integration über die ganze reelle Gerade würde die Zeitordnung verletzen.

## 2. Ein normiertes Gegenensemble

Halte $q=(m,D,a,s,W)$ mit $s=+1$ fest. In der Einzelaufgabe gilt die I1.6-Paarregel. Für die Doppelaufgabe verwenden wir als konkretes Beispiel die beiden N26-Familien der Tabelle. Ihre Bezeichnungen seien P für Paarregel und B für Grundform. Beide existieren in allen drei Modi. [I1.10, Abschnitt 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/kausal.md) trennt die frühen Werte der beiden Familien strikt bei gleichem q. Die Identitäten für die Antworten übertragen die Trennung auf $R_3,R_{19}$.

**Gleiches Mass pro Zeiteinheit.** Gib beiden Familien das Mass $\mathrm du$ und normiere einmal über ihre Vereinigung. Dies bleibt unter $u\mapsto-u$ und Umbenennung der Ereignisse invariant. Dasselbe Ergebnis erhält man bei getrennter Betragsbildung einer reinen Wirkungsphase je unterscheidbarer Geschichte. Eine kohärente Summe von Amplituden wäre ein anderes Modell. Für die Wahrscheinlichkeit der abweichenden Grundform folgt

$$
\Pr(B)-\tfrac12
=\frac{a_B-a_P}{2(a_B+a_P)}
\ \in\ (8{,}36,\ 8{,}91)\cdot10^{-10}.
$$

Die Gesamtwahrscheinlichkeit einer falschen Endordnung liegt also knapp **über der Hälfte**. Bei einer gesonderten Gleichverteilung der Zweige wäre sie genau eine Hälfte. Der Unterschied entsteht durch die Länge der zulässigen Intervalle. Der Prüfer schliesst $a_B-a_P$ zwischen $6{,}69$ und $6{,}94$ in Einheiten von $10^{-9}$ ein. Dazu subtrahiert er die Polynome von $T-t_j$ bei gleichen Eingaben für $j=23,24$ vor der Betragsbildung und addiert die jeweiligen Fehler aus der vollständigen Fixpunktrechnung. Die Differenz der Minima liegt zwischen den kleinsten und grössten Differenzen bei gleichem j.

**Wirkungsgewicht als zusätzliche Hypothese.** Wähle beispielhaft $g_D=1/54$, Modus L, $a=0$, $W=2049$. Der geometrische Unterschied P minus B beträgt $108g_D=2$. Der Prüfer setzt die stationären Uhren und Gewichte in alle Staubspalten einschliesslich der offenen sowie in die beiden Stellerterme ein. Der gemeinsame Quellterm fällt weg. Der zusätzliche Term aus den relativen Zeiten liegt für alle zulässigen Paare zwischen null und $0{,}000104$. Damit gilt unabhängig von beiden relativen Zeiten

| $D$ | $\mathcal I_P-\mathcal I_B$ | $\Pr(B)$ bei einmaliger Normierung von $\exp(-\mathcal I)\,\mathrm du$ |
|---|---:|---:|
| $1938{,}81$ | $>0{,}132$ | $>0{,}530$ |
| $1948{,}07$ | $<-0{,}054$ | $<0{,}487$ |

Die Wahrscheinlichkeitsschranken folgen durch Vergleich der Integranden, Multiplikation mit dem Längenverhältnis und $\exp(x)>1+x$ für $x>0$. Die Rangfolge der Wirkungen kehrt sich um. S1 schreibt weder den hier verwendeten Geometriefaktor noch eine Wahrscheinlichkeitsdeutung dieser Exponentialfunktion vor.

## 3. Bedingte Fortsetzung und Auswahl

Eine lokale Vorschrift für einen **bereits gewählten** Einzelabschluss ist möglich. Ziehe $v$ gleichverteilt auf $(-1,1)$ und setze $u=a_P v$. Dies erfordert nur die Enduhr und die grösste Vorgängerzeit. Die Dichte $\mathrm du/(2a_P)$ ist für jeden solchen Abschluss normiert. Das Kopieren der Vergangenheit ist dabei Teil der Vorschrift. Der Mechanismus funktioniert ebenso für die Grundform und trifft daher keine Entscheidung zwischen den beiden Einzelregeln.

Allgemein sei $\mu$ ein gemeinsames frühes Gesetz und $Z_e(x)$ die endliche positive Gesamtmasse der Fortsetzungen bei Einstellung e. Einmaliges Normieren des gemeinsamen Produkts ergibt für den frühen Zustand das Mass $Z_e(x)\mu(\mathrm dx)/\int Z_e\,\mathrm d\mu$. Es stimmt genau bei fast sicher konstantem $Z_e$ mit $\mu$ überein. Für ausgewählte Aufzeichnungen reicht die Konstanz der bedingten Erwartung von $Z_e$ bei gegebener Aufzeichnung. Eine Punktmasse kann durch blosse Umgewichtung ihres Trägers keine neue frühe Antwort gewinnen.

Das Gegenensemble in Abschnitt 2 setzt direkt auf vollständigen stationären Lösungen an. Es ist kein gemeinsames frühes Vorwärtsgesetz und daher kein Gegenbeispiel zum bedingten Satz von I1.10. Es zeigt, welche Folgerung aus Stationarität, Symmetrie und globaler Normierung allein ausbleibt. Die Wahl des Ensembles bleibt eine physikalische Zusatzannahme.

## Prüfung

Im Ordner dieses Dokuments führt **python3 -IBS endmass.py** die Rechnung mit der Python-Standardbibliothek und der unveränderten I1.10-Referenz in **../ref** aus. Die angezeigten Näherungen dienen der Orientierung. Alle Entscheidungen verwenden rationale Schranken. In der Prüfausgabe bezeichnet G die Grundform und u in der Zeile zum Modus L den normierten D-Eingang.
