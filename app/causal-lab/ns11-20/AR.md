# NS12 und NS13 · Starkes und schwaches Signal bei zeitabhängigem Rauschen

**Einsatzbereich.** Eine gleichmässig abgetastete Zahlenreihe mit stabiler Referenz, endlicher Streuung und näherungsweise normalverteilten, unabhängigen Innovationen. Das Modell ist eine prüfbare Annahme. Die Annahme kann auch nach bestandener Referenzprüfung verletzt sein. Alle Meldungen dienen der Sichtung. Aus ihnen folgt weder eine Ursache noch eine Gerätefreigabe. Bei Schwingungen, kurzen Referenzen, wechselnden Betriebszuständen oder starker zeitlicher Abhängigkeit kann das Verfahren ungeeignet sein.

## NS12 · Annahme und Referenz

Das Modell lautet für eine Folge von Messwerten x mit festem Mittel m

    x[t] − m = φ (x[t−1] − m) + ε[t].

Die Referenz belegt die ersten B Messwerte. [ar.js](ar.js) verlangt mindestens 512 Referenzwerte, mindestens 128 nachfolgende Prüfwerte und höchstens 100 000 Werte insgesamt. Fehlende oder nicht endliche Werte machen die ganze Eingabe ungültig. Die folgenden Aussagen zur Zeitrichtung beziehen sich auf gültige Eingaben.

1. Der Referenzmittelwert m und die Stichprobenstandardabweichung s ergeben die normierten Werte y = (x − m)/s. Interne Skalierung vor der Mittelung begrenzt Überläufe. Bei fester Zentrierung schätzt das Programm φ als Summe der Produkte y[t]y[t−1] geteilt durch die Summe der Quadrate y[t−1], jeweils für t von 1 bis B−1. Bei |φ| > 0,90 bleibt die Auswertung aus.
2. Für n = B−1 Referenzresiduen e[t] = y[t] − φ y[t−1] gilt τ² = Σe[t]²/(n−1). Dieser Nenner ist eine Verfahrenskonvention. Die Parameter sind geschätzt. Eine unverzerrte Varianzschätzung wird nicht vorausgesetzt. In den Eingabeeinheiten gibt die Funktion s als `scale` und sτ als `innovationScale` zurück.
3. Die standardisierten Innovationen e/τ werden für die folgenden Diagnosen auf ±3,5 begrenzt. Bereits ein Betrag über 6 vor Begrenzung schliesst die Referenz aus. Bei einer Restkorrelation im Betrag über 3,5/√n für einen Abstand von 1 bis 10 erfolgt ebenfalls eine Enthaltung. Die Korrelation ist das um den Mittelwert zentrierte verzögerte Kreuzprodukt geteilt durch die gesamte zentrierte Quadratsumme.
4. Die grösste absolute Teilsumme der zentrierten Innovationen, dividiert durch die Wurzel ihrer zentrierten Quadratsumme, darf 1,7 nicht überschreiten. Dieselbe Prüfung gilt für die Beträge nach eigener Zentrierung. Fehlende Streuung oder numerisch unbrauchbare Parameter schliessen die Reihe aus.

Diese Grenzen sind heuristisch. Der Status `ok` betrifft die Referenz. `stopAt` kann später einen vorzeitigen Abbruch innerhalb der Prüfstrecke anzeigen.

## NS13 · Laufende Sichtung

Alle Modellparameter bleiben nach der Referenz fest. Die erste Prüfvorhersage verwendet den letzten Referenzwert. Für jeden folgenden Wert wird der Vorhersagefehler durch τ geteilt. Ein starker Impuls liegt vor, wenn sein Betrag die jeweilige Impulsschwelle erreicht. Dann geht der vorhergesagte Wert anstelle des Ausreissers in den nächsten Schritt ein. Damit soll die entgegengesetzte Folgemeldung nach einem isolierten Impuls vermieden werden. Bei anhaltenden starken Ausschlägen kann das Verfahren mehrere Werte nacheinander ersetzen.

Für die Pegelprüfung ist die Innovation eines gemeldeten Impulses null. Alle anderen werden auf ±3,5 begrenzt. Für jedes vollständig vorliegende rückwärts gerichtete Fenster der Länge w aus 24, 64, 128 und 256 gilt mit dem Mittel a der begrenzten Referenzinnovationen

    Pegelscore = (Summe der letzten w begrenzten Innovationen − w a) / √(w + w²/n).

Die zusätzliche Grösse w²/n berücksichtigt näherungsweise die Unsicherheit des Referenzmittels. Die Unsicherheit der Parameterschätzung ist damit nicht vollständig erfasst. Das betragsgrösste Fenster entscheidet. Eine echte Niveauverschiebung um Δ im Messsignal liefert nach dem Übergang im Mittel den Innovationseffekt (1−φ)Δ/(sτ) vor Begrenzung. Positive Abhängigkeit erschwert die Erkennung. Ein grösserer Ausschlag oder eine Änderung der Streuung können die Interpretation verfälschen.

