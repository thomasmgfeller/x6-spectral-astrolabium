# CST-DUST — Der mathematische Verschiebungsstrom aus den stationären Wirkungszeilen

**10. Dezember 2026 · Umfang:** 32 archivierte Intervallzustände von N25 und N26; genau zwei kausale Ordnungsgeometrien. Dies ist **kein** Nachweis eines physikalischen, positiv normierten Staub-Massenstroms. Originalquelle SHA-256: `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5`.

## A. Die durch die archivierten Zeilen festgelegte quadratische Wirkung

Sei C eine endliche kausale Halbordnung mit tatsächlich gespeicherten transitiven Paaren `order`; `coeff` gibt die von null verschiedenen rationalen k(i,j) für i≺j an. An jedem Ereignis liegen reelle y(i), w(i). Die im ursprünglichen stationären Modell vorhandenen Dichte- und Flusszeilen lassen sich aus folgender **quadratischer, endlichdimensionaler Wirkungsfunktion** ableiten:

\[
S_C(y,w)=19\sum_{j\in C}w_j+\sum_{i\prec j}k_{ij}w_j(y_j-y_i)^2.
\]

Für nicht gespeicherte kausale Paare gilt k=0. Die Zahl 19 ist der Basisterm der archivierten Dichtezeilen; sie hat ohne zusätzliche Kalibrierung keine physikalische Masseneinheit. Dieser Ausdruck ist ein mathematischer Repräsentant der verwendeten stationären Zeilen, **keine** unabhängig hergeleitete relativistische Staub-/Gravitationswirkung.

Aus exakter Differentiation folgen

\[
\partial_{w_j}S_C=19+\sum_{i\prec j}k_{ij}(y_j-y_i)^2=:D_j,
\]
\[
\partial_{y_i}S_C=-2\biggl(\sum_{i\prec j}k_{ij}w_j(y_j-y_i)-\sum_{h\prec i}k_{hi}w_i(y_i-y_h)\biggr)=-2F_i.
\]

Der Faktor -2 und die Orientierung sind durch die Differentiation bestimmt, nicht durch Konvention nach dem Test. Die archivierte Gleichung F_i=0 an **freien inneren Uhren** ist die Euler-Lagrange-Gleichung; nicht an extern festgehaltenen Uhrrollen. Die archivierten positiven freien Gewichte erfüllen D_j=0 auf ihren stationären Zweigen. Die Prüfung der von der Archivstudie **eingeschlossenen** exakten Lösungen erfolgt über rationale Intervallboxen. Die Mittelpunkte sind nicht als Lösungen ausgegeben.

## B. Diskrete Verschiebungsidentität und Schnittbilanz

Wegen ausschliesslicher Uhrdifferenzen gilt S(y+c·1,w)=S(y,w) für beliebige Konstante c. Der natürliche gerichtete **Paarstrom** lautet

\[
J_{ij}=k_{ij}w_j(y_j-y_i)\quad(i\prec j),\qquad F_i=\sum_{i\prec j}J_{ij}-\sum_{h\prec i}J_{hi}.
\]

Die Off-shell-Identität `Σ_i F_i=0` folgt durch paarweise Aufhebung. Für jedes Ordnungsideal I (mit jedem Ereignis auch dessen gesamte Vergangenheit) gilt exakt

\[
\Phi(I):=\sum_{i\in I,j\notin I}J_{ij}=\sum_{i\in I}F_i.
\]

