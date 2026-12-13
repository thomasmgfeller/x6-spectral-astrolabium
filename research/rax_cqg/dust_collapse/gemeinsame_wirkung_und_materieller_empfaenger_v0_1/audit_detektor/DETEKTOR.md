# Bestehende Sender und materielle Records: ausgeführter Anschlussaudit

Stand: 8. Dezember 2026. Repository-Pin: `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6`.

**Die bestehende kanonische Zusatzapparatur kann den retardierten BD-Quellenkernel mathematisch realisieren. Die vorhandene materielle Leeruhrauslese misst dagegen Staubuhren und Verbindungsströme. Bei der bisher festgelegten Null-Staub-Skalar-Kopplung entsteht daraus kein Record eines zusätzlichen Skalarpulses.** Beide Aussagen sind miteinander verträglich. Eine funktionierende explizite Zusatzapparatur ist etwas anderes als ihre Herleitung aus der ursprünglichen materiellen Präparation.

Der Audit führt keine neue physikalische Kopplung ein. Die Originaldateien der drei untersuchten Studien sind unter `../archiv_detektor/` abgelegt. Dort verzeichnet `Herkunft.json` für alle 30 tatsächlich verwendeten Originaldateien Repository-Pfad, Commit, Git-Blob-SHA-1, SHA-256 und Größe. Es handelt sich um eine Auswahl mit den zum ausgeführten Test nötigen eingebetteten Abhängigkeiten, nicht um drei vollständige Repository-Verzeichnisse.

## 1. Ausgeführte Tests und eindeutige Ergebnisse

| Test | Ausgeführtes Ergebnis |
| --- | --- |
| Originaler kanonischer Sender/Zeiger | `Ergebnisse.json`, `Feldkraft.json` und `Gegenrechnung.json` vollständig neu berechnet und exakt verglichen |
| Unabhängige kanonische Kontrolle | 225 Feldtransfers, 141 kausal verbotene Nulleinträge, 121 alte innere BD-Antworten, 171 Umnummerierungen |
| Neue Operatoridentität | Alle 450 Einträge beider Produkte `A G` und `G A` stimmen mit der Einheitsmatrix überein |
| Originaler materieller Geräteaudit | `Kontrollen.json` vollständig reproduziert, einschließlich 176 exakter partieller Ableitungen und vier Wirkungsreduktionen |
| Neue vollständige symbolische Variation | Sechs freie Gerätegleichungen vor Elimination, drei Dichteinkremente und acht Uhr-/Gewichtsableitungen geprüft |
| Skalar–Geräte-Mischableitungen | Alle 14 gemischten Ableitungen der vorhandenen Gerätewirkung nach Skalarfeld und Geräte-/Materiekoordinate sind exakt null |
| Records bei unabhängiger Skalarquelle | Alle sechs symbolischen Quellenableitungen der Gerätepositionen sind null, solange dieselben Materiedaten und Lasten verwendet werden |
| Materielle Rückwirkung bei unbelasteter abgestimmter Kopplung | Alle acht Uhr-/Gewichtsinkremente verschwinden exakt bei `pu=ph=pt=delta=0` |
| Physikalischer Transfer eines Skalarpulses in native Materie | Nicht hergeleitet; fehlender Kopplungsterm exakt benannt |

Die neue Nulltransferprüfung ist eine strukturelle Aussage über die vorhandene Wirkung und ihre Variablen. Die drei symbolischen Quellmarkierungen −1,0,+1 sind keine drei zusätzlichen gekoppelten Staubsimulationen. Der alte Geräteaudit prüft außerdem tatsächliche Gegenfälle: falscher Geräteausgleich bei voller Kopplung, Fehlklassifikation des Nullarms durch zu hohe Last sowie überlappende Anzeigen bei zu grober Auslese.

## 2. Was die kanonische Zusatzapparatur bereits leistet

Im archivierten N19-Senderpaket erhalten die 15 entwickelten Feldereignisse je ein anfangs präpariertes kanonisches Paar \((Q_j,P_j)\). Hinzu kommen ein Senderpaar A und ein Zeigerpaar D, insgesamt 17 Paare. Die vier vergangenen Skalarwerte sind klassische Eingaben mit Wert null.

Der vorhandene gerichtete Übertragungsschritt mit Generator \(b_{ji}Q_iP_j\) lautet

\[
Q_j\leftarrow Q_j+b_{ji}Q_i,\qquad
P_i\leftarrow P_i-b_{ji}P_j.
\]

