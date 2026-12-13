# Nachtrag: fehlgeschlagene Identität von Archivkern und reinem BD-Kernel

Stand: 8. Dezember 2026. Dieser Nachtrag folgt dem ersten tatsächlichen
Quellenvergleich im Ordnungsprüfer. Der ursprüngliche `Pruefplan.md` mit
SHA-256 `46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7`
bleibt unverändert. Der negative Befund wird in
`audit_ordnung/Quellenidentitaet_Fehlbefund.json` erhalten und nicht zu PASS
umetikettiert. Die nachstehenden Vergleichs- und Differenzprüfungen werden
erst nach Fixierung dieses Nachtrags ausgeführt.

## 1. Beobachtete Abweichung und korrigierte Eingabebehauptung

Die sechs folgenden Paargewichte sind im unveränderten Snapshot für alle
drei Ordnungen N23, N25 und N26 gleich gespeichert. Ihre offenen Intervalle
sind leer; der reine geometrische 4D-BD-Koeffizient ist daher jeweils 1.

| Paar (Vergangenheit,Zukunft) | Archivkoeffizient | Archiv minus BD |
| --- | ---: | ---: |
| (15,16) | 99999999999/100000000000 | −1/100000000000 |
| (16,18) | 99999999999/100000000000 | −1/100000000000 |
| (17,18) | 99999999999/100000000000 | −1/100000000000 |
| (18,7) | 99999999999/100000000000 | −1/100000000000 |
| (22,7) | −81/8 | −89/8 |
| (22,21) | 101 | 100 |

Der vollständige Gleichheitsvergleich aus dem ursprünglichen Plan ist somit
**FAIL_GEOMETRIC_KERNEL_IDENTIFICATION**: 18 abweichende Einträge über die
drei Ordnungen, sechs verschiedene geerbte Paarstellen. Diese Zahlen sind
exakte Quelldaten, keine neuen Rundungs- oder Fiteinstellungen.
Der ursprüngliche Anschlussvertrag darf an dieser Stelle nicht als bereits
erfüllter Identitätsnachweis gelesen werden.

Die Γ-Wirkungsform und die konkrete Operatorwahl sind getrennte Eingaben.
Der originale KG-Wirkungsvertrag nennt den unmodifizierten BD-Operator.
Der Snapshot verwendet einen davon abweichenden archivierten Paargewichtskern.
Eine automatische Gleichsetzung beider Modelle ist ausgeschlossen.

## 2. Zwei ausdrücklich getrennte vollständige Rechnungen

Alle Prüfer führen ab jetzt die Varianten `pure_BD` und `archived_pairs`:

- `pure_BD`: ausschließlich aus den offenen Ordnungsintervallen rekonstruierte
  Koeffizienten c^BD; derselbe Γ-Staubwirkungsansatz.
- `archived_pairs`: sämtliche tatsächlich gespeicherten Paargewichte c^arch
  einschließlich der sechs alten Sonderkoeffizienten; derselbe Γ-Ansatz als
  ausdrücklich benannte algebraische Rekonstruktion des archivierten Kerns.

Kein Quellwert wird geändert oder nachgelöst. In der Matrixdarstellung kann
für beide Varianten die gemeinsame Diagonale −a benutzt werden; die Γ-Identität
hebt diesen diagonalen Beitrag exakt auf. Aus den Paargewichten wird keine
zusätzlich gemessene Archivdiagonale abgeleitet.

Für N23, N25 und N26 werden beide vollen Wirkungen berechnet und die alte
Korrektur D_O=S_arch−S_BD als ausdrücklich gespeicherte Polynomidentität geprüft:

    D_O=−(a/4) Σ_(sechs alten Paaren y≺x)
                   w_x[c^arch_(y,x)−c^BD_(y,x)](T_x−T_y)².

Alle abweichenden Paare liegen in O. Zu bestätigen sind zusätzlich die
unveränderte alte Ordnung, gleiche alte Koeffizienten innerhalb jeder Variante
und Gleichheit aller neu hinzukommenden Paargewichte beider Varianten.
Dann muss die vollständige algebraische Differenzprüfung liefern:

    D_25=D_26=D_23,
    ΔS_arch=ΔS_BD.

Diese Gleichheit wird gerechnet; sie ersetzt nicht den fehlgeschlagenen
Vergleich der vollen Operatoren oder der vollen Wirkungen.

## 3. Stationaritätsvoraussetzungen und separate Vorabbeobachtung

