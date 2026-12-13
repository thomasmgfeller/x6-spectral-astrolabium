# CST-DUST · Angetriebene Linksonde und Grenze der Radiusauslese

Für die beiden Bahnen 17→21 und 20→21 wurde die Ordnungsfortsetzung aus dem N22-Linksonden-Prüfpaket untersucht. Selbst bei frei einstellbaren Innenfeldern kann ein Antrieb an der neuen Sonde allein die Stationarität nicht herstellen. Ein zusätzlicher quadratischer Materieterm am positiven Empfänger 21 ist auf dieser Ordnung für alle Zusatzkoeffizienten λ ≤ 68/13 ausgeschlossen. Für stärkere positive Kopplung ist die Existenz offen. In der separaten flachen Geometriekontrolle liefern zwei Kugeln sämtliche hier geprüften Seitenbits gleich. Ihre Halbschnittradien liegen so weit auseinander, dass für mindestens eine der beiden Kugeln der relative Fehler jeder gemeinsamen Radiusschätzung mindestens 181/2981 (rund 6,07 %) beträgt.

## Nachrechnen

Im entpackten Verzeichnis mit Python ab Version 3.10 ausführen. Die Standardbibliothek genügt. Der Lauf benötigt weder einen Netzzugang noch Spezialhardware.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Prüfer rekonstruiert die Schichtkoeffizienten, deckt den kontinuierlichen Uhrenbereich mit zwei unabhängig implementierten Verfahren ab, prüft alle angegebenen Seitenzeichen und vergleicht die Resultate byteweise mit Ergebnisse.json. Herkunft.json enthält die Quellrevision und Eingabeprüfsummen. Die beiden Teile sind auf bekannte Eingaben zugeschnitten und wurden explorativ entwickelt. Eine externe Blindregistrierung liegt nicht vor.

## 1 · Welche Apparate die Feldgleichungen ausschliessen

Geprüft ist genau die Erweiterung der archivierten strikten 22-Ereignis-Ordnung um 22 mit Vergangenheit {0,1,17,20} und Zukunft {7,8,9,10,21}. Die alte Studie bestimmte diese Ordnung durch Einsetzen eines flachen Abtastortes bei einer normierten Verzögerung von 7/1024. Für den folgenden Ausschluss ist die Ordnung fixiert. Die Uhr der Sonde darf das gesamte normierte Fenster [15/32,17/32] durchlaufen. Die alte Geometrie wird bei der Neulösung der Felder nicht als zusätzliche kinematische Gleichung erzwungen.

Die Archivkragen und die signierten Schichtkoeffizienten, einschliesslich der Gerätekorrektur −10⁻¹¹, gelten je Präparation. Die alten Innenfelder sind frei. Bei 21 gilt w₂₁>0. Für das Basismodell bezeichnen Dⱼ und Gⱼ die Dichte- und Uhrzeile in der Normierung des Archivs. Die Aussage nutzt die unveränderten Dichtezeilen D₁₆=D₁₉=0. Für jeden kausal geordneten Feldpunkt mit diesen beiden Zeilen gilt mindestens eine der strikten Ungleichungen

**G₂₁/w₂₁ > 1 oder D₂₁ > 1/2.**

Im freien Modell müssten beide linken Seiten null sein. Das bleibt auch dann erforderlich, wenn ein Apparat beliebige Beiträge zu den Uhrgleichungen an 17, 20 oder 22 liefert und die vier genannten Zeilen unangetastet lässt. Weitere Feldgleichungen, einschliesslich G₂₂, werden für den Widerspruch nicht benötigt. Die Einheiten und die Vorzeichen in der Schranke sind die des archivierten Wirkungsfunktionals. Die Herleitung steht in Herleitung.md.

### Ein Term, der ausdrücklich an den positiven Empfänger koppelt

Mit d=Y₂₁−Y₂₂>0 ergänzen wir als Modelltest die lokale Wirkung um ΔS=λ w₂₁ d². Der freie Schichtkoeffizient auf dem direkten Link beträgt 1, der geänderte 1+λ. Es folgen die zusätzlichen Beiträge +λd² zu D₂₁, −λw₂₁d zu G₂₁ und +λw₂₁d zu G₂₂. Wenn dies die einzige Änderung ist, wird λ ≤ 68/13 durch die Rechnung ausgeschlossen. Insbesondere ist auch das Entfernen oder Verdoppeln des alten positiven Linkterms ausgeschlossen. Für λ > 68/13 fehlt ein Existenznachweis. Der Schwellenwert ist eine bewiesene notwendige Schranke. Er wurde weder als scharfe Grenze noch als physisch gemessene Kopplung bestimmt. Ein Apparat mit weiterer Materie, anderer Ordnung oder geänderten frühen Dichtezeilen braucht seine eigenen Gleichungen.

