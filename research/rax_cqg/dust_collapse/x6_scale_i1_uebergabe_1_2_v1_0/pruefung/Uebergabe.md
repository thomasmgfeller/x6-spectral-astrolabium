# I1.23 · Wann gelingt die lokale Übergabe?

## 1. Vertrag und notwendiger Energiezufluss

Wir verwenden die offenen Zweige N25 und N26 aus [I1.22](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3232d950d41bf4af602e2842868dac1e3245d49b/research/rax_cqg/dust_collapse/x6_scale_i1_traeger_0_1_v1_0/pruefung/Mechanik.md). Setze $u=w_1$, $w=w_2$, $A=t_1-t_0$, $T=t_2-t_1$. Die Nennwerte sind $u=w=1/8$, $A=1$ und

$$
L=1+32/2^{21}=65537/65536,\qquad T=L.
$$

Die Länge L und die Gewichte sind im frühen Modell fest vorgegeben. Sie sind Geräteparameter vor dem Versuch. Die Mechanik fragt während des Laufs weder die tatsächliche Ankunftszeit noch die spätere Schalterwahl ab. Die virtuelle Gewichtsvariation betrachtet eine Familie von Geräten in einer offenen Umgebung der positiven Nennwerte.

Wir ersetzen nur die Summanden $-uA^2/2$ und $-wT^2/2$. Die Kopplung 02 mit Koeffizient −9, die konstanten 19er-Terme und alle anderen Beiträge bleiben unverändert. Die neue erste Strecke ist genau die von I1.22. Eine autonome Hamiltonsche Strecke mit verschwindenden kanonischen Randimpulsen liefert an ihren Uhren die Reaktionen $+H$ und $-H$. Das folgt durch Variation der verschobenen Grenzen, mit Randterm $p\,\delta q-H\,\delta t$ am Ende und umgekehrtem Vorzeichen am Start. Gleiches gilt für fest variierte Randlagen. Bei verbundenen Freiheitsgraden genügt im Inneren Impulsstetigkeit.

Auf 01 kommen $H_{01}=u$ an. Für die alte Last an 2 braucht es $H_{12}=wL$. Damit ist in dieser Klasse der Nettobedarf am Schnitt zwingend

$$
R=wL-u=1/524288.
$$

Eine passive, vollständig geschlossene Fortsetzung desselben Zustands mit unveränderter Energie und ohne weitere Beiträge ist ausgeschlossen. Sie würde $\Delta J_1=-R$ und $\Delta J_2=+R$ ergeben. Information über die Richtung ändert diese Bilanz nicht. Der Satz bindet nur die beschriebene Klasse. Ein geänderter Randterm mit expliziter Uhrabhängigkeit, eine mitvariierte externe Stütze oder veränderte übrige Kanäle müssen neu bilanziert werden.

## 2. Konstruktion mit offener Energiezufuhr an 1

Der ruhende erste Zeiger $y$ hat Länge eins. Seine zweite Komponente ist nichtnegativ. Der Takt $z$ läuft mit Geschwindigkeit 1. Wir übernehmen beide samt Impulsen und Massen. Der alte Sender ist bereits entkoppelt. Neu an 1 sind ein leerer zweiachsiger Zeiger $q=0$ und ein geladenes Speicherkoordinatensystem mit einer Achse $r=0$, beide in Ruhe. Die lokale Vorbereitung liefert die Energie R als Eingang am Schnitt. Das ist eine Randvorgabe. Die Wirkung zur Erzeugung dieses Eingangs wird in Abschnitt 5 getrennt untersucht.

Mit $\mu=969969/2786752$, $E=wL$, $C=E-u/2$ und $m=\mu E L^2$ ist die Lagrangefunktion

$$
\mathcal L=\tfrac u2(\dot z^2+\dot r^2)+\tfrac{\mu u}2|\dot y|^2+
\tfrac m2|\dot q|^2-u\dot z-V.
$$

Der Randterm setzt den von I1.22 übernommenen kanonischen Impuls $p_z=u(\dot z-1)$ fort. Der mechanische Impuls ist $u\dot z$. Alle sechs Massen sind positiv. Die Energie ist die Summe der vier quadratischen kinetischen Terme und V.

B, der Abschneider $\chi$ und das Hubprofil f sind exakt die Polynome aus I1.22. Die Funktion $B$ steigt auf dem Einheitsintervall glatt von 0 auf 1 und bleibt ausserhalb konstant. Für $s=(z-1)/L$ seien $F=f(s)$, $v=\partial_z F$, $a_z=\partial_z^2 F$, $b=B(32s-1)$, $h=B(32s-30)$. Die beiden Fenster liegen vor und nach der Bewegung. Mit $k=48$ definieren wir

$$
\begin{aligned}
g(y)&=2y/(1+|y|^2),\qquad e=q-Fg(y),\\
P(y)&=\chi((|y|^2-1)^2)\,[1+(|y|^2-1)^2],\\
V_0&=uP(y)/2+R\chi(r^2)(1+r^2)+mk^2|q|^2\chi(|q|^2)/2,\\
U&=C+m[-v^2|g|^2/2-a_z g\cdot e+k^2|e|^2/2],\\
V&=(1-b)V_0+(b-h)\chi(|e|^2)U+hCP(q).
\end{aligned}
$$

