# Begrenzter Wirkungs- und Zukunftslasttest

Stand: 8. Dezember 2026. Repositorybasis: `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6`.

Dieser Plan wird nach Quellenlektüre und algebraischer Voranalyse vor dem neuen ausführbaren Audit lokal festgehalten. Er ist keine externe Vorregistrierung und kein Blindtest. Die erwarteten Nullkopplungen und Zukunftslasten sind bereits analytisch erkennbar.

## Gegenstand

Geprüft wird ausschließlich der vorhandene Kandidat `CST-DUST-KG-MIN-v0.1` samt dem nativen Staubterm. Die Originaldateien bleiben unverändert. Es werden weder eine direkte Staub-Skalar-Kopplung noch eine neue Gerätewirkung eingeführt.

Die archivierte gemeinsame Wirkung ist

`S = hbar*kappa*F4 - (1/2) sum_x w_x (Gamma_x[T]+1) - (1/2) sum_x v_x (Gamma_x[Phi]+mu2*Phi_x^2)`

mit `Gamma_x[f]=(1/2) sum_(y<x) B_xy (f_x-f_y)^2`. Die direkte Staub-Skalar-Kopplung ist null. Volumengewichte sind geometrische, festgehaltene Größen und keine Staubgewichte.

## Geometrische Kontrolle

Für jeden der drei archivierten Endtypen wird `M` als die Schnittmenge der strikt positiv markierten Materieorte über alle zugehörigen Archivzustände bestimmt. `P=down(M)` enthält M und sämtliche Vorgänger. Ein neues maximales Ereignis r* erhält genau P als Vergangenheit. Die skalaren Hilfsorte b,c und die früheren Empfänger sind nicht Bestandteil dieser reinen Staubkontrolle. Die Gleichheit von P mit der gesamten alten Staubordnung wird geprüft, nicht vorausgesetzt. Die Daten zeigen insbesondere: v22 ist leer, liegt aber vor positivem v21.

Die archivierten freien Uhrmengen lauten in N23 `4,5,6,11,12,13,14,15,16,17,18,19,20,21,22`; in N25/N26 kommen `range(23,n-1)` hinzu, der neue alte Endpunkt ist jeweils gehalten. Dichte- und Uhrfreiheit werden getrennt geführt.

## Auszuführende exakte Kontrollen

1. Herkunft sämtlicher direkter Originale gegen Git-Blob/SHA-256 und sämtlicher extrahierter Dateien gegen das unveränderte Quell-ZIP prüfen.
2. Die Produktwirkung durch das archivierte `model.py` auswerten; die Skalar-Hesse gegen die originale Inzidenzimplementierung prüfen.
3. Alle gemischten Ableitungen zwischen Phi und T beziehungsweise w auf den drei neuen endlichen Ordnungen exakt bestimmen. Nullquelle und Feldparität kontrollieren. Keine Aussage über eine gemeinsame Geometriesumme ableiten.
4. Die Änderung des Staubfunktionals nach Anhängen von r* als Differenz der vollständigen archivierten Produktwirkungen berechnen und gegen die Paarform vergleichen:

   `Delta S_d = -w_r/2 - w_r/4 sum_y B_ry (T_r-T_y)^2`.

5. Sämtliche alten Uhrableitungen, die neue Uhrableitung und die neue Dichteableitung mit unabhängig berechneter zentraler Differenz der quadratischen beziehungsweise linearen Wirkung abgleichen. Alte Gewichte und alte Uhrwerte bleiben im Fortsetzungstest unverändert.
6. Die alte freie Uhr k, den offenen Intervallinhalt und den exakten Schichtkoeffizienten ausweisen. Erwartete Zeugen: N23 v21 mit +1; N25 v23 mit -9; N26 v23 mit -9. Die zusätzliche Möglichkeit v24 in N26 wird mitgeführt.
7. Für w_r>0 und strikte Uhrzunahme die Nichtnull-Änderung der alten freien Gleichung beweisen. Der Schluss ist ein Ausschluss einer unveränderten stationären Vorgeschichte unter dieser Erweiterung, kein Ausschluss jeder gemeinsam neu gelösten Geschichte.
8. Bei w_r=0 verschwinden der neue Staubterm und die Änderungen der alten Uhrgleichungen. Dieses Atom ist kein positiver Materieempfänger; seine Dichte ist dort keine offene positive Variationsrichtung.
9. Die Rohkoordinatenkonvention `D_y=19+sum c_n(y_x-y_y)^2` separat dokumentieren. Die exakte Koordinatentransformation `T=sqrt(2/(19*a))*y` bei B=a*c führt zu `Gamma[T]+1=D_y/19`. Das ist eine geprüfte algebraische Normierungsbrücke, keine numerische physikalische Kalibrierung.
10. Die im Skalarsektor hinzutretenden symmetrischen Zukunftseinträge explizit prüfen. Die retardierte Testgleichung des vorherigen Quellenlaufs ist dadurch nicht aus dieser Einfeldwirkung abgeleitet.

## Aussagegrenzen

Die Rechnung erzeugt keinen neuen Staubzustand, keine mikroskopische In-In-Theorie, keine physische Radiusauslese, kein neues Geometriegesetz und keine P3-Daten. Ein gesondertes, bereits früher deklariertes kanonisches Gerätegesetz darf getrennt geprüft werden; es ist keine aus diesem Staubterm abgeleitete Kopplung. P3 bleibt HOLD, acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.
