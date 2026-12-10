# Theorieaudit vor der Ausführung: δ45 auf der stationären Lösungsmenge

Stand: 9. Dezember 2026. Rolle: getrennte mathematische Prüfung des bereits
festgelegten Anschlussvertrags; keine symbolische Konstruktion und keine
neue Boxbewertung durch diesen Audit.

## 1. Prüfgrundlage und Status

Geprüft wird `quellen/faktorzeugen/Anschlussvertrag.md`, dessen Inhalt im
vorgelagerten Paket als `NEXT_CONTRACT_NOT_RUN` archiviert ist. Seine sieben
expliziten Quellenpins wurden an den unveränderten lokalen Quelldateien
gegen SHA-256 geprüft; alle stimmen überein. Schema, Fallfolge,
Variablenabbildungen und bereits gespeicherte Zusammenfassungen wurden
gelesen. Neue S-, H-, A- oder R-Polynome und neue Intervalle wurden für
diesen Vorabaudit weder konstruiert noch ausgewertet.

**Ergebnis des Vertragsaudits: logisch geeignet, sofern die nachfolgenden
Ausführungs- und Herkunftsgates tatsächlich bestehen.** Dieser Satz ist
keine Aussage über das noch unbekannte Ergebnis der 32 Fälle.

Der Vertrag betrifft zwei konkrete Familien N25/N26, jeweils heavy/light
und m=20,…,27. Die geerbten Aussagen über Existenz stationärer Lösungen
und Regularität von M werden als getrennte Quellvoraussetzungen verwendet.
Ein bestandener neuer Intervalltest ersetzt keinen Herkunftsnachweis dieser
Voraussetzungen.

## 2. Weshalb die zwei Zeilen genügen können

Sei Σ_c die ursprüngliche stationäre Lösungsmenge des Archivfalls c
innerhalb seiner unveränderten vollen Box B_c. Die Zeilen `flow_y4` und
`flow_y5` gehören zum F-Block des vorhandenen G. Für jedes x in Σ_c gilt
daher F4(x)=F5(x)=0. Die Transformation

    S = F4 + F5,   H = F4 − F5

ist über den rationalen Zahlen invertierbar:

    F4 = (S+H)/2,   F5 = (S−H)/2.

Sie fügt keine neue Modellgleichung hinzu und verliert keine der zwei
ausgewählten Gleichungen. Die Bezeichnungen symmetrisch/antisymmetrisch
beschreiben nur diese Zeilenkombination. Sie setzen keine Austausch-
Symmetrie von y4/y5, der übrigen Gleichungen oder der Randdaten voraus.

Die festgelegten nullbasierten Zeilenindizes müssen zusätzlich gegen die
Labels geprüft werden: N25 12/13 und N26 13/14. Der Prüfer muss die Original-
G-Zeilen und ihre rationalen Normierungen verwenden. Ähnlich benannte
Zeilen eines anderen Registers sind kein Ersatz.

## 3. Monische Restidentität

Im Polynomring ℚ[übrige Variablen][y4] besitzt die Division durch das monische
Polynom y4−y5 eindeutig einen Quotienten A und einen y4-freien Rest R:

    H = A (y4−y5) + R,   R = H|_{y4=y5}.

Die Existenz und Eindeutigkeit dieser Division benötigt keinen Körper der
rationalen Funktionen und keine Division durch einen variablen Ausdruck.
Die Hauptkonstruktion nach der im Vertrag ausgeschriebenen Monomregel ist
eine endliche rationale Polynomoperation. Der algebraische Ersatz y4=y5
zur Definition des Restes ist keine Einschränkung der Zustandsbox und
keine Annahme über stationäre Lösungen.

Vor jeder Intervallbewertung sind folgende Identitäten vollständig und
mit exakten Koeffizienten zu prüfen:

1. S=F4+F5 und H=F4−F5;
2. die beiden Rückidentitäten F4=(S+H)/2 und F5=(S−H)/2;
3. H=A(y4−y5)+R;
4. R ist y4-frei und stimmt mit der formalen Restsubstitution überein;
5. F4,F5,S,H,A,R sind pbar-frei und verwenden nur die vorab gebundene
   aktive Quellvariablenmenge.

Ein als leere Termliste dargestelltes Nullpolynom ist ausdrücklich zu
prüfen. Es darf nicht nur wegen einer leeren oder fehlenden Ergebnisdatei
als Null interpretiert werden. Exponentenvektoren müssen die ganze
gebundene Variablenfolge enthalten; sparse Termauslassung darf weder
Variablenslots noch fehlende Nullgewichte ersetzen.

## 4. Logik der drei wissenschaftlichen Fälle

Auf Σ_c liefert H=0 die Identität A(x)δ45(x)+R(x)=0.

**Fall Z:** A(B_c) enthält null nicht und R(B_c) ist genau [0,0]. Dann
ist A an jedem Punkt der Box ungleich null und R überall null. Also gilt
δ45(x)=0 für jedes x in Σ_c. Weil der feste Minor den Faktor δ45 enthält,
verschwindet dieser Minor auf Σ_c. Dies beweist keinen Rangabfall der
gesamten Matrix C; dessen Rangstatus bleibt OPEN.