Für den k-ten Block zu je 1 024 Prüfpositionen, beginnend bei k = 1, beträgt die Schwelle √(c² + 4 ln k) mit c = 5,6 für Impulse und 4,55 für Pegel. Der Zusatz bremst die Häufung bei langer Beobachtung. Die überlappenden Fenster und Modellschätzungen erlauben keine Aussage über ein garantiertes Fehlalarmniveau. Der Score ist keine Wahrscheinlichkeit.

**Laufzeitstopp.** Ab dem 128. Prüfwert prüft das Verfahren alle 32 Werte die letzten 128 begrenzten Innovationen. Acht 16er-Blöcke werden jeweils für sich zentriert. Das verringert den Einfluss langsamer Lageverschiebungen. Die Summe der Produkte benachbarter Werte innerhalb der Blöcke wird durch die gesamte zentrierte Quadratsumme geteilt. Bei Betrag über 0,45 oder ohne Restvariation endet die Prüfung vor einer Alarmentscheidung an diesem Index. Ein numerischer Überlauf stoppt ebenfalls. Der nullbasierte Index `stopAt` ist der erste nicht mehr bewertete Wert. Die vorherigen Meldungen bleiben sichtbar und zählen auch in der Auswertung. Ohne Stopp ist der Wert `null`. Kurze Änderungen und Abhängigkeiten bei anderen Abständen können unentdeckt bleiben.

Die Meldungen tragen Vorzeichen und Art. Gleichgerichtete Impulsfolgen werden unmittelbar zusammengefasst. Bei Pegelmeldungen sind bis zu acht Lückenpositionen innerhalb einer Gruppe zulässig. Anfang und Ende beziehen sich auf Meldungen. Der angezeigte Peak und das dazugehörige Fenster sind rückblickende Zusammenfassungen. Ein Alarmzeitraum ist keine Rekonstruktion von Beginn oder Dauer einer Störung.

## Zusatzuntersuchung nach den ersten Stressversuchen

Starke Verteilungsschwänze und Änderungen der Abhängigkeit erzeugten in der Gegenprobe Fehlalarme. Die folgende **nachträgliche** Diagnostik [caution.js](caution.js) ergänzt Warnungen. Das eingefrorene AR-Verfahren, die Zulassung und alle Ursprungsalarme bleiben unverändert.

- Eine hohe Pearson-Kurtosis K der n **unbeschnittenen** Referenzinnovationen löst bei K > 3 + 3,5√(24/n) einen Hinweis aus. K ist das vierte zentrierte Moment dividiert durch das Quadrat des zweiten zentrierten Moments. Beide Mittel haben Nenner n. Für unabhängige Standardnormalwerte Z motiviert die Linearisierung mit Z⁴ − 6Z² + 3 und dessen Varianz 24 die Skala. Sie ist eine Orientierung für grosse n. Geschätzte Modellparameter, die Auswahl zugelassener Reihen und die Empfindlichkeit des vierten Moments gegenüber Einzelwerten begrenzen die Aussage. Keine Verteilung wird aus K identifiziert.
- Bei einem geschätzten φ über 0,75 folgt ein eigener Hinweis auf verminderte Empfindlichkeit. Für das stationäre AR-Modell mit bekannter Kovarianz ist die Varianz eines langen Mittelwerts relativ zum unabhängigen Fall asymptotisch um 1 + 2Σ φʲ = (1+φ)/(1−φ) vergrössert, wobei j ab 1 läuft. Oberhalb dieser Grenze ist der Faktor grösser als sieben. Diese Näherung liefert keine exakte Empfindlichkeit für kurze Fenster.

### Neue Kontrollreihen

[test_caution.js](test_caution.js) erzeugt 512 Reihen je Zeile, insgesamt 4 608. Nach 512 Anlaufwerten folgen je 512 Referenz- und 1 024 Prüfwerte. Unabhängige Pseudozufallsinnovationen sind normal- oder Laplace-verteilt mit Varianz eins, vor Multiplikation mit √(1−φ²). Der Startwert für Xorshift32 lautet 0x623ac9af + 512 × Gruppenindex + Reihenindex, beide Indizes ab null in Tabellenreihenfolge. Es wurden keine Impulse oder Mittelwertversätze eingebaut. Bei der letzten Gruppe wechselt ausschliesslich die Rauschstruktur am Ende der Referenz.

K und φ̂ zählen getrennte Warnungen unter den **zugelassenen** Reihen. Beide können gleichzeitig vorkommen. Die letzte Spalte zählt Reihen mit einer Meldung und mindestens einer der beiden Warnungen. Die Stoppregel löscht keine vorherige Meldung.

