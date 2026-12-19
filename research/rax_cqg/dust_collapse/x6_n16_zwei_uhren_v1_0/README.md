# X6-N16 · Schritt 2 · Was zwei Uhren gemeinsam messen

**19. Dezember 2026 · Version 1.0 · Quantenmetrologie · Modellrechnung**

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_n16_zwei_uhren_v1_0/X6_N16_Zwei_Uhren.html) · [Reproduktionspaket](X6_N16_Zwei_Uhren_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Quellcode und Rechendaten](pruefung/)

## Welche Uhr reagiert stärker?

Zwei Dichteprofile erzeugen bei starren Zieluhren denselben Phasenwert an Uhr 6. Wenn die Uhren 12 bis 15 nachgeben, hängt der Kontrast davon ab, wie sie auf die Pulse reagieren. Die Gleichgewichtsregel bestimmt alle vier Werte gemeinsam. Die Vorwärtsregel setzt die Werte nacheinander anhand der schon verfügbaren Eingänge fest.

Die Tabelle zeigt den Betrag des Phasenkontrasts an Uhr 6 relativ zu Uhr 4. Sie verwendet die unverschobenen Sollwerte und die Pulsstärke h = ⅛.

| Steifigkeit κ | Gleichgewicht | Vorwärts |
| ---: | ---: | ---: |
| 0,25 | 135,70 % | 88,51 % |
| 0,5 | 76,19 % | 60,17 % |
| 1 | 43,16 % | 36,66 % |
| 10 | 5,13 % | 4,56 % |

Für jedes endliche κ ≥ ¼ bleibt der Kontrast bei beiden Regeln von null verschieden. Nur im Gleichgewichtsmodell wechselt die Rangfolge, bei κ ≈ 0,35725943. Eine Verschiebung des Sollwerts von Uhr 13 kann den lokalen Phasenkontrast aufheben, während der gemischte Phasenterm erhalten bleibt.

## Was der Quantentest voraussetzt

Bei κ = 1 und Profil + ergibt die ideale kohärente Gleichgewichtsrechnung für den Verschränkungszeugen W ≈ 1,00020332. Der Wert setzt eine kohärente Übertragung der vier Zweigphasen auf zwei Qubits voraus. Im reinen HV/VH-Unterraum des geplanten Sagnac-Versuchs wirkt der gemischte Phasenterm bei der untersuchten Basiswahl nur als globale Phase. Die physikalische Kopplung und ein experimenteller Nachweis stehen aus. Die Studie ändert den Status von P3 und der Laborabnahme nicht.

## Nachrechnen

Das ZIP vollständig entpacken oder im Ordner [pruefung](pruefung/) arbeiten. Getestet mit Python 3.12.16, NumPy 2.3.5 und SymPy 1.14.0. Der Lauf ist deterministisch und benötigt mit den installierten Abhängigkeiten keinen Netzzugang.

~~~sh
python3 -B verify.py
~~~

Die Prüfung vergleicht die SHA-256-Werte, wiederholt die N16-Ausgangsrechnung und erzeugt die rationalen Zertifikate neu. Eine zweite Implementierung berechnet 25 Konfigurationen mit je zwei Profilen und sechs Rauschwerten pro Zustand. Alle 300 Fälle bestanden die internen Prüfungen. Die grösste beobachtete absolute Abweichung der verglichenen Phasenkoeffizienten betrug rund 1,48 × 10⁻¹⁵ rad.

[Anleitung](pruefung/README.md) · [Zertifikat](pruefung/zertifikat.json) · [Modellwerte](pruefung/messwerte_modell.csv) · [N15-Ausgangsregel](../n15_dichte12_eingangsuhren_v0_1/versuch.py) · [Quellenstand 586219c](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/586219ce192a741f95f075d736c3399cda0beeba)
