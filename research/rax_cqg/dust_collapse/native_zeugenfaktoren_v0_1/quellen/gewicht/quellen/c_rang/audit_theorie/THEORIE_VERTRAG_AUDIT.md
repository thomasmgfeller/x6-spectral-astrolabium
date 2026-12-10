# Vorab-Audit: vollständiger C-Rang nach der bewiesenen Relation y4=y5

**Status: PASS_CONTRACT_LOGIC; wissenschaftliche Ausführung weiterhin NOT_RUN.**
Stand: 9. Dezember 2026, Europe/Zurich. Getrennter interner Theorieaudit.

Geprüft wurde der unveränderte Anschlussvertrag im Dichtegleichungspaket,
SHA-256 `3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c`.
Dieser Audit liest den Vertrag und vorhandene Herleitungen/Register. Er
bildet keine eingeschränkte Matrix, führt keine Elimination durch, wählt
keinen neuen Minor und bewertet kein Intervall. Er nimmt insbesondere
keinen Rang oder erfolgreichen stationären Zeugen vorweg.

## 1. Gegenstand und stationärer Übergang

Die bereits vor stationärer Einsetzung abgeleitete Matrix lautet
`C=G_q|_(u,a)`. Ihre 396 ursprünglichen Zellen bleiben der Gegenstand.
Die Substitution φ(y4)=y5 wird auf diese fertigen Polynome angewandt.
Ein neu eingeschränktes G zu differenzieren wäre ein anderer Auftrag.

Der Homomorphismus φ ist durch Übertragen des y4-Exponenten auf y5,
Nullsetzen des y4-Exponenten und exakte Addition kollidierender rationaler
Koeffizienten wohldefiniert. Die volle ursprüngliche Exponentenlänge
bleibt erhalten. Für jeden Punkt x mit x_y4=x_y5 gilt zellenweise
`C(x)=φ(C)(x)=Ĉ(x)`.

Die 32 stationären Übergänge setzen voraus, dass die jeweils übernommenen
Existenz-, M-Regularitäts- und y4=y5-Nachweise genau denselben ursprünglichen
`source_final_state_sha256` betreffen. Das vorhandene Integrationsregister
enthält diese Bindung und den Status `DELTA_ZERO_ON_STATIONARY_SET`.
Es ist keine neue Aussage über alle stationären Lösungen ausserhalb der
gebundenen Fälle. Weitere stationäre Relationen bleiben möglich.

Die rechteckigen Boxen werden nicht verändert: Ein Polynom mit y4-Exponent
null darf auf der ursprünglichen y5-Koordinate bewertet werden. Weder ein
Schnitt der y4-/y5-Intervalle noch ein Ersetzen der gespeicherten Box ist
dafür nötig oder im Vertrag erlaubt.

## 2. Fraktionsfreie Rechnung und übersprungene Spalten

Sei R der rationale Polynomring in der festen vollständigen Variablenfolge,
F sein Bruchkörper. R ist ein Integritätsbereich. Ein kanonisches Polynom
ist genau dann null, wenn seine Termliste leer ist.

Zu Beginn einer Eliminationsstufe seien die bereits gewählten Zeilen in
ihrer tatsächlichen Auswahlfolge I und die Pivotspalten in ihrer aufsteigenden
Originalfolge J gespeichert. Die aktiven Einträge der fraktionsfreien
Rechnung sind orientierte erweiterte Minoren der ursprünglichen Ĉ, mit
festem Zeilenpräfix I und Spaltenpräfix J. Der vorherige Pivot d ist der
entsprechende Präfixminor; für die leere Auswahl ist d=1.

Die Determinantenidentität für zwei angehängte Zeilen und Spalten liefert

    p P_ik − P_ij P_rk = d Pneu_ik.

Dies rechtfertigt die verlangte exakte Division. Ein Tausch zweier aktiver
Zeilen verändert die bereits ausgewählten Präfixzeilen und d nicht.
Die Orientierung wird durch die weitergeführte Zeilenfolge erfasst.
Eine nachträgliche Sortierung der ausgewählten Originalzeilen ohne
Vorzeichenkorrektur wäre daher falsch.

