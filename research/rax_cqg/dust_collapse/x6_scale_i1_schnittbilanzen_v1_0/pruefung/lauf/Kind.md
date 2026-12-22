# Kind und Enduhr aus vergangenheitsabhängigen Grössen

## Exakte Rechnung

Die [Rechnung am Rand](../schluss/schluss.md) setzt Uhr und Gewicht des Hauptkindes als schon gegeben voraus. Wir entfernen jetzt auch diese beiden Tabellenwerte. Als Vorarbeit dient die Eliminierung in [I1.7, Abschnitt 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/drittes.md). Die [lokale Vorschrift](geburt.py) und die [Prüfung über vollständige Quader](band.py) erweitern sie auf den konkreten Vorwärtslauf mit frei geteilten Zeiten.

Es gelte die feste Regel der Referenz. Bei 21 sind $m=(3+s)/2$ gleichartige Hauptkinder mit den direkten Eltern 4, 5, 6, 21 angefordert. Das Kind kennt s. Der Gesamtanteil der Enden ist $H=2^{-20}$. Beide Enden erhalten alle Kinder als direkte Eltern. Es gibt keine weiteren Nachfolger der Kinder und keine anderen Nachfolger von 21. Insbesondere entsteht zwischen 21 und einem Ende nur die Gruppe der m Kinder. Diese strukturelle Zusicherung bestimmt bereits $b=c_{21,A}=c_{21,B}$ als −9 bei einem und 16 bei zwei Kindern. Sie ist eine zusätzliche Regel für erlaubte Fortsetzungen. Die Kenntnis von b allein erzwingt die Zusatzeltern 11 und 13 nicht.

Jedes Hauptkind h ermittelt aus der eigenen Vergangenheit $c_i=c_{ih}$, $A=\sum c_i$, $B=\sum c_i t_i$, $C=19+\sum c_i t_i^2$. Im Modell ist $A>0$. Die Gleichung $F_h=0$ ist $Au^2-2Bu+C=0$ und $G_h=Au-B$. Wegen $J_h=0$, positiver Gewichte und strikt späterer Endzeiten muss $G_h>0$ gelten. Damit bleibt genau

$$
 u=(B+\sqrt{B^2-AC})/A,\qquad G=\sqrt{B^2-AC}.
$$

Die Kinder haben identische Vorgeschichten. Folglich haben sie dieselbe Uhr. Ihre J-Zeilen ergeben $w_h G=H(T-u)$ mit $T=(t_A+t_B)/2$. Daher haben sie auch dieselben Gewichte. Die zweite hierfür benötigte Gleichung erhält man aus $J_{21}=0$. Mit $x=u-t_{21}$ folgt

$$
 m w_h x + bH(T-t_{21})=w_{21}G_{21},\qquad
 w_h=\frac{w_{21}G_{21}-bHx}{mx+bG}.
$$

Die rechte Seite verwendet nur die Vergangenheit und die Zusicherungen der Regel. $G_{21}$ lässt sich am Ort 21 auswerten. Die Sonderkopplung von 22 nach 21 gehört dazu. Bereits $G>19$ und $1<x<1.5$ sichern im exakten Referenzfall die Nennertrennung. Der Test der endlichen Fassung ergibt $|mx+bG|>177$ für N25 und $>319$ für N26. Die mittlere Endzeit ist nun $T=u+w_hG/H$. Die Ausgänge empfangen je einen der komplementären Versätze $\eta,-\eta$ und bilden $t_A=u+(1+\eta)w_hG/H$ und $t_B=u+(1-\eta)w_hG/H$ für $|\eta|<1$. Die Gleichteilung $\eta=0$ ist ohne Unterscheidung möglich. Zwei freie unabhängige Ziehungen würden die exakte Summenbedingung im Allgemeinen verletzen.

Bei exakten inneren Referenzfeldern ist die Rekonstruktion exakt. Der Schluss hängt von den übernommenen Feldern ab. Die Regel beweist für beliebige Präparationen weder, dass Lösungen existieren, noch, dass die anderen Gleichungen automatisch erfüllt werden.

## Kontrollierte Näherung

In [probe.py](probe.py) stammen die früheren Felder aus der I1.6-Präparation und ihren Polynomen. Die Einträge ab Rolle 23 sind vor der lokalen Berechnung ausgeblendet. Die [Geburtsfunktionen](geburt.py) enthalten keine Dateizugriffe. Nach dem Lauf werden die Gleichungen aus der ganzen Ordnung neu berechnet. Das Testgerüst kennt den vollständigen Fall. Die lokale Rechnung erhält die Teilordnung unterhalb des jeweiligen Kindes, die dortigen Zeiten, das Gewicht bei 21 und s. Bei der Gewinnung der beiden Zeitwerte wird keine Aussage über das Ausbleiben einer späteren Geburt aus dem Schweigen eines Senders abgeleitet.

