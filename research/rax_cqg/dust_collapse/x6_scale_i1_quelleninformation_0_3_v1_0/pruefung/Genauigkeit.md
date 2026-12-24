# I1.21 · Wie viel muss zusätzlich übermittelt werden?

## Versuchsvertrag

Wir übernehmen die [zwei positiven Lösungsbänder aus I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) im Modus L und verwenden die **Bandmitten**. Je Zweig gilt durchgehend $U=8-δ_s$, $V=8+δ_s$ mit $δ_-=8{,}96·10^{-12}$ und $δ_+=5{,}05·10^{-12}$. Die Hauptuhr bleibt frei. Es gelten $W=2049$, $S=2^{21}$, $1941≤D≤1942{,}75$, $|a|≤A=1{,}5·10^{-9}$. Wir setzen $x=(D-1941{,}875)/0{,}875$, $u=a/A$.

Das Ziel ist ein **absoluter Fehler kleiner als $10^{-11}$ in der vorzeichenbehafteten Ausgangssumme** bei jeder Präparation und späterer Wahl $s=±1$. Wir wählen diese Schwelle als Vergleich zur Näherung mit bekanntem a aus I1.20. Sie ist eine Rechengenauigkeit in Modelleinheiten. Eine Energie- oder Messgenauigkeit folgt daraus nicht.

Die Vorbereitung bei 0 liefert D exakt und eine Meldung über a. Ort 1 gibt beides unverändert weiter. Erst bei 2 tritt s hinzu. Bei 3 liegen s, der exakte Sollwert $j_2$ und die Meldung vor. Der [Schalter](herkunft21/Herkunft.md) ist unverändert. Seine Inversion liefert D. Es gibt keine weitere von a abhängige Angabe, auch keine Wahl von Ankunftszeiten, Registern oder Abbruchbedingungen. Gezählt wird die Zahl unterscheidbarer Meldungen über a in einem Durchlauf. Die Bandmitten, das Verfahren und die Zahl der Stufen stehen vorher fest.

[kanal.py](kanal.py) ist die getrennt ausführbare Realisierung. Die Senderfunktion hat kein Argument s. Bei endlicher Stufenzahl bleibt das wirkliche a in den Quellen unverändert. Der Empfänger bildet eine Schätzung. Man darf die Lösung für die Zellmitte nicht als exakte Lösung für eine andere Quelle einsetzen.

## Kann ein einzelner stetiger Wert vor dem Schalter alles tragen?

Ein verlustloses Feld für a genügt neben dem vorhandenen D. Endlich viele Symbole können grundsätzlich keine exakte Antwort über das gesamte Intervall liefern, da die stationäre Ausgangssumme bei festem D und s streng mit a wächst. Für rationale a wird die Meldung in der idealen Variante als Bruch kopiert. Bei reellen Eingaben ist eine ideale reelle Leitung ein mathematisches Postulat.

Angenommen, ein einziger stetiger Skalar $r(D,a)$ sei die einzige veränderliche Mitteilung vor der Wahl. Der Empfänger muss den ursprünglichen Sollwert bei 2 exakt erzeugen können. Weil beide Geraden streng ansteigen, fordert das für unterschiedliche D disjunkte Wertebereiche von r. Würden bei einem D zwei a verschiedene Werte liefern, so läge deren Mitte auch für alle genügend nahen D zwischen den entsprechenden beiden Werten. Stetigkeit in a würde diese Mitte bei jedem dieser D erreichbar machen. Der Widerspruch gilt auch am Rand. Also ist r für jedes D konstant in a. Das reicht nach I1.20 nicht einmal für die hier verlangte Näherung. Dieser Ausschluss gilt für eine einzige stetige Meldung, wenn D nicht anderweitig bekannt ist. I1.6 lässt D und a gemeinsam zu.

## Zertifikat des Empfängers

Das [Prüfprogramm](genau.py) baut beide Gleichungssysteme mit dem [Ansatz aus I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/fest.py) neu auf. Zur eindeutigen stationären Lösung gehört eine Korrektur $v=Φ(v,x,u)$ zum affinen Zentrum. Die dritte normierte Eingabe für den Hilfsuhrenversatz wird nach der Bestimmung der Box auf null gesetzt. Die Radien $r_i$ und die Kontraktionsschranke $q<0{,}00028$ beziehen sich auf die Norm $max_i |v_i|/r_i$. Mit $n$ als letztem Index ist

$$
 A_3=A_{aff}(x,u)+(1+1/S)v_n.
$$

