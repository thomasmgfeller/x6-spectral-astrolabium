# Vorabaudit: ursprüngliche Dichtegleichungen und δ45

Stand: 9. Dezember 2026. Dieser Audit liest den gesamten gebundenen
Anschlussvertrag und Originalquellschemata. Er konstruiert keine neuen
Polynome und bewertet keine Originalboxen.

## Prüfgrundlage

Grundlage ist `quellen/delta45/Anschlussvertrag.md`, SHA-256
`b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba`.
Alle zehn dort genannten Dateipins stimmen mit den übernommenen Dateien
überein. In beiden Familien wurden die Original-G-Indizes 0/1 mit beiden
Labelfeldern `density_w4`/`density_w5` und je neun Quelltermen abgeglichen.
Eine Summe, Differenz oder Division dieser Originalterme wurde nicht
ausgeführt. Vollständige Quellmitgliedschaft, Existenz und M-Regularität
bleiben zusätzliche Herkunftsgates des Pakets.

**Ergebnis: Der vorab festgelegte Test und seine Schlussregeln sind
mathematisch tragfähig.** Dies sagt nichts über den noch unbekannten
K/E-Befund aus. Sein wissenschaftlicher Start benötigt die gemeinsame
Versiegelung von Plan, Quellen, Codes, Serialisierung und Umgebung.

## Zwei ursprüngliche Gleichungen

Für jeden unveränderten Archivfall c sei Σ_c die ursprüngliche
stationäre Lösungsmenge innerhalb der vollständigen Box B_c. Die beiden
ausgewählten Zeilen D4,D5 gehören schon zum F-Block von G. Daher gelten
auf Σ_c die beiden Gleichungen D4=D5=0.

Die feste Transformation Sρ=D4+D5, Hρ=D4−D5 ist über ℚ invertierbar:
D4=(Sρ+Hρ)/2 und D5=(Sρ−Hρ)/2. Sie verliert keine der beiden Zeilen
und fügt keine neue Stationaritätsbedingung hinzu. Die Namen der
Quellzeilen setzen weder w4=w5 noch eine Austausch-Symmetrie der
Modellfamilie oder ihrer Randdaten voraus.

Die volle aktive Quellvariablenmenge umfasst 46 bzw. 48 Slots und wird
lexikographisch geordnet. Auch in diesen Zeilen unbenutzte aktive Slots
bleiben in jedem Exponentenvektor erhalten. Das verhindert, dass eine
verkürzte Darstellung mit einer anderen Originalkarte verwechselt wird.
pbar-Variablen sind auszuschliessen; neue pbar-Intervalle sind nicht erlaubt.

## Eindeutige monische Division

Im Ring ℚ[übrige aktive Variablen][y4] existieren eindeutig K und ein
y4-freier Rest E mit

    Hρ = K (y4−y5) + E,   E = Hρ|y4=y5.

Die monische Division benötigt keine rationalen Funktionen und keine
Division durch einen variablen Ausdruck. Der formale Ersatz y4=y5 zur
Restdefinition verändert keine Zustandsbox und setzt keine Eigenschaft
stationärer Lösungen voraus. E≡0 ist ein mögliches Ergebnis, keine
Prämisse des Plans.

Die Haupt-Monomregel und eine unabhängig programmierte Langdivision
sind geeignete getrennte Konstruktionen. Vor Intervallbewertungen sind
alle sechs Identitäten vollständig zu prüfen: Sρ- und Hρ-Definition,
beide Rückidentitäten, Hρ=Kδ45+E und die Restsubstitution. Zusätzlich
sind y4-Freiheit von E und pbar-Freiheit aller Polynome zu prüfen.
Eine fehlende Ergebnisdatei ist kein Nullpolynomnachweis. Auch ein
Nullrest benötigt seine vollständige Produkt- und Substitutionsprüfung.

## Schlussregeln auf derselben stationären Menge

Auf Σ_c gilt K(x)δ45(x)+E(x)=0.

- Ist K(B_c) nullfrei und E(B_c) genau [0,0], folgt δ45=0 auf Σ_c.
  Der bereits gebundene feste Minor verschwindet dort. Der Rang der
  vollständigen Matrix C bleibt OPEN, denn andere Minoren sind damit
  nicht entschieden.
