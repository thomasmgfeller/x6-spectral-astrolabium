# I1.21 · Woher kann Ereignis 3 den Quellenanteil a kennen?

**Im Rechenzustand von I1.6 liegt $a$ bereits bei 0 vor.** Bis 2 trägt ihn die Nachricht über 1, bis 3 die Nachricht von 2. Wer nur Uhren, Gewichte und die normierten Schalterdaten zulässt, muss die Übermittlung gesondert begründen. Genau diese Einschränkung liegt dem [Ausschluss aus I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/README.md) zugrunde.

## Präparation bei 0

Die [Modellbedingungen, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) erlauben vorgegebene Impulse an 15, 17, 20 und 22. Der [Abschnitt «Reichweite» in I1.4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/README.md) erweitert die spezielle Familie $a=0$ und setzt für die Codierung die Kenntnis von $a$ bei 0 voraus. Für $K=2^{22}$ gilt in der [Notation von I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md)

$$
(p_{15},p_{17},p_{20},p_{22})
=\left(0,\frac{a-D/10^{17}}2,\frac{a+D/10^{17}}2,-a\right).
$$

Die Summe verschwindet. Die Quellenregel lautet $t_i=\tau_i+p_i/K$ an den vier Quellen. Die Vorbereitung bei 0 wählt einen gemeinsamen Parameter dieser Vorgaben. Sie führt keinen Impuls $p_0$ ein und ändert weder $t_0,w_0$ noch den Sollwert $j_0$.

## Zwei verschiedene Eingaben bei 3

Der [normierte Schalter](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schalter.py) im Modus L verwendet $D,s$ und gibt $W=2049$ aus. Sein Signal [nach 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/pruefung/lokal.py) stimmt mit dem Sollwert

$$
j_2=0{,}3585245+0{,}0298695s+(0{,}00635995+0{,}00004045s)(D-1941)
$$

überein. Auf $1941\le D\le1942{,}75$ sind beide Geraden streng steigend und die Wertebereiche disjunkt. Somit liefert $j_2$ schon $s,D$. Bei festem $D,s$ bleiben sämtliche Schalterausgaben und die drei Paare $(t_i,w_i)$ für $i=0,1,2$ für alle $|a|\le1{,}5\cdot10^{-9}$ gleich. Auch der Schalterausgang nach 15 enthält kein $a$. Er ist vom Quellenimpuls $p_{15}=0$ zu unterscheiden. Wie [I1.18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/Eingaben.md) erläutert, sind die Sollreaktionen Vorgaben. Eine Messung der gesamten realisierten Reaktion würde spätere Ausgänge einbeziehen.

Im erweiterten [Vorwärtslauf I1.6, §§ 2–4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) gelten dagegen die folgenden Regeln aus [`wachse`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py).

| Ort | Nachricht |
|---|---|
| 0 | Sendet $(L,D,a)$ an 1, 17 und 20. |
| 1 | Gibt das Tupel unverändert an 2 weiter. |
| 2 | Ergänzt $s,W$ und schickt $(L,D,a,s,W)$ an 3. An 15 gehen getrennt zwei vorberechnete Beträge. |
| 3 | Liest ausschliesslich die Nachricht von 2. |

Bei 2 liegt $a$ also vor der Wahl von $s$ vor. Bei 3 genügt aus dem Tupel neben $a$ der aus $D,s$ berechenbare Wert $j_2$. Umgekehrt kann man bei vorgegebenem $j_2$ die zusätzliche Nachricht auf $a$ beschränken. Keine neue Kante ist nötig. Die Übertragung einer unabhängigen Zahl bleibt eine zusätzliche Modellannahme. Die frühere Tabelle für $t_3$ wird dabei nicht übernommen.

## Warum die Quelluhren nicht einspringen

Aus den beiden Quelluhren lässt sich $a=p_{17}+p_{20}$ bei 18 und 22 lesen, aus $a=K(\tau_{22}-t_{22})$ auch bei 21. In beiden Zweigen hat 3 jedoch genau die strikte Vergangenheit $\{0,1,2\}$. Die [drei neuen Enden](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/lokal.py) sind maximal und ändern diese Ordnung nicht. Eine erst bei 17 oder 20 getroffene freie Wahl erreicht weder 2 noch 3. Auch eine zufällig frühere Abarbeitung dieser Orte eröffnet keinen Übertragungsweg.

## Kontrolle

`python3 -IBS herkunft21/herkunft.py` im entpackten Hauptverzeichnis ausführen. Der [Prüfer](herkunft.py) vergleicht den ganzen Stamm vor den Enden und prüft die Quellformeln symbolisch. Das nach unten abgeschlossene Teilstück $\{0,1,2,3,17,20,22\}$ hat je Zweig 38 zulässige Geburtsfolgen. In zwei kommt 3 vor beiden Quelluhren, in 18 nach 22. Das sind Anzahlen, keine Wahrscheinlichkeiten. Je Zweig prüfen 18 Läufe der ursprünglichen Funktion die Nachrichten und den Anschluss an [I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/frueh.py) an den Grenzen und Mittelpunkten für $D,a$ in zwei Geburtsfolgen. Die allgemeine Aussage folgt aus den Elternmengen und den Übergaben in der Tabelle. Eine physische Realisierung und eine autonome Erzeugung von $a$ bleiben offen. **P3 bleibt auf HOLD.**
