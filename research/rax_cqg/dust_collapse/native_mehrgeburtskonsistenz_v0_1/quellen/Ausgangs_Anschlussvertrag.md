# Anschlussvertrag: native Konsistenz der vorhandenen Mehrgeburtsfortsetzungen

**Status: PLANNED — begrenzter Folgeauftrag, noch nicht ausgeführt.**

Stand: 8. Dezember 2026. Ausgangspunkt ist der abgeschlossene Lauf
`materieller_anschluss_und_kausale_traeger_v0_1` mit Quellenpin
`1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3`. Dieser Vertrag beschreibt einen
neuen Vorbereitungstest. Er gehört nicht zu dessen bereits bestandenen
Kontrollen und ändert keine bisherigen Ergebnisdateien.

## 1. Was erhalten bleibt

Die vorhandene kanonische Route bleibt ein funktionsfähiger **bedingter
Zusatzapparat**. Auf den bestehenden Geometrien wurden 198 vollständige
symplektische Schaltungen und 198 vollständige Kovarianzzertifikate geprüft.
Die zweite positive Generation nach der gemeinsamen Quelle v21 wählt v24
in N25 beziehungsweise v25 in N26; diese Regel ist bei lokal verfügbaren
Positivmarken vergangenheitslokal und erweiterungsstabil. Die zugehörigen
normierten Antworten sind +8 beziehungsweise −18. N23 besitzt keinen
strikt späteren positiven Empfangsort. Sein Lesen am Sender selbst hängt
von der ausdrücklich gewählten lokalen Gate-Reihenfolge ab. Daraus wird
kein später materieller Empfang oder Endtypentscheid durch Ausbleiben
eines Ereignisses abgeleitet. Quellen: [Trägeraudit][T] und
[kanonisches Register](Kanonische_Traegerkontrolle.json).

Der [Präparationsaudit](audit_praeparation/PRAEPARATION.md) hat bei sämtlichen
32 archivierten Fortsetzungen gegenüber N23 derselben Massenzweigfamilie
acht alte Uhr- und sieben alte Gewichtsintervalle getrennt. Die archivierten
stationären Lösungen stellen somit keine unverändert übernommene gemeinsame
N23-Vorgeschichte bereit. Das größte durch die Boxen nicht ausgeschlossene
gemeinsame Anfangsideal ist `{v0,v1,v2,v3}`. Komponentweise Überlappung ist
kein Existenznachweis einer gemeinsamen exakten Anfangslösung.

Die zusätzlichen kanonischen Speicher und ihre vollständige N19-Gaußpräparation
bleiben ausdrücklich zusätzliche Ressourcen. Sie werden weder aus sieben
festen Skalarwerten noch aus positiven Staubmarken abgeleitet. Der
[Kopplungsaudit](audit_kopplung/KOPPLUNG.md) erhält die vorhandenen materiellen
Uhrgeräte, die bedingte kotangentiale Randkonstruktion und die passive
Teststreuung. Eine begründete Verbindung dieser Strukturen auf den aktuellen
Kontaktorten ist weiterhin eine Modellfrage.

## 2. Ein vorrangiger, entscheidbarer Vorbereitungstest

Zu prüfen ist ausschließlich:

> Können die tatsächlich vorhandenen N25- beziehungsweise N26-Ordnungen mit
> positiven neuen Staubgewichten an eine vollständig unveränderte stationäre
> N23-Belegung angeschlossen werden, wenn die alten freien Uhrgleichungen
> weiterhin dieselben freien Gleichungen bleiben und keine zusätzlichen
> Quellen oder Haltekräfte eingeführt werden?

Der Test betrifft die **zwei beziehungsweise drei vorhandenen neuen
Staubereignisse zusammen**. Er wiederholt nicht den abgeschlossenen
Einzelgeburtsnachweis für einen zusätzlich erfundenen Empfänger r*.
Wechselwirkungen zwischen den neuen Ereignissen und mögliche Summen-
Kompensationen müssen in der vollständigen Erweiterungswirkung enthalten
sein. Eine Addition isolierter Einzelgeburtsurteile genügt nicht.

Die Frage ist bereits aus den Originaldaten bestimmt: Der unveränderte
[Stationaritätssnapshot](quellen/Stationaritaetsdaten.json.gz) enthält
`old_orders`, `old_coefficients`, die alten freien Uhr- und Gewichtsorte,
die zusätzlichen Freiheitsorte sowie die native Dichtekonstante 19.
Die vorhandene native Staubwirkung ist im
[archivierten Wirkungsvertrag](audit_kopplung/quellen/wirkung/action_contract.json)
und [Originalmodell](audit_kopplung/quellen/wirkung/model.py) angegeben.
Für diesen notwendigen Konsistenztest wird weder ein neues g noch eine
neue Geräte- oder Poissonstruktur benötigt.

