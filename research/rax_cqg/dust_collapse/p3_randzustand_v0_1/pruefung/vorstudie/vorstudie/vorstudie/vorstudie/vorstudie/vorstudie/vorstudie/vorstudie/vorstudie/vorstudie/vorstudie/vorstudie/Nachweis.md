# Konstruktion und Geltungsbereich

## 1 · Welche Vergangenheit bleibt fest?

Sei J(i) die Menge aller Vorgänger von i einschliesslich i selbst. Eine lokale Fortschreibung erzeugt einen neuen Eintrag aus der örtlichen Rolle, den bereits gelieferten Vorgängerdaten und gegebenenfalls einem **jetzt** gewählten Eingriff. Präpariert man dieselben Daten auf einem abgeschlossenen früheren Teil, müssen alle in diesem Teil erzeugten Einträge für jede zulässige Fortsetzung gleich sein. Eine vorab neu optimierte Gesamthistorie erfüllt diese Bedingung im Allgemeinen nicht.

Für N25 und N26 ist J(16) = {0, 1, 2, 15, 16}. Ereignisse 17 und 20, beide Empfänger sowie Ort 7 fehlen. J(7) enthält 19 Orte. Der Leser wird erst nach Ablage des Eingangs bei 7 gewählt. Die Zeitwerte des Feldes bis 7 stammen aus den vorbereiteten Lösungen von #549 ohne Leser. Diese Vorgabe kann Information aus der früheren stationären Randwertaufgabe tragen. Die neue **Markierungsregel** liest keinen dieser Feldwerte. Der **Feldtest** ist ein bedingter Anfangswertversuch ab 7.

Der lokale Transport sieht eine Quellenrolle bei 2 und das örtliche Merkmal „Leerort“ für 15, 17, 20 und 22. Es ist eine mitgelieferte Eigenschaft der Präparation. Ein Leerort kann ein Paket weiterleiten. Die Markierung ist teilbar. Weder eine materielle Identität des Staubes noch ein elementares Teilchen wird daraus gefolgert.

## 2 · Weshalb zwei reservierte Anteile?

Nehmen wir an, an der Gabel sei die positive Menge q vollständig und sofort zuzuteilen. Keine Reserve, keine spätere Korrektur, keine weiteren Empfänger. Betrachte die beiden ursprünglichen Fortsetzungen mit beiden Empfängern auf N25 und N26 und jeweils zwei Varianten.

- Wird die Kante von 16 nach 18 entfernt, bleibt die gesamte Vergangenheit von 19 gleich.
- Ersetzt man die Kante von 16 nach 19 durch eine von 17 nach 19, bleibt die gesamte Vergangenheit von 18 gleich.

Die Transitivität und die direkten Kanten werden nach den Änderungen geprüft. In allen Fällen bleibt J(16) gleich. Die Mengen x bei 18 und y bei 19 müssen bei unveränderter örtlicher Information gleich bleiben. Die drei Anforderungen x = q, y = q und x + y = q widersprechen sich. Für den grössten absoluten Bilanzfehler E gilt

    q = (q−x) + (q−y) + (x+y−q) ≤ 3E.

Die Schranke q/3 ist scharf bei x = y = 2q/3. Dann erhält das Paar zusammen zu viel. Verlangt man x+y ≤ q, ist mindestens eine der Einzelmengen höchstens q/2. Gleiche Hälften erreichen die scharfe Fehlerschranke q/2. Für q = 1/16 ergeben sich 1/48 und 1/32. Das ist ein Satz über die geprüfte Klasse möglicher Ordnungsfortsetzungen. Die geänderten Graphen sind keine nachgewiesenen Lösungen der X6-Feldgleichungen.

Auch die Beschränkung auf Wege zu einer später gewählten Senke hilft nicht. Eine neue Kante von 21 nach 8 lässt die Vergangenheiten von 16, 18, 19, 7 und 21 gleich. Sie ändert bei 19 die Menge der direkten Nachfolger, die später 10 erreichen, von {7} auf {7, 21}.

## 3 · Lokaler Algorithmus und Erhaltung

