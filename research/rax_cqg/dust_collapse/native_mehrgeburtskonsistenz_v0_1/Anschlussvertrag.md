# Anschlussvertrag: bedingte native Randrelation der vorhandenen Mehrgeburtsblöcke

**Status: NEXT_CONTRACT_NOT_RUN.**

Stand: 8. Dezember 2026, Europe/Zurich. Dieser Vertrag beschreibt genau einen
begrenzten Folgelauf. Er gehört nicht zu den bereits ausgeführten Prüfungen von
`native_mehrgeburtskonsistenz_v0_1`. Quellenstand bleibt der veröffentlichte
PR #461, Commit `e02a0df9b43ae70808d640923b0e4f65336d8b6c`.

## 1. Abgeschlossene Frage und erhaltener negativer Quellenbefund

Der heutige Konsistenztest ist abgeschlossen. Die vorhandenen positiven
N25-/N26-Erweiterungen lassen sich unter dem benannten Vertrag nicht an eine
vollständig unveränderte, auf den alten freien Richtungen stationäre
N23-Belegung anschließen. Dieses bedingte Urteil lautet
`EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT`. Der Folgelauf soll diesen
Ausschluss weder erneut rechnen noch durch eine zusätzliche Kraft reparieren.

Die ursprüngliche Identitätsbehauptung über den Kernel bleibt
**FAIL_GEOMETRIC_KERNEL_IDENTIFICATION**. Sechs verschiedene alte Paargewichte
weichen in allen drei Ordnungen vom reinen geometrischen BD-Kernel ab. Die
Varianten `pure_BD` und `archived_pairs` besitzen verschiedene vollständige
Wirkungen und verschiedene alte Stationaritätsvoraussetzungen. Archivzustände
werden nicht zu stationären Lösungen des reinen BD-Kerns erklärt.

Exakt bestätigt ist dagegen, dass ihre ausschließlich im alten Block liegende
Wirkungskorrektur unverändert bleibt. Deshalb sind ihre vollständigen
Erweiterungswirkungen gleich:

\[
\Delta S_Z=S_{O\cup Z}-S_O,
\qquad \Delta S_Z^{\rm arch}=\Delta S_Z^{\rm BD}.
\]

Dies erlaubt eine gemeinsame Untersuchung des neuen Blocks, ohne die beiden
alten Wirkungen gleichzusetzen. Grundlage sind der unveränderte
[Prüfplan](Pruefplan.md), sein [transparenter Nachtrag](Pruefplan_Nachtrag.md)
und der abgeschlossene [Randaudit](audit_rand/RAND.md). Sein
[Randregister](audit_rand/Randregister.json) hat SHA-256
`ef0b107f0b3e3706e8f6e0193659383e1c20a5d4e5c6cd1b09e47a295b8e2929`.

## 2. Die einzige neue Frage

> Welche bedingte Randrelation erzeugt die vorhandene vollständige
> Erweiterungswirkung, wenn genau die tatsächlich freien neuen Variablen
> stationär gestellt werden, die tatsächlichen Terminalparameter gehalten
> bleiben und alle Positivitäts- und Ordnungsbedingungen erhalten werden?

Gesucht werden exakte Zulässigkeitsbedingungen und die daraus folgenden
Randkovektoren. Es werden weder eine gemeinsame alte Präparation noch eine neue
globale stationäre Geschichte vorausgewählt. Die alten Werte dürfen in dieser
bedingten Relation als Randargumente auftreten; ihre globale Verklebung wird
dadurch nicht schon gelöst.

## 3. Unveränderte Geometrien, Variablen und Wirkungssupport

Es gelten weiterhin `O={v0,…,v22}`, `Z25={v23,v24}` und
`Z26={v23,v24,v25}`. Die neuen inneren Variablen und die gehaltenen
Terminalparameter sind exakt:

| Block | Innere freie Variablen u_Z | Gehaltene Terminalparameter theta_Z |
| --- | --- | --- |
| N25 | (T23,w23) | (T24,w24) |
| N26 | (T23,w23,T24,w24) | (T25,w25) |

