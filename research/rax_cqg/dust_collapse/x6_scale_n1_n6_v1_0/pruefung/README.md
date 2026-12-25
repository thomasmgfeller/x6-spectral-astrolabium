# X6-SCALE N1–N6 · Was misst der Staubball?

25. Dezember 2026 · Interne mathematische Modellprüfung · P3 HOLD

Das Gesamtarchiv umfasst N1 bis N6 und die entpackte Referenz I1.40. Das Teilarchiv enthält nur N5 und N6 samt Zusatzkontrollen. Dateien unter n1 bis n6 beziehen sich auf den jeweils enthaltenen Versuch. Beide Archive sind offline benutzbar. Die lose Kopie unter pruefung im Repository dient der Durchsicht. Zum Ausführen das gewünschte ZIP vollständig entpacken.

Im entpackten Ordner mit CPython 3.12 und UTF-8 ausführen

    python3 -IBS verify.py

Das Programm prüft zunächst die Dateiliste und SHA-256, danach die Referenz im Gesamtpaket und die angegebenen Rechnungen gegen ihre Protokolle. Jede Studie enthält Plan.md, Herleitung.md, test.py und Lauf.txt. N5 enthält eine Gegenrechnung. N6 enthält eine nachträgliche Negativkontrolle und eine getrennte Bewegungsdiagnose. Die Generatoren verwenden rationale Zahlen und deterministische Profile. Ein PASS bestätigt auch die Reproduktion eines Ausschlusses. Kein Versuch ist eine externe Replikation.

Ausgangsstand im Repository thomasmgfeller/x6-spectral-astrolabium ist 5409fff1758a3cc0a5fc31907f1779421f7a6949 unter research/rax_cqg/dust_collapse/. Das I1.40-Archiv X6_SCALE_I1_40_Pruefpaket.zip hat SHA-256 8b4e88e048103c6ec969318f7fdc6b4dce028fc7f3eab8d73d8c2f45c6c910e0. Die Herkunft der drei klassischen Eingabedateien ist in n6/Herleitung.md dokumentiert. Die sechs internen Prüfpläne wurden vor den zugehörigen neuen Rechnungen festgelegt. Dies stellt keine unabhängige Präregistrierung dar. Die Ausgangsbefunde waren bekannt. Der alte Kalibrierzustand bleibt von den drei zusätzlichen Profilen getrennt.

Projektmaterial gemäss Apache-2.0 im Rahmen von LICENSE_SCOPE.md. Im Archiv liegen LICENSE und NOTICE des Projekts.
