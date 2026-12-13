# Nachträgliche Herkunftslektüre der sechs alten Sonderkoeffizienten

Diese Quellenbeilage wurde **nach dem Rechenfreeze** angelegt. Sie dokumentiert
die anschließende Herkunftslektüre; sie ergänzt weder die mathematischen
Recheneingaben noch die bereits fixierten Ergebnisregister. Kein hier
archiviertes Programm wurde ausgeführt. Der ursprüngliche Quellenvergleich
und sein erhaltener Fehlbefund bleiben unverändert.

Die fünf Originaldateien stammen aus dem veröffentlichten PR461-Commit
e02a0df9b43ae70808d640923b0e4f65336d8b6c. Sie wurden über die gepinnte
GitHub-Dateiabfrage als Base64 empfangen, unverändert dekodiert und gespeichert.
Der unabhängig berechnete Git-Blob-SHA1 stimmt jeweils mit dem vom Repository
gelieferten Blob überein. [Quellen.json](Quellen.json) enthält für jede Datei
den relativen Ablagepfad, Repositorypfad, Commit, Umfang, SHA-256,
Git-Blob-SHA1 und die originale Quell-URL.

## Vier deklarierte Gerätepaare

[quellen/modell.py](n25_n26_materielle_fortsetzung_v0_1/quellen/modell.py)
definiert die Paarmenge

\[
\mathrm{DEVICE}=\{(15,16),(16,18),(17,18),(18,7)\}.
\]

Die Funktion make zieht für diese Paare exakt \(10^{-11}\) vom jeweiligen
geometrischen Intervallkoeffizienten ab. Bei ihren leeren offenen Intervallen
ergeben sich somit die gespeicherten Werte
\(1-10^{-11}=99999999999/100000000000\).

Die konkrete Definition ist damit belegt. Diese Beilage beansprucht keine
weitergehende historische Erklärung der erstmaligen Einführung dieser vier
Geräteterme.

## Zwei deklarierte zusätzliche Linkkoeffizienten

Die ältere
[Zwei-Link-Studie](n23_stationaere_sonde_mit_zwei_links_v0_1/README.md)
und ihre
[Herleitung](n23_stationaere_sonde_mit_zwei_links_v0_1/Herleitung.md)
führen in ihrer **Rohwirkungsnormierung** den Zusatz

\[
\Delta S_{\mathrm{raw}}
=\lambda w_{21}(Y_{21}-Y_{22})^2
+\eta w_7(Y_7-Y_{22})^2
\]

ein. Am dort gewählten Nennpunkt gelten
\(\lambda=100\) und \(\eta=-89/8\). Zu den ursprünglichen Linkkoeffizienten
1 kommen somit die Zusätze 100 beziehungsweise −89/8 hinzu; die gesamten
Paargewichte sind 101 und −81/8.

Die Studie kennzeichnet diese Änderung der Wirkung ausdrücklich als
Modellannahme. Sie beschreibt, dass die Werte nach numerischer Erkundung
gemeinsamer stationärer Lösungen ausgewählt wurden. Eine unabhängige
Kalibrierung oder blinde Vorregistrierung dieser Auswahl wird dort nicht
beansprucht.

Die Parameter stehen außerdem unter Zusatzkoeffizienten in
[quellen/N23.json](n25_n26_materielle_fortsetzung_v0_1/quellen/N23.json).
Der spätere
[N25/N26-Prüfer](n25_n26_materielle_fortsetzung_v0_1/pruefen.py)
übernimmt sie in build_order ausdrücklich und rekonstruiert die direkten
Paargewichte erneut aus Intervallkernel, Gerätepaarkorrektur und beiden
Linkzusätzen.

## Einordnung für den abgeschlossenen neuen Lauf

Die unterschiedlichen Koeffizienten sind im älteren Quellmodell offen
deklariert. Der fehlgeschlagene Identitätstest im neuen Lauf betraf die
Gleichsetzung dieses archivierten Modells mit dem reinen Intervallkernel.
Die Herkunftslektüre stützt deshalb die im Nachtrag eingeführte Trennung
von pure_BD und archived_pairs; sie ändert keine der beiden Varianten.

Die Rohwirkungsformel dieser älteren Quellen wird nicht ohne die im
Prüfplan festgelegte Normierungsbrücke zur nativen Wirkung erklärt.
Ebenso werden die früher gemeinsam neu bestimmten stationären Zustände
nicht zu einer unverändert eingefrorenen N23-Vorgeschichte umgedeutet.

Die Beilage enthält ausschließlich diese fünf Quellen, ihren
Byteidentitätsnachweis und diese Erläuterung. Sie startet keine weiteren
Modelltests und trifft keine zusätzliche physikalische Modellwahl.