Die Terminalparameter sind symbolische äußere Daten derselben Randaufgabe.
Ihre bisherigen Rollen werden nicht geändert. Es werden keine neuen Zahlen,
keine passenden Zielwerte und keine zusätzlichen festgehaltenen t_star/w_star
gewählt. Eine spätere Auswertung an Archivdaten müsste deren genaue Herkunft
und gegebenenfalls Einschließungsintervalle erhalten; Boxmittelpunkte sind
keine exakten Lösungen.

Die symbolische Terminalfamilie ist eine mathematische Parametrisierung der
bedingten Relation und keine zusätzliche physische Randwahl. Ein Vergleich
mit den 32 vorhandenen Archivfällen muss auf deren ursprüngliche Subfamilie
beschränkt bleiben: `T_terminal=T7=2*s`, `s=sqrt(2/(19*a))` und
`w_terminal=2^(-m)` mit `m in {20,…,27}`, jeweils für N25/N26 und light/heavy.
Diese Daten sind im fertigen Variationsregister unter
`old_free_and_held_roles/new_terminal_original_data` verzeichnet. Die
Herkunftsquelle `herkunft/n25_n26_materielle_fortsetzung_v0_1/pruefen.py`
setzt in `fields()` die Rohuhr des Terminals gleich der alten Rohuhr y7 und
das Gewicht gleich `2^(-power)`. Es wird kein passender Exponent ausgesucht.

Die Gleichheit betrifft zwei gehaltene Randwerte. Sie identifiziert keine
bisher frei variierte Koordinate und ändert weder K noch die alten freien
Masken. Wollte ein anderer Vertrag diese Randwerte später gemeinsam variieren,
müsste er den Pullback einschließlich beider Randreaktionen gesondert
herleiten. Das gehört nicht zu diesem Folgeauftrag.

Der alte Wirkungssupport der gemeinsamen Erweiterung ist

\[
K=\{v3,v4,v5,v6,v15,v16,v17,v19,v20,v21,v22\}.
\]

Diese Menge wurde für diesen Vertrag ausschließlich aus den nichtverschwindenden
alten Uhrkomponenten der beiden fertigen Randregisterfälle abgelesen. Dabei
wurde kein neuer Modelllauf ausgeführt. Es ist der Support von
`d_O DeltaS` in den alten Uhrkoordinaten; DeltaS hängt nicht von alten Gewichten
ab. Der Support wird nicht als neue Antikette oder physisch ausgewählte
Anfangsfläche ausgegeben.

Setze `b=T|K`. Alte Uhren außerhalb K können die zulässige Ordnungsdomäne
weiterhin einschränken. Sie bleiben daher als kinematische Randargumente
`T_bar=T|O\K` erhalten. Sämtliche ursprünglichen strikten Relationen werden
geprüft, auch bei verschwindenden Kernelkoeffizienten und Nullgewichten.
Insbesondere ist numerische Labelreihenfolge keine zusätzliche Uhrordnung;
in N26 bleiben v23 und v24 unvergleichbar.

Die vollständige DeltaS enthält alle neuen Wirkungszeilen einschließlich
`(v23,v24)` in N25 beziehungsweise `(v23,v25)` und `(v24,v25)` in N26.
Sie darf nicht durch die Summe unverbundener Einzelgeburtsurteile ersetzt werden.
Der vorhandene Skalenparameter `a>0` wird nicht angepasst. Neue Gewichte bleiben
strikt positiv; eine weitere Schranke aus einer anderen Spezialkonstruktion
wird nicht ohne vorhandenen Vertrag übernommen.

## 4. Präzise bedingte Randrelation

Für festgehaltene `theta_Z` und kinematische alte Argumente `T_bar` sei
`D_Z` die durch die vollständige Ordnung und die positiven neuen Gewichte
bestimmte offene Domäne. Definiere

