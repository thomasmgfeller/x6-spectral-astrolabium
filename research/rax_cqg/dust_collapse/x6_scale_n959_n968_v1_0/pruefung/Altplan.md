# N939–N943 · Vorab festgelegter Versuch zur lokalen Rückstellung

31. Dezember 2026 · CST-DUST-MC-001 Variante II, Λ = 0 vorgegeben, P3 HOLD. Ausgangspunkt [#697](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung). Alle Zahlen sind Modellgrössen.

## N939 · Frage und Grenze des Versuchs

Kann die vorhandene Feder mit einem lokalen Dämpfer B wieder zentrieren, wenn der Abgriff an C getrennt bleibt? Untersucht wird ein einzelner passiver Rücklauf mit unveränderter B-seitiger Übersetzung. Das vermeidet eine zweite vorgespannte Feder und eine vorgegebene Zentrierarbeit. Die seit dem Einrücken mitgeführte relative Kontaktlage könnte dabei eine Erinnerung an den ersten Durchlauf bewahren. Das ist ausdrücklich zu prüfen, insbesondere an 003120210/64 aus N936. Ein unveränderter Versuch ohne Rücklauf dient als Kontrolle.

Unverändertes N933 bis einschliesslich H = 0,010, mit den ursprünglichen Marken, dem Nachlauf, den beiden bewegten Paaren und der festgehaltenen Restspannung. Keine Kombination mit N934/N935. Massgeblich sind alle gemeinsamen Fehler aus #697, beide Nachweiswege und ihre für die Folgephase gültigen Schranken, einschliesslich der 55 Matrizen, 296 freien Fälle, β = 0, −50, +50, +100 und direkter, gekreuzter oder unterbrochener Verbindung an jeder Stufe. Aktive Ja- und Nein-Signale haben entgegengesetzte Richtung. Bei Unterbruch muss C neutral bleiben. Keine Auswahl über die Sollantwort.

## N940 · Kandidat vor der Rechnung

Ab dem letzten Ausrücken bleibt C frei. Das Ende des Federwegs auf der C-Seite wird am erreichten Wert gehalten. Der B-Abgriff muss den ursprünglichen Hebel s a wieder verwenden (s = ±1, a in [995,1005]). Bei der Freigabe wird der B-seitige Halter kraftschlüssig und impulsfrei an der aktuellen Stelle von B aufgenommen, ohne Änderung des Federhubs h. Danach wirkt die Feder gegen einen viskosen Dämpfer zwischen den Körpern von B. Bei vollständig unterbrochenem zweiten Zweig ist der Federweg wie zuvor gesperrt, nur der lokale Dämpfer greift. In allen Fällen endet der Dämpfereingriff an der zweiten Marke. Dann wird die Restspannung wieder geklemmt. Ideale masselose Abgriffe, starre Halter und lastfreie lokale Auslösung wie in der Modellklasse N933, keine realen Schalter nachgewiesen.

Mit q = q₂, u = u₂, m = 10⁻¹⁰ je Körper, μ = m/2, k = 0,00001225 · [0,995,1,005], A = s a (bei offenem Zweig 0) gilt während des Eingriffs

    q′ = u,    h′ = A u,    μu′ = −A k h − μ γ u,    Q′ = μ γ u².

Die Dämpfungsrate γ liegt unabhängig in [1 000 000, 1 020 000], nahe der kritischen Dämpfung 2 a √(k/μ) am Nennpunkt. Das Zeitbudget von rund zwölf inversen Eigenfrequenzen soll das Abklingen und zugleich die Drift von C prüfen. Ein eigener frei laufender lokaler Schieber (Masse 1, Anfangsort ±10⁻⁶, Geschwindigkeit 1 ±10⁻⁵, Führung |x| < 0,011) überquert erstmals positiv 0,010004 und 0,010028. Markenfehler unabhängig ±10⁻⁶, jeder Schaltverzug unabhängig von 0 bis 0,00000005. Erste Marke öffnet den Rücklauf, zweite beendet ihn. Der Schieber läuft ungebremst weiter. Kein Zeitwert von aussen, keine Signalabfrage, kein Nullsetzen. Nachweis bis zum tatsächlichen Ende je Bahn, spätestens 0,010031. Nach H ist nur die mechanisch abgetrennte Empfangseinheit mit unverändert getrennten Eingängen zu prüfen. Keine Annahme einer Rückkehr der gesamten Vorstufe.

## N941 und N942 · Gemeinsame Kriterien

- Die Zeitreihenfolge muss für alle Fehler gelten. Die alte Übergabe und alle alten Lastgrenzen bis H bleiben gültig. C muss seit dem Abruf durchgehend |q₃| ≤ 3,40925·10⁻⁶ und neutral |u₃| ≤ 0,00096 oder aktiv richtig gerichtet 0,0093 ≤ |u₃| ≤ 0,025 erfüllen.
- B muss am Ende mindestens die neutrale Eingangsbox |q| ≤ 3,40925·10⁻⁶ und |u| ≤ 0,00096 erreichen, der wieder geklemmte Federhub |h| ≤ 10⁻⁶. Das ist eine notwendige Teilrückstellung, keine frische Präparation beider Einzelkörper. Währenddessen |q| < 10⁻⁵, |h| < 10⁻⁴, Einzelwege < 0,041, Einzelkräfte < 25 000, Einzelenergien der neuen Elemente < 1. Beide Schwerpunkte, Kontaktimpulse, Halter, Schieber, Nachlauf und Zustand der Schalter ausweisen.
- Wärme direkt in einen lokalen endlichen Speicher Q mit Q(0) in [0,10⁻⁶], Endwert ≤ 2·10⁻⁶. Keine Abkühlung oder freie Löschung voraussetzen. Verbleib der Information in Restbewegung, Haltern und Senke bilanzieren. Alte Wärme bleibt separat. Rückwirkung auf C sowie Energie und Impuls der abgetrennten Einheit schliessen. Offene Posten der Vorstufe und mechanische Idealisierungen explizit lassen.
- Intervall- oder exakte Schranken über den gesamten Fehlerbereich, erneute Prüfung der 13 320 Zuordnungen, unabhängige mathematische Gegenrechnung mit Suche nach zulässigem Gegenbeispiel und kritische Bilanzprüfung. Keine nachträgliche Wahl von Parametern oder vorteilhaften Zeitpunkten.

## N943 · Bindender Entscheid

PASS nur bei gemeinsamem Nachweis aller Kriterien der lokalen Rückstellung inklusive kontrolliertem Informationsverbleib. Ein zulässiges Gegenbeispiel reicht für STOP für diesen Ansatz. Sonst OFFEN bei verbleibender Beweislücke. Nachweisstand und gesonderten datierten Entscheid vor Folgearbeiten festschreiben. Nur bei PASS folgen N944 Wiederverwendung, N945 zweiter Durchlauf mit wechselnden Eingaben, N946 kumulierte Restzustände und N947 Wiederholungsgrenze. Andernfalls alle vier einzeln NOT_RUN. N948 fasst in jedem Fall Resultate, Grenzen und nächste Frage zusammen. Keine Rekursions-, Skalierungs- oder P3-Freigabe.
