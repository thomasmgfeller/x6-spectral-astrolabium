# Vom stationären Kontrast zur zeitlichen Anzeige

## N849 · Frage und Vorgeschichte

Der [Prüfplan](Pruefplan.md) hält Anfangswerte, Auslesefenster und Fehlerschranke fest. In [N813](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n809_n818_v1_0/pruefung/N813.md) reagierten einzelne X auf eine gemeinsame Verschiebung identisch. [N823](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/N823.md) und [N833](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n829_n838_v1_0/pruefung/N833.md) schliessen die untersuchten stationären Zweikontaktlösungen als Leser aus. [N843](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/N843.md) trennte bei drei Kontakten 280 stationäre Antworten. Für 16 weitere Ja-Eingaben fehlte eine Lösung. In [N847](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/Dynamik.md) hing bereits die extern eingestellte Anfangsuhr vom Profil ab.

Diesmal starten alle neun X bei T, Z bei T+1/2, alle Geschwindigkeiten bei null. Die Rechnung setzt die bereits bestehende 208er-Ordnung voraus. Die Kontakte werden extern bereitgestellt. Der Leser sieht nur die Änderung seiner eigenen Anzeige. Die frühere Sperre gegen eine überall erfolgreiche deterministische Einzelwahl gilt weiter.

## N850 bis N853 · Was ist nachgewiesen?

[Algebra](Algebra.md) leitet die einheitliche Gewichtsvariation und das vollständige Bewegungsgesetz einschliesslich Stützen her. [Zehn Schritte](Einschluss.md) und [Gegenrechnung](Kontrolle.md) schliessen die Lösungen für jede Zeit ein. Die [Fachprüfung](Fachpruefung.md) zählt die Eingaben unabhängig und begründet den Vorzeichenabstand mit gröberen Schranken. Erst nach dem [gesonderten Beschluss](N853.md) folgen die nachstehenden Zusatzprüfungen.

## N854 · Leser mit einem Zahlenwert

Die Funktion read in [lesen.py](lesen.py) empfängt nur d = tZ(λ) − tZ(0). Sie liefert bei d < 0 Nein, bei d > 0 Ja und bei null keine Entscheidung. Der Zielwert B = 1 bedeutet mindestens einen gemeinsamen unmittelbaren Elternort aller drei gewählten X. Er ist Prüfdatum und fehlt im Leser. Der Test verwendet die äusseren Enden der eingeschlossenen Wertebereiche mit beiden Fehlerextremen. Wegen der Monotonie des Vorzeichens genügt dies für die gesamten Intervalle. Alle 232 Nein- und 64 Ja-Fälle sind korrekt. Ohne Eingabegarantie oder ausserhalb des Fensters eignet sich das Vorzeichen allein nicht zum Validieren einer Messung.

## N855 · Was geschieht bei Abweichungen?

Die primäre Garantie umfasst ±0,0005 **für die Differenz insgesamt**. Bei zwei unabhängig fehlerhaften Anzeigen genügen je ±0,00025. Der ergänzende Stresstest nach N853 lässt gleichzeitig die folgenden voneinander unabhängigen Abweichungen zu.

* Auslesen zwischen 0,0045 und 0,0105, bezogen auf denselben Start.
* An jeder der zehn freien Uhren Anfangsfehler bis 0,0001 und Geschwindigkeitsfehler bis 0,001. Die Stämme bleiben wie vorgegeben.
* Zusätzlich gewichtseitig an jedem X und Z ein additiver Fehler bis 0,0001 in w, als vorgegebene stetige Funktion der Hilfszeit. Das ist eine gesonderte Störung der Kraftgleichung. In der exakten algebraischen Variation sind unabhängige Gewichtsfehler keine freien Anfangsdaten. Ein reiner Ablesefehler von w beeinflusst den Leser überhaupt nicht.

Der Rechner prüft auf dem vollständigen rationalen Quader der Gegenrechnung die geänderten Gewichte und Kräfte einschliesslich aller Rückwirkungen. Je Koordinate mit Radius r und Beschleunigungsbetrag höchstens B prüft er 0,0001 + 0,001·0,0105 + B·0,0105²/2 < r. Dasselbe Austrittsargument trägt daher auch ohne Gleichheit der Kontaktuhren. Der Anfangsfehler verschwindet bei Subtraktion der tatsächlichen Startanzeige als direkter Summand, bleibt jedoch in der Kraftbox enthalten. Der Term der Anfangsgeschwindigkeit wird in d eingeschlossen. Für jede der 16 Belegungen genügt ein Repräsentant, weil alle X dieselben unabhängigen Fehlerschranken haben. Eine andere Paarung verknüpft die gleichen lokalen Spalten und die Zweiglasten hängen in der Intervallrechnung nur von den Belegungszahlen ab.

| Gemeinsame Eltern | d vor Ablesefehler, nach aussen gerundet |
|---:|---|
| 0 | [−0,0077729229 / −0,0012155970] |
| 1 | [+0,0011135035 / +0,0066797669] |
| 2 | [+0,0021760712 / +0,0126086398] |

Damit bleibt auch nach dem gesamten Ablesefehler ein Abstand von mindestens 0,0006135035 zur Null. [Daten](lesen.json) in Einheiten 10⁻¹⁰. Das ist eine hinreichende Schranke. Es gibt keine Aussage zu beliebigen Fehlern der Stämme, zeitlich driftender Kalibrierung oder einem realen Rauschprozess.

## N856 bis N858 · Reichweite

[Bilanz und Weitergabe](Bilanz.md) untersuchen einen einzelnen zusätzlichen Ort und die Grenzen der Energieaussage. Die beiden Ja-Profile können nicht allein über das Vorzeichen unterschieden werden. Die 16 stationären Ausfälle liefern hier ein frühes Signal. Ein späteres Gleichgewicht, ein periodischer Takt oder ein beliebiger Paarvergleich folgen daraus nicht.

Für einen Skalentest wären verschiedene Grössen mit derselben lokal herstellbaren Auswahlregel, derselben Kalibrierung, einem begründeten Zeitgeber, einer physischen Speicherung der Startanzeige und einem kontrollierten Übertragungskanal zu vergleichen. Jede Erweiterung erfordert eine neue Prüfung der veränderten Schichten, Rückwirkungen und Ressourcen. Umbenennungen sind keine Skalenänderung. Das Hilfsmodell setzt die Ordnung und eine Bewegungsgleichung voraus. [CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) lässt den physikalischen Modellschluss offen. Variante II, Λ = 0 vorgegeben. Alle Sperren und P3 HOLD bleiben bestehen.
