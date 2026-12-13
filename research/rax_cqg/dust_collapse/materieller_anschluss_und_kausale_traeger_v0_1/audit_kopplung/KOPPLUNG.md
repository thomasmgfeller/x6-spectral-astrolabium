# Materieller Kontakt: vorhandene Wirkung und notwendige Anschlussdaten

Stand: 8. Dezember 2026. Geprüfter Repositorystand:
`1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3` nach PR #460.

## Ergebnis

**Die vorhandene kanonische Zusatzapparatur lässt sich als bedingte Apparatur an einen positiv markierten Ort setzen. Aus der Markierung allein folgt kein gemeinsames materielles Kontaktgesetz.** Die gelesenen Quellen enthalten bereits materielle Uhrgeräte, eine bedingte kotangentiale Randkonstruktion und eine passive materiegewichtete Teststreuung. Ihre Variablen und Gleichungen sind jedoch nicht automatisch diejenigen des kanonischen Feldspeichers. Die Anbindung des vollständigen Feld-Sender-Zeiger-Geräts an die aktuell ausgewählten positiven Stauborte bleibt durch die vorhandenen Eingaben unterbestimmt.

Der neue begrenzte Lauf macht diesen Befund konkret: **12 exakte symbolische Kontrollen bestehen.** Sie bestimmen die vollständigen reziproken Beiträge eines allgemeinen, noch ungewählten Ausdrucks `H=g(w,T)*q*p_D`, den Defekt beim Weglassen der materiellen Impulse, die Folgen einer Feld-Geräte-Identifikation und die notwendigen Ableitungen einer hypothetischen dynamischen Nutzung der passiven Intensität. Sie erzeugen kein neues physikalisches Gesetz und keinen gekoppelten Staublauf. Die sieben verbleibenden Eingaben stehen in [Fehlende_Modelleingaben.json](Fehlende_Modelleingaben.json), die vollständigen Ergebnisse in [Kopplungsregister.json](Kopplungsregister.json).

## 1. Tatsächlich vorhandene Strukturen

### Gemeinsamer Staub-Skalar-Kandidat

Der archivierte Kandidat `CST-DUST-KG-MIN-v0.1` lautet auf festem Causal Set

\[
S=\hbar\kappa F_4(C)
-\frac12\sum_xw_x\bigl(\Gamma_x[T]+1\bigr)
-\frac12\sum_xv_x\bigl(\Gamma_x[\Phi]+\mu^2\Phi_x^2\bigr),
\]

\[
\Gamma_x[f]=\frac12\sum_{y\prec x}B_{xy}(f_x-f_y)^2.
\]

Hier ist `v=ell^4` ein geometrisches Volumengewicht unabhängig von w. T bezeichnet das Staubpotential und Φ ein zusätzliches reelles Skalarfeld. Der Quellenvertrag setzt die direkte Staub-Skalar-Kopplung ausdrücklich auf null. Bei festem C, festen Parametern und unveränderter Randpräparation zerfällt die Wirkung daher in einen T,w- und einen Φ-Teil; die gemischten Φ–T- und Φ–w-Ableitungen verschwinden. Eine mögliche Vermittlung durch veränderte Geometrie wird dadurch nicht ausgeschlossen. Sie wird in diesem Audit nicht konstruiert. Die skalare Wirkungs-Hesse-Matrix des Kandidaten ist symmetrisch; ein zusätzlich eingeführter retardierter Speicher wird dadurch nicht zur nativen Skalar-Evolution. [Quellen: Wirkungsvertrag und Modell][S1]

### Zwei vorhandene Geräte mit verschiedenen Verträgen

Der kanonische Zusatzapparat besitzt unabhängige lokale Paare `(q_i,p_i)` sowie Sender A und Zeiger D. Ein Gate mit Generator

\[
H_{ji}=L_{ji}q_i p_j
\]

erzeugt `q_j += L_ji*q_i`, `p_i -= L_ji*p_j`. Der vorhandene Sender verwendet `H_A=-q_A*p_s`, der Zeiger `H_D=q_r*p_D`. Das ist eine explizite zusätzliche kanonische Struktur. Das Setzen ihres Trägerlabels auf einen Ort mit w>0 ergänzt weder eine w-Abhängigkeit noch eine native Uhrgleichung. [Quelle: kanonische Geräteimplementierung][S2]