Ist die ganze aktive Teilspalte exakt null, liefert diese Spalte keinen
neuen Pivot. Das Überspringen ist korrekt; die nächste Erweiterung verwendet
die tatsächlich gewählten, gegebenenfalls nicht benachbarten Spalten J.
Es müssen keine Spalten getauscht oder Normierungen eingeführt werden.

Unabhängig von dieser allgemeinen Determinantenbegründung muss die konkrete
Ausführung **jede** Division mit Rest null und **jede** Identität
`d*Pneu_ik=U_ik` koeffizientenweise prüfen. Die Zähler müssen aus dem
unveränderten Stufenstand gebildet werden. Ein Divisionsrest oder ein
Widerspruch bleibt NOT_CERTIFIED; ein anderer Pivot oder ein numerischer
Ersatz wäre kein vertragsgemässer Reparaturversuch.

## 3. Globaler Oberrang ohne punktweise Nennerannahme

Über F sind alle als Polynome nichtnull geprüften Pivots und d invertierbar.
Jeder aktive Zeilenschritt hat dort die Form

    Zeile_i ← (p/d) Zeile_i − (P_ij/d) Zeile_r.

Zusammen mit den Zeilentauschen ist dies eine invertierbare
Zeilenoperation. Frühere Pivotspalten sind im aktiven Block null.
Der dokumentierte Abschluss aus r nichtnull Pivots und dem **vollständigen**
verbleibenden Nullblock beweist deshalb Rang_F(Ĉ)=r. Bei sechs Pivots ist
der Restblock in den späteren Spalten leer und der Oberrang sechs bereits
durch die Spaltenzahl begrenzt. Bei r=0 muss die ganze Ĉ null sein.

Alle (r+1)-Minoren sind dann in F null und wegen der injektiven Einbettung
R→F bereits das Nullpolynom in R. An jedem reellen Punkt gilt daher
Rang(Ĉ(x))≤r. Diese Folgerung bleibt auch dort richtig, wo ein formaler
Pivot oder d verschwindet. Es wird nirgends ein rationaler Hilfsnenner
punktweise ausgewertet. Zusätzliche Pivotintervalle sind nicht erforderlich
und vom Vertrag ausdrücklich ausgeschlossen.

Für das ursprüngliche C gilt dieser Oberrang an den gebundenen stationären
Fällen via C(x)=Ĉ(x). Ein einzelner verschwindender 6×6-Minor hätte diesen
globalen Schluss nicht geliefert.

## 4. Fester Zeuge und stationäre untere Schranke

Die gewählten Originalzeilen I in Auswahlfolge und Pivotspalten J bestimmen
genau einen Zeugen `Z=det(Ĉ[I,J])`. Er wird aus der ursprünglichen
eingeschränkten Matrix gebildet, nicht aus einem scheinbar günstigen
Teilblock der eliminierten Matrix. Die feste Leibniz-Expansion und die
getrennte Laplace-Expansion müssen auf dieselben rationalen Koeffizienten
führen. Ein Nullpolynom bei r>0 widerspräche der behaupteten Pivotwahl.
Für r=0 gilt ausdrücklich det(leer)=1.

Alle Matrizen, Pivotentscheidungen, Zeilenbewegungen, Nullentscheidungen,
Zähler, Quotienten, Identitätszellen, r, I, J und Z werden vor jeder
Intervallphase versiegelt. So hängt die Zeugenwahl nicht von späteren
Intervallendpunkten ab.

Ein nullfreies einschliessendes Z-Intervall auf der unveränderten Box
beweist Rang(C(x))≥r an den darin enthaltenen stationären Lösungen. Mit
dem Oberrang folgt Rang(C(x))=r. Enthält das Intervall null, folgt nur
Rang(C(x))≤r; weder Rangabfall noch eine konkrete Nullstelle sind dadurch
bewiesen. Auch ein generisch nichtnull Polynom kann stationär verschwinden.

