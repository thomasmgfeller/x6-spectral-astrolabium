# Vorhandene gemeinsame Wirkung und positiver Empfangspunkt

Stand: 8. Dezember 2026. Geprüfter Repository-Stand: `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6`, nach PR #459.

**Ergebnis:** Der vorhandene gemeinsame Kandidat enthält bei festgehaltener Ordnung keine direkte Staub-Skalar-Kopplung. Ein neuer positiver Staubpunkt in der kausalen Zukunft der archivierten Materie kann zugleich die alte stationäre Uhrgeschichte nicht unverändert lassen, wenn deren freie Gleichungen weiterhin gelten. Beide Aussagen sind jetzt durch die unveränderte archivierte Wirkung exakt nachgerechnet. Sie schließen weder eine gemeinsam nachgelöste größere Geschichte noch ein gesondert deklariertes Messgerät aus.

## 1. Welche Wirkung tatsächlich vorliegt

Das in `04_materiewirkung` eingelesene Originalpaket enthält den Kandidaten `CST-DUST-KG-MIN-v0.1`. Sein Vertrag und die Implementierung `model.py` stimmen in folgenden Punkten überein:

\[
S[C,T,w,\Phi]=\hbar\kappa F_4(C)+S_d[C,T,w]+S_\Phi[C,\Phi],
\]

\[
S_d=-\frac12\sum_xw_x\bigl(\Gamma_x[T]+1\bigr),
\qquad
S_\Phi=-\frac12\sum_xv_x\bigl(\Gamma_x[\Phi]+\mu^2\Phi_x^2\bigr),
\]

\[
\Gamma_x[f]
=\frac12\{B(f^2)_x-2f_x(Bf)_x+f_x^2(B1)_x\}
=\frac12\sum_{y\prec x}B_{xy}(f_x-f_y)^2.
\]

Der diagonale Beitrag des Operators hebt sich in dieser Produktform auf. Es gilt `B_xy=a*c_n`, `a=4/(sqrt(6)*ell^2)>0`, `c=(1,-9,16,-8,0,...)`. Die geometrischen Volumengewichte sind positiv; im ursprünglichen Kandidaten ist `v_x=ell^4`. Sie sind nicht die Staubgewichte `w_x`.

`T` ist das geerbte wirbelfreie Staubpotential, `w` ein integriertes Dichtegewicht und `Phi` ein eigenständiges Skalarfeld. `Phi` wird nicht nachträglich zur Staubuhr umgedeutet. Die direkte Staub-Skalar-Kopplung und die Skalar-Selbstwechselwirkung sind im vorhandenen Vertrag ausdrücklich null. Der gravitative äußere Randbeitrag besitzt den Kontrollwert null und den physikalischen Status `NOT_DERIVED`.

Die allgemeine native Staubherleitung steht unverändert in `archiv_wirkung/gemeinsamer_kandidat/inputs/variation_DERIVATION.md`. Dort werden feste äußere Daten und getrennte freie Mengen `F_T,F_w` verwendet. Die endliche Konstruktion ist ein Variations- und Randwertkandidat. Ein qualifiziertes physikalisches Anfangswertproblem ist dort nicht bereits geliefert.

## 2. Was die drei späteren Arbeitsbereiche hinzufügen

| Arbeitsbereich | Tatsächlich vorhandener Bestandteil | Reichweite |
|---|---|---|
| `03_signalfeld` | Effektives Drei-Uhren-Sendergerät, externe skalare Einspeisung und separat deklarierte gerichtete Transportregeln | Die Transportregel wird dort nicht aus dem nativen Staubterm abgeleitet. |
| `04_materiewirkung` | Einlesen des gemeinsamen Wirkungskandidaten, skalare Hesse, Quellen-/Randantwort, native Staubkontaktkontrolle | Im verwendeten leeren Empfänger und Hilfsort sind die relevanten zielseitigen Staubgewichte null. Eine Klemmantwort ist von einer Antwort auf eine frei variierte Quelle getrennt. |
| `05_verklebung` | Vollständige skalare Paarwirkung einschließlich Kreuzintervallen, Schurreaktionen und alten Haltekräften | Eine nur vorwärts ausgewertete Geburt stimmt nicht automatisch mit sämtlichen freien Gleichungen der Gesamtwirkung überein. |

Die aus `04_materiewirkung` folgende skalare Normierung ist `M=L+tI`, wobei `L=-2 H_scalar(mu2=0)` und `t=2mu2/a`. Die dort ausgewerteten skalaren Quellen sind externe Testquellen. Der Wechsel zum retardierten Gleichungsgesetz des Quellenversuchs aus PR #459 bleibt deshalb eine ausdrücklich andere Modellvorgabe.

