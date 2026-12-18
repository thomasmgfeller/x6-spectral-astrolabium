# X6 · Eingangsregel, Endkraft und Übertragbarkeit der mechanischen Uhr

## 1 · Welche Vorhersage geprüft wird

Im vorherigen Versuch #560 wurde die zusätzliche Trägheit I = 145/100000000 an bereits bekannten Fällen gewählt. Diesen Wert halten wir für den Hauptversuch fest. Die reine Eingangsregel löst jede neue Zelle an 8, 9 und 10 aus dem mitgeführten Zustand und den jetzt anliegenden Kräften. Das Gerät erhält die Kontaktimpulse und die Spannenergie C. Seine aktive Dauer T und der Rücklauf R bis zum ersten absteigenden Nulldurchgang ergeben zusammen die abgelesene Dauer S.

    dᵢ = tᵢ − tᵢ₋₁
    Rᵢ(I) = √[π²/(8H) + 2π² I/Cᵢ]
    Sᵢ = Tᵢ + Rᵢ
    ρ₉ = d₉/S₉     ε = ρ₉ S₁₀/d₁₀ − 1

Der Hauptvergleich eicht den Gang ρ₉ wie bisher für jeden Verlauf einzeln. Im zweiten Vergleich wird sogar der Gang eingefroren. Dafür dienen ausschliesslich die beiden Anzeigen 8 und 9 aus 26_2042, Eingang, angepasst, Nulllast aus #560. Sie ergeben 2,38815968 bis 2,38816006. Der spätere Test eines frei optimierten gemeinsamen Gangs ist eine weitere, getrennte Frage.

Für die bedingte Vorhersage ist der mechanische Kontakt 10 bereits erfolgt. Die Vergleichsanzeige t₁₀ wird dem Leser erst danach übergeben. Der aktuelle Feldzustand beeinflusst die Kontaktkräfte. Das Verfahren belegt deshalb keine Vorhersage aus Ereignis 9 allein und keine eigenständige Messung physikalischer Eigenzeit. Der tolerierte relative Betrag von 2 % ist eine interne Diagnose.

## 2 · Zwei Wege zur Vorbereitung

Für N25 und N26 werden bei W = 2048 neue stationäre Lösungen der früheren gemeinsamen Wirkung berechnet. W ist der Steller an Ort 3. Der neutrale Wert liegt zwischen früheren Prüfpunkten. Die vorherige Lösung zu 2042 dient als Newtonstart. Wie in #551 prüfen wir die Kontraktion und Selbsteinbettung in einer Box vom Radius 10⁻⁴⁸ sowie strikte Zeitordnung, zulässige Gewichte und positive Wege. Die Eingaben für den Folgelauf umfassen die 19 frühen Zeiten und die geeichten Material- und Randwerte. Die späteren Gleichungen sind schon in der Vorbereitung wirksam. Diese Kontrolle prüft eine Übertragung innerhalb der bisherigen Familie.

Für A bis D wird nur die einschliessliche Vergangenheit P von 7 als feste Ordnung verwendet. Die 19 Orte sind 0 bis 7, 11 bis 20 sowie 22. Ihre Hasse-Kanten stehen in schnitt.py und werden separat gegen beide früheren Ordnungen geprüft. Von den Zeiten werden 0, 1, 2 + 32/K, 19/6 + (W−2048)/K und 7 an den Orten 0, 1, 2, 3 und 7 direkt vorgegeben, mit K = 2²¹. An 15, 17, 20 und 22 gelten die bisherigen Sollwerte τ. Diese harte Fixierung und die nachfolgende Wurzelwahl sind zusätzliche Modellannahmen.

Der Strom 3/4 läuft über 2 → 15 → 16 und je zur Hälfte über 18 und 19 nach 7. Für j in der Reihenfolge 4, 5, 6, 11, 12, 13, 14, 16, 18, 19 wird die eingehende Gewichtszeile mit den früheren Koeffizienten cᵢⱼ gelöst. qᵢⱼ ist der soeben festgelegte Stromanteil.

    19 + Σᵢ≺ⱼ (cᵢⱼ + 2⁻³⁸ qᵢⱼ)(tⱼ − tᵢ)² = 0