Das materielle Uhrgerät hat dagegen bereits gewichts- und uhrabhängige Link-, Speicher- und Lastterme. Ein repräsentativer Link besitzt in seiner reduzierten Uhrnormierung die Form

\[
\kappa_{\rm dev}w_j(\Delta X-g_{\rm clk}\Delta Y)^2
+\delta w_j(\Delta Y)^2.
\]

Hinzu kommen Speicherterme und terminale Lasten. Der Code prüft die Ableitungen nach allen unabhängig gehaltenen Gerätepositionen und ergänzt die freien nativen Uhr- und Gewichtsgleichungen. Diese X-Koordinate ist in den gelesenen Quellen nicht mit Φ oder einem kanonischen q identifiziert. Y bezeichnet hier die alte reduzierte Staubuhr; die Geräteformel darf nicht ohne Normierungsbrücke mit T gleichgesetzt werden. [Quelle: materieller Speicher][S3]

Weitere vorhandene Uhr-Link-Terme umfassen `Delta S=lambda*w_21*x^2` sowie ein Gerät mit Wirkung `w_1*((dx+g*b)^2+(du+a)^2)+w_2*(ex^2+eu^2)`. Auch diese Terme sind keine bereits hergeleiteten Φ-Geräte-Kopplungen. Das zweite Gerät dokumentiert zudem einen begrenzten Ressourcenbefund: Bei fester von null verschiedener nativer Zielkraft und Präparation `p=MOMENTUM/g` beträgt sein positiver X-Wirkungsanteil `MOMENTUM^2/(g^2*w_2)`. Ein immer kleineres g liefert dort keine aufwandsfreie, gleich starke Einwirkung. Daraus wird keine physikalisch kalibrierte Energie abgeleitet. Quellen: [Linkkopplung][S7] und [Impulsspeicher][S4].

### Vorhandene kotangentiale Randkonstruktion

Es wäre falsch, im Repository jede Poissonstruktur zu verneinen. `canonical_boundary_v0_1` konstruiert aus einer stationären Vier-Vorgänger-Wirkung eine lagrangesche Randrelation und ergänzt ausdrücklich kanonische Impulse. Eine bedingte zweitklassige Reduktion führt lokal auf `T*M` mit zwei kanonischen Paaren. Der ursprünglichen stationären Relation entspricht darin eine Nullsektion. Die Quelle beansprucht weder einen daraus abgeleiteten physikalischen Hamiltonian noch eine ausgewählte Dynamik oder Präparation. [Quelle: Randkonstruktion][S5]

Diese vorhandene Konstruktion ist ein möglicher strukturierter Ausgangspunkt. Ihr Transport auf die aktuellen positiven Träger samt Kopplung und Randverklebung ist noch nicht ausgeführt. Die dortige offene positive Dichtekarte schließt außerdem das isolierte w=0-Atom nicht ein. Ein globaler kanonischer Gewichtimpuls `P_w` wird deshalb hier nicht als native Tatsache vorausgesetzt.

## 2. Vollständige bedingte Variation eines gewichteten Kontakts

Betrachtet wird ausschließlich der allgemeine Ausdruck

\[
H=g(w,T)q p_D,
\]

mit unbestimmtem reellem glattem g. q steht zunächst für die kanonische Feldspeicherkoordinate. Eine Identität mit Φ ist zusätzliche Eingabe. λ bezeichnet die integrierte Stärke eines isolierten Impulses; Einheiten, Schaltregel und physikalische Bedeutung werden nicht gewählt.

Die vier notwendigen Ableitungen sind

\[
H_q=g p_D,\qquad H_{p_D}=gq,\qquad
H_T=g_T q p_D,\qquad H_w=g_wq p_D.
\]

Im entsprechenden ersten-Ordnungs-Wirkungsbeitrag `-lambda*H` tragen diese Beiträge das Vorzeichen −λ. **Die letzten beiden Terme dürfen bei freien T,w nicht weggelassen werden.** Sind native Werte am Rand gehalten, entstehen dort separat zu erfassende Randreaktionen. Bei den untersuchten Trägern sind v21 in allen Endtypen und v23 in N25/N26 frei; der terminale Ort v24 in N25 beziehungsweise v25 in N26 hat dagegen gehaltene Uhr- und Gewichtsranddaten. Der [separate Trägeraudit](../audit_traeger/TRAEGER.md) prüft diese Zuordnung. Die dortigen stationären Archivwerte werden nicht zu einer gemeinsamen retardierten materiellen Vorgeschichte erklärt.