Der Abschneider ist $\chi(d)=1-B((64d-1)/3)$. Es gibt keinen externen Schaltplan. Die Potenziale sind mindestens dreimal stetig differenzierbar. $|g|\le1$ und $Dg$ ist beschränkt. Auf dem Träger der Abschneider sind die zugehörigen Polynomargumente beschränkt. Damit sind alle Kräfte beschränkt. Durch quadratische Ergänzung gilt

$$
U\ge C-\tfrac m2(v^2+a_z^2/k^2)> C-0{,}4275 E.
$$

Hier wurden $|v|\le32/(21L)$ und $|a_z|\le(32/21)(32/7)(5/2)/L^2$ benutzt. Für $R>0$ gilt $C>E/2$. Der Hamiltonian ist nichtnegativ, die reguläre Anfangswertlösung global eindeutig. Die besondere Abhängigkeit des Speichers von u und w ist ein Zusatzpostulat. Der Vorrat wird weder aus der Kausalordnung abgeleitet noch während des Laufs angepasst.

## 3. Lösung und vollständige Bilanz der vorbereiteten Strecke

Für $|z_1-1|\le1/64$ und $|T-L|\le1/128$ beginnt die zweite Strecke in der ersten Ruhezone und endet bei $s\ge31/32$. Das ist z. B. bei $|A-1|\le1/128$ und einem anfänglichen Taktversatz bis 1/128 erfüllt. Für Laufzeit $\tau$ seit 1 gilt

$$
z=z_1+\tau,\quad r=0,\quad y=y_*,\quad q=F y_* .
$$

Denn $g(y_*)=y_*$ und $Dg(y_*)=I-y_*y_*^T$. Im inneren Bereich verschwindet der Gradient nach y, weil alle Beiträge parallel zu $y_*$ vor der Projektion sind. Die partiellen z-Terme $-mv a_z$ und $+ma_z v$ heben sich auf. Die Kraft auf q beträgt $ma_z y_*$. Auf der ersten Rampe für b ist $V_0=U=C$, auf der letzten für h gilt $U=CP(q)=C$. Alle Ortsgradienten verschwinden dort auf der Bahn. Die gesteuerte Umlagerung leistet netto null Arbeit am Takt. Beim ersten Übergang ändern sich die Anteile um $-u/2,-R,+C$, beim letzten um $-C,+C$. Der Speicher r bleibt mechanisch in Ruhe und sein Potenzial wird abgebaut. Der Nullpunkt des Gesamtpotenzials wird nicht nachträglich verschoben.

| Grösse | Bei 1 | Im Hub | Bei 2 |
|---|---:|---:|---:|
| Taktenergie | $u/2$ | $u/2$ | $u/2$ |
| Bewegung von y und r | 0 | 0 | 0 |
| Bewegung von q | 0 | $mv^2/2$ | 0 |
| Potenzial | $u/2+R$ | $C-mv^2/2$ | $C$ |
| Gesamt | $E$ | $E$ | $E$ |

Die Zeigerleistung $mv a_z$ wird dem Potenzial entnommen. Keine Wärmeabfuhr und kein Bremsimpuls sind in diesem idealen Betrieb nötig. Der Takt trägt durchgehend mechanischen Impuls u und am Ausgang Energie $u/2$. Ein späterer Stopp müsste beides übernehmen. Der Impuls von q ist $mv y_*$ und kehrt nach dem Hub auf null zurück. Für die beiden Zeiger ist der Gesamtdrehimpuls wegen gemeinsamer Rotationssymmetrie erhalten. Die Lagen sind interne Koordinaten mit festem Ursprung. Eine freie räumliche Apparatur mit Translationsimpuls wird nicht modelliert.

Ab der Ablösung sind y und r frei. Die alte Anzeige bleibt ideal in Ruhe, ihre Information wurde nicht gelöscht. Nur q und der Takt werden bei 2 benötigt. Der Empfänger liest $a=1{,}5\cdot10^{-9} q_1/(1+q_2)$. Die Kopie benötigt keine Kenntnis des ursprünglichen a. Ein unbekannter alter Inhalt des Zielzeigers wird nicht verarbeitet.

## 4. Prüfung der vollständigen Wirkung