Die früheste Wurzel strikt nach allen direkten Eltern wird gewählt. An 18 und 19 sind jeweils zwei Wurzeln lokal kausal. Die ganze gewählte Ordnung wird abschliessend geprüft. Ein globales stationäres Gleichgewicht wird für A bis D nicht vorausgesetzt. Der Startwert U₇ ist der mitgeführte Materialwert. Die Konstanten κ = 106 und H = 424 orientieren sich an der Grössenordnung der bisherigen Materialien und sind extern gesetzt. Für A und B ist U₇ = −0,034, für C und D ist U₇ = 0. Nur an 10 wirkt in A und C die Endkraft B₁₀ = 7,1. In B und D bleibt sie null. Die Buchstaben bezeichnen Versuchsbedingungen.

## 3 · Was jeweils vor dem Eingriff gleich bleibt

Aus den 19 Orten werden die elf aktiven Kontakte mit höchstens drei bisherigen Nachfolgern übernommen. Die Materialzustände, Feldlösungen, belasteten Messgeräte und quantisierten Anzeigen stimmen für A und B sowie für C und D bis einschliesslich 9 paarweise überein. Bei gleichen frühen Lasten liefern auch verschiedene letzte Lasten dieselben frühen Datensätze. Die Endkraft wird nur im letzten lokalen Aufruf gesetzt. Zwei getrennte Prozesse berechnen die vier lokalen Fälle bei Nulllast und für den vollständigen Lastwürfel. In der zweiten Kopie fehlen die früheren Messdaten und zwei beim Modulimport verwendete Geometrietabellen sind leer. Für die 24 Kontakte sind Vorbereitung, Eingaben, Feld und Mechanik bytegleich. Dies prüft Dateiabhängigkeiten. Die Herkunft der Modellregeln und der gewählten Parameter bleibt davon unberührt.

Das Protokoll hält interne Vorgaben fest. Ein explorativer Vorlauf bei κ = 100, H = 400 und U₇ = 0 war bekannt. Die Hauptwerte, die beiden stationären Vergleiche und die vier lokalen Bedingungen wurden vor ihrer Auswertung festgelegt. Die allgemeinen Schranken und der Eingriff in die stationär vorbereiteten Fälle sind nachträgliche Analysen. Es liegt keine externe Blindstudie vor.

## 4 · Lastbereich, Gerät und Messung

Die drei kleinen Lasten L₈, L₉ und L₁₀ sind voneinander unabhängig und liegen in [−10⁻⁶, +10⁻⁶]. Die grosse Endkraft wirkt in einer anderen Gleichung und ist ein separater Eingriff. Die in #553 hergeleitete kubische Gleichung wird für das gesamte Intervall je Zelle eingeschlossen. Auswärts gerundete Koeffizienten und strikte Vorzeichen in den drei disjunkten Bereichen (−5000, 0), (0, 2), (2, 5000) sichern je eine Wurzel. Nur die mittlere erfüllt gleichzeitig positive Zeitfolge und 0 < w < 1. Die Endpunkte werden mit ganzzahliger Auswertung und nochmals nach dem Horner-Schema geprüft. Alle drei Ausgangsgleichungen müssen im Ergebnis null enthalten.

Die Geräterechnung verwendet die vollständige Energiebilanz 64 aus #560, einschliesslich Zeigern, Messwärme und Federanschlag. Die kleinste ausgewiesene Radreserve der sechs Hauptläufe liegt über 20. Die lokalen Winkelpaare (16,17) und (11,20) werden an 8 beladen. Im ersten Fenster liefert Paar A die mechanische Dauer, im zweiten Paar B. Die sieben Radabgriffe je Folgekontakt kontrollieren die aktive Dauer. Für sechs mal neun Punktfolgen werden Anzeigen mit Schritt 10⁻¹¹ und konservativ einer Einheit Unsicherheit gelesen. Jedes Fehlerintervall enthält den direkten Wert. Falsche Vorgeschichte, vorzeitige Zielanzeige und fehlender Radabgriff werden verworfen. Ein geändertes Vergleichsziel lässt die bereits erstellte Prognose unverändert.