\[
F_Z(b,u_Z;\theta_Z)=\partial_{u_Z}\Delta S_Z,
\]

\[
\mathcal L_Z(\theta_Z,\overline T)=
\left\{(b,p_K):\ \exists u_Z\in D_Z,
\quad F_Z=0,\quad p_K=-\partial_b\Delta S_Z\right\}.
\]

Das Minuszeichen übernimmt die im vorhandenen Randbeispiel ausdrücklich
benutzte Support-Orientierung. Das Wirkungsdifferential selbst bleibt
`q=dS`. Die mathematische Kotangentialbeschreibung wählt weder einen physischen
CST-Phasenraum noch eine Quantenpräparation oder einen gemessenen Impuls.

Der Folgelauf muss genau folgende Unterscheidungen ausarbeiten:

1. **Zulässigkeit:** Die kritischen Gleichungen werden gemeinsam mit allen
   strikten Ordnungs- und Positivitätsbedingungen behandelt. Ergebnisse sollen
   explizite exakte Bedingungen für die zulässigen Parameterbereiche und die
   zugehörigen Lösungen beziehungsweise leeren Bereiche sein. Reelle algebraische
   Wurzeln allein genügen nicht.
2. **Reguläre kritische Relation:** Der Rang des vollständigen Differentials
   `d_(b,u) F_Z` wird auf der kritischen Menge geprüft. Seine Regularität ist
   von der Invertierbarkeit der inneren Hesse-Matrix `H_uu` zu unterscheiden.
   Die frühere Randkonstruktion zeigt gerade, dass eine reguläre erzeugende
   Familie keinen isolierten inneren Sattel voraussetzt.
3. **Lokale Lösbarkeit und mehrere Zweige:** Ein invertierbares `H_uu` kann
   eine lokale Lösung `u_Z(b)` begründen. Das beweist noch keine globale
   Eindeutigkeit. Mehrere zulässige Zweige, Zusammenstöße und Ausnahmebereiche
   sind gesondert zu kennzeichnen. Bei singulärem `H_uu` wird nicht automatisch
   Nichtexistenz oder fehlende Lagrange-Eigenschaft behauptet.
4. **Verschwindende Nenner und Randfälle:** Vor jeder Division wird die
   Nichtnullbedingung festgehalten. Nullnenner werden in den ursprünglichen
   Gleichungen separat behandelt. Radikal-, Eliminations- oder Quadrierschritte
   werden durch Rückeinsetzen kontrolliert. Ein ausgeschlossener Grenzfall
   wie `w=0` oder eine kollabierte strikte Uhrlücke wird nicht stillschweigend
   in den offenen positiven Vertrag aufgenommen.
5. **Randantwort:** Für jeden zulässigen Zweig wird der vollständige Kovektor
   `p_K=-d_b DeltaS` mit derselben Orientierung ermittelt. Aussagen über eine
   reguläre lagrangesche Relation benötigen die tatsächliche Rang- und
   Differentialprüfung dieser erzeugenden Familie. Sie sind keine automatische
   Übertragung der früheren speziellen F1/F2-Reduktion.

Der Auftrag benötigt keine Parameteroptimierung und keine frei erfundene
Kontaktfunktion. Bereits analytisch sichtbare Erwartungen werden vor einer
neuen Rechnung als solche angegeben; der Folgelauf ist kein Blindtest.

## 5. Alte Gleichungen bei einer späteren Verklebung

Für den neuen Block dürfen die alten Uhren als Randargumente behandelt werden.
Dies hält sie nicht nachträglich in der vollständigen Geschichte fest. Bei
einer tatsächlichen Verklebung mit dem alten Block müssen alle zuvor freien
Variationsrichtungen erhalten bleiben.

Für jeden alten freien Uhrort `k in F_T^O intersect K` wäre notwendig

\[
\partial_{T_k}S_O+\partial_{T_k}\Delta S_Z=0,
\quad\text{also}\quad \partial_{T_k}S_O=(p_K)_k.
\]

