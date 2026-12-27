# Was bleibt nach dem letzten Impuls?

**X6-SCALE · Nachtrag zu N142–N148 · 27. Dezember 2026**

[Interaktive Bilanz](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0/) · [Markenprogramm](marken.py) · [Prüfpaket](X6_N148_Nachtrag.zip) · [Ausgaben](Lauf.txt) · [SHA-256](SHA256SUMS)

Vier Zähler mit einmaliger Zufuhr kommen zur Ruhe. Die Paararbeit erklärt die gesamte Differenz im Antrieb. Für eine Änderung der Vakuumenergiedichte fehlt ein Austauschgesetz. Diese interne Nachprüfung ergänzt [N139–N148, Stand #651](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/84982a9bccf90ce07c361fd4c2f0b0d57dfce3e0/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0). Die ursprünglichen Prüfdateien und der Modellvertrag bleiben unverändert.

## 1 · Warum die beiden Fortsetzungen dieselbe Wirkung haben

Seien $i,j=5,\ldots,9$ die Elternränge der neuen Spitzen in der [41-Orte-Gabel von N146](../x6_scale_n139_n148_v1_0/pruefung/rand/Herleitung.md). $C_{ij}$ zählt die Differenz der Vielfachheiten I minus II. Für beliebige $F,a,b,d,e$ folgt in vier Zeilen

```math
\begin{aligned}
P(x,y)&=\sum_{ij}C_{ij}x^{i-5}y^{j-5}=(x-1)^2(y-1)^2(x-y)^2.\\
P(t,t)&\equiv0\ \Longrightarrow\ \sum_{i+j=s}C_{ij}=0\quad(\forall s).\\
P(x,1)=P_y(x,1)&=0\ \Longrightarrow\ \sum_j C_{ij}(1,j)=0,\quad\text{symmetrisch }\sum_i C_{ij}(1,i)=0.\\
\therefore\quad 0&=\sum_{ij}C_{ij}\left[F(i+j)+a_i+b_i j+d_j+e_j i\right].
\end{aligned}
```

Die dritte Zeile nutzt $j=(j-5)+5$. Die Ableitung liefert das verschobene erste Moment, die Zeilensumme entfernt die Verschiebung. Spalten folgen durch Vertauschung von $x$ und $y$.

Für die hier verwendeten Benincasa–Dowker-artigen Schichtkoeffizienten $c=(1,-9,16,-8)$, sonst null, und $s=i+j$ ist

```math
D_{ij}=\sum_{h=0}^3 c_h[(10-i+h)^2+(10-j+h)^2]=2s-74,\qquad
w_s=\frac{z(2s-11/2)}{4096},\quad z=\frac{1062}{137}.
```

Der neue Wirkungsbeitrag $1024(w_s-1/8)^2-w_s(19+zD_{ij})/2$ und die neue Zeitreaktion $2zw_s$ hängen nur von $s$ ab. Die alte Uhr am Rang $k$ von Arm A erhält je Spitze $z(10-k)c_{i-k} w_s$, bei festem $i$ affin in $j$. Entsprechendes gilt für B. Neue Gewichtsableitungen verschwinden, alte ändern sich nicht. Damit stimmen der Wirkungszuwachs $39088750887/153755648$ und sämtliche ersten Feldableitungen nach Zuordnung der Spitzen über $s$ überein.

**Geltung.** Punktweise, mit vorgegebenen Randuhren und zugelassenen gleichen Vergangenheiten. Das kleinere 21-Orte-Paar hat zwölf unterschiedliche alte Lasten. Auch beim 41-Orte-Paar unterscheiden sich die gemischten Reaktionen der Vorserie bei festen Gewichten. Die Identität betrifft genau die angegebene Klasse von Summanden. [Exakte Kontrolle](polynom.py)

## 2 · Wohin gehen 0,028634 E₀?

Die [N143-Rechnung](../x6_scale_n139_n148_v1_0/pruefung/antrieb/Herleitung.md) verwendet den gleichsinnigen Impuls $+1/16384$, exakte Messung und freie Massenpaare. In 32 Takten zahlen beide Stationen nur bei $j=7,\ldots,14$. Mit $W_j$ als Arbeit beider Arme und $E_0=J_0^2/m$ gilt im mechanischen Teilmodell

```math
\Delta(E_{\rm Netz}+E_{\rm Tanks})_j=-W_j,\qquad
W=\sum_{j=0}^{31}W_j=0{,}028634156260589497\ldots E_0.
```

Das entspricht rund 5,727 % des Anfangsvorrats $E_0/2$ und im Mittel $0{,}00089481738314\,E_0$ je Takt. Die auslaufenden Paare tragen die Arbeit fort. Sie fehlt für die Rückstellung und ist vollständig verbucht. Die separate Frage nach den Kosten von Steuerung und Stützen bleibt offen. Der Fernstopp A bei 12 und B bei 15 in N142 betrifft den anderen Impuls $+1/5000$.

### Wann wäre eine Änderung von Λ möglich?

In SI hat $\Lambda$ die Dimension einer inversen Fläche. Die Standardbeziehung für Vakuumenergiedichte lautet $\Lambda_{\rm eff}=8\pi G u_{\rm vac}/c^4$ [1]. Eine homogene Vakuumkomponente mit $p=-u$ könnte durch einen bilanzierten Austausch $Q$ gespeist werden [2]. **Zusatzannahme** wäre, dass ein Anteil $\eta_j$ der Paararbeit tatsächlich in diese Komponente übergeht. Der Paarsektor müsste denselben Betrag abgeben. Für eine feste physische Zelle mit Volumen $V$ ergäbe sich dann

```math
\Delta\Lambda_{{\rm eff},j}=\frac{8\pi G}{c^4}\frac{\eta_j W_j}{V},\qquad
\dot\Lambda_{\rm eff}=\frac{8\pi G}{c^4}\lim_{\Delta t\to0}\frac{\eta_j W_j}{V\Delta t}.
```

Bei konstantem Anteil wäre die Gesamtänderung über die 32 Takte entsprechend $8\pi G\eta W/(c^4 V)$. Weder die Kopplung noch ein physisches Zellvolumen oder eine Verfeinerungsfamilie folgen aus N143. Die Originalbilanz enthält keinen solchen Transfer. Wer die gesamte Paararbeit nochmals dem Vakuum gutschreibt, zählt sie doppelt.

**Grenztest.** Eine feste positive Energiemenge je Takt bei festem $V$ und konstantem $\eta>0$ liefert eine divergente Rate. Umgekehrt sei die Taktlänge gleich der Beschleunigungsdauer, die Kraft je Masse durch einen festen Wert $F_{\max}$ begrenzt, $m$ fest und die Zahl frischer Paare aus Ruhe höchstens zwei pro Takt. Dann gilt wegen $|J|\le F_{\max}\Delta t$ und Paararbeit $J^2/m$

```math
0\le\frac{\eta_j W_j}{V\Delta t}\le\frac{2F_{\max}^2}{mV}\Delta t\longrightarrow0\quad (0\le\eta_j\le1).
```

Auch über eine feste Dauer verschwindet der Beitrag in dieser Verfeinerung. Die Vorserie begrenzt den normierten Befehl, eine feste physikalische Kraftgrenze ist hier eine **zusätzliche** Annahme. Andere Skalierungen sind offen. Eine endliche positive Rate benötigt pro Volumen eine Übertragung erster Ordnung in $\Delta t$ und ein physikalisches Austauschgesetz. Im [Staubballvertrag](../model_contract_v0_1/CONTRACT.md) bleibt $\Lambda=0$.

## 3 · Ein Impuls, 1 000 Takte

[marken.py](marken.py) rekonstruiert wie [N145/N147](../x6_scale_n139_n148_v1_0/pruefung/geburt/test.py) die Arbeitsfolge aus N137. Die Zähler erhalten je Arm die acht Zahlungen des einen exakten Impulses. Ab Takt 15 kommt keine neue Arbeit hinzu. Die Schwelle $q$ gilt lokal. Der Anteil $r$ einer Marke kehrt nach drei Takten zum selben Empfänger zurück. Angaben für beide Arme zusammen, Indizes 0 bis 999.

| Schwelle | Rückgabe | Marken | Letzte Marke | Letzte Rückkehr | Ab Ende Takt in Ruhe | Rest / E₀ | Gebunden / E₀ |
|---|---:|---:|---:|---:|---:|---:|---:|
| E₀/256 | 0 | 6 | 11 | – | 14 | 0,005196656261 | 3/128 |
| E₀/256 | ½ | 12 | 17 | 20 | 20 | 0,005196656261 | 3/128 |
| E₀/128 | 0 | 2 | 10 | – | 14 | 0,013009156261 | 1/64 |
| E₀/128 | ½ | 4 | 13 | 16 | 16 | 0,013009156261 | 1/64 |

**Warum später keine Marke mehr entsteht.** Je Arm seien $A_j$ die kumulierte externe Arbeit, $R_j$ das Restguthaben, $L_j$ die Energie unterwegs und $M_j$ die kumulierte Zahl. Nach jeder Buchung gilt

```math
A_j=R_j+L_j+(1-r)q M_j,\quad 0\le R_j<q,\quad
M_j\le\frac{A_\infty}{(1-r)q}.
```

Bei $q>0$, $0\le r<1$ und endlichem Impuls gibt es nur endlich viele Emissionen. Drei Takte nach der letzten Emission ist die Leitung leer. Sobald auch die Zufuhr endet, bleibt der Rest unter der Schwelle. Der Zähler ist in Ruhe. Eine zweite Rechnung ohne Leitungssimulation verwendet $M_j=\lfloor A_j/q+r M_{j-3}\rfloor$ mit $M_{j<0}=0$. Der Endwert ist die kleinste nichtnegative ganze Zahl $m$ mit $A_\infty/q-(1-r)m<1$. Jede solche Zahl ist durch Induktion eine obere Schranke, der erreichte Endwert erfüllt die Ungleichung selbst.

**Grenze.** Bei halber Rückgabe verdoppelt sich hier die Zahl, während die gebundene Energie gleich bleibt. Das isolierte Modell nähert sich keinem aktiven Grenzzyklus. Die Ruhe mit positivem Rest ist keine Aussage über kosmischen Kollaps. Dauerzufuhr, vollständige Rückgabe und die Entstehung neuer kausaler Beziehungen sind andere Probleme. Physisches Wachstum NOT_RUN · Pilotradien 0/8 · P3 0/60 NOT_RUN · P3 HOLD.

## Nachrechnen

Im Verzeichnis oder im entpackten ZIP, CPython 3.12.16, nur Standardbibliothek, keine Zufallszahlen oder Netzzugriffe.

```sh
python3 -IBS marken.py
python3 -IBS verify.py
```

[Kontrollrechnung](kontrolle.py) mit Polynom-Inversion, mechanischer Bilanz und unabhängiger Zählrekursion. Die Rechnungen sind rational, die Tabellen und die HTML-Anzeige gerundet. Die Prüfsummen im Archiv decken den Inhalt ohne dessen eigene Prüfliste ab. Die Prüfliste im Repository enthält zusätzlich die ZIP-Datei. Die Gegenrechnung ist projektintern.

## Physikalische Referenzen

1. A. Guth, [The Cosmological Constant](https://web.mit.edu/8.286/www/lecn18/ln07-euf18.pdf#page=3), MIT 8.286, 2018, Gl. 7.2–7.5. SI-Konvention und Druck.
2. D. Wands, J. De-Santiago und Y. Wang, [Inhomogeneous vacuum energy](https://arxiv.org/pdf/1203.6776#page=2), 2012, Gl. 8, 10–11. Austausch und Gegenbuchung in der homogenen Kosmologie.