## 3. Unveränderter mathematischer Vertrag

Die alten Ereignisse sind `O={v0,…,v22}`. Die echten Fortsetzungsmengen lauten
`Z25={v23,v24}` und `Z26={v23,v24,v25}`. Vor der Ableitung ist anhand der
Originalrelationen zu bestätigen, dass O jeweils ein Anfangsideal ist und
alle alten Intervallkoeffizienten unverändert bleiben. Numerische Labels
dürfen nicht als zusätzliche Zeitordnung behandelt werden.

Auf festem C wird genau die vorhandene Wirkung benutzt:

\[
S_{\rm dust}(C,T,w)=-\frac12\sum_{x\in C}w_x
\left(1+\frac12\sum_{y\prec x}B_{xy}(T_x-T_y)^2\right),
\qquad B_{xy}=a\,c_{(y,x)},\quad a>0.
\]

Die archivierten Koeffiziententupel haben dabei die Reihenfolge
`(Vergangenheit,Zukunft)`; die Matrixindizes von B lauten entsprechend
`(Zukunft,Vergangenheit)`.

Die Werte aller alten T und w bleiben beim Vergleich gleich. Die Voraussetzung
ist, dass die ursprünglichen freien N23-Gleichungen erfüllt sind; hierfür
werden keine gerundeten Boxmittelpunkte als exakte Lösungen eingesetzt.
Die neuen Gewichte werden als strikt positiv behandelt und die Uhren müssen
die tatsächlich vorhandenen strikten Ordnungsrelationen erfüllen. Die
archivierten gehaltenen Terminaldaten werden als Randdaten geführt, nicht
nachträglich zu freien Variablen oder zu Ausgleichskräften erklärt.

Die native Γ-Normierung und die Rohkoordinaten bleiben getrennt. Ein Wechsel
zu archivierten y-Werten verwendet allein die bereits festgelegte gemeinsame
Brücke

\[
T=\sqrt{\frac{2}{19a}}\,y.
\]

Es gibt keine endtypabhängige Neukalibrierung. `J_w`, `j_phi` und `q_A` bleiben
verschiedene Eingaben. Für diesen Vorbereitungstest wird keiner dieser
Begriffe zu einer neuen Kompensationsquelle gemacht; die kanonische
Gerätewirkung wird nicht zusätzlich in die native Wirkung hineingelesen.

Aus der **vollständigen** Differenz

\[
\Delta S=S_{\rm dust}(O\cup Z,T,w)-S_{\rm dust}(O,T|_O,w|_O)
\]

sind alle alten Variationsbeiträge abzuleiten. Bei bestätigter Idealeigenschaft
muss für einen alten Ort k gelten

\[
\Delta E_{T_k}
=\frac{\partial\Delta S}{\partial T_k}
=\frac12\sum_{z\in Z}w_zB_{zk}(T_z-T_k),
\qquad
\Delta E_{w_k}=0.
\]

Die Gleichung für T_k wird nur an den tatsächlich freien alten Uhrorten als
Stationaritätsforderung verwendet. Für gehaltene alte Orte ist dieselbe
Ableitung als Randreaktion auszuweisen. Insbesondere darf ein freier Ort
nicht deshalb aus dem Test entfernt werden, weil sein eigenes Gewicht null
ist: Zukünftige Wirkungszeilen können weiterhin von seiner Uhr abhängen.

## 4. Prüfverfahren und endlicher Abschluss

Der Folgeauftrag erstellt ein kleines selbständiges Python-Prüfpaket mit
unveränderten Quellkopien, Quellenmanifest, lokal fixiertem Prüfplan und
exaktem Ergebnisregister. Er umfasst zwei Geometrien, keine neue
Geometriesuche und keine nachgelöste Kopplungsfamilie.

1. Die c-Koeffizienten werden unabhängig aus den offenen Intervallen beider
   Originalordnungen rekonstruiert und mit dem Snapshot verglichen. Alte
   Freiheitsmengen und gehaltene Randorte werden ausdrücklich registriert.
2. Die vollständige Wirkung wird symbolisch differenziert. Die 30 freien
   alten Uhrzeilen und 22 freien alten Gewichtszeilen beider Erweiterungen
   werden mit den obigen Differenzformeln verglichen. Gehaltene Uhrzeilen
   erscheinen in einem getrennt bezeichneten Randreaktionsregister.
3. Gesucht wird pro Erweiterung ein exaktes Vorzeichen- oder algebraisches
   Zertifikat, das die gleichzeitige Forderung `Delta E_Tk=0` an allen alten
   freien Orten mit positiven neuen Gewichten und strikter Ordnung ausschließt.
   Alle Beiträge der zwei beziehungsweise drei Geburten bleiben dabei zusammen.