Nur unter der **zusätzlichen lokalen Kotangentialannahme**

\[
(q,p),\quad(D,p_D),\quad(T,P_T),\quad(w,P_w)
\]

hat der isolierte Impuls die exakte endliche Karte

\[
\begin{aligned}
D'&=D+\lambda gq,&p'&=p-\lambda g p_D,\\
P_T'&=P_T-\lambda g_T q p_D,&
P_w'&=P_w-\lambda g_w q p_D.
\end{aligned}
\]

q, p_D, T und w bleiben während dieses einzelnen Gates konstant. Deshalb ist die Karte hier nicht lediglich eine lineare Näherung in λ. Die Prüfung ergibt für ihre vollständige 8×8-Jacobi-Matrix exakt `M J M^T=J`.

Lässt man die beiden materiellen Impulsschübe weg, bleiben vier unabhängige unerwünschte Klammern und ihre antisymmetrischen Partner:

\[
\begin{aligned}
\{D',P_T'\}&=\lambda qg_T,&
\{D',P_w'\}&=\lambda qg_w,\\
\{p',P_T'\}&=-\lambda p_Dg_T,&
\{p',P_w'\}&=-\lambda p_Dg_w.
\end{aligned}
\]

Das Register weist alle acht Einträge aus. Bei festgehaltenen **externen Parametern** T,w bleibt die kleinere Karte auf den zwei Geräte-/Feldpaaren kanonisch. Dies ist ein anderer Variationsvertrag. Für den vollständigen offenen Vier-Paar-Vertrag müssen die neuen Beiträge verschwinden, wenn man die alten freien materiellen Gleichungen unverändert übernehmen will. Soll dies bei λ≠0 für alle unabhängigen Geräteeingaben in einer offenen Menge gelten, ist `g_T=g_w=0` notwendig; auf einer zusammenhängenden Karte ist g dann konstant. Sonderpräparationen mit `q*p_D=0` sind davon zu unterscheiden.

Ein konstantes g besitzt in diesem isolierten Gate keine direkte T-/w-Ableitung. Es schließt eine **indirekte** materielle Reaktion über andere bereits spezifizierte Geräte-Materie-Terme nicht aus. Diese Möglichkeit erfordert aber die tatsächliche Identifikation oder Verklebung der Gerätefreiheitsgrade samt ihren Gleichungen; sie entsteht nicht aus einer gemeinsamen Ortsmarkierung.

## 3. Verschwindender mittlerer Impuls genügt nicht

Für unabhängige q und p_D mit `E[p_D]=0`, Varianzen `V_q,V_pD` und fest ausgewertetem `d=g_T` oder `g_w` liefert derselbe bedingte Impuls

\[
\mathbb E[\Delta P]=0,\qquad
\operatorname{Var}(\Delta P)
=\lambda^2d^2(\mu_q^2+V_q)V_{p_D}.
\]

Der Prüfer wertet genau diese Momente symbolisch aus. Die Formel ist eine bedingte Momentidentität für die deklarierte unabhängige Präparation. Sie ersetzt weder eine physikalische Zustandwahl noch die Untersuchung korrelierter Präparationen. Sie zeigt, warum eine verschwindende mittlere Rückwirkung nicht als identisch verschwindende Einwirkung auf jede Realisierung oder jeden Zustand behandelt werden darf. Eine neue Präparation zur Unterdrückung dieser Varianz müsste in der gemeinsamen Geräte- und Ressourcenbilanz stehen.

## 4. Eine Variablenidentifikation verändert die Aufgabe

Für eine allgemeine Konfigurationswirkung `S(q,X,T,w)` bezeichne `E_q,E_X,E_T,E_w` ihre unabhängigen Variationskoeffizienten. Eine erklärte Identifikation

\[
X=h(q,T,w)
\]

führt durch Zurückziehen des Wirkungsdifferentials auf

\[
E_q'=E_q+h_qE_X,\qquad
E_T'=E_T+h_TE_X,\qquad
E_w'=E_w+h_wE_X.
\]

Der Prüfer bestätigt dieselben Beiträge durch die Multiplikatorwirkung `S+eta*(X-h)`, mit `eta=-E_X`. Er prüft die allgemeine erste Variation über unabhängige formale Ableitungskoeffizienten. Insbesondere darf man nicht gleichzeitig die unveränderten alten Gleichungen `E_q=0` und `E_X=0` aus der identifizierten Variation folgern.