Mit $I_f=\int_0^1 (f')^2=1393376/969969$ ist $m I_f/L=wL^2/2$. Daher

$$
I_{01}^{neu}=u(1/2-A),\qquad
I_{12}^{neu}=-ET+mI_f/L,\qquad
\Delta I=\tfrac u2(A-1)^2+\tfrac w2(T-L)^2 .
$$

Dabei wurden die Bewegungsgleichungen und die kanonischen Impulse an beiden Rändern berücksichtigt. Am Schnitt stimmen die Impulse von y und z überein. Das alte x bleibt entkoppelt. Die neuen Achsen beginnen mit Impuls null. Die Variation der gemeinsamen Taktphase liefert null. Setze $d=A-1$, $e_T=T-L$. Dann

$$
(\Delta J_0,\Delta J_1,\Delta J_2)=(-ud,ud-we_T,we_T),\qquad
(\partial_u\Delta I,\partial_w\Delta I)=(d^2/2,e_T^2/2).
$$

Beim Nennwert sind sämtliche ersten Differenzen null. Insbesondere bleibt die formale Gewichtsantwort an 1 bei −10 und an 2 bei $-[19-9(1+L)^2+L^2]/2$. Die Differenz der zweiten Ableitung nach $t_1$ ist $u+w=1/4$. Gleiche Zeitfehler beider Strecken können sich bei 1 verdecken, während die äusseren Antworten abweichen.

Die gesamte alte Ausgangssumme bei 1 ist 3,590. Auf jeder betrachteten Lösung beträgt der Rest ausser 12 genau $3{,}590-wL$. Damit folgt $J_1=(3{,}590-wL)+E-u=3{,}465$. Das [Prüfprogramm](pruefung.py) rekonstruiert die vollständige Zeile inklusive der offenen Enden aus beiden Gleichungssystemen. Die unveränderten Quellen, Hilfsimpulse und übrigen Uhren folgen aus der Unabhängigkeit der Wirkungsdifferenz von allen anderen Variablen. Es ist ein Fortsetzungsnachweis der alten Lösungen. Weitere Randwertlösungen sind möglich.

## 5. Wer trägt den Vorrat?

**Offener Eingang.** Die Rechnung oben zählt die bei 1 über die Systemgrenze gelieferte Energie R. Sie umfasst keine frühere Weltlinie des Speichers. Der Impuls des vorbereiteten ruhenden Speichers ist null. Ein realer Liefermechanismus müsste seine eigene Wirkung angeben. Die Vorgabe $j_1$ ist eine Reaktion und für sich kein Energiebeleg.

**Zusätzlich von 0 mitgeführter Speicher.** Ist der Vorrat schon zwischen 0 und 1 in Ruhe mit der Energie R geladen, liefert er die zusätzliche Wirkung $-RA$. Bei unverändertem Rest ergeben sich für die drei Uhrableitungen $(+R,-R,0)$ und für die Gewichte $(A,-LA)$. Die geschlossene Vorladung zerstört die Übereinstimmung. Ein blosses Weglassen dieses Terms wäre eine Bilanzlücke. Bei gewichtsunabhängig festgehaltener früherer Energie entfallen deren Gewichtsableitungen, die Uhrlast bleibt.

**Geändertes Speichergesetz.** Auch im offenen Modell darf man bei der virtuellen Variation nicht stillschweigend $R$ als Zahl einfrieren. Ersetzt man nur im Anfangspotenzial $wL-u$ durch den festen Nennwert, bleibt die Sollbahn am Nennpunkt gleich. In der ersten Variation kommt aber $(L\,\delta w-\delta u)\int(1-b)\,dt$ hinzu. Bei $z_1=1$ ist das Integral $3L/64$, weil die Stufe symmetrisch ist. Die Annahme über die Gewichte ist prüfbar.

**Mögliche Umbuchung.** Ein zusätzlicher Gegenbeitrag $+RA$ würde den mitgebrachten Vorrat formal genau aufheben. Ohne Nachweis eines vorhandenen, entsprechend reduzierbaren Kanals wäre das eine neue Randwirkung. Sie wird nicht in den Befund eingerechnet.

## 6. Störungen und Reichweite

Ein gedrehter Einheitszeiger hat dieselbe Energie und wird exakt in der falschen Richtung kopiert. Bei einer anfänglichen Verschiebung des leeren Ziels um $10^{-6}$ ist die Zusatzenergie $mk^2 10^{-12}/2$. Die [numerische Gegenrechnung](simulation.py) zeigt eine messbare Rückwirkung auf y. Für einen Taktfehler $\delta\dot z$ ändern sich Eingangsenergie und mechanischer Impuls um $u(\delta\dot z+\delta\dot z^2/2)$ und $u\delta\dot z$. Der Takt muss schon mit diesem Fehler eintreffen oder einen Stoss erhalten. Die gestörten Endimpulse sind nicht mehr null. Dann genügt es nicht, die Energiedifferenz als gesamte Variation zu melden. Die numerischen Versuche sind Anfangswerttests, keine neu gelösten stationären Gesamtlösungen.

Modus L, $1941\le D\le1942{,}75$, $W=2049$, beide vorab festgelegten Hilfsuhrenpaare und die Schalterwahl aus I1.21 bleiben erhalten. Die 1206 Vergleiche benutzen D separat und exakt. Die physische Übermittlung von D, die Auswahl der Verbindung, eine tatsächliche Messung und die Weitergabe von 2 nach 3 sind nicht Bestandteil des Geräts. Die Hilfsuhren werden nie angepasst. Die rationalen Identitäten tragen die Aussagen auf dem Kontinuum. Die Gitter und die numerische Integration dienen als interne Kontrollen. P3 bleibt auf HOLD.