Der Versuchsaufbau stellt zwei getrennte Ausgänge sowie die spätere Paarquittung bereit. Damit ist die Anzahl der Konten vorab festgelegt. Die Anzahl real eintreffender Empfänger bleibt offen. Im symmetrischen Aufbau erzwingt die Invarianz unter Austausch zweier gleich behandelter Konten zusammen mit Erhaltung gleiche Hälften. Die austauschbare Behandlung ist eine Zusatzannahme. Die Ordnung allein erzwingt sie nicht.

1. Die Quelle bei 2 markiert a = 1/16 und liefert den Anteil r sowie die Seitenquote b. Die zusätzliche Trägermenge im Transportversuch ist Q = 3/4. Der erste leere direkte Empfänger in den geprüften Ordnungen ist 15. Er leitet an den nichtleeren Ort 16 weiter. Die Eindeutigkeit gilt auf den beiden geprüften Graphen.
2. An der Gabel entstehen die beiden festen Ansprüche ar und a(1−r). Beide Konten erhalten im Trägerversuch Q/2. Der Eingangswert r wird aus dem weitergereichten Paket entfernt. Die Ereignisnummern 18 und 19 kommen in dieser Regel nicht vor.
3. Ein nichtleerer direkter Empfänger der Gabel prüft, ob er einen leeren direkten Vorgänger besitzt. Das trifft auf 18 wegen 17 und 20 zu, auf 19 nicht. Er übernimmt nur den passenden Anspruch. Ort 19 reserviert gegebenenfalls den Bruchteil b für einen Seitenempfänger. Die Seitenquittung verlangt genau einen nichtleeren direkten Vorgänger und keinen Eingang der ersten Farbe. Bei 21 sind die direkten Vorgänger 19 und der Leerort 22. Bei 7 kommt auch der nichtleere Ort 14 hinzu.
4. Nur ein vollständiges Paar erlaubt eine Lesung. Das Fehlen eines Eingangs ist von einer eingetroffenen Nullmenge unterscheidbar. Die Hauptmenge a[1−b(1−r)] läuft ab 7 drei Schritte weiter. Der Seitenbestand ab(1−r) liegt bei 21. Die entsprechenden Trägermengen sind Q(1−b/2) und Qb/2. Diese Weiterleitungsdauer gehört zum Versuchsaufbau.

Auf einem nach unten abgeschlossenen Zwischenstand zählen sämtliche erzeugten Ansprüche, deren Einlösung noch nicht erfolgt ist, einschliesslich der Endbestände. Ein Schritt ersetzt genau die eingelösten Beträge durch gleich grosse Summen. Deshalb bleibt der Bestand nach Ereignis 2 gleich (Q,a), falls jeder Anspruch höchstens einmal eingelöst wird. Davor ist er null. Der Lesewert ist Information und wird nicht als zweite Materialmenge gezählt.

Wichtig ist die Eindeutigkeit. Zwei unvergleichbare Bewerber mit derselben lokalen Rolle können den Konflikt nicht allein erkennen. Die externe Prüfung verwirft einen doppelten Bezug, sie verteilt nichts nachträglich um. Ausfälle hinterlassen offene Ansprüche. Die Konstruktion garantiert keinen Abschluss für andere Graphen. Bei einer vollständigen Paarung mit b = 0 bleibt die Summe für jedes r zwischen 0 und 1 exakt gleich a.

## 4 · Passive Farbe im unveränderten Materialstrom

In der Lösung ohne Leser von #549 bezeichnen y₆ und y₇ die beiden Wegmengen über 15 und 16, mit Fortsetzung über 18 bzw. 19. Die Indizes beginnen bei null. Alle vier zertifizierten Lösungen erfüllen y₆, y₇ > 0,08604. Die Markierung benötigt nur die Abschnitte ab 2. Auf den zwei Wegen wird dort die jeweilige Teilmenge ar und a(1−r) eingefärbt. Der ungefärbte Rest ist nichtnegativ. Jeder der beiden Wege hat selbst bei einseitiger Färbung noch mehr als 0,02354 Reserve. Die obere Grenze für die gesamte färbbare Menge bei festem r ist

    min(y₆/r, y₇/(1−r))   mit Auslassung eines Terms bei Nenner null.