Ein exakter algebraischer Gegencheck mit festem `T!=0` verdeutlicht den Unterschied: Für `S=(X-T)^2+q^2`, eingeschränkt auf `X=q`, liegt die reduzierte stationäre Stelle bei `q=T/2`. Die beiden alten unabhängigen Gradienten sind dort `(T,-T)` und nicht null. Das Beispiel ist ein Variationsgegenbeispiel und kein neues Staubmodell.

Auch auf einem **zusätzlich angenommenen** kanonischen Phasenraum reicht die Koordinatengleichheit nicht. Beschränkt man die zwei Paare `(q,p),(X,P_X)` auf `X=kappa*q`, bleiben drei Koordinaten mit einer Zweiform vom Rang zwei. Ihre Nullrichtung in `(q,p,P_X)` ist `(0,-kappa,1)`. Ein passender kanonischer Punkttransform ist

\[
Q=q,\quad R=X-\kappa q,\quad
P_Q=p+\kappa P_X,\quad P_R=P_X.
\]

Eine Reduktion benötigt zusätzlich einen Constraint-/Quotienten- beziehungsweise Dirac-Vertrag sowie den Transport von Randdaten und Zuständen. Die Gleichheit `X=kappa*q` allein bestimmt diese Auswahl nicht.

Bei einer materialabhängigen Kalibrierung `kappa=kappa(w,T)` kommen sogar im bedingten kanonischen Punkttransform die Beiträge

\[
P_T'=P_T+qP_X\kappa_T,\qquad
P_w'=P_w+qP_X\kappa_w
\]

hinzu. Auch hier prüft der Code die gesamte 8×8-Symplektik. Eine Umbenennung der Koordinate ohne Impuls-, Constraint- und Randtransport würde relevante Gleichungen verlieren.

## 5. Die passive Intensität ist vorhanden, ihr dynamischer Kontakt noch offen

Die vorhandene Studie zur Stationsuhr definiert die inkohärente Einfachstreuung

\[
I_r=\sum_{s\prec j\prec r}w_j(G_{js}G_{rj})^2.
\]

Sie ist ausdrücklich eine zusätzliche Testfeldregel bei quellenfreier archivierter Staubwirkung und ausgelassener Apparatrückwirkung. Die Summe enthält die Quadrate einzelner Streuamplituden; sie ist kein kohärentes Quadrat einer Amplitudensumme. Ihr externer Rücklaufkanal verwendet zusätzliche Uhr- und Einbettungsdaten. Die Quelle behauptet dafür keine gemeinsame CST-Wirkungsherleitung. [Quelle: passive Streuung][S6]

Die w-Abhängigkeit des Observablen ist daher eine vorhandene materielle Sensitivität innerhalb dieses Testvertrags. Sie liefert noch keine zugehörigen nativen Bewegungsgleichungen. Nur als weitere **hypothetische** Algebra wird geprüft, welche Beiträge ein Generator `H_I=I_r*p_D` hätte. Mit formalen Amplituden `z_j=G_js*G_rj` wären bei festem Kernel

\[
\frac{\partial H_I}{\partial w_j}=p_Dz_j^2,\qquad
\frac{\partial H_I}{\partial z_j}=2p_Dw_jz_j,\qquad
\frac{\partial H_I}{\partial p_D}=I_r.
\]

Die z_j sind hier formale Transferamplituden und keine bereits identifizierten nativen Φ-Koordinaten. Wenn ein vollständig spezifizierter Kernel selbst von weiteren Variablen abhängt, kommen deren Kettenregelbeiträge hinzu. Der Audit erhebt `H_I` nicht zum vorhandenen oder neu gewählten physikalischen Modell.

## 6. Endliches Register der noch notwendigen Eingaben

