# I1.18 · Was muss die Präparation bis 2 übertragen?

**Bei vorgegebener Paarregel genügt in L und B neben den Schalterdaten die Übermittlung von $a$. In U braucht man vor der freien Wahl von $s$ zwei stetige reelle Angaben, selbst wenn ausschliesslich der Kontrast $\Delta=w_4-w_6$ gefragt ist.** Nach der Wahl kann eine einzige Zahl den Kontrast mitteilen. Dafür müsste sie bereits erzeugt sein.

## Verfügbare Daten

Im [Vorwärtslauf I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) präpariert 0 den Modus, $D$ und $a$. Ereignis 1 leitet die Angaben an 2 weiter. Erst dort entstehen $s$ und der Stellwert $W$. In beiden Ordnungen hat 2 die strikte Vergangenheit $\{0,1\}$. Die ersten drei Uhren sind $0,1,2+1/65536$, ihre Gewichte je $1/8$. Die Uhren von 17, 20 und 22 liegen ausserhalb dieser Vergangenheit. Die Übermittlung der Präparation ist eine zusätzliche Annahme. Wer sie weglässt, sieht bis 2 lediglich die festen Felder und die jeweils bereitgestellten Schalterdaten.

Betrachte den [Schalter](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schalter.py) mit der Normierung $W=2049$. Die drei Sollreaktionen $j_0,j_1,j_2$ sind Vorgaben. Eine Messung der realisierten Gesamtreaktionen würde bereits die späteren Ausgänge einbeziehen. Bei bekanntem Modus reichen folgende Daten zur Rekonstruktion der Eingaben des [globalen Rechners](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md).

| Modus | Was der Schalter verrät | Zusätzlich von 0 benötigt |
|---|---|---|
| L | $j_2$ bestimmt $s,D$ | $a$ |
| B | $j_0$ bestimmt $D$, dann $j_2$ das Vorzeichen | $a$ |
| U | $j_2$ bestimmt $s$. Sämtliche Schalterausgaben sind bei festem $s$ konstant | $D,a$ |

In L gilt

$$
j_2=0.3585245+0.0298695s+(0.00635995+0.00004045s)(D-1941).
$$

Die beiden streng steigenden Funktionen haben getrennte Wertebereiche. Das Maximum für $s=-1$ ist $0.373333865$, das Minimum für $s=+1$ ist $0.374377124$. In B erhält man $D=1901-149(j_0+0.56644)/0.94265$. Die beiden Werte von $j_2$ bei diesem $D$ liegen strikt auseinander. In U liefert der Schalter immer die L-Werte bei $D=1941$. Liegen $D,a$ selbst vor, braucht der globale Rechner keinen eigenen Moduscode, denn $j_0$ trennt B von den übrigen Modi. In L und U liefern identische Daten dieselben Gleichungen. Die Anzahl zusätzlicher Angaben in der Tabelle zählt nur die Übertragung neben dem Schalter. Die L- und B-Regeln verwenden $D$ bereits zur Erzeugung der Schalterdaten.

## Ununterscheidbare Präparationen bei festem Vorzeichen

Es gelten die [Parameterbereiche und Zeitäste aus I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Symmetrie.md), insbesondere $|a|\le A=1.5\cdot10^{-9}$ und $|W-2049|\le0.01$. Schreibe bei festem Modus und Stellwert $F_s(D,a)=\Delta$. In allen sechs Bereichen gilt

$$
\partial_D F_s>0,\qquad \partial_a F_s<-400,\qquad \partial_W F_s<-0.00016.
$$

Selbst wenn man $D$ kennt, liefern $a=-A$ und $a=A$ identische Schalterdaten und um mehr als $1.2\cdot10^{-6}$ verschiedene Kontraste. Bei einem zusätzlich frei eingestellten $W$ muss auch dessen Wert vorliegen. Die Normierung beseitigt diese Freiheit.

Ohne weitergeleitetes $D,a$ ist der kleinste mögliche absolute Fehler im ungünstigsten Fall genau

$$
E_0=\tfrac12\bigl(F_s(h,-A)-F_s(l,A)\bigr).
$$