Im jetzigen Audit werden die früheren Geräteterme nicht verändert. Ein gesondertes kanonisches Gerät kann eine konstruktive Messroute besitzen; seine Kopplung darf nur nicht als bereits vorhandene Staub-Skalar-Mischung dieses minimalen Kandidaten ausgegeben werden.

## 3. Exakte Nullkopplung bei fester Ordnung

Bei festgehaltenem `C`, `v`, `mu2` und unveränderten Randpräparationen zerfällt die Wirkung in getrennte Feldsektoren. Daher gilt

\[
\frac{\partial^2 S}{\partial\Phi_x\partial T_y}=0,
\qquad
\frac{\partial^2 S}{\partial\Phi_x\partial w_y}=0.
\]

Die Ausführung berechnet diese Ableitungen aus der vollständigen archivierten Produktwirkung auf den drei untersuchten Staubordnungen mit je einem zusätzlichen Testpunkt. **Alle 3 962 gemischten Ableitungen verschwinden exakt.** Auch die Feldparität und der homogene Skalargradient bei `Phi=0` werden kontrolliert.

Damit existiert aus diesem Ansatz bei fester Geometrie kein automatisch durch Staubdichte erzeugter linearer skalarer Quellterm. Das Ergebnis setzt festgehaltene Randpräparationen voraus. Es verbietet keine Korrelation durch gemeinsam gewählte Zustände und keine geometrisch vermittelte Kopplung in einer gemeinsamen Historiensumme. Die Wirkungssumme über verschiedene `C` separiert im Allgemeinen gerade nicht in zwei unabhängige Theorien.

Der tatsächliche Skalar-Hessian lautet

\[
H_\Phi=-\frac12D^{\mathsf T}\operatorname{diag}(v_xB_{xy})D-\mu^2V.
\]

Er ist symmetrisch und enthält im hier betrachteten freien Zeilenblock Beiträge zukünftiger Feldwerte. Daraus allein folgt kein allgemeines physikalisches Akausalitätstheorem. Es folgt aber, dass das separat gewählte retardierte Einfeldgesetz nicht schon der vollständige Gradient dieser Wirkung ist.

## 4. Freie und gehaltene native Variablen

Die folgenden Mengen werden aus dem gepinnten Stationaritätssnapshot gelesen. Sie werden nicht aus dem gewünschten Ausgang rekonstruiert.

| Ordnung | Freie alte Uhrorte | Freie alte Dichteorte |
|---|---|---|
| N23 | 4,5,6,11,12,13,14,15,16,17,18,19,20,21,22 | 4,5,6,11,12,13,14,16,18,19,21 |
| N25 | N23-Menge plus 23 | N23-Menge plus 23 |
| N26 | N23-Menge plus 23,24 | N23-Menge plus 23,24 |

Die übrigen alten Variablen sind im jeweiligen Archivvertrag gehalten. Insbesondere sind die späten Endpunkte 24 in N25 und 25 in N26 gehalten. Die leeren Orte 15,17,20,22 haben zwar freie Uhrvariablen, aber keine offene positive Dichtevariation. Anfangs- oder Endranddaten dürfen deshalb nicht durch pauschale Anwendung einer freien Dichtegleichung ersetzt werden.

Die Quelle des Snapshots unterscheidet ausdrücklich Uhrfreiheit, Dichtefreiheit und den Rand. Die archivierten alten Zustände werden hier nicht erneut gemeinsam gelöst. Der nachstehende Satz prüft exakt die **Änderung** ihrer freien Uhrgleichungen und ist damit unabhängig von einer numerischen Nulltoleranz der alten Lösung.

## 5. Relational bestimmter geometrischer Testpunkt

Für jeden Endtyp sei `M` die Menge der Orte, deren archivierte Gewichtsuntergrenze in sämtlichen zugehörigen Zuständen strikt positiv ist. Definiert wird `P=down(M)`. Ein neues maximales Ereignis `r*` erhält genau P als kausale Vergangenheit.

Die aus den Daten ermittelten Mengen sind:

- N23: `M={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,18,19,21}`.
- N25: zusätzlich `23,24`.
- N26: zusätzlich `23,24,25`.

In allen drei Fällen ergibt die Berechnung `P={0,...,n-1}`. Das wurde geprüft und nicht vorausgesetzt. Insbesondere ist 22 zwar leer, aber Vorgänger des positiven Ortes 21. Die skalaren Hilfsorte b,c und die bisherigen Empfänger gehören nicht zu P.

