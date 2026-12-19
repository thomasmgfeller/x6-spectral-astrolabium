# X6 · N16 · Zwei Uhren in einem Quantenversuch

Stand 19. Dezember 2026. Theoretische Modellrechnung, keine Labordaten. Alle Dateien ausser den verlinkten Quellen sind offline nutzbar. Den Forschungsbericht direkt im Browser öffnen. Die Regler berechnen die Werte aus rationalen Polynomkoeffizienten, die auch im Zertifikat stehen.

## Reproduktion

Mit Python 3.12.16, NumPy 2.3.5 und SymPy 1.14.0 geprüft. In einer Umgebung mit den beiden Bibliotheken genügt im entpackten Ordner der Aufruf

```sh
python verify.py
```

Falls Bibliotheken fehlen, enthält requirements.txt die verwendeten Versionen. Der Test selbst benötigt weder Netzzugriff noch Geräte oder Zugangsdaten. Kein Python-Optimierungsmodus, da die Prüfungen assert verwenden. Die Prüfsummen vergleichen die Dateien mit dem beigelegten Verzeichnis. Sie bestätigen keine externe Urheberschaft.

## Was die Dateien prüfen

- ausgangstest.py übernimmt den eingebetteten Test aus X6_N16_Phasenkodierung.html vom 15.12.2026. Dieser [Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6d4889119de37d646fbb4d560ff63ddfe2a27b5e/research/rax_cqg/dust_collapse/n15_dichte12_eingangsuhren_v0_1/versuch.py) liefert die N15-Wirkungsregel. Die frühere N16-Notiz legte die Kette und die beiden Profile fest.
- modell.py erzeugt die 16 Zielterme, die stationäre und die lokale Lösung, die Kontrollauslese und die Verschiebung des Sollwerts an Uhr 13. S bezeichnet das gemeinsame stationäre Modell, F die lokale Vorwärtsrechnung. C verwendet die Vorwärtslösung, liest aber die globale lineare Vorlast von S aus. C ist eine Rechenkontrolle und kein drittes Wirkungsgesetz.
- beweis.py erstellt zertifikat.json im Arbeitsspeicher neu. Die Zahlen stehen als vollständig gekürzte Brüche in Zeichenketten. Die Koeffizienten sind nach steigender Potenz von t = κ − 1/4 geordnet. Die Schlüssel u4 und u6 liefern Δφ/(2Dh), Gplus und Gminus liefern γ/(Dh²). d_ steht für die Ableitung nach κ. R ist u6/u4 bei δ = 0. In branches_s stehen die vier Werte der ergänzten Wirkung geteilt durch D, vor Abzug globaler Phasen. Die Zahlenpaare sind die Vorzeichen der Pulse an 4 und 6. Die Driftgrössen sind Ableitungen nach der Sollwertverschiebung. Bei slope4 stehen Zähler und Nenner als geordnetes Paar. Das Vorzeichenargument über alle κ gilt für den angegebenen Bereich, das Driftargument hat eigene Grenzen.
- messung.py verwendet eine zweite Formulierung mit numerischer Auswertung der Wirkung, zentralen Differenzen für die quadratische Form und einer direkten lokalen Rekursion. Sie bildet die vier Amplituden, beide Teilspuren, eine separierbare Referenz und alle Eigenwerte der partiellen Transposition. Die Auswertung verwendet keine symbolischen Lösungen als Eingangsdaten. Erst danach folgt der Vergleich mit dem Zertifikat. Beide Implementierungen beruhen auf denselben Modellannahmen.
- messwerte_modell.csv enthält 25 berechnete Fälle bei δ = 0. phase4, phase6 und gamma stehen in rad, P4 und P6 sind Wahrscheinlichkeiten bei gleichen Vorchancen und idealer Kohärenz. W ist die Summe der drei Korrelationen nach lokaler Phasenkompensation für das jeweils fest präparierte Profil. Vcrit gilt nur für identische unabhängige lokale Dephasierung. In der starren Referenz sind γ und Δφ₆ exakt null. Nach numerischer Prüfung sind die entsprechenden Tabelleneinträge auf die exakten Grenzwerte gesetzt.
- verify.py vergleicht die exakten Zertifikate vollständig. Für die 25 numerischen Zeilen gelten absolute Toleranzen 10⁻¹², für R wegen der kleinen Nenner 10⁻⁹. Die Dateien werden beim Prüfen nicht überschrieben.
- Die Quellverweise, Modellgleichungen und Grenzen sind im enthaltenen HTML-Bericht aufgeführt. Die dortigen Diagramme sind Auswertungen, keine Messdaten. Es handelt sich um keine externe Replikation oder formale Lean-Prüfung.

## Grenzen der Interpretation

Es werden vier feste Dichten mit zwei Präparationen und vier bewegliche Uhren verwendet. Die Präparation wird bei der Pulswahl nicht neu bestimmt. Die Nachgiebigkeit und die Umsetzung der Wirkung in eine kohärente Phase sind Zusatzannahmen. Die Kette ist keine aus allen Staubgleichungen abgeleitete Historie. Die F-Regel ist lokal vorwärts konstruiert. Eine kohärente Implementierung der Zweige und die Rückkehr verbleibender Freiheitsgrade in denselben Zustand sind im Labor ungeprüft. Das Paket enthält weder ein Verschlüsselungsverfahren noch einen Nachweis für einen Quantenkanal im Gerät.