Außerhalb K bleiben die alten freien Uhrgleichungen unverändert. Die alten
freien Gewichtsvariationen bleiben ebenfalls erhalten, da
`partial_(w_k) DeltaS=0` für alte k gilt. Am bisher gehaltenen v3 wird die
Randreaktion ausgewiesen, aber keine neue freie Nullgleichung verlangt.
Die alten Nullgewichte an v15,v17,v20,v22 werden nicht zu frei variierbaren
Dichten; ihre bisherigen freien Uhrgleichungen bleiben bestehen.

Der alte Block wird in dieser Bilanz jeweils mit seiner benannten Variante
`pure_BD` oder `archived_pairs` verwendet. Eine bedingte Lösung des neuen Blocks
allein beweist keine gemeinsame Lösung dieser alten und neuen Gleichungen.
Die bereits ausgeschlossene vollständig eingefrorene N23-Stationarität wird
nicht erneut verlangt, um sie ein zweites Mal zu widerlegen.

Es wird kein `S_comp=-DeltaS` hinzugefügt. Eine so gewählte Aufhebung wäre keine
aus der vorhandenen Materiewirkung hergeleitete Lösung. Ebenso werden weder
alte freie Variablen zu Haltepunkten erklärt noch neue Haltekräfte versteckt.

## 6. Erhaltene Vorarbeiten und endlicher Rechenstopp

Die vorhandene bedingte kanonische Randkonstruktion bleibt eine verfügbare
Vorarbeit für erzeugende Familien, Orientierungen und kontrollierte Reduktion.
Ihre Vier-Vorgänger-Geometrie, speziellen Constraints, zusätzlich gehaltenen
Werte, Dirac-Klammern, Maße und Zustände werden nicht übertragen. Eine
mathematische Randrelation begründet keine globale Gewichtskonjugierte am
isolierten Nullatom. Der funktionierende zusätzliche kanonische Apparat aus
dem vorherigen Lauf wird erhalten und nicht erneut gerechnet.

Der Folgelauf endet nach einer endlichen, reproduzierbaren Darstellung der
bedingten Randrelationen, ihrer exakten Zulässigkeitsbedingungen, regulären
Bereiche, Mehrzweige und ausdrücklich behandelten Ausnahmefälle. Die
vorhandenen Differenzwirkungs- und Quellenbefunde werden als geprüfte Eingaben
verknüpft; der abgeschlossene Gesamt-Ausschluss wird nicht als neue Aufgabe
wiederholt. Es folgt keine offene Suche nach Kopplungen oder Zuständen.

Danach verbleibt eine konkrete physische Modellentscheidung: Welche
gemeinsamen nativen Anfangs- und Randdaten sollen präpariert werden, welcher
der getrennten alten Operatorverträge ist gemeint und wie sollen die aus
derselben Wirkung berechneten Randkovektoren physisch behandelt werden?
Dieser Vertrag trifft diese Wahl nicht. Das Viererideal `{v0,v1,v2,v3}` ist
bisher nur durch die Archivboxen nicht ausgeschlossen; weder eine gemeinsame
exakte Lösung noch eine gemeinsame physische Präparation folgt daraus.

## 7. Statusgrenzen

**NEXT_CONTRACT_NOT_RUN.** Durch die Niederschrift dieses Vertrags wurde keine
neue kritische Relation ausgewertet und kein neues Ergebnisregister erzeugt.
Ein späteres PASS würde die korrekte Algebra des benannten bedingten Tests
bezeichnen, keine physikalische Freigabe. Ein leerer, singulärer oder mehrdeutiger
Bereich wäre als Ergebnis zu erhalten und nicht durch Parameterwahl zu entfernen.

Physischer Materietransfer, verlässliche Endtypklassifikation, gemeinsame
native Anfangspräparation, globale stationäre Lösung, Arealradius und
Massenkalibrierung werden dadurch nicht hergestellt. **P3 HOLD; acht Pilotradien
und 60 P3-Prüfpunkte NOT_RUN.**