Die Wirkungskontrolle benutzt die Staubordnung plus r*, also 24,26 beziehungsweise 27 Punkte. In einer größeren Skalarordnung mit zusätzlich beibehaltenen b,c und alten Empfängern bleiben die hier abgeleiteten Geburtsterme unverändert: Diese zusätzlichen Orte liegen außerhalb P und erhalten keinen direkten Zusatzkoeffizienten aus der neuen Zeile. `r*` ist in diesem Abschnitt ein geometrischer Testpunkt. Seine positive Materialität ist eine zusätzliche zu prüfende Behauptung.

## 6. Enger Fortsetzungsausschluss für einen positiven neuen Punkt

Weil r* maximal ist, ändern sich die alten Intervallgrößen und alten B-Zeilen nicht. Dennoch ändert sich die gemeinsame Staubwirkung um

\[
\Delta S_d
=-\frac{w_r}{2}
-\frac{w_r}{4}\sum_{y\in P}B_{ry}(T_r-T_y)^2.
\]

Die Ableitung nach einer alten Uhr `T_k` ist

\[
\boxed{
\Delta q_k
=\frac{\partial\Delta S_d}{\partial T_k}
=\frac{w_r}{2}B_{rk}(T_r-T_k).
}
\]

Die vollständige nichtverschwindende neue Zeile auf alten freien Uhrorten lautet:

| Endtyp | Freie alte Uhrorte mit Zusatzlast | Normierte Schichtkoeffizienten `B_rk/a` |
|---|---|---|
| N23 | 21 | +1 |
| N25 | 21;23 | +16;−9 |
| N26 | 21;23;24 | −8;−9;−9 |

Als je ein besonders einfacher Zeuge dienen:

| Endtyp | Alter freier Ort k | Offenes Intervall zwischen k und r* | Exakte Zusatzlast |
|---|---:|---|---|
| N23 | 21 | leer | `+(a*w_r/2)*(T_r-T_21)` |
| N25 | 23 | {24} | `−(9*a*w_r/2)*(T_r-T_23)` |
| N26 | 23 | {25} | `−(9*a*w_r/2)*(T_r-T_23)` |

Bei `a>0`, `w_r>0` und strikter Uhrzunahme `T_r>T_k` ist jede dieser Lasten ungleich null. War die alte freie Gleichung zuvor `q_k=0`, ist die neue Gleichung bei unveränderten alten Uhren und Gewichten `q_k+Delta q_k != 0`.

**Damit ist genau folgende Fortsetzung ausgeschlossen:** Ein einzelner neuer positiver Staubpunkt wird über P angehängt, die komplette alte stationäre Uhr-/Gewichtspräparation bleibt erhalten, und sämtliche bisher freien Uhrgleichungen sollen ohne zusätzliche Kräfte weiter gelten. Auch das Halten des alten letzten Randpunkts beseitigt das Hindernis nicht; die in der Tabelle gewählten Zeugen sind tatsächlich frei.

Der Satz schließt keine gemeinsame Neuberechnung der alten und neuen Variablen aus. Er schließt auch keine andere Randaufgabe, zusätzliche ausdrücklich modellierte Gerätekräfte oder mehrere gemeinsam ausgewertete neue Ereignisse aus. Solche Änderungen sind andere Aufgaben und benötigen ihre vollständigen Gleichungen.

Die neue Uhr- und positive Dichtegleichung werden ebenfalls exakt mitgeführt:

\[
\partial_{T_r}\Delta S_d
=-\frac{w_r}{2}\sum_yB_{ry}(T_r-T_y),
\]

\[
\partial_{w_r}\Delta S_d
=-\frac12-\frac14\sum_yB_{ry}(T_r-T_y)^2.
\]

Ihre gemeinsame positive Lösung wird nicht behauptet oder durch die Invertierbarkeit eines skalaren B ersetzt. Am Atom `w_r=0` verschwinden neue Staubwirkung und sämtliche Uhrlasten. Die Dichteableitung ist dort aber keine offene positive Tangentialgleichung. Ein leerer zusätzlicher Skalarpunkt ist deshalb noch kein positiver materieller Empfänger.

## 7. Rohkoordinaten mit der Konstante 19

Die tatsächlichen N23-Archivgleichungen verwenden Rohuhren y und