Dabei sind $l,h$ die Grenzen der mit den Schalterdaten verträglichen D-Werte. In L und B gilt $l=h=D$, in U bleibt das ganze Intervall $[1940.9995,1941.002]$. Die Extremwerte folgen aus der Monotonie. Ihr Mittelwert erreicht die Schranke. Für $W=2049$ und in L und B beispielhaft $D=1941$ gibt die Tabelle die untere ganze Zahl $k$ mit $k\le10^{16}E_0\le k+1$ an.

| Modus | $s=-1$ | $s=+1$ |
|---|---:|---:|
| L | 6032782411 | 6337712001 |
| B | 6032091717 | 6337369157 |
| U | 924451274004 | 936419660700 |

## U vor der Wahl bei 2

Sei $W$ vorerst fest. Die Nachricht $r(D,a)$ wird vor der freien Wahl von $s$ gesendet. Zusätzlich zur Nachricht darf der Empfänger $s,W$, den Modus, die festen Felder, alle Schalterdaten und sogar die ganze Paarregel kennen. Weitere von $D,a$ abhängige Informationen erhält er keine. Für jeden Punkt der Präparation müssen beide Ausgänge möglich bleiben. Deswegen muss dieselbe Nachricht beide Komponenten von $F=(F_-,F_+)$ zugänglich machen.

Mit $p_s=\partial_D F_s$ und $q_s=\partial_a F_s$ erfüllt **jede** Matrix $J$ aus den eingeschlossenen Zeilen $(p_-,q_-),(p_+,q_+)$ die Ungleichung

$$
-1.143 < \det J=p_- q_+-p_+ q_- < -1.094.
$$

Dies gilt auch für die über eine Verbindungsstrecke gemittelte Matrix. Die Differenz der beiden Funktionswerte ist diese Matrix mal der Eingabedifferenz. Folglich bestimmt das Kontrastpaar $D,a$ eindeutig. Auf dem Rand des Präparationsrechtecks nimmt jede einzelne stetige reelle Nachricht an zwei gegenüberliegenden Punkten denselben Wert an. Die Nachrichtendifferenz wechselt bei einer halben Umrundung ihr Vorzeichen. Eine exakte Vorhersage für beide Zweige ist daher ausgeschlossen. Zwei reelle Angaben genügen durch Übermittlung der Präparation selbst. Die Aussage betrifft stetige Sender auf dem vollen Rechteck. Für einen vorab festgelegten Einzelzweig entfällt dieses Argument.

### Scharfer Fehler für eine stetige reelle Nachricht

Sei $u=F_-+F_+$. Bei festem bekanntem $W$ ist der kleinste uniforme Fehler über alle stetigen Sender und beliebige Ausleseregeln genau

$$
E_* = \tfrac12\max_{P,Q:\ u(P)=u(Q)} |F_-(P)-F_-(Q)|.
$$

Die Nachricht $u$ erreicht diese Grenze, wenn die Auslese für jeden Zweig die Mitte seiner Extremwerte auf der jeweiligen Niveaumenge ausgibt. Die Spannweiten beider Zweige stimmen dort überein.

Umgekehrt seien $P,Q$ verschieden mit gleichem $u$, geordnet nach $D_P<D_Q$. Dann gilt auch $a_P<a_Q$. Entlang dieser Niveaulinie existiert für jeden Zwischenwert von $a$ genau ein passendes $D$ zwischen den beiden Endwerten. Es gilt

$$
\left.\frac{dF_-}{da}\right|_{u}
=\frac{-\det J}{p_-+p_+}>0.
$$

Damit ist $g=F_-(Q)-F_-(P)=F_+(P)-F_+(Q)>0$. Auf dem Rechteck mit den gegenüberliegenden Ecken $P,Q$ hat jeder stetige reelle Sender zwei gegenüberliegende Randpunkte mit gleicher Meldung. Auf den beiden vertikalen Seiten beträgt der Abstand der Werte von $F_-$ mindestens $g$, denn links ist $F_-(P)$ das Maximum und rechts $F_-(Q)$ das Minimum. Auf den horizontalen Seiten beträgt der Abstand von $F_+$ mindestens $g$, denn unten ist $F_+(P)$ das Minimum und oben $F_+(Q)$ das Maximum. Mindestens eine Vorhersage verfehlt daher ihr Ziel um mindestens $g/2$. Maximieren liefert die Behauptung.