Die Rechnung verwendet die Wegintervalle mit Radius 10⁻⁴⁸. Jeder farbige Kantenbetrag wird mit den tatsächlich lokal erzeugten Ansprüchen verglichen. Die Wegzerlegung wird ausschliesslich im nachgelagerten Kapazitätsnachweis benötigt. Der Farbanteil hat nur bei 2 eine Quelle und bei 10 einen Abgang. Die Färbung ändert die Gesamtmenge an 2 nicht. Sie kann als zusätzliche passive Eigenschaft auf dem bereits vorliegenden Material geführt werden.

Die primäre Mischvariable z aus #549 bleibt separat bestehen. Schon ohne Leser liegt sie um etwa 1,9 · 10⁻¹⁴ über 1/2. Die neue Marke wird als zusätzlicher passiver Anteil modelliert. Die im Trägerversuch verwendete Aufteilung von 3/4 über 16 wird bei diesem Vergleich nicht übernommen. Auf der Kante von 19 nach 21 ist die alte Kapazität null. Eine positive Seitenströmung benötigt deshalb eine eigene Präparation.

## 5 · Prüfung aller Zwischenstände

Die beiden Ordnungen umfassen 40 und 45 direkte Kanten. Ein Zwischenstand ist eine nach unten abgeschlossene Ereignismenge. Beginnend mit der leeren Menge ergänzt der Prüfer jeden möglichen nächsten Ort. Der lokale Schritt erhält nur seine direkten Vorgänger. Stimmen sein Resultat und die eingelösten Konten bei jeder Erweiterung mit dem Referenzlauf überein, folgt die Unabhängigkeit von der Reihenfolge durch Induktion. Die Anzahl der Abläufe wird durch Addition der Anzahlen auf allen eingehenden Übergängen bestimmt.

| Ordnung | Zwischenstände | Übergänge | Zulässige Reihenfolgen |
|---|---:|---:|---:|
| N25 | 470 | 1 455 | 2 139 988 236 |
| N26 | 506 | 1 563 | 11 713 528 128 |

Die Zahlen gelten jeweils für jedes der zehn Programme. Es sind fünf Werte r ∈ {0, 1/4, 1/2, 3/4, 1} und zwei Werte b ∈ {0, 1/2}. Zusätzlich prüft der Lauf pro Ordnung 16 feste Umnummerierungen für jedes Programm, die umgekehrte Reihenfolge gleichzeitiger Möglichkeiten und die umgekehrte Reihenfolge der Eingänge.

Für jedes Programm erzeugt ein getrennter Prozess aus nur fünf Orten den Stand bis 16. Dessen serialisierte Ausgabe wird byteweise verglichen, eingelesen und mit zwei Reihenfolgen fortgesetzt. Beide Ordnungen liefern für das gleiche Programm denselben Stand. Vor Wahl des Lesers werden ausserdem die bis 7 vorhandenen Stromdaten, die vorbereiteten Zeiten und die benötigten Anfangsparameter festgehalten. Ihre Bytes müssen nach der Rechnung übereinstimmen. Der SHA-256-Wert dient als Kennung für diesen Vergleich.

Bei 80 Einzelausfällen entfällt jeweils eine der Verbindungen 16→18, 16→19, 18→7 oder 19→7. Im zweiten Fall tritt 17→19 hinzu. Bei allen bleibt die Summe erhalten und die Paarlesung gesperrt. Eine frühere Regel für 21 prüfte nur die Abwesenheit des ersten Paareingangs. Fiel 18 aus, konnte auch 7 die Seitenmenge beanspruchen. Die oben angegebene Bedingung behebt diesen Einzelfehler. Entfernt man gleichzeitig 14→7 und 18→7, reicht auch diese lokale Bedingung nicht mehr. Die zehn Fälle mit aktiviertem Seitenweg werden wegen doppelter Inanspruchnahme verworfen. Dasselbe Problem zeigt ein zusätzlicher Empfänger mit der Rolle von 19. Ein allgemeines Verfahren zur eindeutigen Vergabe in beliebigen wachsenden Ordnungen bleibt offen.

## 6 · Warum eine blosse Neulösung des späteren Blocks scheitert

Zwei Gegenrechnungen betreffen die alte Wirkung. Alle früheren Feldwerte, Seitenwerte, Wegmengen und übrigen Eingriffe bleiben jeweils fest.

