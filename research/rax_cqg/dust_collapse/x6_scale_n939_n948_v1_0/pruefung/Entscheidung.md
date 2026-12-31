# N948 · Die alte Richtung bleibt in der Lage von B ablesbar

31. Dezember 2026 · [Vorab registrierter Plan](Pruefplan.md) · [N943](N943.md) · [Reproduktion](README.md)

**N943 STOP für den geprüften passiven Rücklauf.** Der Empfänger C hält die Antwort. Der Speicher B kommt zur Ruhe im Sinn des vorgegebenen Geschwindigkeitsbands. Die Feder entspannt sich weit genug. Dennoch verfehlt B die zulässige Lage in mindestens einem vorbereitbaren Fall.

| Schritt | Status | Befund |
|---|---|---|
| N939 | DONE | [Ausgangsfall](Ruecklauf.md) 003120210/64. Bei H gilt q ≥ 3,434921·10⁻⁶. Ohne Rückstellung bleibt der Fall bis zur zweiten Marke ausserhalb der Lagegrenze. |
| N940 | DONE | Ein freier Schieber löst nach H die vorhandene Feder am B-Abgriff und einen Dämpfer für 21,94978 bis 26,05027 Millionstel Modellzeit aus. Ideale Kontakte bleiben Voraussetzung. |
| N941 | PARTIAL | [Lokale Bilanz](Senke.md) mit Wärmeaufnahme ≤ 2,562·10⁻¹⁵ und [Restinformation](Information.md). Keine vollständige Rückführung der Hilfskörper. |
| N942 | NEGATIVE | C hält alle 13 320 Zuordnungen. Die [unabhängige Gegenprüfung](Probe.md) widerlegt die gemeinsame Rückstellung von B und Feder. |
| N943 | STOP | [Verbindlicher Entscheid](N943.md) vor allen Folgeschritten. |
| N944 | NOT_RUN | Erneute Nutzung des Speichers durch N943 gesperrt. |
| N945 | NOT_RUN | Zweiter Durchlauf mit wechselnden Eingaben durch N943 gesperrt. |
| N946 | NOT_RUN | Kumulierte Wärme und Reserven über mehrere Zyklen durch N943 gesperrt. |
| N947 | NOT_RUN | Wiederholungsgrenze durch N943 gesperrt. |
| N948 | DONE | Abschluss mit Ausschluss für den gewählten Mechanismus. Keine Rekursions- oder Skalierungsfreigabe. |

## Die fehlende Bezugsposition

Für die B-Relativlage q und den Federhub h gilt während des Rücklaufs bei eingekuppeltem Hebel A ≠ 0 exakt q − h/A = konstant. Beim Schliessen übernimmt die Kupplung die aktuelle Position. Für den positiven Fall folgt bei erlaubtem Endhub bereits q > 3,42710·10⁻⁶. Die Eingangsgrenze beträgt 3,40925·10⁻⁶. Das Dämpfungsgesetz verändert die Geschwindigkeit, lässt aber die genannte Beziehung bestehen. Mehr Dämpfung allein löst den Konflikt in diesem Aufbau nicht.

Eine zweite Prüfung trennt Lage und Signalinhalt. Bei synchroner direkter Ansteuerung von B aus der Ruhe im Ursprung hat die Relativlage am Ende in allen 296 freien Fällen das Vorzeichen der alten Antwort und einen Betrag über 1,22·10⁻⁶. Das belegt eine erhaltene Unterscheidbarkeit in dieser Teilfamilie. Eine physische Ausleseauflösung oder Löschwärme pro Bit ist daraus nicht bestimmt.

## Nächste Forschungsfrage

Kann eine mechanisch zugängliche Referenz für die neutrale Relativlage den Versatz korrigieren, ohne die alte Information in einer beweglichen Abstützung zu verstecken? Zu prüfen wären deren Gegenimpuls, die Schaltarbeit und der Endzustand der Referenz selbst. Hier wurde kein weiterer Versuch begonnen.

CST-DUST-MC-001 Variante II mit vorgegebenem Λ = 0. Bis H gilt #697 unverändert. Darüber hinaus ist nur die abgetrennte Empfangseinheit bis zum Ende des einzelnen Eingriffs eingeschlossen. Keine technische Umsetzung oder experimentelle Evidenz. P3 HOLD.