- Ist E(B_c) nullfrei, kann δ45 an keiner stationären Lösung null sein:
  Sonst wäre dort E=0. Mit den fünf geerbten nullfreien Minorfaktoren
  und dem nichtnull konstanten Vorfaktor folgt ein nichtnull 6×6-Minor.
  Weil C sechs Spalten hat, ist Rang C=6. Erst unter der getrennt
  geerbten Invertierbarkeit von M folgt Rang(D_q u)=Rang(−M⁻¹C)=6.
- Trifft keine dieser hinreichenden Regeln zu, lautet die Entscheidung
  UNDECIDED und der Rangstatus OPEN. Ein nullhaltiges Intervall beweist
  für sich weder einen stationären Nullpunkt noch ein Nullpolynom.

Keine dieser Regeln setzt voraus, dass die K/E-Einschliessungen exakte
Bildmengen der gesamten Box sind. Sie dürfen ohne eigenen Beweis nicht
als solche bezeichnet werden. Die Sonderaussage über disjunkte Faktoren
des früheren Minorprodukts ist hier nicht automatisch übertragbar.

## Widerspruchsgates und alter Rest

Bei geerbter stationärer Existenz ist K≡0 oder K(B_c)=[0,0] zusammen
mit nullfreiem E ein Zertifikatswiderspruch: Die stationäre Gleichung
wäre unerfüllbar. Dies muss NOT_CERTIFIED ergeben und darf kein
Rangzertifikat sein. Ebenso widerspricht ein neuer Delta-Nullschluss
einem geerbten nullfreien Delta-Intervall; ein Nichtnullschluss
widerspricht einem geerbten Delta-Intervall [0,0].

Die früheren A/R-Ergebnisse bleiben unverändert gebunden. Sie haben
δ45 nicht entschieden und sind deshalb kein Gegenbeweis gegen einen
späteren neuen Schluss. Sollte δ45=0 auf Σ_c folgen, ergibt die bereits
geprüfte alte Identität H=Aδ45+R=0 auf derselben Menge auch R=0. Dieser
logische Schluss verändert weder die alten Intervalle noch die Tatsache,
dass R als freies Polynom acht nichtnull Terme besitzt. Er rechtfertigt
keine neue R-Faktorisierung, keine R-Neubewertung und keine Aussage w4=w5.

Eine leere Menge Σ_c würde konditionale Schlüsse formal trivialisieren.
Deshalb ist das getrennte Existenzgate nötig. Die Mindest-Widerspruchs-
kontrollen behaupten keine vollständige Fehlerfreiheit aller geerbten
Zertifikate; sie verhindern, offensichtliche Widersprüche als Befund
auszugeben.

## Ausführung und Budget

Je Implementierung sind genau zwei neue symbolische Konstruktionen
vorgesehen, in Reihenfolge N25/N26. Es gelten 240 Sekunden je Ordnung
und höchstens 200000 Einträge in jedem expliziten Ergebnis-Dictionary,
gezählt nach jedem Monombeitrag. Ein Ressourcenabbruch oder eine
verletzte Identität beendet die Studie ohne Ersatzalgorithmus.
Die Containergrenze ist kein formaler globaler Speicherbeweis.

Vor den Boxbewertungen werden vollständige Identitäten und deren
getrennte Gegenprüfungen versiegelt. Es bleiben genau 32 Originalfälle
in der Folge N25/N26 × heavy/light × m=20,…,27; in jedem Fall K vor E.
Der volle final_state und sein historischer Hash, Heldaten, Nullgewichte
und Slotabbildungen werden geprüft. Je Implementierung entstehen genau
64 Polynomdatensätze, einschliesslich [0,0]-Datensätzen für Nullpolynome.
Alle Monom-, Potenz-, Produkt- und Summenspuren werden exakt verglichen.

Es gibt keine weiteren Sρ/Hρ/δ45/A/R-/Zeugenbewertungen, keine neue
Wurzel, keinen Mittelpunkt, keine Teilbox, Kontraktion oder Intervall-
schnitt. y4=y5 darf nicht vorab in eine Zustandsbox eingesetzt werden.
Sämtliche Erstlaufbelege sind unveränderlich. Zwei tatsächliche lesende
Replays vergleichen dasselbe finale Paket; Sollreferenzen ersetzen keine
beobachteten Prozesszeiten, Ausgaben und Exitcodes.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik
bleiben NOT_DERIVED; gemeinsame physikalische Anfangspräparation und
gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.