Die Schichtgewichte sind genau \(1,-9,16,-8\). Jeder vollständige Schritt ist kanonisch. Die Positionsaktualisierungen in einer natürlichen Reihenfolge liefern für die strikt kausale Matrix L

\[
F=I+L+L^2+\cdots=(I-L)^{-1},\qquad
A=-I+L,\qquad G=A^{-1}=-F.
\]

Dies wurde auf sämtlichen 15 entwickelten N19-Ereignissen erneut exakt geprüft. Der bestehende direkte Sender mit Generator \(-Q_A P_z\) schreibt \(-Q_A\) in die Feldkoordinate und \(+P_z\) in den Senderimpuls. Bei gleichen übrigen Anfangsspeichern folgt

\[
\delta Q=-F e_z Q_A=G e_z Q_A.
\]

Der vorhandene Detektorschritt \(Q_rP_D\) erzeugt

\[
Q_D\leftarrow Q_D+Q_r,\qquad
P_r\leftarrow P_r-P_D.
\]

Der Zeiger wird anschließend entkoppelt. Sein gespeicherter Positionswert bleibt während der weiteren Rechnung gleich. Für \(z=16,r=18\) gilt \(F_{rz}=1\), also \(\delta Q_D=-Q_A\). Die vollständige archivierte Zeigerzeile lautet bei eingeschaltetem direkten Sender

\[
Q_D^{\rm final}=Q_D^{\rm initial}-8Q_{15}^{\rm initial}
+Q_{16}^{\rm initial}+Q_{17}^{\rm initial}+Q_{18}^{\rm initial}-Q_A^{\rm initial}.
\]

Spätes Senden hinter dem Empfänger und die jeweilige Umkehrkontrolle reproduzieren die zugehörige Nullverteilung. Diese funktionierende Zusatzkanonik wird durch den Nulltransfer des anderen, materiellen Geräteansatzes nicht ausgeschlossen.

### Kraftsender und zusätzliche Annahmen

Für den ebenfalls vorhandenen Generator \(+Q_AQ_z\) werden zuerst nur Impulse geändert. Der Feldort erhält \(-Q_A\), der Sender \(-Q_z\). Erst der zusätzlich vorgegebene freie Schritt

\[
Q_j\leftarrow Q_j+\lambda P_j
\]

macht den Kraftstoß als Positionssignal lesbar. Im vorhandenen N19-Protokoll gilt

\[
\delta Q_D=-\lambda F_{rz}Q_A.
\]

Die vier wiederholten Registerwerte für \(\lambda=0,1/2,1,2\) sind exakt \(0,-1/2,-1,-2\) bei Sendermittelwert 1. \(\lambda\) ist ein zusätzlich gewählter Bewegungsparameter, keine aus dem Staubzeitabstand abgeleitete Zahl.

Die vollständige ausgeschaltete Feldpräparation hat Positionskovarianzrang 15; auf den elf inneren Orten Rang 11. Jeweils ist die Determinante der doppelten Kovarianz eins. Vier anfängliche kanonische Kragenpaare liefern bei linearer Auslese dagegen höchstens Rang 8. Diese Schranke betrifft den gesamten gemeinsamen Feldspeicherzustand; sie ist kein Unmöglichkeitsbeweis für die Nachbildung eines einzelnen Zeigerwertes.

Für eine physikalische Übernahme bleiben damit präzise vorausgesetzt: die zusätzlichen Speicherpaare, ihre anfängliche gemeinsame Präparation, ihre Verfügbarkeit bis zur Verwendung, die genannten Sender- und Detektorgeneratoren, der kinetische Schritt beim Kraftsender und die Verbindung dieser Freiheitsgrade zur Staubmaterie. Diese Annahmen sind im Original offen ausgewiesen. Sie werden durch die Gleichheit \(G=-F\) nicht aus der nativen Staubwirkung abgeleitet.

## 3. Die vorhandene materielle Gerätewirkung

Der zweite Ansatz benutzt positive Materialträger bei 16,18,7 und liest die Staubuhren der benachbarten leeren Punkte 15 und 17 über Verbindungsströme. Mit

\[
u=Y_{15},\ s=Y_{16},\ h=Y_{17},\ t=Y_{18},\ k=Y_7
\]

und positiven Gewichten \(w_z,w_r,w_7\) gelten auf den drei Abtastverbindungen 15→16,16→18,17→18 die Terme

