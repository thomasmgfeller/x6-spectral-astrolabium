# CST-DUST: Native Mehrgeburtskonsistenz

**Ergebnis: Die unveränderte Übernahme einer bereits stationären vollständigen N23-Geschichte in N25 oder N26 ist unter dem geprüften Vertrag ausgeschlossen.** Die weiterhin freie alte Uhr v15 erhält durch die neuen positiven Geburten eine strikt negative zusätzliche Wirkungsableitung. Der vollständige Zwei- beziehungsweise Dreigeburtsblock kann diese Last unter den benannten Bedingungen nicht ausgleichen.

**Zugleich ist eine geerbte Eingabegleichsetzung widerlegt:** Der archivierte Paargewichtskern ist an sechs alten Paaren nicht der reine geometrische BD-Kernel. Beide vollständigen Wirkungen wurden deshalb getrennt aufgebaut. Ihre alten Korrekturen sind identisch und fallen aus der Erweiterungsdifferenz heraus. Das bedingte Mehrgeburtsurteil gilt für beide Fassungen; alte stationäre Belegungen dürfen zwischen ihnen nicht übertragen werden.

Stand: **8. Dezember 2026, Europe/Zurich**. Ausgangspunkt ist der veröffentlichte PR #461, Commit `e02a0df9b43ae70808d640923b0e4f65336d8b6c`. Dieser Bericht behandelt einen endlichen Konsistenztest des deklarierten Staubwirkungskandidaten. Er liefert weder einen physisch nachgewiesenen Staubkollaps noch ein gelöstes retardiertes Anfangswertproblem.

| Ebene | Ergebnis | Bedeutung |
| --- | --- | --- |
| Quellenidentifikation | FAIL_GEOMETRIC_KERNEL_IDENTIFICATION | 18 exakte Abweichungen über drei Ordnungen, sechs verschiedene alte Sonderpaare |
| Vollständige Algebra und unabhängige Gegenrechnungen | PASS | Die getrennten Wirkungen, ihre Differenzen und Ableitungen sind reproduzierbar |
| Unveränderte alte stationäre Geschichte | EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT | Gilt für N23→N25 und N23→N26 jeweils unter derselben Kernfassung |
| Physischer Materietransfer und physischer Randimpuls | NOT_DERIVED | Eine algebraische Randreaktion bestimmt noch keine physische Präparation |
| Gemeinsame exakte Anfangspräparation | NOT_PROVED | Die frühere Boxenverträglichkeit des Viererideals bleibt nur eine notwendige Vorprüfung |
| P3, Pilotradien und Prüfpunkte | HOLD; 8 NOT_RUN; 60 NOT_RUN | Keine physische Freigabe durch diesen Lauf |

## 1. Die präzise geprüfte Frage

Der alte Block ist `O={0,…,22}`. N25 fügt `Z25={23,24}` hinzu; N26 fügt `Z26={23,24,25}` hinzu. Geprüft wurde, ob die alten Werte unverändert bleiben können, wenn sie bereits die alten freien Gleichungen erfüllen, sämtliche bisherigen freien Variationen erhalten bleiben und die neue vollständige Geschichte dieselbe Wirkung ohne zusätzliche Kräfte erfüllen soll.

„Eingefroren“ bezeichnet hier ausschließlich die verglichenen alten Lösungswerte. Es bedeutet nicht, dass ehemals freie Uhrvariablen nachträglich zu Randdaten erklärt werden. Diese Unterscheidung ist entscheidend: Die alte Uhr v15 bleibt frei, obwohl ihr eigenes Staubgewicht ein festes Nullatom ist.

Die Untersuchung setzt alte Stationarität nur bedingt voraus. Sie berechnet keine neuen exakten N23-Lösungen und ersetzt keine Intervallbox durch ihren Mittelpunkt. Die Behauptung lautet: Jede alte stationäre Belegung, die die angegebenen Positivitäts- und Ordnungsbedingungen erfüllt, scheitert an dieser unveränderten Fortsetzung. Eine leere oder anders beschaffene alte Lösungsmenge wird dadurch nicht ausgeschlossen oder konstruiert.