Eine zweite numerische Integration verwendet Simpson für den Hub und Runge–Kutta vierter Ordnung für die freie Feder. An den 18 Nulllastkontakten der Hauptreihe liegt die grösste absolute Differenz auf den zwei Gittern unter 10⁻⁹. Die Impulsdaten sind gemeinsam. Die Intervallrechnung liefert die Schranken über den ganzen Lastwürfel, die gerundeten Messprotokolle betreffen nur die neun Punkte je Fall.

## 5 · Warum der Vergleich kippt

Bei Nulllast haben A und B d₉ ≈ 0,962424 und S₉ ≈ 0,402958 gemeinsam. Beim Ausschalten der Endkraft verkürzt sich der aktive Hub an 10 von 0,351578 auf 0,271657. Die Spannenergie fällt von 0,018508 auf 0,001524. Wegen des Terms I/C verlängert sich der Rücklauf von 0,066754 auf 0,147264. Beide Änderungen heben sich in der mechanischen Dauer fast auf.

    A   S₁₀ ≈ 0,418332     d₁₀ ≈ 0,984995     ε ≈ +1,4364 %
    B   S₁₀ ≈ 0,418922     d₁₀ ≈ 0,968203     ε ≈ +3,3410 %

Das Feldintervall schrumpft um etwa 1,70 %, während die Mechanik rund 0,14 % länger läuft. Gegenüber der gleichen Eichung bewegt sich die Anzeige damit in die falsche Richtung. Im nachträglichen Eingriff an N25 und N26 bleiben die jeweiligen stationär vorbereiteten Eingangsdaten bis 9 unverändert. Der Abschaltversuch ist eine neue Randbedingung während der Fortschreibung. Die abgeschaltete Fortsetzung ist kein neu gelöstes stationäres Gleichgewicht.

## 6 · Eine Schranke für jede gemeinsame Zusatzträgheit

Gesucht wird das Infimum des grössten absoluten Fehlers über alle angegebenen Bedingungen und deren Lastwürfel. Dabei darf ein gemeinsames I ≥ 0 gewählt werden. Das Gerät muss in allen Fällen wie in #560 mit positiver Zeigerbewegung, positiven Rückgaben, gültigen Winkeln und Energiebilanz funktionieren. Ein Ausfall zählt nicht als Erfolg. Die Aussage betrifft die idealen Modellzeiten. Für den Ausschluss genügt jeweils ein Paar bei Nulllast. Für die erreichbare obere Schranke wird eine konkrete Wahl im vollständigen Lastbereich aller betreffenden Fälle gerechnet.

Die tatsächliche aktive Zeit kann wegen früherer Messstösse von I abhängen. Wir schliessen sie deshalb wie in #560 für alle zulässigen Rückläufe ein. Nach 8 werden die beiden Winkelpaare von den Kontaktimpulsen nicht mehr verändert. Je Paar sinkt die Differenzenergie Ω²/4 bei einem Winkelimpuls J um J(Ω−J). Das Rad erhält J(Ω−2J) zurück und der Zeiger erhält J². Auch der Tempoabgriff verbraucht Differenzenergie. Die Summe aller positiven Rückgaben ist daher durch die anfängliche Differenzenergie beider Paare beschränkt. Diese liegt fallweise unter 0,00020. Ein Radabgriff multipliziert einen früheren Energieversatz mit (1+η)⁻². Die reine Radrechnung mit einer Zusatzenergie zwischen null und dem jeweiligen Höchstbetrag umschliesst somit alle halben Hubzeiten. Die Hülle [T⁻, T⁺] gilt unabhängig von I.

