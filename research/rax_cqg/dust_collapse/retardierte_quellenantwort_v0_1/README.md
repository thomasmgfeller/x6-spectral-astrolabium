# CST-DUST · Retardierte Quellenantwort und das gemeinsame Empfängerziel

**8. Dezember 2026. Der begrenzte kausale Quellenversuch ist ausgeführt.** Die Hauptrechnung und zwei getrennte Kontrollrechnungen stimmen exakt überein. Alle 192 einzelnen Empfängeranschlüsse sind unter den deklarierten Quellenbedingungen erreichbar. Für beide Anschlüsse zusammen sind alle 96 Probleme ausgeschlossen. Ein gemeinsamer früher Quellenvektor über N23, N25 und N26 scheitert für jeden der 32 Frühpräfixe. Der Widerspruch ist eine einfache Intervallidentität, keine numerische Ungenauigkeit.

Die alleinige Entfernung des alten Zielwerts an Ereignis 11 macht die ausdrücklich geänderte Kontrollaufgabe lösbar. Dabei ist dort der Feldwert **26 statt 1** erzwungen. Dieses Ergebnis ist eine Diagnose des Hindernisses und erfüllt das ursprüngliche gemeinsame Ziel nicht.

## 1. Was gerechnet wurde

Ausgangspunkt ist der öffentliche Repository-Stand `f21852e86061e8a99d7fb1a7cc7f1483be3824a6` (Merge PR #458). Der unveränderte Datensnapshot enthält die Ordnungen N23, N25 und N26, die beiden skalaren Hilfsorte b,c sowie je einen Empfängeranschluss an 11 beziehungsweise 13. N23/N25/N26 zählt ausschließlich die Staubereignisse. Mit dem vorgeschalteten Siebenerpräfix, b,c und Empfänger umfassen die neuen vollständigen Skalarordnungen 33, 35 beziehungsweise 36 Ereignisse.

Alle 32 möglichen frühen Geburten aus den drei sechselementigen Anfangsidealen werden erneut vollständig aufgezählt. Der Anfangsbereich ist ein Ideal, keine Antikette. Seine sieben Feldwerte sind null. Alle übrigen Skalarfelder sind Entwicklungsvariablen, auch frühere skalare Randorte. Die Quellen sind an den 18 archivierten, materiell positiv markierten alten Orten zulässig. Die Empfänger und alle anderen entwickelten Orte sind quellenfrei.

Das neue Testgesetz ist der normalisierte masselose 4D-BD-Operator A mit Diagonale −1. Für y≺x hängt A_xy von der Zahl n offener Intervallpunkte ab: die vier Koeffizienten sind 1,−9,16,−8, danach null. Es gilt Aφ=j. Der dimensionsbehaftete Operator wäre B=4/(√6 ℓ²) A und die zugehörige Quelle j=(√6 ℓ²/4)J. Diese Skala wird nicht nach Endtyp angepasst. Die sieben früheren Parameter des symmetrischen Operators wurden nicht als ungeprüfte Massenparameter übernommen.

Die unmittelbare Staub-Skalar-Kopplung bleibt null. Die 34 archivierten Staubzustände liefern Materialmarken; sie werden nicht neu gelöst. Die Rechnung ist somit eine neue skalare Anfangswert-/Kontrollaufgabe auf festen Ordnungen. Sie ist keine bereits hergeleitete gekoppelte Staubdynamik und kein Nachweis vierdimensionaler Kontinuumsgeometrie.

## 2. Vollständige Zielprüfung

Die beibehaltenen Zielwerte sind

φ6 = φ11 = φ13 = φ22 = φb = φc = φr = 1.

Die Quellen dürfen signiert sein; ein Amplitudenbudget wird nicht vorausgesetzt. Ein gemeinsamer früher Befehl darf den bekannten Frühpräfix verwenden, jedoch weder die spätere Endtypbezeichnung noch den späteren Empfängeranschluss. Für die gemeinsame Prüfung muss deshalb derselbe Vektor der 18 Quellen in allen sechs Varianten eingesetzt werden.

| Kontrollaufgabe | Zahl der Fälle | Lösbare Fälle | Rang des Zielsystems / augmentierter Rang |
| --- | ---: | ---: | --- |
| Ein bekannter Anschluss je Frühpräfix und Endtyp | 192 | 192 | 7 / 7 |
| Beide Anschlüsse gemeinsam, je Frühpräfix und Endtyp | 96 | 0 | 7 / 8 |
| Alle sechs Varianten gemeinsam, je Frühpräfix | 32 | 0 | 7 / 8 |
| Diagnose: nur das Ziel φ11=1 entfällt, alle sechs gemeinsam | 32 | 32 | 7 / 7 |

Die 192 Feldprobleme besitzen sechs verschiedene freie Antwortmatrizen; alle 32 vorgeschalteten Nullpräfixe lassen diese alten Matrizen unverändert. Die Fallzahlen sind keine unabhängigen empirischen Stichproben. Exakte Quellen- und Feldzeugen beziehungsweise rationale linke Nullzeugen stehen im Ergebnisregister. Die Hauptrechnung nutzt Vorwärtseinsetzung und SymPy für die Steuerungsränge. Die unabhängige Rechnung rekonstruiert die Ordnung durch Graphsuche und verwendet Fraction-Gauss-Jordan-Elimination ohne Import des Hauptlösers. Ein dritter Audit beginnt unmittelbar beim archivierten Rohsnapshot.

## 3. Das Hindernis ist exakt −25

Die Empfängeranschlüsse heißen r11 und r13; sie sind zwei alternative maximale Erweiterungen derselben Vergangenheit. Ihre retardierten Vorgängerzeilen unterscheiden sich auf jeder der drei Ordnungen ausschließlich so:

| Feld in der gemeinsamen Vergangenheit | Zeile r11 minus Zeile r13 |
| --- | ---: |
| φ6 | −25 |
| φ11 | +1 |
| φ13 | −1 |
| Alle anderen gemeinsamen Felder | 0 |

Die Diagonale ist bei beiden Empfängern gleich −1. Aus ihren Gleichungen folgt daher

φ(r11) − φ(r13) = −25 φ6 + φ11 − φ13 − j(r11) + j(r13).

Für passive Empfänger sind beide letzten Quellterme null. Die alten Zielwerte φ6=φ11=φ13=1 erzwingen eine Empfängerdifferenz −25. Zwei Empfängerwerte von je 1 verlangen dagegen die Differenz null. Das ist unvereinbar.

Dieser Beweis benötigt keine Beschränkung auf genau 18 gemeinsame frühere Quellen. Auch zusätzliche Quellen in der gemeinsamen Vergangenheit können ihn nicht aufheben, solange die festgelegten drei alten Zielwerte, das retardierte Feldgesetz und die Passivität beider Empfänger gelten. Bei einem als bekannt angenommenen Anschluss dürfen verschiedene Quellenpräparationen verwendet werden; genau das ist in der gemeinsamen Aufgabe ausgeschlossen.

| Quellenpräparation, die den genannten Anschluss trifft | Feld am Anschluss r11 | Feld am Anschluss r13 |
| --- | ---: | ---: |
| Strenger Einzelversuch für r11 | 1 | 26 |
| Strenger Einzelversuch für r13 | −24 | 1 |

Diese Tabelle wurde durch Einsetzen der berechneten Quellen in beide vollständigen Gleichungen geprüft. Für jede gemeinsame Präparation, die die alten drei Feldziele erfüllt, beträgt der größere der beiden absoluten Empfängerfehler gegenüber Ziel 1 mindestens 25/2=12,5 normierte Feldeinheiten. Diese Untergrenze ist keine kleine Rundungs- oder Rauschfrage.

Der Unterschied zum alten stationären Vertrag ist sichtbar: Im symmetrischen Intervall-Laplace-Operator trugen die beiden Empfänger unterschiedliche Diagonalsummen 7 beziehungsweise 32. Im neuen BD-Testoperator ist die Diagonale fest −1. Daher lassen sich dieselben numerischen Sollwerte nicht unverändert als identische physikalische Aufgabe zwischen den beiden Modellen übertragen. Der alte 224-Fälle-Ausschluss bleibt unter seinen eigenen Voraussetzungen bestehen; die jetzigen 32 gemeinsamen Prüfungen betreffen ein neues, nur masseloses Testgesetz.

## 4. Was die lösbare Diagnose tatsächlich ändert

Wird ausschließlich φ11=1 freigegeben, während φ6=φ13=1 und beide passiven Empfängerwerte gleich 1 bleiben sollen, fordert dieselbe Identität zwingend φ11=26. Die Rechnung findet einen gemeinsamen Quellenvektor für sämtliche drei Endtypen und beide Anschlüsse. Das Zielsystem hat Rang 7 bei 18 Quellenvariablen, also elf freie Quellenparameter.

Ein exakter, nicht auf minimale Amplitude optimierter Zeuge ist:

| Quelle | Normierter Wert j |
| --- | ---: |
| v1 | −1 |
| v2 | −103/69 |
| v3 | −125797/1472 |
| v4 | 105905/736 |
| v6 | 315823/4416 |
| v11 | 672581/552 |
| v13 | −14501/23 |
| Alle anderen zugelassenen Orte | 0 |

Dieser Zeuge ist eine algebraische Präparation. Er ist keine aus Staubdichte abgeleitete Quelle und keine Aussage über realisierbare Stellleistung. Schon die gespeicherte Antwortzeile φ22=−j1 erzwingt in dieser Normierungs- und Zielkonvention j1=−1. Eine auf j≥0 beschränkte Quelle könnte selbst das Ziel φ22=1 nicht erreichen. Das ist kein allgemeiner Ausschluss positiver Staubmasse; Vorzeichen und Bedeutung einer physikalischen Materiekopplung sind noch festzulegen.

## 5. Spätere Materie kann die vorhandenen Empfänger nicht erreichen

| Hintergrund | Spät hinzugefügte materielle Ereignisse | Beziehung zu beiden Empfängeranschlüssen |
| --- | --- | --- |
| N23 | keine | keine späte Materialstelle verfügbar |
| N25 | v23,v24 | jeweils unvergleichbar mit dem Empfänger |
| N26 | v23,v24,v25 | jeweils unvergleichbar mit dem Empfänger |

Alle genannten späten Materiestellen haben in den zugehörigen Archivzuständen strikt positive untere Gewichtsschranken. Für ihre Antworten am Empfänger gilt trotzdem exakt (A⁻¹)rs=0. Der Audit prüft zehn geometrisch verschiedene Koeffizienten beziehungsweise 160 solche Koeffizienten bei Mitführung aller archivierten Fortsetzungszustände. Eine größere Quellenamplitude an diesen Orten verändert diese Nullantwort nicht.

Die beiden skalaren Hilfsorte b,c liegen in der Empfängervergangenheit. Für sie existieren im Staubarchiv jedoch keine Uhr-/Dichtewerte. Ihr Status ist fehlender Materialrecord, nicht bestätigte Materie und auch nicht ein nachgewiesenes Gewicht null.

Bei festem Anschluss ist die komplette Antwort des Empfängers auf die 18 alten Quellen für N23, N25 und N26 identisch. Dieser Empfänger kann die späteren Staubfortsetzungen in dem geprüften retardierten Versuch nicht unterscheiden. Für eine Auslese dieser Fortsetzungen braucht es einen materiell begründeten Empfänger in ihrer kausalen Zukunft.

## 6. Kausalität, Verstärkung und Variationsprüfung

Alle 5 312 freien Einheitsquellen wurden vorwärts gelöst. Hauptrechnung und unabhängige Inversion stimmen in allen 147 264 freien Antwortmatrixeinträgen exakt überein. Sämtliche 97 920 Einträge außerhalb der jeweiligen kausalen Zukunft sind exakt null, einschließlich unvergleichbarer Ereignisse. Alle 192 Probleme wurden unabhängig nach Umbenennung und geänderter Speicherreihenfolge erneut assembliert und invertiert. Die gemeinsamen Stammdaten bleiben bei Zukunftserweiterung gleich.

Der frühere N19-Referenzversuch wird unter seinem eigenen Vertrag mit zwei festen Kragen reproduziert: alle 121 Antwortkoeffizienten auf den elf freien Orten stimmen mit dem Archiv überein. Die Sender-Empfänger-Antwort ist −1 vorwärts und 0 rückwärts. Diese Referenz hat andere Randdaten als der jetzige Siebener-Anfangsidealversuch; die Verträge werden nicht gleichgesetzt.

Kausalität garantiert hier keine kleine Verstärkung. Für die vollständige freie Inverse gilt max|Gxy|=106 815 und ||G||∞=221 772. Beschränkt man die Quelle auf die 18 zugelassenen Stellen, beträgt die maximale Zeilensumme 123 002. Der größte einzelne Betrag ist die Antwort −106 815 an v10 auf eine normierte Einheitseinspeisung an v1. Das sind endliche algebraische Sensitivitätsgrößen. Sie belegen weder eine physikalische Instabilität noch gravitativen Kollaps. Vorzeichen und Amplitudengrenzen einer realen Quelle wurden nicht hergeleitet.

Die separate symbolische Variationsprüfung besteht 13 exakte Kontrollen. Für festgehaltene Anfangsdaten f liefert

S_resp = aᵀ W (A_FF r + A_FI f − j)

bei Variation nach a exakt die festgelegte retardierte Gleichung. Die Variation nach r enthält den adjungierten Operator im Hilfsfeldsektor. Das bloß verdoppelte naive Einfeldfunktional liefert dagegen im Negativtest weiterhin Zukunftsterme. Weitere Kontrollen zeigen, dass eine vom aktuellen Feld abhängige Quelle Eindeutigkeit verlieren kann und dass S_resp(r,0)=0 keine eigenständige Geometrierückwirkung oder nichttriviale Geburtsphase erzeugt. Ein mikroskopisches Schwinger-Keldysh-Modell wird nicht behauptet.

Ein separater Wachstums-Negativtest bestätigt außerdem: Die positive vergangenheitsabhängige Modulation z^m mit anschließender Eltern-Normierung gibt für zwei natürliche Geburtsfolgen desselben Endposets bei z=2 die Gewichte 2/21 und 2/27. Sie wahrt die geforderte Historienkovarianz also nicht automatisch. Im Quellenversuch werden keine Geburtswahrscheinlichkeiten geändert.

## 7. Bedeutung für den nächsten physikalischen Schritt

Die Kontrolle beantwortet jetzt zwei offene Fragen eindeutig. Der retardierte Operator ist auf diesen Ordnungen kausal auswertbar. Die unveränderte Übernahme des alten gemeinsamen Empfängerziels ist jedoch unvereinbar mit ihm. Außerdem können die vorhandenen späten Materiestellen keine Rückkopplung zu den vorhandenen Empfängern erzeugen.

Der nächste physikalische Anschluss muss daher Quelle, Empfänger und zulässige Anfangsdaten aus einer deklarierten gemeinsamen Wirkung begründen. Eine materielle Auslese ist als eigenes Observable festzulegen; das bloße Übertragen des Zahlenwerts 1 zwischen verschiedenen Feldgesetzen genügt nicht. Falls die neue Auslese die späte Staubfortsetzung erkennen soll, muss ihr materielles Empfangsereignis nach dieser Fortsetzung liegen. Alle zusätzlichen freien Uhr-, Dichte- und Gerätegleichungen müssen mitgeführt werden. Der neue Anschlussvertrag beschreibt diese Gates, ohne eine freie physikalische Kopplung zu erfinden.

Die gespeicherten alten Staubwerte dürfen dabei nicht heimlich als Endtypinformation verwendet werden: In allen 32 archivierten Fortsetzungszuständen sind bereits die Gewichtsintervalle an sieben alten Orten von denen des entsprechenden N23-Massenzweigs disjunkt. Sie sind stationär nachgelöste Präparationen, keine nachgewiesene gemeinsame retardierte Vorgeschichte. Der jetzige Lauf benutzt ausschließlich ihre positive Materialstütze als Metadatum.

**P3 bleibt HOLD. Acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.** Ein gekoppelter Staub-/Feld-/Geometrielauf, eine physische Radiusmessung und eine neue Wachstumsdynamik sind durch diese Kontrollrechnung nicht ausgeführt.

## 8. Reproduktion und Dateien

Geprüft mit Python 3.12.16 und SymPy 1.14.0. Der ausführbare Code benötigt Python ab 3.10 und SymPy 1.14.0; sämtliche Eingaben sind im Paket enthalten. Nach Bereitstellung dieser Abhängigkeit ist kein Netzwerkzugriff erforderlich.

```sh
python3 -B alles_pruefen.py
```

Der Prüfer kontrolliert die Dateihashes, wiederholt den Hauptlauf, rekonstruiert die unabhängige Rechnung, wiederholt den Steuerungs- und Variationsaudit und gleicht die Register exakt ab. `PASS` bezeichnet eine korrekte Reproduktion einschließlich der bestätigten Unmöglichkeit. Der primäre gemeinsame Zielvertrag hat weiterhin den getrennten Status `FAIL_BY_EXACT_CERTIFICATE`.

| Datei | Inhalt |
| --- | --- |
| Pruefvertrag.md und VORAB.sha256 | Lokal fixierter Vertrag nach archivischer und algebraischer Voranalyse |
| Ergebnisse.json | Hauptlauf, Matrizen, Quellen-/Feldzeugen und Nullzeugen |
| Unabhaengige_Ergebnisse.json und Abgleich.json | Getrennte Inversion, Kontrollränge und exakter Vergleich |
| Steuerungspruefung.json und STEUERUNG.md | Intervallidentität, Materialstütze, Erreichbarkeit, Wachstums-Negativtest |
| Variationsregister.json und VARIATION.md | 13 symbolische Variationskontrollen und deren Grenzen |
| Herkunft.json und archiv/ | Gepinnte Herkunft, neun originale Dateien, ausgewählte Archivdaten |
| Anschlussvertrag.md | Nächste physikalische Aufgabe und notwendige Gates |
| Validierung.json und SHA256SUMS | Gesamtergebnis und abschließende Integrität |

Die lokale Planfixierung ist kein extern beglaubigter Zeitstempel. Die Empfänger-Inkompatibilität war vor der vollständigen Rechnung algebraisch erkennbar. Der Lauf ist eine gezielte exakte Modellprüfung, kein empirischer Blindtest. Alle Rechnungen wurden ohne kostenpflichtige externe Rechenläufe durchgeführt.

## Quellen

- Projektbasis: [PR #458](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/458), [geprüfter Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/f21852e86061e8a99d7fb1a7cc7f1483be3824a6).
- [Frühe Geburt und Quelleninformation](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f21852e86061e8a99d7fb1a7cc7f1483be3824a6/research/rax_cqg/dust_collapse/fruehe_geburt_und_quellinformation_v0_1).
- [N19-Pulsreferenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f21852e86061e8a99d7fb1a7cc7f1483be3824a6/research/rax_cqg/dust_collapse/n19_sendepuls_und_kausale_empfangsantwort_v0_1).
- Dowker und Glaser, [Causal set d'Alembertians for various dimensions](https://arxiv.org/abs/1305.2588).
- Dable-Heath, Fewster, Rejzner und Woods, [Algebraic Classical and Quantum Field Theory on Causal Sets](https://arxiv.org/abs/1908.01973).
- Belenchia, Benincasa und Dowker, [The Continuum Limit of a 4-dimensional Causal Set Scalar d'Alembertian](https://arxiv.org/abs/1510.04656).
- Galley, [The classical mechanics of non-conservative systems](https://arxiv.org/abs/1210.2745).
- Crossley, Glorioso und Liu, [Effective field theory of dissipative fluids](https://arxiv.org/abs/1511.03646).
- Rideout und Sorkin, [Classical sequential growth dynamics for causal sets](https://arxiv.org/abs/gr-qc/9904062).