### Numerische Grenzen ohne Optimierung des Senders

Für $R=(h-l)/2$ gilt auf dem ganzen U-Rechteck mit der Zeilensummennorm

$$
\frac{1}{\|(J\,\mathrm{diag}(R,A))^{-1}\|_\infty}
=\frac{|\det J|}{\max\{(|q_-|+|q_+|)/R,(p_-+p_+)/A\}}
>1.109\cdot10^{-8}.
$$

Normiert haben die gegenüberliegenden Randpunkte Abstand zwei. Für eine obere Grenze sende $r=D-5577a$. Die Auslese wählt die Mitte des mit $r$ verträglichen Intervalls

$$
[-A,A]\cap[(l-r)/5577,(h-r)/5577]
$$

und wertet dort mit $D=r+5577a$ den gewählten Zweig aus. Der Fehler beträgt höchstens $A\max_s\sup|q_s+5577p_s|$. Damit gilt

$$
1.109\cdot10^{-8}<E_*<1.161\cdot10^{-8}.
$$

Diese beiden Grenzen bleiben gültig, wenn der genaue Stellwert erst bei 2 gewählt wird. Der lineare Sender verwendet ihn nicht. Die Zahl 5577 dient nur der Fehlerschätzung. Die optimale Nachricht $u$ setzt beide Modellantworten voraus. Auch die Auslese des linearen Senders benötigt die Modellregel. Keine dieser Konstruktionen begründet eine autonome Dynamik der Geschwister.

## Zusatzprüfung mit einer weiteren Grösse

In U kann selbst eine zusätzlich bekannte einzelne Grösse $H$ aus der folgenden Tabelle den fehlenden Datensatz nicht ersetzen. Halte jeweils $s,W$ fest und verlange $H(D(a),a)=H(1941,0)$. Es handelt sich um vier getrennte Vergleiche.

| $H$ | Strikte Grenzen für $dF_s/da$ bei festem $H$ |
|---|---:|
| $t_3$ | −16.13 bis −15.43 |
| $M=2w_4+w_6$ | 651 bis 690 |
| $w_{16}$ | 670 bis 671 |
| $w_{19}$ | 328 bis 333 |

Für jede Zeile hat $H_D$ festes Vorzeichen und $A\sup|H_a|<0.0005\inf|H_D|$. Daher liegt für jedes $a$ genau eine Lösung innerhalb des D-Fensters. Die Ableitung ist $q_s-p_s H_a/H_D$. Insbesondere bleibt bei exakt gleicher Summe eine Kontrastdifferenz von mehr als $1.953\cdot10^{-6}$ zwischen den beiden Endwerten von $a$. Die Gleichheit einer einzelnen Grösse bedeutet keine Übereinstimmung des gesamten Vorbereichs.

Zusammen bestimmen $t_3,M$ bei festem $s,W$ in U die Eingaben eindeutig. Die Determinante der Ableitungen nach $D,a$ liegt auch für jede gemittelte Matrix über $2.3\cdot10^{-6}$. In L und B genügt bei bekanntem $D$ schon $t_3$ oder $M$, denn $\partial_a t_3>0.0015$ und $\partial_a M<-12$. Diese Grössen liegen bei 2 noch nicht als Messungen vor.

## Reproduktion

[Inline-Prüfungen in eingaben.py](eingaben.py) laufen mit `python3 -IBS eingaben.py`. Die exakten rationalen Ableitungsgrenzen entstehen wie im [Fixpunktbeweis von I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Symmetrie.md) durch Ableiten des Originaloperators und drei nach aussen gerundete Schrankenverbesserungen. Nur die sechs Werteinschlüsse für $E_0$ nutzen die zertifizierten Polynome mit Fehlergrenze $6\cdot10^{-20}$ je Gewichtskoordinate.