Es wurden die tatsächlichen beiden Fortsetzungen untersucht. Kein Stellplatz, kein Empfänger, keine Quelle und keine kompensierende Wechselwirkung wurde neu gewählt. Der Ausgangsauftrag ist im gepinnten [Anschlussvertrag von PR #461](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/Anschlussvertrag.md) dokumentiert.

## 2. Transparenter Prüfverlauf und Quellenkorrektur

Der ursprüngliche lokale `Pruefplan.md` wurde vor Erzeugung der neuen Ergebnisregister gehasht. Er war keine externe Präregistrierung und kein Blindtest: Der Kandidat v15 stand bereits im Anschlussvertrag; auch v3 war aus der Quellenlektüre als mögliche gehaltene Randreaktion bekannt.

Der erste vollständige Koeffizientenvergleich scheiterte. Dieser negative Befund bleibt unverändert in `audit_ordnung/Quellenidentitaet_Fehlbefund.json` erhalten. Sein damaliger Zwischenstatus, der einen ausdrücklichen Nachtrag verlangte, ist eine historische Aufzeichnung. Die danach ausgeführte Untersuchung wurde durch `Pruefplan_Nachtrag.md` festgelegt und gehasht. Der ursprüngliche Plan und das erste FAIL wurden nicht überschrieben.

| Festgehaltenes Dokument | SHA-256 |
| --- | --- |
| Ursprünglicher Prüfplan | 46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7 |
| Ausdrücklicher Nachtrag | 4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554 |
| Erster negativer Quellenbefund | e0cec7e5509c0782f1cc6e41b46ab4522c0940bfc776f5fd266d8f9e87b29cc8 |

Der Nachtrag trennt zwei vollständige Koeffizientenfamilien: `pure_BD` wird allein aus der Ordnung rekonstruiert; `archived_pairs` verwendet sämtliche tatsächlich gespeicherten Paargewichte. Auch die zusätzliche Erwartung für die alte v15-Kerndifferenz wurde offen als Beobachtung nach Entdeckung des Fehlbefunds festgehalten. Sie ist keine blinde Vorhersage.

Die ursprünglichen elf Quelldateien sind in `Quellen.json` mit Pfad, Größe, SHA-256 und Git-Blob-Identität verzeichnet. Der Snapshot trägt zusätzlich seinen älteren internen Herkunftscommit; dieser wird nicht mit dem PR461-Veröffentlichungsstand verwechselt. Die später ergänzte Herkunftslektüre steht separat in `herkunft/` und liefert keine neuen numerischen Eingaben für die abgeschlossenen Audits.

## 3. Woher die sechs alten Sonderpaare stammen

Für alle folgenden Paare ist das offene Ordnungsintervall leer. Der reine geometrische Koeffizient ist daher jeweils 1. Im Archiv stehen dagegen dieselben sechs Sonderwerte in N23, N25 und N26.

| Paar (Vergangenheit, Zukunft) | Archivkoeffizient | Archiv minus reiner BD-Koeffizient |
| --- | ---: | ---: |
| (15,16) | 99999999999/100000000000 | −1/100000000000 |
| (16,18) | 99999999999/100000000000 | −1/100000000000 |
| (17,18) | 99999999999/100000000000 | −1/100000000000 |
| (18,7) | 99999999999/100000000000 | −1/100000000000 |
| (22,7) | −81/8 | −89/8 |
| (22,21) | 101 | 100 |

Die nachträgliche Herkunftsprüfung erklärt diese Zahlen: Das ältere [N25/N26-Parametermodell](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/n25_n26_materielle_fortsetzung_v0_1/quellen/modell.py) definiert genau die vier genannten `DEVICE`-Paare und zieht dort jeweils `1/10^11` ab. Der [zugehörige Fortsetzungsprüfer](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/n25_n26_materielle_fortsetzung_v0_1/pruefen.py) fügt die beiden übrigen Änderungen ausdrücklich hinzu und rekonstruiert sie unabhängig aus den Intervallen.

Die [ältere N23-Zwei-Link-Studie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/README.md) benennt `λ=100` und `η=−89/8` als Modellannahmen. In ihrer Rohwirkungsnormierung kommen die Terme `λ w21(Y21−Y22)² + η w7(Y7−Y22)²` hinzu. Nach dieser Quelle wurden die Werte nach numerischer Erkundung gemeinsamer stationärer Lösungen ausgewählt; sie sind keine unabhängig kalibrierten oder blind vorregistrierten physikalischen Parameter.

Damit ist die Herkunft der Abweichungen konkret belegt. Es handelt sich um deklarierte frühere Modelländerungen, nicht um nachgewiesene Datenbeschädigung oder Rundungsfehler. Korrigiert wird die Gleichsetzung dieses veränderten Archivs mit dem unmodifizierten BD-Kernel. Die allererste historische Motivation der vier schwachen Geräteänderungen wurde hier nicht weiter rekonstruiert.

## 4. Vollständige Wirkung und zwei getrennte alte Modelle

Der geprüfte Ansatz verwendet das Staubpotential `T` und die integrierten Gewichte `w`. Die Koeffizienten werden als `c_(y,x)` mit Vergangenheit zuerst geschrieben. In der Operatormatrix steht derselbe Wert in Zeile `x`, Spalte `y`. Für `pure_BD` gilt `c(n)=(1,−9,16,−8)` für offene Intervallgrößen 0,1,2,3 und sonst null. Auch Ereignisse mit Nullgewicht zählen bei diesen Intervallen mit.

Mit `a>0` lautet die vollständige Wirkung:

```text
B_xx = −a;   B_xy = a c_(y,x) für y≺x.

Γ_x(T) = [B(T²)_x − 2 T_x (BT)_x + T_x² (B1)_x] / 2
       = (a/2) Σ_(y≺x) c_(y,x) (T_x−T_y)².

S_C(T,w) = −(1/2) Σ_x w_x [1+Γ_x(T)]
         = −(1/2) Σ_x w_x
           −(a/4) Σ_(y≺x) w_x c_(y,x) (T_x−T_y)².
```

Die [deklarierte ursprüngliche Wirkungsfassung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/audit_kopplung/quellen/wirkung/action_contract.json) nennt ausdrücklich den unmodifizierten Operator. Die gemeinsame Γ-Form allein beweist deshalb keine Identität mit dem archivierten Paargewichtskern. `archived_pairs` ist hier die ausdrücklich bezeichnete algebraische Rekonstruktion der gespeicherten modifizierten Paargewichte in derselben Funktionsform.

Die Diagonale hebt sich in der Γ-Produktidentität exakt auf. Die gemeinsame Schreibkonvention `B_xx=−a` darf deshalb nicht als zusätzlich gemessene oder aus den archivierten Paaren eindeutig erschlossene Diagonale ausgegeben werden.

Alle sechs Sonderpaare liegen im alten Block. Die volle alte Korrektur lautet

```text
D_O = S_arch−S_BD
    = −(a/4) Σ_(sechs alte Paare y≺x)
        w_x [c_arch(y,x)−c_BD(y,x)] (T_x−T_y)².

D_25 = D_26 = D_23,   daher   ΔS_arch = ΔS_BD.
```

Diese Gleichheiten wurden aus den sechs vollständigen Wirkungen gerechnet. Sie werden nicht bloß aus der gemeinsamen Liste neuer Koeffizienten behauptet.

## 5. Warum alte Stationarität nicht übertragbar ist

Gleiche Erweiterungsdifferenzen bedeuten keine gleichen alten stationären Zustände. v15 erscheint unter den sechs Änderungen nur im Paar (15,16). Daraus folgt exakt:

```text
E_arch,O,T15 − E_BD,O,T15
  = ∂_T15 D_O
  = −a w16 (T16−T15) / (2·10^11) < 0.
```

Die strikte Relation `15≺16` ist in der Ordnung bestätigt; die archivierten N23-Daten haben positives `w16`. Unter `a>0`, `w16>0` und strikter Uhrordnung kann dieselbe Belegung deshalb nicht an dieser freien Uhr für beide vollständigen Wirkungen stationär sein. Insbesondere folgt aus `E_arch,O,T15=0` ein positives `E_BD,O,T15`.

Der Mehrgeburtstest verwendet darum zwei getrennte Konditionale: alte Stationarität unter `pure_BD` mit der entsprechenden Erweiterung und alte Stationarität unter `archived_pairs` mit deren Erweiterung. Archivierte stationäre Belegungen werden nicht als Lösungen des reinen BD-Modells ausgegeben. Die Prüfung konstruiert auch keine neue Lösung für eine der beiden alten Varianten.

## 6. Vollständige Erweiterung und tatsächliche Freiheitsrollen

O ist in beiden Ordnungen ein Anfangsideal. Alte Relationen und offene Intervalle bleiben unverändert. Alle alten Koeffizienten bleiben innerhalb ihrer jeweiligen Familie gleich. Der gesamte neue Beitrag ist deshalb

```text
ΔS = −(1/2) Σ_(z∈Z) w_z
     −(a/4) Σ_(z∈Z) Σ_(y≺z) w_z c_(y,z) (T_z−T_y)².
```

Die innere Summe umfasst alte und neue Vorgänger. In N25 gehört `(23,24)` dazu; in N26 gehören `(23,25)` und `(24,25)` dazu. Diese drei neuen-neuen Wechselwirkungen haben jeweils Koeffizient 1 und wurden vollständig mitgeführt. Die Rechnung ersetzt den gemeinsamen Block nicht durch unabhängig behandelte Einzelgeburten.

| Rolle | Orte | Anzahl pro Fortsetzung |
| --- | --- | ---: |
| Alte freie Uhren | 4,5,6,11,12,13,14,15,16,17,18,19,20,21,22 | 15 |
| Alte freie Gewichte | 4,5,6,11,12,13,14,16,18,19,21 | 11 |
| Alte gehaltene Uhren | 0,1,2,3,7,8,9,10 | 8 |
| Alte gehaltene oder stratumfeste Gewichte | 0,1,2,3,7,8,9,10,15,17,20,22 | 12 |
| Feste alte Nullgewichte; Uhren weiterhin frei | 15,17,20,22 | 4 |
| Neue freie Uhren und Gewichte | N25: 23; N26: 23,24 | 1 beziehungsweise 2 |
| Gehaltene neue Terminaluhr und Terminalgewicht | N25: 24; N26: 25 | 1 |

Für jeden alten Ort k wurde direkt aus der vollständigen Wirkung geprüft:

```text
ΔE_Tk = (a/2) Σ_(z∈Z,k≺z) w_z c_(k,z) (T_z−T_k),
ΔE_wk = 0.
```

Das umfasst über beide Erweiterungen 46 alte Uhr- und 46 alte Gewichtszeilen. Die acht Komponenten an festen alten Nullgewichten sind ambiente Polynomableitungen: Sie sind weder zugelassene freie Gewichtsvariationen dieses Vertrags noch abgeleitete physische Randkräfte. Neue freie und gehaltene Zeilen wurden ebenfalls vollständig erfasst.

## 7. Das strikte Ausschlusszertifikat an v15

Die tatsächlich rekonstruierten neuen Koeffizienten an v15 sind in N25 `(-8,0)` und in N26 `(-8,-8,0)`. Die zu den negativen Einträgen gehörenden Uhrlücken sind durch die jeweiligen strikten Ordnungsrelationen positiv. Damit folgt für beide Kernfassungen:

```text
N25: ΔE_T15 = −4a w23(T23−T15) < 0.

N26: ΔE_T15 = −4a [w23(T23−T15)+w24(T24−T15)] < 0.
```

Vorausgesetzt sind `a>0`, strikt positive neue Gewichte und streng ordnungserhaltende Uhren. Das eigene alte Gewicht `w15=0` beseitigt diese Beiträge nicht: In den betreffenden Paartermen multipliziert das Gewicht am neuen zukünftigen Ereignis die Uhrdifferenz.

Wenn die alte freie v15-Gleichung unter derselben Variante erfüllt ist, lautet die neue vollständige Gleichung `E_neu,T15=0+ΔE_T15`. Sie kann deshalb nicht verschwinden. Bereits diese eine beibehaltene freie Gleichung genügt zum Ausschluss. Alle anderen alten und neuen Zeilen bleiben im Register, werden aber nicht zur Verschleierung dieses strikten Hindernisses numerisch angepasst.

Der Terminalbeitrag hat an v15 Koeffizient null. Die neuen-neuen Terme enthalten T15 nicht und können die Last dort ebenfalls nicht kompensieren. In N26 addieren sich die beiden strikt negativen Beiträge. Es wurden weder unabhängige frei wählbare Uhrlücken angenommen noch gemischte Vorzeichenzeilen ohne Beweis als eindeutig eingestuft.

## 8. Gehaltene Randreaktion und korrekte Orientierung

Unter den acht gehaltenen alten Uhren ist in beiden Erweiterungen ausschließlich v3 neu belastet. Ihre Ableitungen haben dieselbe Struktur mit T3 anstelle von T15:

```text
N25: Δq_T3 = −4a w23(T23−T3).
N26: Δq_T3 = −4a [w23(T23−T3)+w24(T24−T3)].
```

Diese gehaltene Reaktion wird dokumentiert; für v3 wird keine zusätzliche freie Nullgleichung verlangt. Die vorhandene [bedingte kanonische Randkonstruktion](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e02a0df9b43ae70808d640923b0e4f65336d8b6c/research/rax_cqg/dust_collapse/materieller_anschluss_und_kausale_traeger_v0_1/audit_kopplung/quellen/canonical_boundary_v0_1/DERIVATION.md) benutzt für den Support die Orientierung `p=−dS`. Daher muss bei einem solchen Vergleich das Vorzeichen gegenüber dem Wirkungsgradienten umgedreht werden.

Die alten Komponenten sind partielle Ableitungen bei festgehaltenen neuen Terminaldaten. Eine spätere gemeinsame Variation miteinander gleichgesetzter alter Kragen- und neuer Terminalwerte würde eine gesonderte Bilanz beider Randreaktionen verlangen. Eine solche physische Randidentifikation wird hier nicht vorgenommen.

Eine spätere Verklebung benötigt auf identifizierten freien Richtungen die Bilanz `dS_links+dS_rechts+dS_ext=0`. Eine hypothetische Zusatzwirkung müsste dort `dS_comp=−dΔS` liefern. Diese notwendige Ableitungsbedingung wählt jedoch keine physische Zusatzwirkung, keine Präparation und keinen Zustandsraum. Im vorliegenden Lauf wurde keine solche Kompensation eingeführt.

Auch eine gemeinsame Belegung des früher nicht ausgeschlossenen Viererideals `{0,1,2,3}` bestimmt nicht automatisch gemeinsame Randkovektoren. Gerade v3 macht den Unterschied zwischen gleichen Konfigurationswerten und einer vollständigen gemeinsamen Randpräparation sichtbar. Die spezielle ältere Dirac-Reduktion eines anderen Trägers wird nicht auf diesen Block übertragen.

## 9. Rohkoordinaten und Nullgewichtskontrolle

Die Normierungsbrücke wurde einschließlich der Kettenregel geprüft. Mit `s=√(2/(19a))` und `T=s y` gilt für jede der beiden Koeffizientenfamilien:

```text
S_raw = Σ_x w_x [19+Σ_(i≺x)c_(i,x)(y_x−y_i)²].
S_native(T(y),w) = −S_raw(y,w)/38.

∂_yk ΔS_native = s ∂_Tk ΔS_native bei T=s y
               = (1/19) Σ_z w_z c_(k,z)(y_z−y_k).
```

Hier bezeichnet y die Rohuhr, i und x die Ereignisindizes. Die Brücke ist eine algebraische Normierung, keine neue physische Längen-, Massen- oder Zeitkalibrierung. Ein bloßes Ersetzen von T durch y ohne den Ableitungsfaktor wäre falsch.

Setzt die formale Kontrolle alle neuen Gewichte auf null, verschwinden ΔS und die alten Lasten. Die neuen ambienten Gewichtsableitungen verschwinden im Allgemeinen nicht. Daraus folgt kein Vakuumzustand und keine physisch vorbereitete Nullgewichtsgeschichte. Der offene positive Gewichtssektor und das feste Nullatom bleiben getrennte Rollen.

## 10. Unabhängige Rechnungswege und integrierte Kontrolle

Die vier Auswertungen teilen die gepinnten Quelldaten, importieren aber keine benachbarte Auditimplementierung. Die rechnerische Unabhängigkeit betrifft die Konstruktion und Überprüfung der Identitäten; sie macht die gemeinsam benannten Modellannahmen nicht zu unabhängig bestätigter Physik.

| Prüfung | Umsetzung | Geprüfter Inhalt |
| --- | --- | --- |
| `audit_ordnung` | Python-Standardbibliothek, dünn besetzte exakte Polynome | Alle Intervalle, vollständige Null-/Nichtnullkoeffizienten, beide volle Wirkungen, neue Zeilen und transportierte Markierungen bei Umbenennung |
| `audit_variation` | Unabhängige vollständige SymPy-Wirkungen | Γ-Identität, alle Variablenableitungen, alte Korrektur, Vorzeichen und drei Normierungsbrücken |
| `audit_rand` | Originale lokale Γ-/Wirkungsfunktionen durch begrenzte AST-Extraktion | Vollwirkungsidentität, gehaltene und freie Rollen, Support-Orientierung und bedingte Randbilanz |
| `differenzen_pruefen.py` | Standardbibliothek mit exakten rationalen Zahlen | Vollständige Γ-Wirkungen und exakte zentrale Differenzen an drei festgelegten Kontrollfeldern |
| `alles_pruefen.py` | Registervergleich und beschränkter Polynomausdrucksleser | Volle symbolische Identitäten sowie direkte Verknüpfung aller rationalen Ableitungswerte mit den symbolischen Ergebnissen |

Die synthetischen Uhren sind aus einer natürlichen Nummerierung der jeweiligen Originalordnung konstruiert. Der dabei verwendete stabile Tie-Breaker ist ausschließlich eine Implementierungskontrolle. Die drei festgelegten Skalen sind `1`, `2/5` und `7/3`; die zentrale Schrittweite ist `1/1000`. Alle relevanten strikten Uhrlücken bleiben erhalten. Freie positive Gewichtsrichtungen bleiben positiv; Ableitungen an festen Nullatomen werden nur ambient ausgewertet.

| Zählung | Umfang |
| --- | ---: |
| Vollständige geordnete Quellenpaarvergleiche | 1830 |
| Abweichende Einträge / verschiedene Sonderpaare | 18 / 6 |
| Vollständige Wirkungen: drei Ordnungen, zwei Fassungen | 6 |
| Verschiedene alte Ableitungszeilen über zwei Fortsetzungen | 92 |
| Davon freie Uhr-/Gewichtszeilen | 30 / 22 |
| Davon gehaltene oder stratumfeste Uhr-/Gewichtszeilen | 16 / 24 |
| Alte Zeilenprüfungen in zwei Kernfassungen | 184 |
| Verschiedene neue Ableitungszeilen / in zwei Fassungen | 10 / 20 |
| Vollständige Prüfungen je Normierungsbrückentyp | 148 |
| Synthetische Kontrollfelder: drei pro Fortsetzung | 6 |
| Kontrollfälle nach zusätzlicher Unterscheidung der zwei Kernfassungen | 12 |
| Exakte zentrale Ableitungen und symbolische Gegenverknüpfungen | 612 |

Die Zahl 612 entsteht aus 204 Zeileninstanzen in beiden Fassungen mal drei Kontrollfelder. Sie bezeichnet keine 612 Geometrien oder physischen Präparationen. Zusätzlich werden 36 volle beziehungsweise differenzierte Wirkungswerte und 30 neue ambiente Gewichtsableitungen am formalen Nullgewichtspunkt registerübergreifend verknüpft. Der allgemeine Ausschluss folgt aus den symbolischen Vorzeichenidentitäten; die synthetischen Punkte überprüfen deren Implementierung und Datenverknüpfung.

## 11. Was folgt und was offen bleibt

Der geschlossene Test zeigt, warum eine bloße positive Erweiterung die vollständig alte stationäre N23-Geschichte nicht unverändert retten kann. Die Rand- und Variationsfrage ist damit präziser gefasst. Retardiertheit des Zeilenoperators allein garantiert keine ausschließlich vergangenheitsabhängigen Ableitungen einer gewöhnlichen Gesamtwirkung: Eine alte Uhr tritt auch in späteren Paartermen auf. Dieser algebraische Befund ist kein Nachweis physischer Akausalität.

Nicht ausgeschlossen sind gemeinsam neu eingestellte volle stationäre Lösungen, bei denen der alte Restriktionsblock für sich nicht stationär ist und seine alten Ableitungen die Zusatzlast ausgleichen. Ebenso wenig entscheidet der Test über eine gemeinsame exakte Lösung ab dem Viererideal, einen anders begründeten Randvertrag oder eine erst noch spezifizierte retardierte Anfangswerttheorie. Diese Aufgaben verlangen jeweils zusätzliche, ausdrücklich festgelegte Voraussetzungen.

Die frühere bedingte kanonische Zusatzapparatur wird durch diesen Lauf weder erneut gerechnet noch als native materielle Kopplung umgedeutet. Auch die früheren Boxentrennungen archivierter Belegungen werden nicht zu einer Lösung des nun ausdrücklich separaten reinen BD-Stationaritätsproblems. Physische Größen wie Arealradius, Masse, Randimpuls und ein gemeinsamer materieller Zustand bleiben unhergeleitet.

## 12. Genau ein begrenzter Anschlussauftrag

Der neue `Anschlussvertrag.md` formuliert die **bedingte native Randrelation des tatsächlichen Zwei-/Dreigeburtsblocks**. Er ist `NEXT_CONTRACT_NOT_RUN` und wurde in diesem Lauf nicht vorweggenommen.

Die freien neuen Variablen sind `u25=(T23,w23)` beziehungsweise `u26=(T23,w23,T24,w24)`. Die tatsächlichen Terminalwerte bleiben gehaltene Parameter. Der alte Wirkungssupport ist in beiden Erweiterungen `K={3,4,5,6,15,16,17,19,20,21,22}`. Aus der vollständigen gemeinsamen ΔS soll unter positiven neuen Gewichten die Relation `∂_u ΔS=0`, `p_K=−∂_(T_K)ΔS` bestimmt werden.

Die symbolische Terminalfamilie legitimiert keine neue physische Randwahl. Ein Vergleich mit den 32 vorhandenen Archivfällen bleibt auf `T_terminal=T7=2s`, `s=√(2/(19a))`, und `w_terminal=2^(−m)` für `m=20,…,27` beschränkt. Das sind vorhandene gehaltene Daten für beide Fortsetzungen und beide archivierten Präparationen; es wird kein geeigneter Exponent nachträglich ausgewählt. Die Gleichheit zweier gehaltener Randwerte macht keine alte freie Variable zu einem Haltepunkt.

Der Folgeauftrag verlangt exakte Zulässigkeitsbedingungen für alte Randuhren und Terminaldaten, getrennte Behandlung regulärer, mehrdeutiger und singulärer Fälle sowie die daraus folgenden Randkovektoren. Alle Ordnungsrelationen gelten weiter, auch wenn der zugehörige Kernelkoeffizient null ist. Neue willkürliche Terminalzahlen, ein Fit oder eine künstliche Wahl `S_comp=−ΔS` gehören nicht dazu.

Dieser nächste Schritt kann eine bedingte mathematische Randantwort liefern. Die danach verbleibende physische Frage lautet, welche gemeinsamen Anfangs- und Randdaten präpariert werden und welche Bedeutung ihre Kovektoren im gewählten Vertrag erhalten. Ein Kotangentialraum allein bestimmt keinen physikalischen Zustand.

## 13. Reproduktion und Paketinhalt

Das vollständige ZIP enthält diesen Bericht als Markdown und eigenständiges HTML, beide festgehaltenen Pläne, die unveränderten Quellen, die separat dokumentierte Herkunftslektüre, sämtliche Prüfprogramme und Ergebnisregister, den Folgeauftrag und `SHA256SUMS`. Das HTML benötigt weder JavaScript noch nachgeladene Schriftarten oder eine Verbindung zum Rendern der Formeln; es verwendet dafür ausdrücklich lesbare Textnotation.

Die Hauptprüfung benötigt Python ab 3.10 und SymPy 1.14.0. Die dokumentierte Ausführung erfolgte mit Python 3.12.16. Bei bereits vorhandener Abhängigkeit funktioniert die Reproduktion ohne Netzwerkzugriff:

```sh
python3 -B alles_pruefen.py
```

Dieser Standardaufruf schreibt keine Ergebnisdateien. Er prüft das vollständige Dateiinventar vor und nach der Ausführung, lässt die vier Audits und den HTML-Vergleich laufen und vergleicht die integrierten Ergebnisse mit `Validierung.json`. Assertions dürfen nicht mit `-O` oder `PYTHONOPTIMIZE` abgeschaltet werden. Die Versionen stehen in `requirements.txt` und `Laufumgebung.json`.

`--write-summary` dient ausschließlich dem erstmaligen Paketaufbau. `paket_bauen.py` erzeugt das vollständige ZIP mit reproduzierbaren Metadaten, prüft alle Archivmitglieder, CRC und Inhaltsbytes und legt HTML sowie Validierungs-JSON separat ab. Der feste ZIP-Zeitstempel ist Verpackungsmetadatum, kein Präregistrierungsnachweis.

PASS im integrierten Register bedeutet, dass diese deklarierten Identitäten und bedingten Urteile reproduziert wurden. Der Quellenvergleich bleibt FAIL; P3 bleibt HOLD, die acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
