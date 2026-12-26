# X6-SCALE N46–N50 · Offline-Nachrechnung

Im entpackten Verzeichnis X6_SCALE_N46_N50 mit Python 3.12 ohne Netz oder Zusatzpakete ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht die Dateiliste, alle im inneren SHA256SUMS genannten Hashes und die sieben vollständigen Protokolle. PASS bestätigt die Reproduktion der internen Rechnung einschliesslich der Ausschlüsse. Bei N49 werden komplexe Vektoren numerisch geprüft. Alle kombinatorischen Zählungen und die Stationaritätsprüfungen sind ganzzahlig oder rational. Die Auswertungen benötigen keine externen Forschungsdateien.

Lesefolge n46, n47, n48, gegenprobe, n49, n50, anschluss. Pro Ordner enthalten test.py und Lauf.txt Programm und Sollausgabe, Herleitung.md die Annahmen und Argumente. Plan.md steht jeweils daneben, für N49 und N50 gemeinsam in Plan_49_50.md. Die neun Graphen in n50/Arme.txt sind die Vertreter der Gegenrechnung in deren Reihenfolge. Die beiden letzten Zeilen sind Prisma und K₃,₃. Alle anderen Eingaben stehen direkt im jeweiligen Programm. Nachtrag und Anschlussprüfung sind als nachträglich motivierte Analysen abgegrenzt.