## 2 · Was die acht idealen Linkbits über den Radius aussagen

Die in der Vorarbeit verwendeten geraden Bahnen und normierten Ereignisuhren werden beibehalten. Für eine Kontrollkugel mit Zentrum (0,0,z) gilt R(t)=r−(t−1/2)/8. Verglichen werden die bekannte grosse Kugel (z,r)=(−9/4,357/200) und ein neu gesuchter rationaler Zeuge (−2,49/31). Die Ordnung, Uhren, Gewichte und Ortskoordinaten sind pro Präparation identisch. Die Kugeln variieren in Zentrum und Radius. Ergebnisse.json nennt die genauen rationalen Margen für schwer und leicht.

| Geprüfte Daten | Gemeinsamer Befund |
|---|---|
| 22 Ereignisse je Präparation | Alle 19 positiven Marken innen, alle drei leeren aussen. Die 19 normierten Radialkoordinaten sind innerhalb jeder Kugel paarweise getrennt. |
| Drei alte flache Bahnen durch Ereignis 11 | Im ganzen ursprünglichen Fenster innen. Positive Randmargen an beiden Enden genügen wegen der Konvexität der bewegten Kugel mit affinem Radius. |
| Sämtliche kreuzenden Hasse-Links auf fünf absoluten Schnitten | Die einzelnen Bits stimmen mit dem archivierten Vektor der grossen Kugel auf jedem Schnitt überein. |
| Acht kreuzende Links im gesamten geschlossenen relativen Band 5/16 ≤ u ≤ 3/8 | Alle acht benannten Bits stimmen zeitpunktweise überein. Aussen sind 17→18, 17→21, 20→18 und 20→21. |
| Verzögerung 7/1024 nach der jeweiligen Startuhr | Auf den zwei ausgewählten Bahnen ergibt sich in allen Vergleichen das Aussenbit. |

Hier läuft u von der späteren der beiden leeren Fensteruhren bis zur früheren der beiden positiven Fensteruhren. Die Intervallprüfung schliesst alle Uhren der archivierten Boxen ein. Die fünf absoluten Schnitte sind 15/32, 31/64, 1/2, 33/64 und 17/32. Für Zwischenzeiten ausserhalb des angegebenen Bandes wird keine Übereinstimmung der Linkbits behauptet.

Für zwei ununterscheidbare positive Werte a<b hat die beste gemeinsame Schätzung unter relativem Absolutfehler den Wert 2ab/(a+b). Ihr maximaler Fehler ist (b−a)/(b+a). Hier ergibt das 181/2981 ≈ 6,0718 % für den Radius und 539561/4459561 ≈ 12,0990 % für die Fläche 4πr² am Halbschnitt. Dies sind Untergrenzen für die grössere Modellfamilie. Ein idealer Zeiger, dessen Impuls ausschliesslich vom ermittelten Bit abhängt, erhält dieselben Eingaben in beiden Fällen.

### Kontrolle mit vorgegebenem Zentrum

Wenn ein unabhängiges Verfahren das Zentrum exakt liefert und das flache Radiusgesetz gilt, grenzen bereits zwei alte Ereignisse den Radius ein. Für jede der zwei Präparationen, auch einzeln, wurden folgende nach aussen erweiterte Grenzen mit strikten rationalen Seitenzeichen verifiziert.

| Vorgegebenes z | Innen-/Aussenmarke | Offenes Intervall für r |
|---|---|---|
| −1 | 1 und 15 | (0,999; 1,001) |
| −2 | 18 und 17 | (1,579; 1,583) |
| −9/4 | 18 und 17 | (1,783; 1,787) |

Ein physischer Zugang zum Zentrum oder ein aus der gekoppelten Dynamik erzeugtes, empfindliches Randdatum bleibt offen. Das geometrische Kontrollmodell setzt Seitenbits und die Einbettung voraus. Die unabhängige positive Masseneichung bleibt ebenfalls offen. Alle acht physischen Pilotradien und 60 P3-Punkte haben den Status NOT_RUN.

[Referenzstand auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/822a713cffc778147bd5dc018ef7e0fe95dbf99f) · [N23-Ordnungen und Feldgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/822a713cffc778147bd5dc018ef7e0fe95dbf99f/research/rax_cqg/dust_collapse/n23_alle_anbindungen_der_leeren_sonde_v0_1)