Zum Ausschluss einer Fehlergrenze δ bei Eichung an 9 verwenden wir x = 10, y = 9 desselben Falls und m = (1+δ)d₁₀/d₉. Für einen beliebigen gemeinsamen Gang ρ müssen alle Intervalle [(1−δ)d₁₀/S₁₀, (1+δ)d₁₀/S₁₀] einen gemeinsamen Punkt enthalten. Hier bezeichnen x und y zwei verschiedene Schlusskontakte und m = [(1+δ)/(1−δ)]dₓ/dᵧ. In beiden Fällen widerlegt ein strikt positiver Wert der folgenden unteren Hülle die angestrebte Grenze.

    L(I) = Tₓ⁻ − m Tᵧ⁺ + Rₓ(I) − m Rᵧ(I)
    r = Cᵧ/Cₓ
    (Rₓ′/Rᵧ′)² = r² [1/(8Hᵧ) + 2I/Cᵧ] / [1/(8Hₓ) + 2I/Cₓ]

Der Quotient der Ableitungen liegt zwischen r√(Hₓ/Hᵧ) und √r, da sein Quadrat ein Quotient zweier positiver affiner Funktionen ist. Liegen beide Endwerte unter m, fällt die Hülle. Dann reicht ihr positiver Wert an der Trennstelle für alle kleineren I. Liegen beide darüber, steigt die Hülle und deckt alle grösseren I ab. Die Ableitungsprüfung gilt nur für diese Hülle. Es wird keine Monotonie der vollständigen Messdynamik angenommen.

Für A und B mit Eichung an 9 liegt die Trennstelle bei 1,24388 · 10⁻⁶. A sperrt den unteren Bereich, B den oberen. Bei allen sechs Hauptbedingungen leisten C und B das Gleiche an 1,3618 · 10⁻⁶. Die nachträglichen Grenzen der stationär vorbereiteten Paare verwenden je den belasteten und den entlasteten Schlusskontakt. Die geprüfte Fehlerschwelle liegt jeweils um 10⁻⁸ im relativen Fehler über der berichteten Untergrenze. Die numerischen Differenzen, Ableitungsgrenzen und oberen Einschliessungen liegen in Schranken.json und Randwechsel.json.

## 7 · Die nachträglichen Grenzen richtig lesen

Mit der vorgeschriebenen Eichung an 9 beträgt der bestmögliche grösste Betrag über A und B mehr als 3,150 % und weniger als 3,152 %. Über alle sechs Hauptbedingungen liegt er zwischen 3,261 % und 3,264 %. Die beiden stationär vorbereiteten Paare mit und ohne Endkraft ergeben für N25 den offenen Bereich (3,150 %, 3,152 %) und für N26 (3,165 %, 3,167 %). Jede Zeile ist ein eigenes Optimierungsproblem.

Selbst wenn ein einziger gemeinsamer Gang zusätzlich frei gewählt wird, liegt das Optimum für A bis D zwischen 2,304 % und 2,307 %. Zum Ausschluss dienen A und B jeweils im Vergleich zu D. Bei allen sechs Hauptbedingungen liegt es zwischen 2,309 % und 2,310 %. Dann wird bei 1,2615 · 10⁻⁶ geteilt und N25 beziehungsweise B mit D verglichen. Die gemeinsamen Gänge 2,4185 beziehungsweise 2,413733 belegen die oberen Schranken an den entsprechenden Trennstellen. Sie sind nachträgliche Beispiele. Ein frei optimierter gemeinsamer Gang muss die frühe Eichung nicht genau erfüllen und kann deshalb beim allein bewerteten Schlusskontakt besser abschneiden.

Diese Aussagen gelten für den Federabschluss mit einem gemeinsamen Zusatzrotor, festen Materialannahmen und der beschriebenen linearen Auslesung. Keine der Schranken schliesst andere Mechaniken oder einen aus dem Zustand unabhängig bestimmten Randabschluss aus. Ob die beiden Endkräfte physikalisch austauschbare Zustände des Staubballs sind, bleibt offen. Der nächste Test sollte die Endkraft aus einem lokal fortgeschriebenen Randzustand bestimmen und die Regel vor der nächsten Messung festlegen. Die gemeinsame Identifikation von Masse, Eigenzeit und Arealradius bleibt offen.
