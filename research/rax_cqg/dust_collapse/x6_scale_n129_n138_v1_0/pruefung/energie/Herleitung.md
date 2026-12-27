# N129–132 A · Reicht die Energie am richtigen Ort?

Für einen gleichsinnigen Impuls der Stärke 1/4096 würde der gesamte Vorrat rechnerisch reichen. Beim dritten Befehl fehlt beiden Stationen bereits lokal Energie. Der [Prüfer](test.py) rechnet mit Brüchen nach dem [Plan](../Plan.md). Der letzte Abschnitt verschärft den Befund nachträglich unter einer zusätzlichen Symmetrieannahme.

## N129 · Mechanischer Arbeitsport

Jede Station verwendet je ausgeführtem Befehl ein frisches Paar gleicher freier Massen m aus Ruhe. Für einen dimensionslosen Armbefehl u wirken während τ konstante Kräfte ±J₀u/τ. J₀ ist die Impulseinheit. Aus m dv/dt = F folgen Geschwindigkeiten ±J₀u/m und Wege ±J₀uτ/(2m). Die Kraftgrenze je Masse ist J₀/τ. Der Gesamtimpuls des Paares bleibt null. Das Integral der Leistung Fv über beide Bewegungen ergibt

    W = J₀² u²/m = E₀ u²,     E₀ = J₀²/m.

Diesen Zusammenhang erzeugt die gewählte Mechanik. Bei Anfangsgeschwindigkeiten, Lastbewegung oder Rückgewinnung ändert er sich. Wir zählen die kinetische Energie abgegebener Paare weiter mit. Pro vollständigem Einzelimpuls braucht jede Station acht Paare. Ein unbegrenzter Betrieb würde Nachschub oder Rückführung erfordern.

Die Abbildung der normierten Streuenergie auf E₀ ist gesetzt. Ein idealer Wandler speist die Kräfte aus dem lokalen Tank. Der Befehl gilt zugleich als Signal u in der Zeitgleichung. Die Bewegung der Massen liefert keine Herleitung dieser Signalwirkung. Arbeitsbedarf der Zeitstrecke, Fremdlast, Präparation, Schalter, Auslesung und Zeitbasis bleiben offen. Die Dauer τ muss in einen Befehlsschritt passen. Dafür fehlt eine physikalische Eichung.

## N130 · Entnahme mit Rückwirkung

Wie in N121 starten beide lokalen Speicher leer. Nur der erste Platz der Leitung B nach A trägt eine Eins. Jede Leitung enthält drei Plätze. Mit ankommendem Wert r, Speicher z und a=3/5, b=4/5 entsteht pro Kontakt

    h = az + br,   y = −bz + ar,   z_neu = a h bei u ≠ 0, sonst h.
    g = (h² − z_neu²)/2.

y erreicht die andere Station nach drei Schritten. Die lokale Gutschrift g ist beim selben Kontakt verfügbar. Der Tank nimmt g auf und gibt bei erfolgreichem Auftrag u² ab. Der Test endet bei Überschreitung der Kraft- oder Budgetgrenze unmittelbar nach den Gutschriften und vor dem Befehlspaar. Diese Auswertung beider Arme im Nachhinein liefert kein verteiltes Stoppverfahren. An jedem geprüften Schnitt gilt in Einheiten E₀

    ½ Σ(acht Speicher- und Leitungswerte)² + Tank A + Tank B + abgegebene Paararbeit = ½,

wobei die Summe über die einzelnen Quadrate läuft. Dies folgt unmittelbar aus h²+y²=z²+r². Ohne Entnahme scheitert jeder getestete Nichtnullimpuls beim ersten Befehl. Mit Entnahme weichen bei vollständiger Ausführung gegenüber dem unberührten Netz zuerst die lokalen Speicher bei j=7, die Ausgänge bei j=8 und die ankommenden Signale bei j=11 ab. Der Schalter reagiert auf beliebig kleine Nichtnullwerte mit derselben Entnahme. Die Netzantwort ist daher am Nullimpuls unstetig.

## N131 und N132 · Scharfe Grenzen der festgelegten Regel

Die Rekonstruktion aus den beiden N124-Zeilen verwendet acht Messwerte bis j−3 und sechs bekannte Befehle. Sie extrapoliert ohne Fremdlast und setzt den nächsten erwarteten Zeitfehler auf null. Aus Ruhe ergibt ein sektoraler Einheitsimpuls genau acht Nichtnullbefehle c₇ bis c₁₄. Für die Amplitude p sind die Armbefehle p cⱼ und ±p cⱼ. Solange der Auftrag ausführbar ist, sind die Entnahmemuster für alle p ≠ 0 identisch. Mit Cⱼ = Σ(k≤j) cₖ² und kumulierter Gutschrift Gᵢⱼ am Arm i folgt

    |p| ≤ 1/max |cⱼ|,     p² ≤ min(i,j mit Cⱼ>0) Gᵢⱼ/Cⱼ.

