# N909–N918 · Offline-Reproduktion

Das Archiv vollständig entpacken. Im entpackten Ordner mit Python ab 3.11 ausführen (geprüft mit CPython 3.12.16 unter Linux, nur Standardbibliothek).

    python3 -IBS verify.py

Erwartet wird PASS für die Reproduktion, N913 PASS im idealen Modell und P3 HOLD. Alle zehn Ergebnisdateien werden aus den Quellen geprüft. Keine Zufallseingaben, kein Netzwerk. Die Prüfungen verwenden Assertions und dürfen nicht mit Optimierung laufen.

[Einzelstatus](Entscheidung.md) · [Prüfplan](Pruefplan.md) · [Schwelle](Norm.md) · [Kritik](Fachpruefung.md) · [Beschluss](N913.md)

Die unveränderten Python-Quellen kern, motor, dritte und kette sowie LICENSE und NOTICE stammen aus thomasmgfeller/x6-spectral-astrolabium, Stand 33aedd9993d0858a4d56e6fd56f4ca2d78be8f35, Abschnitt x6_scale_n899_n908_v1_0/pruefung. Die Rechnungen betreffen ein internes Modell. Keine Versuchsdaten. Die lesbaren Dezimalgrenzen sind nach aussen gerundet. Rückschlüsse auf ein autonomes Gerät oder skalenübergreifende Dynamik erfordern weitere Nachweise.
