# N60 · Was der kollektive Ausgleich vorhersagt

[Vorabfestlegung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/194586ab67d6c36c29fb58918924807b721d58ac). Vor der Auswertung waren die synchronen Wurzelzahlen, das lokale Scheitern in N56 und die Ränge bekannt. Die zwei Muster A und B wurden hierfür neu gewählt. Sie haben verschiedene ungeordnete Zeitmengen. Neun Graphen je Muster liefern 18 bedingte Rechenfälle. Das sind weder unabhängige Stichproben noch Messdaten. Alle neuen Zahlen beziehen sich auf Skalenzeiten u.

## Gewählte Regel

Für jede Fünfergruppe werden die ersten drei Zeiten wie in N56 aus den Eingaben berechnet. Aus N57 kommt die Rechtsinverse Q. Jeder Durchlauf berechnet die vierten Zeiten U = 85,658828888435 · 1 + Q a und die zugehörigen Gewichte neu. Mit der vollständigen Summe R über alle Stränge ist der nächste Wert von a gleich a + R/0,558. Am synchronen frühen Zweig hat diese Abbildung die Ableitung (1 + β/0,558) I, ungefähr 0,000521 I. Das begründet lokale Konvergenz durch Stetigkeit nahe dem Fixpunkt. Es garantiert keine bestimmte Anzahl Schritte für die Testdaten.

Der Rechenkern bildet die Spalten aus fünf Kindern, dem Profil 112222 und den Vorgängern des Strangs. Nach dem vierten Ort liegen die Kinder ausserhalb der Kopplungsreichweite. Der älteste offene Ort v trägt seine Reaktion bei Entstehung und die Beiträge der drei folgenden Orte. Die Gewichtsfunktion für den nächsten Ort ist affin. Mit r = u−v und w(u) = b+a' r erfüllt r die Gleichung a' r² + b r − p_v/8 = 0. Wir rekonstruieren p_v bei jedem Schritt neu, sortieren beide Wurzeln und verfolgen jeden zulässigen Weg. Der Test verwendet die reine Kettenform ab der vierten Schicht. Die Auswahl der gemeinsamen vierten Zeiten bleibt eingefroren.

## Ergebnisse

Alle 18 gestörten Fälle erreichen die Schwelle nach neun Aktualisierungen. Maximalbetrag des Kinderrests unter 1,451 · 10⁻³², grösste Verschiebung einer vierten Uhr unter 0,000945. Unter lokalem Mittelabschluss liegen die Maximalreste zwischen 0,0006397 und 0,001920. Ein Fehler von +0,01 am ersten Strang erzeugt bei neu berechnetem Gewicht mindestens 0,0055746. Die frühe fünfte Uhr liegt zwischen 88,54108 und 88,54279. Auf allen 930 Strangvorkommen bestätigen sich 2, 1, 2 und 0 zulässige Wege. Keine späte fünfte Wahl erreicht Schicht sechs. Ausfälle an Schicht acht gehören somit zur bestätigten Prognose. Die synchrone Kontrolle benutzt nur die frühe vierte Wahl.

Das Programm gibt je Fall die Zahl der Aktualisierungen, beide maximalen Reste, die grösste Korrektur, die Störkontrolle und die Extremzeiten aus. Zwei Durchläufe mit 72 und 104 Dezimalstellen müssen dieselben Klassifikationen und dieselben Werte bis auf 10⁻⁵⁵ absolut liefern. Die ausgewiesenen Grenzen betreffen diese Rechnungen. Es gibt keine rationale Zertifizierung der gestörten Bäume. Die ergänzende Kontrolle in ../kontrolle60 rekonstruiert die Gesamtordnungen bis einschliesslich der frühen fünften Schicht.