Beide Bedingungen zusammen sind notwendig und hinreichend für diesen Auftrag. Die lokale Bedingung prüft jeden Schnitt vor der nächsten Zahlung. Nach j=14 bleiben alle Summen konstant. Bei freiem Zugriff auf den gesamten Vorrat wäre allein energetisch p² ≤ 1/(4 C₁₄) erforderlich.

| Richtung | Kraftgrenze für abs(p) | Gesamtvorrat | Lokale Deckung | Engpass |
|---|---:|---:|---:|---|
| gleichsinnig | 0,000729325318 | 0,000255048555 | 0,000171904421 | A bei 10 |
| gegensinnig | 0,562948103495 | 0,144407456967 | 0,094945187074 | B bei 9 |

Abgerundet auf zwölf Nachkommastellen. Exakte Brüche und Schnittwerte stehen im [Protokoll](Lauf.txt). Die Angaben mit 1e12 sind abgerundete Billionstel. „covered“ bedeutet 32 vollständig abgerechnete Kontakte je Arm.

| p | Gleichsinnig | Gegensinnig |
|---|---|---|
| 1 | Stopp 7, Kraft und Tanks | Stopp 7, Tanks |
| 1/1024 | Stopp 7, Tanks | gedeckt |
| 1/4096 | Stopp 9, Tanks | gedeckt |
| 1/16384 | gedeckt | gedeckt |
| 0 | keine Entnahme | keine Entnahme |

Bei 1/4096 gleichsinnig beträgt die angeforderte Gesamtarbeit rund 0,458147. Vor Zahlung bei j=9 sind rund 0,013309 und 0,002509 lokal verfügbar. Je Arm wären rund 0,016920 nötig. Bei 1/16384 gleichsinnig bleiben dagegen am Ende rund 0,164314 im Netz, 0,146028 und 0,161024 in den Tanks. Die Paare tragen rund 0,028634.

## Explorative Verschärfung · Kann eine andere gleichsinnige Regel helfen?

Für dasselbe Netz, dieselbe Entnahmeregel und rein gleichsinnige realisierte Befehle u_A=u_B=u mit u vor j=7 null scheidet sogar jede beschränkte Zeitantwort auf 1/4096 im unendlich fortgesetzten linearen Innern aus. Hier sind beide Zahlungen stets identisch. Zusätzliche Entnahmen ohne ausgeführten Befehl oder externe Gutschriften sind ausgeschlossen.

Sei Sⱼ die bis j geleistete Summe der u² pro Arm. Der Prüfer geht alle 16 gemeinsamen Schaltmuster der Kontakte 7 bis 10 durch. Für jedes Muster beschränkt die kleinere kumulierte Gutschrift Sⱼ von oben. Selbst das Maximum dieser kleineren Gutschrift liegt bei j=9 unter 0,061 und bei j=10 unter 0,094. Ferner ist S∞ ≤ 1/4. Diese Schranken erlauben auch beliebige spätere Befehle.

Das gleichsinnige Polynom D aus N122 hat D(0)<0<D(−t) für t=0,364424. An einer Nullstelle z in (−t,0) erzwingt die Zeitgleichung aus Ruhe bei beschränkter Antwort p + Σ uⱼ zʲ = 0. Tatsächlich konvergiert dort die erzeugende Reihe der Zeitwerte und nach Multiplikation mit D verschwindet ihre linke Seite. Nach Ausklammern von |z|⁷ liefert Cauchy-Schwarz für die ersten vier Summanden mit Gewichten 1,1,1,1/16 und danach für den Rest

    Σ(j=7…10) |uⱼ| t^(j−7) ≤ √[((15 S₉ + S₁₀)/16)(1+t²+t⁴+16t⁶)] < 0,274,
    Σ(j≥11) |uⱼ| t^(j−7) ≤ t⁴/(2√(1−t²)) < 0,010.
    |p| < 0,284 t⁷ < 1/4096.

Der Widerspruch betrifft diese Versorgung bei reiner Gleichbewegung. Er lässt gemischte Befehle, andere Entnahmeregeln und endliche Randprobleme offen. Eine Grenze für die gesamte X6-Theorie folgt daraus nicht.
