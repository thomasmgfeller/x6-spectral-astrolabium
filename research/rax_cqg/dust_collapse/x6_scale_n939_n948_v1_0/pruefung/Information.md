# N941–N942 · Bleibt die alte Antwort lokal ablesbar?

Die Rückstellung von B umfasst zwei getrennte Fragen. Eine neutrale Relativgeschwindigkeit ist erforderlich. Auch die Lage kann das alte Signal verraten. Dazu genügt die folgende zulässige Teilfamilie. Sie ergänzt den im [Prüfplan](Pruefplan.md) genannten Lagezeugen und ändert kein Entscheidungskriterium.

## Symmetrische Vorbereitung

Für jedes freie Tripel wähle die beiden Verbindungen direkt. B startet mit beiden Körpern im Ursprung und in Ruhe. Den beiden viskosen A-B-Kontakten geben wir gleiche Anfangsbedingungen der Folger, gleiche Markenfehler, Schaltverzüge und Reibungswerte. Diese Wahl ist in den unabhängigen Fehlerintervallen enthalten. Beide Kontakte schliessen und öffnen synchron. Die Geschwindigkeitsdifferenz am Eingang A hat die Richtung σ = +1 für Ja, −1 für Nein. Im [alten Kontaktgesetz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung/Kontakt.md) gilt ab Kontaktbeginn mit der dortigen Rate λ

    u_B(t) = u_A(0) (1 − exp(−λt))/2.

Die Bewegung bleibt bis T in derselben Richtung. Damit ist σ q(T) ≥ 0. Beim anschliessenden freien Speichern legt B in dieser Richtung wenigstens 0,009889999 · 0,0001324657 zurück. Auch die beiden entgegengesetzten Antworten sind unter derselben Vorbereitung des Speichers realisierbar.

## Worst-Case-Schranke

In der [Zusatzrechnung](wiederlesen.py) ziehen wir drei mögliche Rückwege vom ungerundeten Speicherweg ab. Zuerst zählt die maximale Geschwindigkeit während der ganzen elastischen Kontaktdauer. Dann folgt die Restgeschwindigkeit mal Wartezeit ab frühestem Ausrücken bis zum spätesten Start der Dämpfung. Zuletzt folgt der grösstmögliche Weg während des Rücklaufs aus der Invariante. Das ergibt

    σ q_Ende > 1,22 · 10⁻⁶.

Daher trennt das Vorzeichen von q am Ende auf dieser Teilfamilie alle 232 Nein und 64 Ja. Die Geschwindigkeiten liegen bereits im Neutralbereich. Die Identität von B und der ursprünglichen Antwort folgt hier allein über die **Richtung der Relativlage**. Die Verfügbarkeit einer entsprechend genauen physikalischen Messung bleibt offen. Der Nachweis macht keine Verteilungsannahme, keine Aussage über ein statistisches Bitmass und keine Behauptung gleicher Trennbarkeit für andere Anfangszustände. C bleibt ebenfalls Träger der Antwort.

## Gegenkontrolle

Für den anderen, vorab benannten Fall 003120210/64 sind die B-Startwerte von null verschieden. Dort muss schon die Positionsprüfung fehlschlagen. [Hauptrechnung](Ruecklauf.md), [unabhängige Gegenrechnung](Probe.md) und [Energiebilanz](Senke.md) verwenden unterschiedliche Schranken. Ihre Aussagen beziehen sich auf den jeweils angegebenen Fall und die gesamte dort zugelassene Fehlerfamilie. Der Quervergleich prüft alle drei Verletzungen und die Variante ohne Rücklauf. Die unveränderten Daten aus #697 werden anhand von [N938.sha256](N938.sha256) geprüft.