Die Intervallarithmetik muss insbesondere gerade Potenzen nullhaltiger
Intervalle mit unterer Grenze null bilden. Die festgelegte expandierte
Monomsumme ist konservativ; gemeinsame Variablenabhängigkeiten dürfen zur
Einschliessung vergessen, aber nicht durch Mittelpunktwerte ersetzt werden.
Die 32 Zeugenbewertungen je Implementierung benötigen keine zusätzliche
Bewertung alter Faktoren, von C-Zellen oder von Eliminationsnennern.

## 5. Implizite Karte und Interpretationsgrenze

Die übernommene Herleitung liefert an den tatsächlich stationären Zuständen

    M D_q u + C = 0,       D_q u = −M⁻¹ C.

Bei derselben geerbten M-Regularität haben C und D_q u denselben Kern und
damit denselben Rang. Eine neue Vollinverse von M ist nicht erforderlich.
Die ausgewählten Gleichungszeilen des C-Minors sind keine automatisch
ausgewählten beobachtbaren u-Komponenten.

Ein festgestellter Rang r bestimmt zunächst die Dimension 6−r des
infinitesimalen Kerns in den gewählten sechs q-Argumenten. Er identifiziert
kein bestimmtes einzelnes Argument als redundant und beweist keinen
physikalischen Eichquotienten. Aussagen über eine konstante Rangumgebung,
endliche Niveaufasern oder ein gemeinsames N25-/N26-Bild erfordern ihre
jeweiligen zusätzlichen Voraussetzungen; sie werden hier nicht neu
berechnet oder als automatischer Studienbefund behauptet.

Unverändert bleiben: w4=w5 wird weder geprüft noch vorausgesetzt; P3 HOLD;
acht Pilotradien und 60 Checkpoints NOT_RUN; physikalischer Randimpuls,
Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige
physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung
NOT_PROVED.

## 6. Konkrete Prüfstellen für Code und Protokoll

1. Vollständigkeit der 396 ursprünglichen und eingeschränkten C-Zellen;
   feste Zeilen-/Spaltenlabels und 46/48 Variablennamen; keine Neudifferentiation.
2. Sichere Kopie des Stufenstands; feste erste nichtnull aktive Pivotzeile;
   vollständige aktive Nullspalten und finaler Nullblock; richtige Minororientierung.
3. Eigene rationale Polynomarithmetik in beiden Implementierungen; vollständiger
   Vergleich der verlangten Zwischenbelege, nicht nur von Endrängen oder Hashes.
4. Zeitbudget 240 Sekunden je Familie und Implementierung einschliesslich
   Einschränkung, Elimination, Zeuge und Identitätsprüfungen. Monomgrenze 200000
   je explizitem Ergebnis-Dictionary nach jedem Monombeitrag, auch in Divisionen.
   Eine globale Prozessspeichergrenze wird damit nicht behauptet.
5. Getrennte unveränderliche Erstlauf- und Phasensiegel; tatsächliche beobachtete
   Replays des finalen Originals und einer frischen ZIP-Extraktion; keine
   historische Statusdatei als Ersatz für tatsächliche Ausführung.

Diese Punkte konkretisieren den bestehenden Vertrag. Sie führen kein neues
wissenschaftliches Auswahlverfahren oder zusätzliches Intervallbudget ein.

## 7. Gelesene Quellen

- `native_dichtegleichungen_delta45_v0_1/Anschlussvertrag.md`, SHA-256 oben.
- Dessen `Integrationsregister.json`, SHA-256
  `6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af`.
- Dessen `quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/README.md`,
  Abschnitt 2, sowie `audit_theorie/HERLEITUNG.md`, insbesondere Abschnitte 2–6.
- Das gepinnte `Abhaengigkeitsregister.json` wurde nur auf vorhandenes
  Schema/Metadaten gelesen; daraus wurde keine neue Matrixeinschränkung gebildet.

**Kein mathematischer Vertragswiderspruch gefunden.** Die Ausführung darf nach
vollständiger Code-/Planbindung beginnen. Ein späteres PASS des Verfahrens ist
von einem möglichen fachlichen OPEN oder NOT_CERTIFIED getrennt auszuweisen.