| Kennung | Konkreter noch zu liefernder Inhalt |
|---|---|
| M1 | Positiver Träger, kausaler Kontakt-/Auslösezeitpunkt und Fortbestand der gespeicherten Anzeige. Eine retrospektive terminale Auswahl genügt nicht als vergangenheitslokale Schaltregel. |
| M2 | Begründete gemeinsame Variations- oder Poissonstruktur auf den aktuellen Trägern, einschließlich Constraints, positiver Karte und Dichte-Nullatom. Die vorhandene bedingte Randkonstruktion muss dafür tatsächlich transportiert werden. |
| M3 | Verhältnis von kanonischem q, nativem Φ und materiellem X: Kalibrierung, Einheiten, konjugierte Impulse, Reduktion sowie Rand- und Zustandstransport. |
| M4 | Physikalisch begründeter Wechselwirkungsterm, Unterstützung und Schaltregel mit einheitlichen Gesetzen für alle Endtypen. Kein Auswählen von g anhand gewünschter Antwortzahlen. |
| M5 | Sämtliche reziproken Feld-, Geräte-, freien Uhr- und Gewichtsgleichungen sowie separat erfasste Reaktionen gehaltener Randdaten. |
| M6 | Strikte Unterscheidung von `J_w`, `j_phi` und `q_A`; gemeinsame materielle Präparation und Auswahl einer Lösungsfamilie ohne Kenntnis des späteren Pulses oder Endtyps. |
| M7 | Alle zusätzlichen Speicher, gemeinsame Präparation, Kovarianzen, Impulsfluktuationen, Ressourcen und ein physisch begründetes Auslese-/Fehlerkriterium. |

Das Register nennt notwendige Angaben für die deklarierte Anschlussaufgabe. Es ist kein Satz über die einzig mögliche oder mathematisch minimale Parametrisierung aller Kontaktmodelle. Die Reihenfolge legt keine bevorzugte neue Kopplung fest.

## 7. Reproduktion, Quellenumfang und Freigabegrenzen

Aus diesem Verzeichnis genügt

```bash
python3 -B kopplung_pruefen.py
```

Der Standardlauf berechnet die zwölf Kontrollen neu und vergleicht beide Ergebnisdateien lesend. `--write` regeneriert sie ausdrücklich. Er prüft außerdem alle 14 unveränderten Quelldateien einschließlich LICENSE/NOTICE anhand von Dateilänge, SHA256 und Git-Blob-SHA, den Commitpin sowie den Hash des vorab fixierten [Prüfplans](Pruefplan.md). Der Plan wurde nach dem analytischen Entwurf lokal fixiert; dies ist keine externe Vorregistrierung oder verblindete Studie. Die archivierten historischen Quellen werden nicht als eigenständig vollständige Laufumgebung importiert; die neue Reproduktion betrifft die hier angegebenen symbolischen Kontrollen und ihre Quellenidentitäten.

Die Suche umfasste die genannten Hauptquellen und sechs gezielt inventarisierte Nachbarstudien: `canonical_boundary_v0_1`, `minimal_scalar_action_v0_1`, `n17_materiekopplung_strom_und_schalen_v0_1`, `n23_linkkopplung_und_radiusgrenze_v0_1`, `n23_stationsuhr_und_materieecho_v0_1` und `n19_materieller_impulsspeicher_vor_dem_sender_v0_1`. Ausgewählte relevante Originale wurden unverändert archiviert. Es wird keine erschöpfende Prüfung aller Repositorydateien behauptet. Alle Pfade und Identitäten stehen in [Quellen.json](Quellen.json).

**PASS betrifft diese algebraische Reproduktion.** Der physikalische Kontaktstatus bleibt `UNDERDETERMINED_BY_INSPECTED_EXISTING_MODEL`. Es wurde kein konkretes g gewählt, kein neues natives Kontaktgesetz eingeführt und kein physikalischer Phasenraum hergeleitet. Der neue gekoppelte Materielauf ist `NOT_RUN`. Ein physischer Materietransfer, eine qualifizierte Detektion oder eine Klassifikation sind nicht nachgewiesen. P3 bleibt **HOLD**, die acht Pilotradien und 60 Prüfpunkte bleiben **NOT_RUN**. Arealradius und Massenkalibrierung werden hier nicht bestimmt. Der bereits abgeschlossene enge Ausschluss einer positiven Einzelgeburt bei unveränderter Vergangenheit wird nicht als offene Route wieder eingeführt.

[S1]: quellen/wirkung/action_contract.json
[S2]: quellen/kanonisches_geraet/sonden.py
[S3]: quellen/materielles_geraet/speichermodell.py
[S4]: quellen/n19_materieller_impulsspeicher_vor_dem_sender_v0_1/geraet.py
[S5]: quellen/canonical_boundary_v0_1/DERIVATION.md
[S6]: quellen/n23_stationsuhr_und_materieecho_v0_1/Herleitung.md
[S7]: quellen/n23_linkkopplung_und_radiusgrenze_v0_1/Herleitung.md