**Alle früheren Gleichungen weiter verlangen.** Zwei Lösungen sollen sich nur in den Zeiten, Gewichten und drei Randvariablen der Orte 8, 9, 10 unterscheiden, bei zusätzlicher reiner Zeitlast dort. Für den früheren Ort i lautet die Differenz seiner Zeitgleichung

    Σⱼ Cᵢⱼ [Δ(wⱼ tⱼ) − tᵢ Δwⱼ] = 0,     j ∈ {8, 9, 10}.

Die folgenden Paare haben dieselbe Zeile für diese drei späteren Orte und keine direkte Stromkopplung dorthin. Die unteren Schranken der Zeitabstände gelten in allen vier Ausgangsboxen.

| Paar | Zeile | Betrag des Zeitabstands |
|---|---|---:|
| 11 und 16 | (−8, 0, 0) | > 0,73 |
| 12 und 13 | (16, −8, 0) | > 0,115 |
| 18 und 19 | (−9, 16, −8) | > 0,021 |

Subtraktion der beiden Gleichungen eines Paars erzwingt nacheinander Δw₈ = Δw₉ = Δw₁₀ = 0. Wiedereinsetzen und Positivität der Gewichte fixieren die Zeiten. Aus den drei Gewichtsgleichungen folgen dann unveränderte Randvariablen, weil κ/S positiv ist. Eine zusätzliche unkompensierte Zeitlast verbleibt im Gleichungssystem. Diese Sperre gilt unter den genannten Fixierungen. Sie schliesst andere Freiheitsgrade oder eine erweiterte Dynamik nicht aus.

**Nur neun spätere Gleichungen gemeinsam lösen.** Die Inverse des Jacobi-Blocks für t, w und U an 8 bis 10 ergibt in allen vier Fällen ∂t₈/∂L₁₀ > 0,00236 bei verschwindender Zusatzlast. Eine nachträgliche Last an 10 beeinflusst also 8. Das Vorzeichen entspricht einer addierten Last in der Zeitgleichung. Für die rationale Näherungsinverse R und die Matrix D am alten Zentrum wird die maximale absolute Zeilensumme verwendet. Aus dem Ableitungsrahmen von #549 folgt

    δ = ‖I−RD‖ + ‖R‖ 10⁶ (10⁻⁴⁸ + 10⁻⁶²) < 1,
    ‖Dₑₓₐₖₜ⁻¹−R‖ ≤ ‖R‖ δ/(1−δ) < 10⁻⁴⁴.

Das ist eine partielle Antwort des neunstelligen Blocks. Das vollständige System reagiert anders. In #549 verschiebt der alte aktive Leser die Aufteilung um rund 1,04123 Prozentpunkte zwischen beiden Einstellungen.

## 7 · Ein gerichteter Versuch ab 7

Pro Schritt i = 8, 9, 10 werden ausschliesslich die eingehenden Terme der bisherigen Feldgleichungen und die hier eintreffende Last verwendet. Ausgehende Terme und die erneute Variation der Vergangenheit entfallen. Das ist ein neues dynamisches Gesetz. Die Reaktion des Lesers ist ebenfalls neu. Der Leser kann die beiden bei 7 eingetroffenen Marken A und B getrennt erfassen. Die drei Einstellungen führen zu h = 0, A/a oder −B/a. Auch bei ausgeschaltetem Antrieb liegt die Paarquittung vor. Die Last ist L₈ = 10⁻⁶ h, L₉ = L₁₀ = 0. Die Polarität und die Verstärkung sind Modellannahmen. Der Lesereffekt ist somit eine bewusst erzeugte Antwort.

Sei Q₇ die weitergeleitete Trägermenge, S = w₇, k = κ, H = κm. Die früheren Randparameter heissen hier α und β zur Unterscheidung von Marke und Seitenquote. Der Start ist U₇ = Hα/H. Die zusätzliche Endlast Bᵢ ist Hβ an 10 und sonst null. Der Rechenschritt an 8 oder 9 empfängt den Wert Hβ nicht. Für p vor i sei nₚ die Zahl der Ereignisse strikt zwischen p und i. Die Reihenfolge p = i−1 bezeichnet hier den jeweiligen direkten Trägervorgänger.

    cₚ = C(nₚ) + 2⁻³⁸ Q₇ · 1[p = i−1]
    C(0), C(1), C(2), C(3) = 1, −9, 16, −8, danach null
    Pⱼ = Σₚ cₚ (tᵢ − tₚ)ʲ      für j = 1, 2
    d = tᵢ − tᵢ₋₁,    e = d−1,    v = wᵢ/S−1

