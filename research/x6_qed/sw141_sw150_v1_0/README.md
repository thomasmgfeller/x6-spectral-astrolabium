# X6-QED · SW141–SW150 · Mindestfläche bei der ersten Bitübernahme

1. Januar 2027 · [Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw141_sw150_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw141_sw150_v1_0/index.html#en) · [PDF](X6_QED_SW141_SW150.pdf) · [Offline-Prüfpaket](X6_QED_SW141_SW150_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Einzelstatus](status.json)

**SW145 STOP für A und T. SW150 abgeschlossen, experimentelle Vorbereitung HOLD.** Unter dem bisherigen Fehlervertrag kann die Abweichung am belasteten D-Knoten zur P-Anforderung das Bit umkehren, während ihre Spannungszeitfläche beliebig klein bleibt. Auch bei einer festgehaltenen intakten Pflichtserie kann eine falsche Übernahme dieselbe vollständige Beobachtung liefern.

## SW150 · Bilanz

1. **Fläche A.** Der Einpol auf einem dauerhaften Plateau mit auf die Versorgung begrenzter Ansteuerung über den Serienwiderstand hat eine scharfe untere Grenze τ ln 2 nach Division durch den Logikhub. Beim Lastpunkt aus [#714](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/714) ist das 1 ps. Schon eine reguläre Flanke nahe der Probe hebt diese allgemeine Garantie auf. Bei beliebiger interner C-Störung können auch auf dem ruhigen Plateau stetige Verläufe mit Spitzenhöhe 3/4 und Fläche höchstens 3h/4 das Bit ändern, für beliebig kleine positive Halbbreite h. Das Infimum ist null. Dafür muss kein einzelner Puls Fläche null besitzen.
2. **Trennung T.** Eine endliche Gruppe beschränkt gewichteter Integrale mit je positivem Fehlerradius und gemeinsam zulässigen Fehlerkombinationen kann die sichere Unterscheidung nicht garantieren. Zu jeder solchen Gruppe lässt sich eine Störung wählen, die alle Anzeigen zugleich innerhalb der Unsicherheit der intakten Kontrolle belässt. Die Beobachtung kann sogar vor der Rundung gleich ausfallen. Auch exakte zugängliche Ausgangszeiten trennen das Paar nicht. Pauschale Sperren würden die Nutzung einer vorgeschriebenen intakten Serie verhindern.
3. **Serien.** Bei START 23 wird trotz Eins am Eingang eine Null gespeichert, bei 26 im anderen Lauf trotz Null eine Eins. Das erlaubte Verhalten eines einzigen C-Zweigs umfasst beide internen Wirkungen. Die Quittung der gesetzten Schiene ist echt. Zehn von 16 gezielten Varianten gelangen mit falschem Bit durch die gemeinsame Auswertung einschliesslich zusätzlichem Betragsfenster. Jeweils alle 36 000 Ergebnisse stimmen mit der Pflichtkontrolle überein. Vier Varianten werden gesperrt und zwei korrekt freigegeben. Das ist keine Häufigkeitsschätzung. Die unveränderten öffentlichen Serien 6901–6903 bleiben positiv, negativ und positiv. Elektrische Zuordnung und SW16-Wertung sind in diesen Fällen korrekt.
4. **Reichweite.** Die stetigen Gegenfolgen auf dem festen Plateau benötigen mit abnehmender Dauer zunehmend hohe Spitzenströme im defekten Zweig. Die technische Erzeugbarkeit ist offen. Eine allgemeine Lastgarantie für beliebige Folgen ist bei 0,05 ps bedingter Zeitreserve ebenfalls offen. Die Ergebnisse tragen keinen Schluss auf alle Sensoren. SW85, SW95, SW105, SW115 und SW135 bleiben STOP, alle zugehörigen Auslassungen bleiben bestehen. SW125 bleibt PASS für seinen Satz über nachgelagerte Leser. Keine FPGA-, Hardware-, Labor-, Photonen- oder QKD-Freigabe.

| Schritt | Beleg und Ergebnis |
|---|---|
| [SW141](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/f6eeb8b278d57a73a9b4bee1af14c7fedf1d58f8) |
| [SW142](SW142.md) | Infimum null, [unabhängige Gegenrechnung](SW142_Gegenrechnung.md) |
| [SW143](SW143.md) | Simulation und Fenstergrenzen |
| [SW144](SW144.md) | [Gegenprüfung](SW144_Kritik.md) und [Nachweise vor Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/8c529463851842ea052c6e30d26e19d2e0231c37) |
| [SW145](SW145.md) | [STOP für beide Thesen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/2752b2e2dc546ece6d6aed920ff4291c55fe4979) |
| SW146 Messprinzip | NOT_RUN |
| SW147 Toleranzen, Last, gemeinsame Fehler | NOT_RUN |
| SW148 Integration der Vetologik | NOT_RUN |
| SW149 Gegenprüfung und neuer Blindtest | NOT_RUN |
| SW150 Abschluss | HOLD für experimentelle Vorbereitung |

**Nächste Forschungsfrage.** Welche unabhängig kontrollierbaren physikalischen Grenzen könnten bei einem Defekt einen Abstand m > 0 der intakten Pflichtprobe zur Schwelle und eine einheitliche Steigungsgrenze K für die Spannungsdifferenz garantieren? Dann ergäbe sich bedingt eine normierte Mindestfläche m²/K für den gesamten Verlauf. Separat wäre zu zeigen, welcher Anteil vor der Frist gegenüber allen intakten Kontrollen messbar bleibt. Solche zusätzlichen Voraussetzungen sind bisher nicht nachgewiesen.

## Reproduktion

Im Checkout oder nach vollständigem Entpacken unter X6_QED_SW141_SW150 in research/x6_qed/sw141_sw150_v1_0 wechseln. Python 3.12.16 mit Standardbibliothek. Deterministischer Lauf ohne Zufallsauswahl.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[verify.py](verify.py) prüft die Prüfliste, [247 Referenzdateien](reference.json), Einzelstatus und [Versuche](pruefung144.py). Die äussere Prüfliste umfasst das ZIP, die innere alle Studieninhalte ohne das Archiv selbst. Der Volltest rechnet [Grenzen](gegenrechnung142.py), [Fenster](flaeche143.py), [kritische Gegenprobe](kritik144.py), Zeitraster, frühere Kontrollen und [Vollserien](serien144.py) nach. Mit --quick werden Zeitraster, alte Regressionen und Vollserien aus den gebundenen Daten gelesen. Die analytischen Schlüsse stehen in den Texten.