\[
L_{ij}=\kappa w_j[\Delta X-g(Y_j-Y_i)]^2
+\delta w_j(Y_j-Y_i)^2.
\]

Hinzu kommen zwei Speicherterme \(\kappa w_7(Z_u-X_u)^2\), \(\kappa w_7(Z_h-X_h)^2\), ein Zeitstempelterm \(\kappa w_7[B-(k-t)]^2+\delta w_7(k-t)^2\) und die festen terminalen Lasten

\[
-2(p_uZ_u+p_hZ_h+p_tB).
\]

Die sechs Gerätepositionen \(A,X_u,X_h,Z_u,Z_h,B\) werden unabhängig variiert. Erst danach liefern ihre Gleichungen

\[
\begin{aligned}
A&=g(s-u)+\frac{p_u}{\kappa w_z},\\
X_u&=g(t-u)+\frac{p_u}{\kappa}\left(\frac1{w_z}+\frac1{w_r}\right),\\
X_h&=g(t-h)+\frac{p_h}{\kappa w_r},\\
Z_u&=X_u+\frac{p_u}{\kappa w_7},\qquad
Z_h=X_h+\frac{p_h}{\kappa w_7},\\
B&=k-t+\frac{p_t}{\kappa w_7}.
\end{aligned}
\]

Diese Terme enthalten **kein Skalarfeld** \(\phi\). Die Quellen \(J=\pm10^{-6},0\) im ursprünglichen materiellen Versuch sind Quellen der Dichtegleichung \(\partial A_{\rm dust}/\partial w_z=J\). Sie sind nicht die Quelle \(j_\phi\) des retardierten Skalarversuchs.

## 4. Alle materiellen Rückwirkungsterme bleiben erhalten

Die Elimination der Gerätepositionen ergibt zusätzlich zur nativen Wirkung

\[
\begin{aligned}
A_{\rm dev,red}={}&-2g[p_u(t-u)+p_h(t-h)]-2p_t(k-t)\\
&-\frac1\kappa\left[\frac{p_u^2}{w_z}
+\frac{p_u^2+p_h^2}{w_r}
+\frac{p_u^2+p_h^2+p_t^2}{w_7}\right]\\
&+\delta\left[w_z(s-u)^2+w_r((t-s)^2+(t-h)^2)+w_7(k-t)^2\right].
\end{aligned}
\]

Alle acht Uhr-/Gewichtsableitungen stimmen exakt mit den zunächst unabhängig variierten unreduzierten Termen überein. Die Zusatzterme in den Dichtegleichungen sind

\[
\begin{aligned}
\Delta D_z&=\delta(s-u)^2+\frac{p_u^2}{\kappa w_z^2},\\
\Delta D_r&=\delta[(t-s)^2+(t-h)^2]+\frac{p_u^2+p_h^2}{\kappa w_r^2},\\
\Delta D_7&=\delta(k-t)^2+\frac{p_u^2+p_h^2+p_t^2}{\kappa w_7^2}.
\end{aligned}
\]

Für \(G_i=-\tfrac12\partial A/\partial Y_i\) lauten die Uhrinkremente

\[
\begin{aligned}
\Delta G_u&=-gp_u+\delta w_z(s-u),\\
\Delta G_s&=-\delta w_z(s-u)+\delta w_r(t-s),\\
\Delta G_h&=-gp_h+\delta w_r(t-h),\\
\Delta G_t&=g(p_u+p_h)-p_t-\delta w_r[(t-s)+(t-h)]+\delta w_7(k-t),\\
\Delta G_7&=p_t-\delta w_7(k-t).
\end{aligned}
\]

Im ursprünglichen Gerätetest bleiben \(w_7\) und die Normierungsuhr \(Y_7\) fest. Ihre Ableitungen sind daher keine alten freien Gleichungen. Werden diese Randvariablen künftig freigegeben, müssen ihre nativen **und** die oben ausgewiesenen Geräteableitungen gemeinsam mitgeführt werden. Der vorliegende Audit verwirft diese Gleichungen nicht stillschweigend.

Bei unbelasteter abgestimmter Kopplung \(p_u=p_h=p_t=\delta=0\) verschwinden sämtliche Zusatzableitungen. Die Geräte können dann vorhandene Unterschiede der Staubuhren kopieren, ohne die betrachtete native Lösung zu verändern. Die dafür erforderlichen Gerätefreiheitsgrade und die Abtastmöglichkeit der Einzelströme bleiben zusätzliche Annahmen.