\[
D_x^{\rm native}(y)=19+\sum_{y'\prec x}c_{n(x,y')}(y_x-y_{y'})^2.
\]

Die allgemeine Wirkungsherleitung verwendet dagegen `Gamma[T]+1`. Diese Konventionen werden nicht still gleichgesetzt. Bei `B=a*c` ergibt die exakt geprüfte Koordinatentransformation

\[
T=\sqrt{\frac{2}{19a}}\,y
\]

die Identität

\[
\Gamma[T]+1=\frac{D^{\rm native}(y)}{19},
\qquad
\Delta S_d=-\frac{w_r}{38}D_r^{\rm native}(y).
\]

Somit lautet die entsprechende Rohkoordinatenableitung

\[
\Delta q_k^{(y)}=\frac{w_r}{19}c_{n(r,k)}(y_r-y_k).
\]

Ein insgesamt von null verschiedener Faktor einer Rohresidualgleichung ändert deren Nullstellen nicht. Der Audit prüft die hier ausdrücklich benannte Wirkungsnormalisierung und die Transformation symbolisch. Er kalibriert weder die physische Länge ell noch eine positive Ruhemasse. Insbesondere ist das integrierte Dichtegewicht w nicht schon ein separat kalibrierter Staubstrom-Massenwert.

## 8. Ausführung und Reproduktion

`wirkung_pruefen.py` lädt das unveränderte originale `model.py`. Die Produktwirkung wird gegen die Paarform und die Skalar-Hesse gegen die originale Inzidenzform geprüft. Erste Ableitungen werden zusätzlich gegen zentrale Differenzen abgeglichen; wegen des höchstens quadratischen beziehungsweise linearen Polynoms sind diese Differenzen exakt und keine numerische Approximation.

| Kontrolle | Umfang | Ergebnis |
|---|---:|---|
| Direkte Originaldateien, Git-Blob und SHA-256 | 27 | PASS |
| Unveränderte extrahierte ZIP-Dateien | 21 | PASS |
| Gemischte Skalar-/Staub-Ableitungen | 3 962 | exakt null |
| Änderungen aller alten Uhrgradienten | 74 | exakte Identität |
| Zentrale Differenzen einschließlich neuer Uhr und Dichte | 80 | exakte Übereinstimmung |
| Positive Geburt bei unveränderter stationärer Vergangenheit | 3 Endtypen | ausgeschlossen unter den genannten Bedingungen |
| Nullgewicht-Kontrolle | 3 Endtypen | neue Staubuhrlasten null |
| Rohkoordinaten-/Wirkungsbrücke | 3 Endtypen | exakte Identität |

Der lokal vor der Ausführung fixierte Plan steht in `Pruefplan.md` und `PLAN.sha256`. Die algebraischen Erwartungen waren vorab bekannt; es handelt sich nicht um einen empirischen Blindtest. Das Ergebnis steht in `Wirkungsregister.json`.

```sh
python3 -B audit_wirkung/wirkung_pruefen.py
```

Dieser Aufruf wiederholt die Rechnung und vergleicht das vollständige Register, ohne die Originaldaten oder Ergebnisdateien zu ändern. `--write` ist ausschließlich zur bewusst neu erzeugten Referenz vorgesehen.

**Status:** Wirkungs- und Lastaudit PASS; direkte Staub-Skalar-Quelle nicht im bestehenden Kandidaten vorhanden; unveränderte positive Einzelgeburt ausgeschlossen; gemeinsam neu gelöste materielle Fortsetzung NOT_TESTED; P3 HOLD, acht Pilotradien und 60 P3-Prüfpunkte NOT_RUN.

## Originalquellen

Alle Herkunftseinträge mit Repository-Pfad, gepinntem Commit, Git-Blob und SHA-256 stehen in `archiv_wirkung/Herkunft.json`; ZIP-Mitglieder stehen zusätzlich in `archiv_wirkung/Extraktion.json`.

- [Vorhandener gemeinsamer Wirkungskandidat im Quellenarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/04_materiewirkung/quellen/CST_DUST_Gemeinsamer_Skalarwirkungsansatz_v0_1_Pruefpaket.zip).
- [Native Staubkontakt- und Randprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/04_materiewirkung/pruefen.py).
- [Vollständige skalare Verklebung und alte Lastgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/05_verklebung/pruefen.py).
- [Archivierter Stationaritätssnapshot](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6989647968c1ba7aa244e3f6a40b1adf58f6e8c6/research/rax_cqg/dust_collapse/fruehe_geburt_und_quellinformation_v0_1/stationaer/Stationaritaetsdaten.json.gz).
