# N829–N838 · Prüfplan vor der Rechnung

30.12.2026 · main 0c13c10eab4a9b863689522af3cc6ce1678b412e (#686). Variante II mit vorgegebenem Λ = 0. P3 HOLD. Frühere Sperren einschliesslich N773, N803, N813 und N823 bleiben bestehen.

## Versuch

N829 rekonstruiert die Entscheidung für einen Empfänger. N830 untersucht die minimalen verbundenen Erweiterungen um genau zwei neue Orte U ≺ V. Zwei verschiedene Kontakte X₁, X₂ sollen beide V erreichen. U muss mindestens einen der beiden sehen. Keine zusätzlichen Eingänge, keine Eingriffe in die Stammpräparation. Direkte Eltern sind ausschliesslich die gewählten X und bei V auch U. Damit sind vorab zwei Schaltungen festgelegt. A vereinigt beide X bei U und führt U nach V. B führt X₁ nach U und vereinigt U und X₂ bei V. Auch die vertauschte Rollenzuweisung prüfen. Keine q- oder r-Hilfsleitungen. Diese Familie ist durch die minimalen Eingänge bestimmt, sie umfasst keine parallelen oder extern gestützten Empfänger.

N831 leitet die vollständigen stationären Gleichungen einschliesslich Rückwirkung her. N832 prüft alle 55 Matrizen, 36 Paare je Matrix und s = 0,1,2 gemeinsame Eltern mit beiden Rollenzuweisungen bei B. Jede Variante separat vergleichen. Prüfe Transport einschliesslich Stämmen, Zweigen, Kopien und Rollen. Unabhängige Gegenrechnung. Die Zeiten der beiden gewählten X, U und V sind frei. Keine Symmetrie voraussetzen. Die sieben anderen X, die Stammzeiten und alle bisherigen Festlegungen bleiben wie bei N823. Strikte Ordnung, alle freien Gewichte im Inneren (0,1), unveränderte 118 Schutzreaktionen und beide p, 36 Zielreaktionen null, Last höchstens 25 000 an jedem Ort. Notwendige Bedingungen dürfen Fälle vor dem Lasttest ausschliessen. Alle zulässigen Lösungen berücksichtigen, Unsicherheit explizit benennen. Exakte oder einschliessende Rechnung.

## N833

Einzige lokale Ausgabe ist das Paar (tV,wV) am letzten Ort. Keine externen Paarbezeichnungen, Vorfahrenzahlen oder Auslese aus dem Gesamtgraphen. PASS erfordert für dieselbe Schaltung und Präparation mindestens zwei verschiedene s mit belegbar getrennten, zulässigen stationären Antworten, ohne willkürliche Wurzelwahl. Keine Lösung zählt nicht als zweite Antwort. Sonst STOP, bei fehlendem Nachweis offen lassen. Schriftlicher Einzelbeschluss nach Gegenprüfung und vor jeder Folgearbeit. Keine nachträgliche Erweiterung der Familie.

Nur nach PASS folgen N834 Rekonstruktion, N835 Robustheit, N836 Dynamik und N837 vollständige Energie- und Rückwirkungsbilanz bei tragenden Voraussetzungen. Bei STOP alle vier NOT_RUN. N838 dokumentiert in jedem Fall Befund, Grenzen und Reproduktion. Kein Schluss von Stationarität auf einen Ablauf.
