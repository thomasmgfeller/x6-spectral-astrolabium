# Was sich vom früheren Impulsspeicher übernehmen lässt

## Feldreaktion und mechanischer Impuls

Für einen Nachfolger $z$ von Leser 18 mit alter Vergangenheit $J^-[18]$ liefert die Fortsetzung aus [#581](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/581) die dimensionslose Zusatzwirkung

$$
G=-\frac{\eta}{2}F_z,\qquad F_z=19+\sum_i b_i d_i^2,\qquad d_i=t_z-t_i.
$$

Die aktiven Adressen sind $i=(2,15,16,17,18,20)$ mit $b=(-8,16,-9,-9,1,-9)$. Die negativen partiellen Ableitungen nach den sechs früheren Zeitwerten und der Zielzeit sind

$$
j_i=-\eta b_i d_i,\qquad j_z=-\sum_i j_i.
$$

Für die vollständige Liste gilt $\sum j=0$ und $\sum t j=\eta(F_z-19)$. Bei $F_z=0$ beträgt das Moment $-19\eta$. Es ist keine mechanische Energie. Unter $t_z=t_z((t_i)_{i\prec z})$ mit $F_z=0$ ist auch $G$ identisch null. Die totale Ableitung nach einer früheren Uhr verschwindet deshalb. Eine mechanische Auswertung der partiellen Ableitungen muss die Zielreaktion eigens führen.

[#553](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_gegenkraft_v0_1/pruefung/Nachweis.md) §§3–4 postuliert eine normierte Übertragung auf lokale Kopien früherer Werte. Die fortgeschriebenen Impulse gehören dem Empfänger. Ein früherer Eintrag wird nicht mitvariiert. Ein solcher Übergang ist eine zusätzliche Vorschrift. An einem alten Pflichtort würde die geschlossene S1-Gleichung weiterhin den verschwindenden Reaktionszuwachs verlangen.

## Mechanische Bilanz unter eigenen Annahmen

Je Paar mit $r_i=\eta b_i$ kann man eine Feder mit $K_f>0$, $K_f+r_i>0$ und Gegenkopplung $K_f r_i/(K_f+r_i)$ einsetzen. Ihre stationäre Auslenkung ist $j_i/K_f$. Die sechs Federn speichern $C=\sum_i j_i^2/(2K_f)$. Die Zielreaktion ist der Gegenanteil derselben sechs Kontakte. Sie benötigt beim Zählen der Federenergie keinen siebten Paarterm.

[#554](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_impulsspeicher_v0_1/pruefung/Nachweis.md) §§1–4 setzt getrennte Rotorwinkel und unveränderliche Kopien ein. Bei positiven Trägheiten $I_a$, normierter Übersetzung der Liste in einen Impuls und $0\le\rho\le1$ sei

$$
E(P)=\frac12\sum_a P_a^2/I_a,\quad W=E(P+j)-E(P).
$$

Alle Impulsträger einschliesslich der Zieladresse gehen in $E$ ein. Ein zusätzlicher Gegenrotor hätte hier bei vollständiger Liste Zuwachs null. Die drei Phasen sind gemeinsames Spannen, lineare Übertragung und Entspannen. Für genau dieses Programm gilt mit Vorrat $V$ und Mindestreserve $V_{\min}>0$

$$
V\ge V_{\min}+C+\max(0,W),\qquad
\Delta V=-W-\rho C,\qquad \Delta Q=\rho C.
$$

Die Sperre ist am Eingang zu prüfen. Während der linearen Übertragung ist $E(P+u j)$ konvex in $u\in[0,1]$. Deshalb genügen die beiden Endpunkte zur Kontrolle dieser Phase. Die bisherige X6-Wirkung bestimmt weder $I_a$ noch $K_f$, Übersetzungsfaktor, Reserve, Verlustanteil oder die Umrechnung in physikalische Energie. Bei festem $j(\eta)=\eta v$ und Start aus Ruhe wächst die kinetische Energie ohne Entladung wie $E(v)(\sum_k\eta_k)^2$.

## Rückgewinnung und Grenzen

| Quelle | Übertragbarer Befund | Voraussetzung |
|---|---|---|
| [#555](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_entladung_v0_1/pruefung/Nachweis.md) §§4–6 | Gegenläufige Rotoren desselben Sektors mit Impulsen $a<0<b$ können bei Einheitsträgheit durch Austausch $\sigma=\min(-a,b)$ die Energie $\sigma(b-a-\sigma)$ zurückgeben. Bei sieben Rotoren und Summe null genügen höchstens sechs solche Eingriffe. | Ideale Paarwahl, verlustfreie Schaltung und Stopp am ersten Nulldurchgang. Die Winkel und Messdaten werden dabei nicht zurückgesetzt. |
| [#556](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_schaltung_v0_1/pruefung/Nachweis.md) §§3–6 | Bei einem Schaltprofil $s$ und konstantem kanonischem $P$ stellt der Weg zurück zu $s=0$ den mechanischen Impuls $\Pi=P+sJ$ wieder her. Die Wärme bleibt. | Bei frei mitbewegten Feldern $x$ lautet die zusätzliche Rückwirkung auf die Feldzeilen bei Einheitsträgheit $s(DJ)^\top\Pi+h\nabla C$. Die dortige Wirkung enthält zusätzliche Materialfelder. |
| [#557](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_impulsuebergabe_v0_1/pruefung/Nachweis.md) §§4–7 | Ein weiterer Empfänger und eine einseitige Reibkupplung ermöglichen bleibende Teilübergabe. Schlupfwärme stammt aus den beiden Rotoren. Ein zweiter Abzug vom Vorrat wäre eine Doppelzählung. | Schaltbarriere und Verlustgesetz sind neu gewählt. Die dortigen Kosten gelten nur für diese Programme. |
| [#558](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_zeiteichung_v0_1/pruefung/Nachweis.md) §§1–4 und [#559](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a3e1ef9d5b3c7c4d0a8a66a7b94b5faa8395c8f2/research/rax_cqg/dust_collapse/p3_winkelmessung_v0_1/pruefung/Nachweis.md) §§1–5 | Eine mechanische Dauer benötigt eine eigene Zuordnung zu den X6-Uhren. | Ein Umlauf pro Ereignis lieferte im geprüften Aufbau keinen gemeinsamen konstanten Gang. |

Eine abgeschlossene mechanische Bilanz ab Bereitstellung eines Pakets lässt die Erzeugung der Zelle, Übermittlung der Kopien, Messung, Steuerung und Löschung von Schaltinformation offen. Die früheren Resultate zu Kapazität und Laufzeit betreffen andere Präparationen.
