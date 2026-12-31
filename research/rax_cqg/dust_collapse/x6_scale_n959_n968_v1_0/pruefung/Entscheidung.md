# N968 · Beide Paare zentriert, Arbeitsvorrat unterscheidbar

31. Dezember 2026 · CST-DUST-MC-001 Variante II · Λ = 0 vorgegeben · P3 HOLD

**Die Summenfeder behebt das mechanische Hindernis von N953 im Modell.** Das Signal bleibt in C. Doch beim Schliessen kosten die beiden Federn je nach Vorgeschichte unterschiedlich viel Arbeit. Die endliche Entladung multipliziert den Unterschied mit einem strikt positiven Faktor. Damit scheitert die gemeinsame Bedingung für N963.

| Schritt | Status | Nachweis und Grenze |
|---|---|---|
| N959 | DONE | [Vorabplan](Pruefplan.md) vor Auswertung festgeschrieben, ursprüngliche Bänder und Vorlauf erhalten. |
| N960 | DONE | [Zwei innere Kraftwege](Kraft.md) zentrieren B und R. Der Schalter ist idealisiert. |
| N961 | DONE | [Energie und Impuls](Budget.md) bilanziert. W bleibt antwortabhängig. Keine technische Messauflösung dafür angenommen. |
| N962 | NEGATIVE | [Vollvergleich](Paare.md) und [unabhängige Kontrolle](Kontrolle.md) zeigen die Verletzung bei gleichen Nicht-Signal-Startdaten. |
| N963 | STOP | [Bindender Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/2c126fc5d9011e83fc6955929dc5eff26ad6fad1) mit [Nachweisstand](N963.md). |
| N964 | NOT_RUN | Keine Wiederverwendung nach STOP. |
| N965 | NOT_RUN | Kein zweiter Durchlauf mit Null oder Wechsel. |
| N966 | NOT_RUN | Keine kumulierte Wärme-, Drift- oder Informationsprüfung. |
| N967 | NOT_RUN | Keine Wiederholungsgrenze bestimmt. |
| N968 | DONE | Geltungsbereich, Gegenbeispiele und nächste Frage dokumentiert. |

## Welche Hürde fällt

N933 zeigte unter Idealannahmen eine einmalige verzögerte Übertragung. N943 scheiterte an q−h/A bei festem Hebel. In N953 trieb die Summe der Relativlagen frei. Die neue Feder schliesst gleichsinnig an beide Paare an und ändert diese Summe bei weiterhin verschwindendem räumlichem Gesamtimpulswechsel. Für die kurze Randbahn 003120210/64 bestätigen sich J > 3,9325·10⁻¹² und sup |G| > 1,5889·10⁻⁶ als notwendige Schranken. Der konkrete Aufbau erreicht dort J > 7,14·10⁻¹⁰ mit beiden Vorzeichen. Das Integral ist kein räumlicher Nettoimpuls.

Beide Lagen bleiben am Ende unter 1,501·10⁻¹² im Betrag, beide Tempi unter 5,416770·10⁻⁶. |h| ≤ 10⁻⁶. Die 55 Matrizen und 296 Tripel liefern bei 13 320 Zuordnungen 2 368 positive, 8 584 neutrale und 2 368 negative Antworten. Alle stimmen. C bleibt unter 3,269174·10⁻⁶. Betriebsbänder und eine mögliche gemeinsame mechanische Nullanzeige genügen nicht zur Zustandslöschung.

## Was den Ausschlag gibt

Bei gleichem versetztem B und R in Ruhe bei null bleibt W_Nein−W_Ja > 1,940224·10⁻¹³ bei 14 848 Paaren. Bei zentriertem B und R in Ruhe bei ±ε bestätigt eine zweite Rechnung |ΔW| > 1,16·10⁻¹⁴ je Präparation. Mit der Seite von R wechselt das Vorzeichen. Das Energiebudget reicht, der Endinhalt von Q bleibt unter 1,049999·10⁻⁶. Die Endwerte in W sind bereits eine unterscheidende Komponente des gemeinsamen Zustands.

Die lineare Entladung kann bei gegebenem endlichem Zeitfenster und endlicher Rate keine exakte Unabhängigkeit erzeugen. Das betrifft diese Konstruktion. Weder die reale Auslesbarkeit noch ein allgemeiner Ausschluss interner Rückstellungen ist gezeigt. Keine Hardwaremessung, kein geschlossener Zyklus, keine Freigabe für Rekursion oder Skalierung.

**Nächste Frage.** Kann ein lokaler Mechanismus für jeden Eingang denselben festen Arbeitsbetrag entnehmen, den Überschuss direkt in den endlichen isolierten Abfluss leiten und dabei den Zustand des Dosierers samt Haltern von der Antwort unabhängig halten? Hier wurde kein solcher Mechanismus geprüft.