| Innovationen | φ | Abgelehnt / 512 | Zugelassen | K hoch | φ̂ hoch | Mind. eine Warnung | Stopp | Mind. eine Meldung | Davon mit Warnung |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | −0,7 | 6 | 506 | 0 | 0 | 0 | 0 | 3 | 0 |
| Normal | 0 | 14 | 498 | 1 | 0 | 1 | 0 | 3 | 0 |
| Normal | +0,5 | 6 | 506 | 3 | 0 | 3 | 0 | 5 | 0 |
| Normal | +0,8 | 7 | 505 | 2 | 467 | 467 | 0 | 9 | 7 |
| Laplace | −0,7 | 45 | 467 | 466 | 0 | 466 | 0 | 165 | 164 |
| Laplace | 0 | 71 | 441 | 441 | 0 | 441 | 0 | 145 | 145 |
| Laplace | +0,5 | 40 | 472 | 472 | 0 | 472 | 0 | 177 | 177 |
| Laplace | +0,8 | 52 | 460 | 460 | 442 | 460 | 0 | 160 | 160 |
| Normal | 0 → +0,7 | 11 | 501 | 2 | 0 | 2 | 501 | 234 | 2 |

Die Kurtosiswarnung markierte 1 839 von 1 840 zugelassenen Laplace-Reihen und 6 von 2 015 zugelassenen stationären Normalreihen. Diese Häufigkeiten sind an die gewählten Verteilungen und die vorherige Referenzauswahl gebunden. Bei einem späteren Wechsel der Rauschstruktur erhielten alle 501 zugelassenen Reihen einen Laufzeitstopp. In 234 davon war davor bereits mindestens eine Pegelmeldung aufgetreten. Nur zwei dieser 234 trugen eine Vorwarnung. Die Referenz kann spätere Änderungen nicht vorwegnehmen. Die Warnung senkt selbst keine Fehlalarmrate. Die Zusatzserie prüft keine Trefferleistung bei echten Anomalien.

## Reproduktion

Im Modulordner mit Node.js ohne Zusatzpakete ausführen.

```sh
node test_ar.js
node test_caution.js
```

Der erste Test vergleicht die Modellgleichungen mit einer direkten Rechnung in Messwerteinheiten und prüft Vorzeichen, Skalierung, Impulsrückprall, Blockschwelle, Restkorrelation und 1 794 Präfixe. Der zweite reproduziert die neun Zeilen und kontrolliert die Warnlogik. Beide Tests prüfen auch die API ohne Node-spezifische Modulbindung. Eingefrorener SHA-256-Wert des primären [AR-Programms](ar.js) ist `4c05aebf3b4ffa3cb57bb49a6980424bc01958d1c6547a354fb7319c96dd8e32`.

## NS20 · Einen Bericht lokal nachrechnen

[replay.js](replay.js) erzeugt im Browser über `X6Report.create(input, selected = null, answers = {})` den Bericht im Schema `x6.ns20/1`. Die Eingabe hat genau die Felder `text` (vollständige Messreihe als Text, auch für Demos), `format` (`single`, `csv`, `semi` oder `tab`) und `baseline` (Anzahl Referenzwerte). Der Parser prüft auch eine vorhandene Zeitspalte. Die Auswertung arbeitet mit den Messwerten in Zeilenreihenfolge. **Der Export enthält die gesamte Texteingabe und die Antworten.** Vor einer Weitergabe auf vertrauliche Daten prüfen.

`selected` ist der nullbasierte Index in `analysis.events`. Nur nach bestandener Referenzprüfung und ohne Laufzeitstopp lässt sich eine Meldung auswählen. Der Prüfplan entsteht aus ihrer Art und den angegebenen Antworten. Ohne Auswahl bleibt `selected` gleich `null`, `answers` ist leer und `plan` gleich `null`. Ein solcher Bericht kann auch eine Enthaltung oder einen Stopp mit früheren Meldungen dokumentieren.

Aus diesem Verzeichnis mit Node.js ausführen

```sh
node replay.js bericht.json
node test_replay.js
```

Die Kommandozeile berechnet Analyse, Warnungen und Prüfplan neu und vergleicht den gesamten eingelesenen Bericht mit dem erwarteten JSON per `deepStrictEqual`. Auch geringfügige Zahlenabweichungen durch unterschiedliche Laufzeitumgebungen können zum Fehlschlag führen. Der Rückgabecode ist bei Übereinstimmung 0, sonst 1. Fehlermeldungen enthalten keine Datenauszüge. Die Prüfung belegt nur rechnerische Konsistenz mit den lokalen Programmversionen. Umformatierte, inhaltlich gleichwertige Eingaben oder ein vollständig neu erstellter Bericht können sie bestehen. Herkunft, Echtheit, Richtigkeit der Antworten und kausale Zuordnung bleiben offen.