4. Ein Zertifikat wird unabhängig aus der vollständigen Ableitung und der
   Intervallkoeffizientenzeile geprüft. Eine reine Nullgewichtskontrolle darf
   das algebraische Verschwinden der Last prüfen; sie ist keine physisch
   präparierte Vakuumgeschichte. Eine vollständige Relabeling-Kontrolle
   transportiert auch Freiheits- und Randmarken.

Die Quelleninspektion zeigt bereits einen konkreten Kandidaten für Schritt 3:
v15 gehört zu den alten freien Uhrorten. Die gespeicherten Koeffizienten
lauten in N25 `c_(15,23)=−8`, `c_(15,24)=0` und in N26
`c_(15,23)=c_(15,24)=−8`, `c_(15,25)=0`, wobei `c_(k,z)=B_zk/a`.
Dies begründet eine **analytische Erwartung vor dem Folgelauf**. Sie muss
gegen Ordnung, Normierung, vollständige Wirkung und Freiheitsvertrag
reproduziert werden. Der geplante Test ist damit nicht verblindet; ein
ausgeführtes neues Ergebnisregister liegt durch diesen Vertrag noch nicht vor.

Ein negatives Zertifikat schließt nur die im Kasten formulierte eingefrorene
Fortsetzung mit unverändert freien alten Gleichungen aus. Es behauptet keine
Nichtexistenz neu angepasster stationärer Lösungen, keiner gemeinsamen Lösung
ab `{v0,…,v3}` und keiner anders begründeten Randverklebung. Falls der
notwendige Test keinen Ausschluss liefert, lautet das Ergebnis
`NOT_EXCLUDED_BY_OLD_EOM_TEST`; erst zusätzliche neue Gleichungen und eine
Existenzprüfung könnten daraus eine vollständige Fortsetzung machen.
Ein Komponentenintervall mit Null darin genügt hierfür nicht.

Der Auftrag endet mit diesem reproduzierbaren Konsistenzurteil und seiner
Reichweite. Eine Suche nach beliebigen Kopplungen zur Reparatur eines
negativen Ergebnisses gehört nicht zum Lauf.

## 5. Danach verbleibende Modellentscheidung

Der nächste benötigte Modellinput ist ein **nativer Rand- und
Präparationsvertrag** für den aktuellen Anschluss: Welche gemeinsamen
Anfangsdaten werden festgehalten, welche Zwischenranddaten werden verklebt,
und wie werden die aus derselben Wirkung folgenden Randimpulse behandelt?
Eine vollständige eingefrorene N23-Belegung und ein bloß boxenkompatibles
Viererideal sind unterschiedliche Voraussetzungen.

Die vorhandene [bedingte Randkonstruktion](audit_kopplung/quellen/canonical_boundary_v0_1/DERIVATION.md)
ist dabei ausdrücklich verfügbar. Aus der hier ohnehin bestimmten
`Delta S` darf ihr Wirkungsdifferential als mögliche formale Randreaktion
angegeben werden. Seine Interpretation als physikalischer Randimpuls auf
den aktuellen Trägern erfordert aber den tatsächlichen Transport der dortigen
Randvariablen, Constraints und Präparation. Die frühere spezielle
Vier-Vorgänger-Reduktion wird nicht ohne Ableitung übertragen; insbesondere
werden kein globaler Gewichtimpuls am w=0-Atom und keine verborgene Haltekraft
eingeführt. Das Vorliegen eines mathematischen Kotangentialraums entscheidet
diese physikalische Auswahl nicht.

Diese eine Modellentscheidung ist vor einer neuen materiellen Kopplung
transparent festzulegen. Der Vertrag verlangt nicht, alle sieben offenen
Kontaktfelder parallel zu lösen. Bis dahin bleiben die bestehenden
kanonischen Gates, die vollständige Präparation und ihre positiven
Trägerkontrollen erhalten, mit ihren ausdrücklich bedingten Aussagen.
Es werden keine neuen Konstanten, keine Zielwertanpassungen und keine
Informationen über den späteren Endtyp zur Präparation oder Schaltung benutzt.

## 6. Statusgrenzen

Der Folgetest ist **PLANNED / NOT_RUN**. Ein künftiges PASS seines Prüfers
würde die korrekte Reproduktion des jeweiligen Konsistenzurteils bezeichnen,
nicht automatisch eine physikalische Freigabe. Materielle Übertragung,
verlässliche Endtypklassifikation, eine gemeinsame native Anfangslösung,
Arealradius und Massenkalibrierung sind damit weiterhin nicht nachgewiesen.
P3 bleibt **HOLD**; die acht Pilotradien und 60 P3-Prüfpunkte bleiben
**NOT_RUN**.

[T]: audit_traeger/TRAEGER.md