Die drei örtlichen Gleichungen für tᵢ, wᵢ und Uᵢ sind

    0 = −wᵢ P₁ + k(Uᵢ−e) + Lᵢ
    0 = −(19+P₂)/2 + k(Uᵢ−v)/S
    0 = H(Uᵢ−Uᵢ₋₁) − k(Uᵢ−e) − k(Uᵢ−v) − Bᵢ.

Elimination der zweiten und dritten Gleichung ergibt

    D = S(19+P₂)/(2k)
    Uᵢ = [H Uᵢ₋₁ + Bᵢ + k(D−e)]/(H−k)
    wᵢ = S(1+Uᵢ−D).

H−k ist strikt positiv. Die Zeitgleichung ist folglich kubisch in d. Für jede der 264 untersuchten Zellen werden drei getrennte Vorzeichenwechsel innerhalb (−5000, 0), (0, 2) und (2, 5000) eingeschlossen. Der Leitkoeffizient ist strikt positiv. Damit sind alle reellen Nullstellen erfasst. Die erste läuft rückwärts, die dritte verletzt 0 < wᵢ < 1. Die zweite ergibt einen zulässigen Wert nach allen Vorgängerzeiten. Sie ist unter diesen Bedingungen eindeutig.

Die Rechnung erfolgt mit ganzzahligen Intervallgrenzen in Schritten von 10⁻⁶⁸ und Rundung nach aussen. Die vorgegebenen Zeiten und S werden um 10⁻⁴⁸ aufgeweitet, die vier skalierten Parameter um 10⁻⁶². Eine Mittelpunktsrechnung wählt nur die zu prüfenden Grenzen. Beide Vorzeichen werden anschliessend am gesamten Koeffizientenintervall geprüft. Einsetzen der Lösung in die drei ursprünglichen örtlichen Gleichungen muss jeweils ein Intervall mit null ergeben. Der Existenznachweis beruht auf den Vorzeichenwechseln.

## 8 · Was sich aus dem Test schliessen lässt

Vier Ausgangszustände, zehn Präparationen und drei Leser ergeben 120 Fälle. Für 24 weitere Gegenversuche wird bei unverzweigter Fortsetzung ab 7 eine einzelne Last von ±10⁻⁶ an 8, 9 oder 10 angelegt. Frühere Zellprotokolle bleiben bytegleich. Die Zeit im belasteten Ort und an allen folgenden Orten reagiert mit dem Vorzeichen der Last. Zusammen ergeben sich 88 verschiedene Feldläufe. Ein zweiter Prozess erhält pro Schritt nur eine Eingabezeile mit den vorliegenden Zahlen. Alle Zellprotokolle müssen mit der direkten Rechnung übereinstimmen.

Im Leitfall N25, W = 2042, r = 1/2 und b = 0 bewirkt die positive Leserstellung gegenüber „Aus“ an 8, 9 und 10 rund +3,569, +2,380 und +1,184 in Einheiten von 10⁻⁹. Die Änderung der alten Zeitgleichung bei 16 wäre dabei −8 Δ[w₈(t₈−t₁₆)] ≈ +3,857 · 10⁻¹¹. Sie ist bei jeder von null verschiedenen Leselast von null getrennt. Der Wert an 16 bleibt also nur fest, weil diese frühere Gleichung nicht erneut gefordert wird.

Bereits ohne Leser weichen die Zeiten um −0,014891, −0,047752 und −0,076398 von der stationären Referenz ab. Dieser Unterschied ist eine Folge des Dynamikwechsels. Weder eine Messgenauigkeit noch eine experimentell beobachtete Kraft folgt daraus. Die Marke ist auch keine Eichung von Masse, Eigenzeit oder Arealradius.

Der nächste entscheidende Test ist die Herleitung einer gerichteten Randantwort aus dem lokalen früheren Zustand und die Vorhersage der unbelasteten Zeiten 8 bis 10 ohne Nachjustieren an diesen Zeiten. Dazu sollten die Zustände getrennt zur Herleitung und zur blinden Prüfung verwendet werden. Die bisherigen stationären Zeiten dienen als Beziehungstest zur Vorstudie. Sie sind kein unabhängiger physikalischer Messstandard.