Die Voraussetzung einer alten stationären N23-Belegung gilt immer nur unter
dem jeweils benannten Operator. Die archivierten Zustände werden nicht als
stationäre Lösungen des reinen BD-Kerns ausgegeben.

Bei der unabhängigen Untersuchung des Fehlbefunds ist bereits analytisch
sichtbar, dass v15 nur im ersten der sechs Sonderpaare auftritt. Als zusätzliche
explizite Quellenkontrolle ist daher symbolisch zu bestätigen:

    ∂_T15 D_O = −a w_16(T_16−T_15)/(2·10^11).

Bei a>0, w16>0 und 15≺16 ist diese Differenz strikt negativ. Falls eine Belegung
E_T15^arch=0 erfüllt, folgt E_T15^BD>0. Unter diesen benannten Bedingungen kann
dieselbe Belegung nicht für beide vollständigen Wirkungen stationär sein.
Das ist eine vor der neuen Rechnung formulierte analytische Erwartung nach
Entdeckung der Koeffizientenabweichung, keine blinde Vorhersage.

Das eigentliche Mehrgeburtsurteil bleibt getrennt: Für jede Variante wird die
jeweilige vollständige alte Stationarität vorausgesetzt und die neue Last aus
derselben Variante gebildet. Ein identisches ΔS kann deshalb dasselbe bedingte
Ausschlusszertifikat liefern, ohne die alten stationären Zustandsmengen
gleichzusetzen oder deren Existenz neu nachzuweisen.

## 4. Umfang der zusätzlichen Prüfungen

Der Ordnungsprüfer erhält den negativen Quellenvergleich und registriert beide
Koeffizientenfamilien sowie den vollständigen gemeinsamen neuen Zeilenteil.
Die Relabeling-Kontrolle transportiert die archivierten Sonderkoeffizienten
als Paarmarkierungen; sie werden nach Umbenennung nicht an numerischen Labels
neu angebracht. Die rein geometrischen Koeffizienten bleiben eine eigene Familie.

Der Variationsprüfer berechnet beide vollständigen Wirkungen, deren gemeinsame
alte Korrektur, die v15-Stationaritätsdifferenz und beide vollständigen
Erweiterungsdifferenzen. 30/22 freie und 16/24 gehaltene alte Ableitungszeilen
bleiben die Zahl verschiedener Zeilen des gemeinsamen Erweiterungsproblems.
Die Prüfung dieser Zeilen in zwei Operatorvarianten ist separat zu zählen.
Alle neuen Wechselwirkungen und Variationsmasken bleiben wie im ursprünglichen
Plan erhalten. Nur die alten Gewichtungsdaten werden korrekt unterschieden.

Die rationalen Kontrollen verwenden dieselben drei vorab festgelegten
synthetischen Felder und dieselbe Schrittweite. Sie berechnen beide vollen
Γ-Wirkungen, überprüfen die unveränderte alte Korrektur, vergleichen ihre
Erweiterungswirkungen und prüfen deren zentrale Differenzen getrennt.
Die Verdoppelung der Operatorvarianten ist keine Verdoppelung unabhängiger
Geometrien oder synthetischer Präparationen. Kein Kontrollfeld ist eine
behauptete native stationäre Lösung.

Der Randaudit verwendet die gemeinsame ΔS erst nach ihrem tatsächlichen
Gleichheitsnachweis und benennt beide vollständigen Vorgeschichteverträge.
Die Orientierung p_support=−dS, die Rohbrücke, die Nullatomtrennung und die
ungewählte Kompensationsbilanz bleiben unverändert.

## 5. Unveränderte Reichweite und Abschluss

„Eingefroren“ bezeichnet die verglichenen Lösungswerte, nicht ein nachträgliches
Verbot ihrer bisherigen freien Variationen. Insbesondere bleibt die alte
v15-Uhrgleichung erhalten. Die Bedingung eines gemeinsamen alten stationären
Blocks wird nicht mit einer gemeinsamen Präparation nur auf {v0,…,v3}
verwechselt.

Die ursprüngliche Hauptfrage, das Ende nach dem endlichen Konsistenzurteil und
alle physischen Statusgrenzen bleiben bestehen. Es wird keine Kopplung zur
Reparatur eines negativen Resultats gewählt. Die Ausgabe unterscheidet
**Quellenidentifikation FAIL** von **Reproduktion und bedingtem Variationsurteil
PASS**. P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
