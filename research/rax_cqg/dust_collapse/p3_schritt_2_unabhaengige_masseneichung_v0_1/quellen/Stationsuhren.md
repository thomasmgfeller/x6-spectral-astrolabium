# CST-DUST · Erstechos aus positivem Staub und eine unabhängige Modelluhr

**2. Dezember 2026.** In einer passiven Einfachstreuung reagieren alle 36 vorgegebenen Empfangsmarken der sechs N35-Ordnungen auf archivierte Materie. Auf dem N23-Grundsystem kann eine zusätzlich eingeführte, gleichförmig laufende Modelluhr den ersten Rücklauf takten. Bei der schweren Präparation schliessen zwei zulässige Einbettungen eine aus den benutzten intrinsischen Daten garantierte Genauigkeit von 5 % für die erste Empfangseigenzeit des bewegten Geräts aus. Die strikte Untergrenze beträgt 14,04 % in diesem Modell.

| Präparation und Stationsuhr | Ortszeuge A, erster Takt | Ortszeuge B, erster Takt |
|---|---:|---:|
| Schwer, ruhend | 66 | 66 |
| Schwer, bewegte Station | 98 | 74 |
| Leicht, ruhend | 70 | 70 |
| Leicht, bewegte Station | 87 | 84 |

A ist der Ortszeuge `gleiches_Seitenbit`, B der Ortszeuge `wechselndes_Seitenbit`, jeweils mit Kanal 17 aus PR 423. Die Bezeichnungen stammen aus früheren geometrischen Kugeltests. Die hier verglichenen intrinsischen Eingaben sind dieselbe vollständige kausale Relation, dieselben älteren Staubfelder und Uhren je Präparation und dieselbe Sendermarke. Äussere Ortskoordinaten und die Orientierung des bewegten Geräts relativ zur eingebetteten Materie sind zusätzliche Informationen. Die Station startet bei Ereignis 17. Die gewählte Zeiteinheit stammt aus der flachen Einbettung. Die Tickdauer ist 1/4096 dieser Eigenzeiteinheit, die bewegte Station läuft mit Geschwindigkeit 3/5 relativ zur Karte. Das erste registrierte Signal stammt in allen acht Materiekontrollen von Ereignis 18. Seine Auswahl ergab sich durch Prüfung aller zugelassenen Ereignisse.

**Diskreter Vergleich.** In 29 der 36 N35-Empfangskanäle tragen die Ereignisse 18 und 21 bei. In sieben schweren Kanälen trägt zusätzlich das Ereignis 7 bei. Die künstlich eingefügten Kontaktmarken haben wie im Vorgänger Gewicht null. Die älteren besetzten Stellen liefern die Streuung. Das Gerät liest hier bereits vorgegebene Empfängermarken. Die zugehörigen Staubuhren bleiben im eingefrorenen dynamischen Sektor frei.

**Vakuumkontrolle.** Für beide Präparationen werden alle Gewichte einschliesslich der Kragen für den Detektortest auf null gesetzt. In allen 36 reinen Ordnungsauslesen und acht Taktkontrollen ist der materieabhängige Rücklauf dann exakt null. Die Kontrolle prüft das Abschalten der passiven Kopplung; eine gemeinsam gelöste Vakuumgeometrie ist offen. Das direkte, ungestreute Signal ist in dieser Observable per Definition abgezogen.

**Physischer Status.** Registriert werden einzelne besetzte Raumzeitereignisse. Die Bindung des zuerst gesehenen Ereignisses an dieselbe mitbewegte Stauboberfläche, eine intrinsische räumliche Kalibrierung der Stationsbewegung, eine absolute Längeneinheit und eine unabhängige positive Masseneichung stehen aus. Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf `NOT_RUN`. Die acht experimentellen Materie-Taktkontrollen dieses Pakets sind andere Fälle als die acht physischen Pilotradien.

## Offline nachrechnen

Mit Python 3.10 oder neuer im entpackten Ordner ausführen. Benötigt wird nur die Standardbibliothek.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Prüfer kontrolliert das gepinnte Eingangsarchiv, reproduziert PR 425 samt dessen Vorgängern, berechnet die versiegelten Vorhersagen neu, kontrolliert sie durch eine zweite Rechnung und vergleicht das Ergebnisregister byteweise. Der zweite Weg summiert diskrete Pfadprodukte, liest Gewichte und Ortskoordinaten aus dem Archiv und bestimmt den ersten erreichten Zählertakt über eine reine Kausalungleichung. Beide Wege benutzen dieselben Ausgangsdaten, dieselbe Modellannahme und die Standardbibliothek.

`Pruefvertrag.md` hält den vor der neuen Rechnung lokal fixierten Versuchsplan fest. Der SHA-256-Wert wurde vor der Auswertung im Gespräch festgehalten, die Datei `Prognosen.json` vor dem zweiten numerischen Ausleseweg lokal gehasht. Die vier Fälle der neuen Bewegungsrichtung sind modellinterne Vorhersagekontrollen. Es gibt keine öffentlich vorregistrierte oder physisch verblindete Messung. `Herleitung.md` dokumentiert Modell und Fehlerschranke.

[Quellstand auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/09759ab9e0ab84edd62020bcc7595c40bc975114/research/rax_cqg/dust_collapse/n23_fruehe_nahechos_und_empfangsuhren_v0_1) · [N23-Ortszeugen aus PR 423](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/423).
