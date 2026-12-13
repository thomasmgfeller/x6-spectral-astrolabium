# Plan der lesenden Ergebnisintegration

`integration_pruefen.py` integriert ausschliesslich vorhandene, getrennt
versiegelte Ergebnisse. Der Code importiert keine wissenschaftliche
Implementierung und führt keine Faktorisierung, Produktentwicklung oder
Polynom-/Faktorbewertung auf einer Zustandsbox aus. Er wählt keine neuen
Zeugen, Parameter, Minoren oder Fälle.

Vor der ersten Ausführung wird dieser Plan gemeinsam mit dem vollständigen
Integrationscode und `Pruefplan.md` extern in
`Integrationsplanversiegelung.json` gehasht. Die Rolle lautet
`INTEGRATION_CODE_AND_PLAN_BEFORE_FIRST_INTEGRATION`; das Siegel enthält
`created_utc`, `plan_sha256`, `files` und `new_scientific_evaluations=0`.
Diese Festlegung betrifft die spätere Datenintegration, nicht die Auswahl
der wissenschaftlichen Faktordarstellung oder Fälle.

Verbindlich ist die veröffentlichte Quelle PR #469, Commit
`199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`, Tree
`78ba539598cfb00d87c0edd9098c2ce67dc3f4d7`. Alle 252 Quellfiles werden gegen
das feste ursprüngliche Manifest und `Quellen.json` geprüft.

Der Integrator prüft vollständig die Dateihashes und Rollen aller Plan-,
Faktorisierungs-, Produkt-, Faktor-, Intervall-, Vergleichs- und Theoriesiegel.
Er prüft die aufgezeichnete UTC-Reihenfolge transitiv: gemeinsame
Codefestlegung vor Faktorisierung; Hauptfaktorisierung vor unabhängiger
Produktprüfung; beide vor dem Faktorsiegel; Faktorsiegel vor beiden
Intervallläufen; beide Intervallerstsiegel vor dem vollständigen Vergleich
und dem Theorie-Prüfsiegel; eigener Plan vor eigener erster Integration.
Zeitstempel dokumentieren interne Abläufe und sind keine externe oder
blinde Präregistrierung.

Beide vollständigen ursprünglichen Zeugen, Zeilen-/Spaltenfolgen und
vorhandenen exakten Produktkoeffizienten müssen übereinstimmen. Haupt- und
Gegenrechnung müssen dieselben kanonischen Faktorlisten und Gammawerte
enthalten. Alle gemeinsamen Fallfelder sowie die vollständigen Faktor-,
Monom-, Potenz- und Produktschrittaufzeichnungen müssen exakt übereinstimmen.
Der Integrator zählt deren bereits gespeicherte Intervallfelder und
Endpunktvorkommen selbst und vergleicht die Zähler mit dem separaten
Vergleichsregister. Er berechnet dabei keine neuen Intervallschranken.

Alle 32 vollständigen `final_state`-Objekte, ihre kompakten Originalhashes,
Variablenzuordnungen, 576 gehaltenen Intervalle und 128 Nullgewichte bleiben
gebunden. Die bereits gespeicherten Endpunkte bestimmen den Zeugen- und
Gesamtrangstatus getrennt. Insbesondere begründet `[0,0]` nur das Verschwinden
des festen Zeugen und keinen Rangabfall der ganzen Matrix.

`Integrationsregister.json` enthält zwei Familien, die vier Gruppen
N25/heavy, N25/light, N26/heavy, N26/light, alle 32 Ergebniszeilen, die
vollständigen Artefakt- und Siegeldigests sowie die Vergleichszahlen und
Anspruchsgrenzen. Ressourcenwerte werden als Beobachtungen der festgelegten
Wache geführt, niemals als formaler globaler Spitzenwertbeweis.

## Nachträgliche Beschreibung der vorhandenen Ergebnisse

Nach Vorliegen der Haupt-/Gegen-/Vergleichsregister wurde die Integration vor
ihrem eigenen ersten Siegel um eine rein beschreibende Auslese ergänzt:
Nullhaltigkeitszahlen je bereits gespeichertem Faktorintervall, echte
Teilmengenbeziehungen zwischen den bereits gespeicherten neuen und alten
Endintervallen sowie exakte Breitenquotienten und ihre Extremfälle. Dafür
werden ausschliesslich vorhandene rationale Endpunkte verglichen oder
subtrahiert. Es gibt keine erneute Polynom-Box-Auswertung, keinen
Intervallschnitt und keine neue Fallauswahl. Diese Ergebnisbeschreibung ist
ausdrücklich nachträglich und keine zusätzliche Vorhersage des Faktorversuchs.

Die separate, ebenfalls nachträgliche theoretische Auswertung des exakten
kartesischen Box-Wertebereichs wird als solche aus dem Theorieregister
übernommen. Ein Nullwert irgendwo im vollständigen kartesischen Boxbereich
beweist keinen Nullwert an der zertifizierten stationären Lösung und keinen
Rangabfall. Der Integrator führt dafür keine neue stationäre Probe aus.

Standard und `--check` sind lesend und verlangen ein bytegleiches vorhandenes
Integrationsregister sowie dessen Erstsiegel.
`--write` verweigert bereits vor jeder Ergebnisverarbeitung ein vorhandenes
Paketmanifest, Integrationsregister oder Integrationserstsiegel. Nach der
ersten Integration entsteht `Integration_Erstversiegelung.json` mit Start-
und Abschlusszeit sowie Code-, Plan-, Eingabe- und Ergebnishashes. Der
Integrator ändert keine wissenschaftliche Datei oder ältere Studie.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation und
gemeinsame N25-/N26-Bildüberlappung bleiben NOT_PROVED.