**Fall NZ:** R(B_c) enthält null nicht. Wäre δ45(x)=0 an einer stationären
Lösung, ergäbe die Restidentität R(x)=0, ein Widerspruch. Daher gilt
δ45(x)≠0 auf Σ_c. Die fünf anderen Faktoren des schon gebundenen Minors
sind auf der ganzen Box nullfrei; also ist derselbe feste 6×6-Minor dort
an jeder stationären Lösung ungleich null. C hat sechs Spalten, folglich
ist sein Rang genau sechs. Erst mit der getrennt geerbten Invertierbarkeit
von M folgt außerdem Rang(D_q u)=Rang(−M⁻¹ C)=6.

**Fall U:** Keine dieser Voraussetzungen ist erfüllt. Der Test entscheidet
δ45 nicht und der Rangstatus bleibt OPEN. Ein nullhaltiges A- oder
R-Intervall beweist keine Null des jeweiligen Polynoms auf Σ_c.

Die beiden ersten Regeln sind hinreichend; ihre Nichterfüllung beweist
weder das Gegenteil noch einen physikalischen Misserfolg. Die Intervalle
von A und R sind allgemeine expandierte Einschliessungen. Anders als die
disjunkten linearen Faktoren des Vorpakets sind ihre Wertebereiche ohne
separaten Beweis nicht als exakt anzunehmende Boxbilder zu bezeichnen.

## 5. Konsistenz und strenge Aussagegrenze

Alle Aussagen auf einer leeren Menge Σ_c wären formal wahr, aber kein
wissenschaftliches Rangzertifikat für eine vorhandene stationäre Lösung.
Darum muss die nichtleere geerbte Lösungsmenge über den unveränderten
Quellfall und dessen Existenzzertifikat gebunden bleiben. Liefert der neue
Test einen Widerspruch zu dieser Voraussetzung, ist der Ergebnisstatus
NOT_CERTIFIED, nicht ein erfolgreicher Rangnachweis.

Eine ohne neue Polynomintervalle mögliche Mindestkontrolle ist:
Identisch verschwindendes A beziehungsweise das exakte Intervall
A(B_c)=[0,0] zusammen mit nullfreiem R(B_c) widerspricht stationärer
Existenz. Ebenso darf ein behaupteter δ45=0-Schluss keinem übernommenen
nullfreien δ45-Intervall gegenüberstehen; ein δ45≠0-Schluss darf nicht
mit dem übernommenen Einzelintervall [0,0] zusammenfallen. Der bereits
archivierte δ45-Bereich und die fünf übrigen Faktorbereiche dürfen dazu
nur gelesen werden. Keine neue H-, δ45- oder Produktbewertung ist nötig.

Die völlige Ausschliessung aller denkbaren Zertifikatsfehler wird durch
diese Kontrollen nicht behauptet. Ihre Aufgabe ist es, offensichtliche
logische Widersprüche nicht als wissenschaftlichen Erfolg zu deklarieren.

## 6. Herkunfts- und Ausführungsgates für die Implementierungen

Vor dem ersten wissenschaftlichen Lauf sind Plan, Originalvertrag,
vollständiges Quellinventar, Codes, Serialisierung und Umgebung zu binden.
Für jede Box müssen der historische `source_final_state_sha256`, der
aktuelle vollständige `final_state`-Hash und die Variablen-Slotabbildung
übereinstimmen. Die Heldaten, Nullgewichte w15,w17,w20,w22 und die
Terminalslots N25:24/N26:25 bleiben erhalten. Der Pbar-Ausschluss darf
nicht durch erfundene Intervalle umgangen werden.

Das Zählen expliziter sparse Ergebnispolynome nach jedem Monombeitrag ist
eine konkrete Budgetprüfung. Es ist kein formaler globaler Speicherbeweis.
Ein Timeout, ein Überschreiten der 200000-Monom-Grenze, eine ungültige
Termliste oder eine fehlende Identität muss den Lauf beenden. Ein anderer
Algorithmus darf danach nicht stillschweigend den fehlgeschlagenen
Erstlauf ersetzen.

Nach den beiden Konstruktionen und ihren getrennten Koeffizientenprüfungen
sind die vollständigen Ergebnisse erneut vor den Boxbewertungen zu
versiegeln. Je Implementierung werden genau die vorgesehenen 64
Polynomdatensätze erzeugt: in der festgelegten Fallfolge A, dann R.
Das Nullpolynom erhält ausdrücklich einen Datensatz [0,0]. Alle Monom-
und Summenintervalle sind zu speichern, nicht nur Endpunkte. Erst nach
den getrennten Erstsiegeln erfolgt der vollständige Ergebnisvergleich.

Zwei spätere lesende Replays wiederholen dieselben Prüfungen. Die echten
Prozessbelege enthalten Start/Ende, Exitcode und Ausgaben; eine
deterministische Sollreferenz wird nicht als tatsächlicher Laufnachweis
ausgegeben. Replays müssen Paketmitgliedschaft, Bytes und Änderungszeiten
unverändert lassen.

## 7. Konsequenz für die weitere Arbeit

Der sinnvolle Anschluss hängt vom noch ausstehenden Befund ab. Ein
gesicherter Nullschluss würde den jetzigen Minor als stationären
Rangsechs-Zeugen ausschliessen und eine separat begrenzte Untersuchung
der vollständigen C-Matrix rechtfertigen. Er autorisiert keine neue
Minorensuche innerhalb dieses Auftrags. Ein Nichtnullschluss würde
hingegen die sechs mathematischen Eingangsrichtungen dieser stationären
Karte zertifizieren. Keiner der beiden Schlüsse zählt physikalische oder
eichreduzierte Freiheitsgrade und keiner setzt P3 frei.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.