Als Vorschlag erzeugen wir durch sechs Einsetzungen ab null ein Polynom P je Komponente, kürzen auf Gesamtgrad fünf und runden die Koeffizienten auf Vielfache von $10^{-38}$. Für das Zertifikat wird **der volle Rest ohne Gradkürzung** ausgewertet. Sei $||·||_1$ die Summe der absoluten Polynomkoeffizienten. Sie beschränkt den Funktionsbetrag auf dem ganzen Einheitsquadrat. Geprüft werden $||P_i||_1<r_i$ und

$$
 d_i=||Φ_i(P,x,u)-P_i||_1,\qquad
 ρ=\frac{\max_i d_i/r_i}{1-q}.
$$

Durch Subtraktion im Fixpunktproblem ist der normierte Abstand höchstens ρ. Einsetzen in die letzte Zeile ergibt $|v_n-P_n|≤d_n+q r_n ρ$. Auf diese Weise geht eine grosse relative Unsicherheit in einer anderen Komponente nicht unvermindert in die Ausgangssumme ein. Die Rechnung verwendet für die erneute Einsetzung ganze Koeffizienten. Bei gemeinsamem Nenner b einer Zeile und Skalierung $B=10^{38}$ wird ein Monom von Grad h mit Koeffizient c durch $bcB^{2-h}$ mal die h skalierten Faktoren dargestellt, dividiert durch $bB^2$.

Zuletzt runden wir die Koeffizienten von $A_{aff}+(1+1/S)P_n$ auf $10^{-22}$ und addieren die Summe der Rundungsfehler. Das fertige Polynom $H_s(x,u)=\sum c_{ij}x^iu^j$ hat elf bzw. zehn von null verschiedene Koeffizienten. Sie werden vollständig gegen die Auswertedatei geprüft. Der Gesamtfehler ist auf jedem Zweig unter $6{,}3·10^{-20}$. Wir verwenden als einfachere Schranke $ε=10^{-18}$. Die Formel stammt aus den vollständigen Gleichungen. Für die örtliche Auswertung sind die Koeffizienten vorab bekannt.

## Scharfe Mindestzahl

Setze $T=10^{-11}$, $M_s=\sum j|c_{ij}|$ und $R_s=(H_s(s,1)-H_s(s,-1))/2$. Der Punkt $x=s$ wird nur für den unteren Beweis gewählt. Für jeden Sender muss bei diesem festen D die volle Spannweite der möglichen Ausgaben abgedeckt sein. Die eindeutige stationäre Lösung ist stetig, ihre Spannweite dort mindestens $2(R_s-ε)$. Eine einzelne Antwort deckt höchstens $2T$ ab, auch bei beliebig unzusammenhängenden Mengen am Eingang. Daraus folgt $K≥(R_s-ε)/T$.

Umgekehrt zerlege der Sender $[-1,1]$ für beide Zweige gleichmässig in K Zellen. Er sendet die Nummer $k=\min(K-1,\lfloor K(u+1)/2\rfloor)$. Der Empfänger nimmt $u_k=(2k+1-K)/K$. Wegen $|u-u_k|≤1/K$ und $|∂_u H_s|≤M_s$ liegt der absolute Fehler unter $ε+M_s/K$. Die beiden Endpunkte sind eingeschlossen.

| Zweig | $(R_s-ε)/T$ grösser als | $M_s/T$ kleiner als | kleinstes K mit erforderlichem Fehler |
|---|---:|---:|---:|
| N25 | 484996,673 | 484996,674 | 484997 |
| N26 | 510553,587 | 510553,589 | 510554 |

[genau.py](genau.py) prüft $ε+M_s/K<T$ mit ganzen Zählern und Nennern. Für denselben Sender vor der Wahl genügt $K=510554$. Weniger ist bereits wegen N26 ausgeschlossen. $2^{18}=262144$ reicht nicht, $2^{19}=524288$ genügt. Bei voller Nutzung der 19 Bit gilt für beide Zweige ein Fehler unter $9{,}739·10^{-12}$. Für die Uhr teilt man jede Schranke durch 2097153. Diese Zahlen betreffen den zusätzlichen Informationsgehalt für a bei exakter Seiteninformation. Sie sind keine Bitzahl für D, den ganzen Versuch oder eine exakte reelle Quelle.

Eine getrennte Robustheitsprobe erlaubt eine Abweichung der Quelle bei der **Erfassung** bis $7{,}6·10^{-17}$, vor der Quantisierung auf das zulässige Intervall begrenzt. Die wahre Präparation bleibt unverändert. Mit 524288 Zellen genügt $ε+M_s(1/524288+7{,}6·10^{-17}/A)<T$. Die normale Programmausgabe setzt fehlerfreie Erfassung voraus. Bitfehler, Übertragungsenergie und die physische Präzision von D und der Hilfsuhren sind nicht in diesem Budget enthalten.