Für I⊂I' folgt `Φ(I')−Φ(I)=Σ_(i in I'\I) F_i`; die Flüsse stimmen **on shell** bei einer Schale aus ausschliesslich freien Uhren überein. Bei gekoppelten oder festgehaltenen Uhren gibt es Randreaktionen; die Gleichheit des Flusses über beliebige zeitartige Schnitte ist daher nicht allgemein gezeigt. Die hier verwendeten `height`-Ideale sind mathematisch intrinsisch, aber ohne Staubmaterie keine komovierende Oberfläche.

## C. Ausgeführte Prüfungen

Aus den unveränderten Daten wurde pro Fall die Kausalrelation auf Transitivität geprüft. Alle nichtverschwindenden k sind auf vergleichbaren Paaren gespeichert. Vollständige, exakte Paarstrom- und Ableitungsintervalle wurden für 32 Fälle gebildet. An 528 freien Uhr-Zeilen und 400 freien Gewichts-Zeilen schliessen die Residualintervalle null ein. Das ist ein **Konsistenzcheck**, kein eigenständiger Existenzbeweis für neue Zustände.

| Eigenschaft | N25 | N26 |
| --- | ---: | ---: |
| Unterschiedliche Familien-Posets | 1 | 1 |
| Anzahl Ereignisse | 25 | 26 |
| Vergleichbare Paare | 190 | 205 |
| Direkte Links | 40 | 45 |
| Kopplungen auf Links | 40 | 45 |
| Kopplungen über längere Intervalle | **85** | **89** |
| Strikte positive Paarströme pro archiviertem Fall | 59 | 69 |
| Strikte negative Paarströme pro archiviertem Fall | **57** | **56** |
| Exakt verschwindende Ströme pro Fall | 9 | 9 |
| Negative Paarströme direkt auf Links | **1** | **1** |

Der direkte Link 22→7 hat in sämtlichen 32 Zuständen einen strikt negativen Stromwert. Alle Vorzeichenentscheidungen erfolgten mit rationalen Schranken. Der Strom ist somit nicht generell nichtnegativ und kann nicht ohne weitere Definition als positive Staub-Massenladung gelesen werden.

Ein unabhängiges Prüfprogramm hat 816 exakte Uhr-Ableitungen und 816 exakte Gewichts-Ableitungen **direkt aus der Wirkung über symmetrische endliche Differenzen** berechnet. Weil S quadratisch in y und linear in w ist, ist diese Differenz exakt, nicht nur eine Approximation. Ausserdem wurden 384 Schnittidentitäten an den Midpoints mit `Fraction`, 512 labelpermutierte vollständige Wirkungen und 32 Vakuumkontrollen geprüft.

## D. Was die Wirkung **nicht** bestimmt

1. **Keine intrinsische direkte Linkverteilung:** J lebt auf den nichtnotwendig direkt verlinkten kausal vergleichbaren Paaren. Um daraus einen Strom ausschliesslich auf Links zu konstruieren, ist eine Routing-Regel nötig. Auf dem ursprünglichen Kausaldiamanten mit Links `3→4→11` und `3→5→11` lässt sich ein Zusatzfluss `(+a,-a,+a,-a)` in den vier entsprechend orientierten Kanten addieren, ohne irgendeine Divergenz oder irgendeinen Ordnungsideal-Fluss zu ändern. Die Originalwirkung wählt kein physikalisches Routing. Die nicht eindeutige Wahl einer zusätzlichen Zirkulation kann unter einer Umetikettierung als Dekoration transportiert werden; dies macht sie noch nicht aus der ursprünglichen Wirkung bestimmbar.
2. **Keine positive Materieladung:** Die hier abgeleitete Verschiebungssymmetrie der Uhrkoordinaten liefert einen *signierten* Paarstrom, nicht den positiv normierten Staubmassenstrom `J_dust` aus einer physikalisch festgelegten Staubwirkung. Auf mindestens einem Link pro Fall ist der Strom strikt negativ. Die nichtkausallokalen Wechselwirkungen erfordern ausserdem eine physikalische Interpretation.
3. **Vakuumkontrolle ≠ Vakuumlösung:** Das künstliche Setzen aller w=0 ergibt J=0 und S=0, doch die Gleichungen ∂S/∂w_j=D_j=0 sind dann im Allgemeinen **nicht** erfüllt (beispielsweise y konstant ⇒ D_j=19). Ein stationärer und normierter Vakuumsektor ist nicht hergeleitet.
4. **Keine materielle Schnittfläche:** Die im Test verwendete Höhe des Posets ist kein nachgewiesener komovierender Staubschnitt. Es fehlen Längen-/Flächenmass, Strom-Einheiten, Normierung, unabhängige Massenladung, Zweimassen-Kalibrierung und die Einbettungs-/Dichtegrenzkontrolle.
5. **Bedingte Observable:** Die kausalen Rollen wurden in der Vorstudie etikettierungsinvariant identifiziert, aber die tatsächlichen skalaren Dekorationen y,w benötigen weiterhin einen physikalischen Zugang. Ein bloß mathematisch etikettierungsinvarianter Ausdruck ist nicht automatisch messbar.

## E. Schlussstatus

- `SHIFT_ACTION_DERIVATIVE_PASS` und `PAIR_CURRENT_COVARIANCE_PASS` für die angegebenen endlichen Modellspezifikationen.
- `PHYSICAL_DUST_CURRENT_NOT_DERIVED` trotz exaktem algebraischen Paarstrom.
- `M_phys_NOT_DERIVED`, `A_phys_NOT_DERIVED`, `COMMON_PREPARATION_NOT_PROVED`, `P3_HOLD`.
- Acht Pilotradien und 60 P3-Checkpoints weiterhin `NOT_RUN`.

Diese Unterscheidung ist notwendig, um eine algebraische Uhr-/Noether-Identität nicht als empirischen Nachweis einer Staubmasse oder Singularitätsauflösung zu überinterpretieren.