Die Quadratwurzel wird mit ganzzahliger Rechnung auf 68 Nachkommastellen nach unten eingeschlossen. Die exakten rationalen Rechenschritte erfüllen $J_h=J_{21}=0$ auch mit der so gerundeten Kinduhr, weil G dazu konsistent berechnet wird. Der Fehler in $F_h$ liegt unter $10^{-65}$.

Die uniforme Kontrolle in [band.py](band.py) vergleicht mit dem Kindpolynom $u_0,w_0$ aus I1.6. Setze $x_0=u_0-t_{21}$, $G_0=A u_0-B$, $\delta=u-u_0$, $d=m(x_0+\delta)+b(G_0+A\delta)$. Die Norm eines Polynoms ist die Summe der absoluten Koeffizienten in normierten Eingängen, jeweils vom Betrag höchstens eins. Sie liefert eine obere Schranke für den Betrag. Wegen $F'_h>38$ in der geprüften Umgebung gilt $|\delta|\le\|F_h(u_0)\|/38+10^{-68}$. Mit $R=w_0(mx_0+bG_0)+bHx_0-w_{21}G_{21}$ folgt exakt

$$
 d(w_h-w_0)=-R-[(m+bA)w_0+bH]\delta .
$$

Die Änderung der Kinduhr bleibt unter $2.73\cdot10^{-30}$, die des Gewichts unter $3\cdot10^{-31}$. Für den direkten Vergleich mit dem alten Endpolynom $T_0$ definiere $r=H(T_0-u_0)-w_0G_0$, $s'=mw_0x_0+bH(T_0-t_{21})-w_{21}G_{21}$. Dann

$$
 Hd(T-T_0)=m[(x_0+\delta)(H\delta-r)+w_0\delta(Ax_0-G_0)]-s'(G_0+A\delta).
$$

Nach Zusammenfassen vor der Intervallschätzung bleibt $|T-T_0|<1.36\cdot10^{-25}$. Dies ist ein Vergleich mit dem alten Polynom. Der getrennte Vergleich mit der aus den alten Kindfeldern neu berechneten Mitte aus [schluss.py](../schluss/schluss.py) ergibt $<5.89\cdot10^{-24}$. Die Reaktionsfehler jener Rechnung steigen in den verbleibenden Zeilen um weniger als $10^{-27}$. Die identischen Endspalten lassen den Versatz exakt wegfallen. Bei 17 und 20 sind auch die Kindspalten identisch. Im Differenzrest bleibt deshalb nur ein Faktor $16m|t_{17}-t_{20}|\,|w_h-w_0|$ übrig. Mit den bisherigen Normschranken gilt so überall $|R_J|<6.91\cdot10^{-21}$, $|F|<1.8\cdot10^{-27}$ für geschlossene Zeilen und $|R_{20}-R_{17}|<5.01\cdot10^{-42}$.

## Vergleich der beiden Schnittwerte mit der exakten Referenz

Die mitgerechnete [I1.9-Kontrolle](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/vorlauf.py) gibt $|\Delta t_3|<1.71\cdot10^{-24}$ und $|\Delta w_{19}|<4.6\cdot10^{-25}$ für die früheren Polynome. Der [Schnittnachweis](../ref/Schnitt.md) liefert $|\beta|<39$, die Steigungsschranke 400 für den Beitrag bei 3, $|g|<16$ in U und Fehler unter $10^{-55}$ bzw. $10^{-52}$ für die ursprünglichen Tabellenzeiten 16 und 19. Die sieben möglichen J-Reste tragen höchstens $7r$ zu Q und $112r$ zu K bei, $r=6.91\cdot10^{-21}$. Der Fehler aus den beiden Zeiten wird mit $125[34(10^{-55}+10^{-52})+10^{-55}]$ eingeschlossen. Die endliche Auswertung von $\gamma$ ändert den Koeffizienten um weniger als $3\cdot10^{-53}$. Wegen $|J_i|<20$ in U, der absoluten Kopplungssummen bis 34 und der Zeitgrenzen 0 bis 5 liegt der Einfluss auf K unter $3\cdot10^{-49}$.

Damit sind die Abstände der tatsächlichen vollständigen Endlesen vom exakten Referenzschnitt in allen sechs Quadern kleiner als $3.64\cdot10^{-18}$ bei Q und $7.75\cdot10^{-19}$ bei K. Die genannten Fehlergrenzen gelten im Modell. Eine entsprechende experimentelle Auflösung ist nicht belegt.
