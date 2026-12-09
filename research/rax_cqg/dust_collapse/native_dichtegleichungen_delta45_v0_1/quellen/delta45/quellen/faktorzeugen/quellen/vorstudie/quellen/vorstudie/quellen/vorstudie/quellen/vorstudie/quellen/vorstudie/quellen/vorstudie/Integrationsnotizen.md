# Integration und unabhängiger Review

Stand: 8. Dezember 2026, Europe/Zurich.

## Unveränderte wissenschaftliche Quellen

Ausgangspunkt ist Commit `5edbfaad828886c1a181a6f34ce89f82b4d56d83`.
Das vorherige Paket wird nicht nachträglich geändert. Die direkten
Vorstudienquellen, die 28 zur Herkunftsprüfung erforderlichen Originalquellen
und die Darstellungsbasis sind bytegleich kopiert und getrennt gepinnt.
Die Darstellungsbasis wird ausschließlich als Markdown-/HTML-Renderer
verwendet; ihr früherer wissenschaftlicher Erzeugungseinstieg wird nicht
aufgerufen.

## Getrennte Prüfwege

- Die Theorie rekonstruiert die vollständigen alten und erweiterten Wirkungen,
  alle 26 freien reduzierten Gleichungen und ihre vollständigen Jacobians.
- Die Intervallimplementierung rekonstruiert Koeffizienten und Masken separat
  und verwendet eine unabhängig hergeleitete zweite Ableitung der eliminierten
  Uhr. Sie importiert den neuen Theorieprüfer nicht.
- Die Herkunftsprüfung nutzt die ausdrücklich gepinnten ursprünglichen
  Residuen und Vorkonditionierer zur Reproduktion vorhandener Zertifikate.
  Deren korrekte Verbindung zum Wirkungsgradienten wird gesondert durch
  die 116 ursprünglichen Zeilenidentitäten geprüft.
- Die Integration vergleicht Quellen, Masken, Fälle, Koeffizienten und
  Ergebnisregister, rechnet das gemeinsame w21-Gegenzeugnis direkt nach und
  prüft die zusätzliche endliche Bildinklusion.

## Präzisierungen vor dem Abschluss

Beim Theorieaufbau wurde ein struktureller Matrixgleichheitsvergleich durch
eine exakte algebraische Kürzungsprüfung ersetzt. Das betraf die Darstellung
einer identischen rationalen Inversen, keine geänderte Gleichung.

Der unabhängige Review präzisierte die Bezeichnung der letzten beiden
Eliminationskorrekturterme: Sie tragen auch zur Diagonale bei. Außerdem wurde
die Nichtsingularitätsfolgerung ausdrücklich in der tatsächlich verwendeten
radiusgewichteten Unendlichkeitsnorm formuliert. Eine ungewichtete Norm wurde
nicht als geprüft ausgegeben. Beide Präzisierungen sind vor der endgültigen
Erzeugung in Code und Herleitung umgesetzt.

Die unmittelbare Eindeutigkeitsübertragung aus einer Vollbox gilt zunächst nur
auf ihrem kompatiblen reduzierten Urbild. Eine anschließende endliche
Einschließungsprüfung erweitert den Nachweis für genau neun Fälle auf die
ganze aktuelle alte Projektionsbox. Diese Integration verändert keine
Eingangsbox und keinen der drei wissenschaftlichen Registerbefunde. Die
Herkunftsprüfung allein bleibt korrekt mit ihrem engeren Geltungsbereich
ausgewiesen.

## Zusätzliche unabhängig bestätigte Einschließungen

Die neun positiven Bildinklusionen wurden unabhängig anhand von 96 neuen
Komponentenvergleichen, 832 alten freien Koordinaten und 640 gehaltenen
Parameteridentitäten bestätigt. Die ursprünglichen neuen Boxen wurden aus
Zentren und Radien rekonstruiert. Bei den übrigen 23 Fällen bedeutet die
fehlende Zertifizierung durch diese äußere Einschließung keine bewiesene
Mehrdeutigkeit.

Die Nichtsingularität des reduzierten Jacobians wird aus dem überprüften
vollständigen Zertifikat und dem tatsächlichen Schur-Komplement gefolgert,
nicht allein aus der Invertierbarkeit des inneren Blocks. Die globale
Eindeutigkeit wird ihrerseits aus Vollbox-Eindeutigkeit und Hebung gefolgert,
nicht allein aus punktweiser Jacobi-Invertierbarkeit.

## Abschlussreview und Berichtstreue

Die abschließenden lesenden Herkunfts- und Theoriereviews bestätigen die uniformen Quantoren,
die tatsächlichen gehaltenen Parameter, ihre historische Herkunft und die
neun beziehungsweise 23 unterschiedlichen Eindeutigkeitsbereiche. Die
mehrdeutige Formulierung zur Zertifikatsübertragung im Anschlussvertrag wurde
präzisiert: Nur die positiven Zertifikate des archivierten Paarkerns dürfen
nicht auf den reinen BD-Kern übertragen werden.

Der nächste Vertrag enthält die vier frühen Gewichtsidentitäten und die
Uhrverschiebungsbilanz als exakte Kontrollen. Gemeinsame Parameter bleiben
punktweise gemeinsam; identische reine Parameterterme dürfen vor einer
späteren Intervallauswertung algebraisch gekürzt werden. Diese Festlegungen
führen den Folgeauftrag nicht bereits aus.

Die HTML-Erzeugung erhält sämtliche Textbestandteile des Hauptberichts,
kontrolliert die vier Ausschlusstabellenzeilen und beide Zertifikatsschranken
gegen die Register und prüft Struktur, Tabellen, Anker und lokale Begleitlinks.
Der unveränderte frühere Renderer akzeptiert keine relativen Dateilinks;
der neue Darstellungsadapter übersetzt daher zuvor geprüfte lokale Links
vorübergehend in Anker und stellt im fertigen HTML ihre ursprünglichen Ziele
wieder her. Der frühere wissenschaftliche Erzeugungseinstieg bleibt unbenutzt.
Die Kontrolle ist strukturell und textbezogen; eine visuelle Browserprüfung
steht in dieser Umgebung nicht zur Verfügung und wird nicht behauptet.

## Grenzen des Laufes

Es wurden weder neue Nullstellen noch neue physikalische Randwerte gewählt.
Die alten fünf Bildschnitt-Schritte werden nur in ihrer archivierten Form
reproduziert. Die zusätzlich im nächsten Anschlussvertrag benannten fünf
Schritte für die verbleibenden Fälle gehören nicht zu diesem Lauf.
Der Zusammenhang mit einer physikalischen Anfangspräparation bleibt offen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