Die bisher leeren Orte werden durch diese Kopie nicht zu frei stationären positiven Materieereignissen. Für die festgelegten alten Anfangsuhren gilt weiterhin

\[
D_{15}=8\left(u+\frac{47}{8}\right)^2+\frac{63}{8}>0,
\qquad D_{17}=19+(h+5)^2>0.
\]

Eine freie positive Gewichtsvariation an 15 oder 17 würde eine nicht erfüllbare zusätzliche Gleichung verlangen. Das vorhandene Gerät setzt deshalb keine positive Geräteposition an diesen leeren Orten voraus.

## 5. Exakter Nulltransfer und die fehlende Hypothese

Bei der festgelegten Null-Staub-Skalar-Kopplung gilt für jede Geräte- oder Materiekoordinate q

\[
\frac{\partial^2 A_{\rm dev}}{\partial\phi_x\partial q}=0.
\]

Die vorhandenen Gerätegleichungen und ihre materielle Rückwirkung ändern sich somit nicht, wenn ausschließlich die separate skalare Quelle verändert wird. Für dieselbe Materie-/Gerätepräparation, dieselben Lasten, dieselbe Ordnung und dieselbe ausgewählte materielle Lösungsfamilie folgt

\[
\frac{\partial X}{\partial j_\phi}=0
\]

für alle sechs Gerätepositionen. Das gilt auch dann, wenn das zusätzliche Skalarfeld eine von null verschiedene retardierte Antwort \(\delta\phi=A^{-1}\delta j_\phi\) besitzt. Eine nachträgliche Auswahl eines anderen stationären Staubhintergrunds abhängig von \(j_\phi\) wäre eine neue extern informierte Präparation, keine vom vorhandenen Gerät erzeugte Antwort.

Ein formales direktes Produkt aus der unveränderten materiellen Geräteaufgabe und dem neuen skalaren Antwortfunktional ist mathematisch möglich, wenn alle freien Gleichungen beibehalten werden. Es besitzt aber gerade **keinen** Skalar-zu-Materie-Signaltransfer. Die Verwendung des retardierten Antwortfunktionals ersetzt außerdem weiterhin das frühere skalare Einfeldgesetz und ist als neue Modellhypothese auszuweisen.

Die genau fehlende physikalische Hypothese ist ein deklarierter Materie–Skalar-Wechselwirkungsterm oder kanonischer Generator, der den Skalareingang in die materielle Geräteantwort überführt und zugleich **sämtliche** reziproken Feld-, Uhr-, Gewichts- und Gerätegleichungen festlegt. Eine bloße Identifikation \(J_w=j_\phi\) oder \(J_w=\phi_z\) ohne diese Ableitungen wäre eine neu erfundene Kopplung. Sie wird hier nicht vorgenommen.

Alternativ kann die bereits vorhandene kanonische Feldapparatur als explizites Zusatzmodell weiterverwendet werden. Dann müssen ihre Speicher- und Präparationsannahmen erhalten und ihre physische Einbettung in die Staubmaterie getrennt nachgewiesen werden. Ihre mathematische Funktion wurde im vorliegenden Audit bestätigt.

## 6. Reproduktion und Status

Mit Python und SymPy im Verzeichnis `audit_detektor`:

```sh
python3 -B pruefen.py --check
```

Der Prüfer kontrolliert zunächst alle archivierten Originalhashes. Danach reproduziert er die kanonischen und materiellen Originalregister in getrennten Prozessen und führt die neue symbolische Prüfung aus. `--check` vergleicht das vollständige Ergebnisregister, ohne es umzuschreiben. Es ist kein Netzwerkzugriff erforderlich.

**Status:** Apparate-Reproduktion und Ableitungen PASS; mathematische kanonische Realisierung des BD-Kernels PASS; physikalische Ableitung eines Skalarpulses in nativer Materie NOT_DERIVED; P3 HOLD; acht Pilotradien und 60 P3-Prüfpunkte NOT_RUN.

## Gepinnte Projektquellen

- [Kanonischer Sender, Detektor und gespeicherte Pulsantwort](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/n19_sender_detektor_und_gespeicherte_pulsantwort_v0_1).
- [Native Staubantwort und Anfangsimpulse](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/n19_staubantwort_und_anfangsimpulse_v0_1).
- [Materielle Leeruhrauslese und Speicher](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/n19_materielle_leeruhrauslese_und_speicher_v0_1).
