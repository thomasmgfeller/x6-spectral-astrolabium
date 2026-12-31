# SW59 · Vorab festgelegter synthetischer Blindtest

Nach SW55 und vor dem ersten Testlauf eingefroren. Eine vom Schaltungsentwurf getrennte Bearbeitung erzeugt mit den unveränderten SW17-Funktionen key_for und fixture genau drei Serien. 5901 ideal muss positiv sein, 5902 null negativ, 5903 light positiv einschliesslich Verlust, Doppel, ungültig und Abbruch. Je 36 000 IDs ohne Wiederholung oder Auswahl. Jedes gesetzte Portbit erzeugt eine 3-ns-Anregung bei Taktmitte, START bei Offset 5 ns. Nominale Parameter und zugehöriges Abbruchregister. Keine Quellwahrheit im Leser.

Vor der Beobachtung wird die Zuordnung mit pack festgelegt. Nur sechs Bänke, Laufnummer, Länge, Protokoll und Abbruchregister gehen an die Bindung. Beide Abzüge stabil halten. Original gegen Rücklesung prüfen. Erst nach audit den Schlüssel mit reveal öffnen. Alle 36 000 Werte müssen je einzeln der getrennten Diagnose entsprechen. Die unabhängige Zählung nach SW17 muss beide SW16-Grenzen und das Urteil bestätigen. Protokolliere Tabellen- und Schlüsselprüfsummen. Keine echte Geheimhaltung der öffentlichen Testvektoren.

Bei 5901 zusätzlich Schlüsselvertauschung, veränderter Export und ein zweiter START 3,2 ns nach dem ersten START der ersten ID, jeweils einzeln. Alle drei müssen vor Wertung scheitern. Kein Umstimmen oder Nachziehen. Bei verletzter Erwartung anhalten und dokumentieren.
