# Prüfvertrag · Übertragung des vorhandenen kanonischen Geräts

Stand: 8. Dezember 2026. Ausgangsrevision: `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6`.

Dieser begrenzte Zusatztest wird nach der Quelleninspektion und den getrennten
Geometrie-/Wirkungsprüfungen festgelegt. Er ist keine externe Vorregistrierung
und kein statistischer Blindtest. Die skalaren geometrischen Antworten sind
bereits bekannt; geprüft wird ihre vollständige kanonische Geräterealisierung.

## Festgelegte Aufgabe

Die im bestehenden N19-Gerätemodell benutzte Gatefamilie wird unverändert auf
die sechs neuen geometrischen Empfängerordnungen übertragen. Die neue
Empfängerregel ist `P=down(M)` mit der gemeinsamen positiven Materialstütze
jedes archivierten Endtyps. Seine Materialität wird dabei nicht vorausgesetzt.
Die sieben festen Präfixfelder bleiben null; die freien Feldspeicher sind
zusätzliche Gerätefreiheitsgrade, keine hergeleiteten Staubuhren.

Für jedes freie Ereignis j und jeden nichtverschwindenden direkten Koeffizienten
L_ji=A_ji mit i≺j wird der vorhandene Hamilton-Impuls H=L_ji q_i p_j benutzt.
Er ändert beide kanonischen Gleichungen:

`q_j -> q_j + L_ji q_i`, `p_i -> p_i - L_ji p_j`.

Der direkte Sender benutzt H_A=−q_A p_s, der Empfänger H_D=q_r p_D. Die Gates
werden ereignisweise in einer linearen Erweiterung der Ordnung angewendet.
Ein endgültiger Zeigerrecord wird beim Empfang gespeichert und bleibt bei
späteren Ereignissen unverändert. Alle Impulsrückwirkungen werden mitgeführt.

## Kontrollen

- Alle freien positionsbezogenen Transportkoeffizienten gegen den unabhängig
  invertierten Operator vergleichen: F=−G=(I−L)^−1.
- Die vollständige kanonische Form prüfen, einschließlich aller Feld-, Sender-
  und Zeigerimpulse. Bei reinem Feldtransport gilt der Impulsblock F^(−T)=−A^T.
- Zwei verschiedene natürliche Nummerierungen müssen dasselbe Endgerät liefern.
- Je Ordnung die Quelle v21 sowie jeden späten positiven Quellort einzeln
  prüfen: aktiv, ausgeschaltet, abgekoppelter Empfänger und vertauschte Rollen.
- Für eine echte Spätkontrolle genau einen Hilfspunkt nach r* anfügen und dort
  erst nach dem gespeicherten Empfang senden; der Zeigerrecord muss unverändert
  bleiben. Dieser zusätzliche Punkt ist ebenfalls nur eine Geräte-/Geometriekontrolle.
- Vorzeichenwechsel und aktiver Nullmittelwert benutzen dieselbe lineare Karte.
  Es werden keine an den Antworten angepassten Parameter verwendet.
- Die bereits im N19-Gerätemodell verwendete Referenzpräparation bleibt sichtbar:
  unabhängige Feldpositionsvarianzen 1/2, Sender- und Zeigervarianz jeweils 1.
  Aus den exakten Zeigerzeilen werden Varianzen berechnet; getrennte Mittelwerte
  sind kein Nachweis rauschfreier Endtypidentifikation.

## Aussagegrenze

Ein PASS bestätigt eine algebraisch vollständige Übertragung des ausdrücklich
erweiterten kanonischen Gerätemodells. Es leitet weder dessen Speicher,
Präparation und Hamilton-Impulse aus der nativen Staubwirkung ab, noch macht
es r* zu einem positiv besetzten Staubereignis. Die native Wirkung besitzt
weiterhin keine direkte Staub-Skalar-Kopplung. Der Test ersetzt keine
materielle Anfangsaufgabe und keine P3-Messung.
