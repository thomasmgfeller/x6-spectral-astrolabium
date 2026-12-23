# X6-SCALE I1.15 · Gewichte bei 16 und 19 ohne Nachkalibrierung

**23. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Die in [I1.14](../x6_scale_i1_gewicht_21_v1_0/README.md) benötigten Gewichte $w_{16}$ und $w_{19}$ lassen sich bei vollständig übermittelter Präparation und fester [Paarregel aus I1.6](../x6_scale_i1_wachstumsregel_v1_0/README.md) berechnen. Der neue [Rechner](pruefung/auswahl.py) löst das globale Gleichungssystem ohne tabellierte Zielgewichte und ohne spätere Messungen. Die Felder der strikten Vergangenheit allein reichen im Allgemeinen nicht aus.

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/) · [Interaktiver Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/X6_SCALE_I1_15.html) · [Forschungsbericht](X6_SCALE_I1_15.pdf) · [Prüfpaket](X6_SCALE_I1_15_Pruefpaket.zip) · [Herleitungen und Quelltexte](pruefung/README.md)

## Eingaben und Modellannahmen

- An 0 können die Präparation $D$ und der Quellenanteil $a$ festgelegt werden. Die Rechnung benötigt ausserdem die drei Sollreaktionen $j_0,j_1,j_2$, das Signal $s$ bei 2 und den dort bekannten Stellwert $W$. Die normierte Bilanz setzt $W=2049$. Die beiden zusätzlichen Einstellungen im Browser dienen der Sensitivitätsprüfung.
- Das Signal wählt die ursprüngliche Anschlussregel. Für $s=-1$ haben beide Enden in N25 nur 23 als direkten Elternknoten. Für $s=+1$ haben beide Enden in N26 die Eltern 11, 13, 23 und 24. Wegen identischer Anschlüsse genügt bei gleichen Endgewichten die mittlere Enduhr.
- Der Rechner kennt den vorgeschriebenen Stamm, die Kopplungen und die gewählten Wurzeläste. Die Uhren bei 3, 17, 20 und 22 werden nicht als Messwerte eingelesen. Die physikalische Herleitung der Regel, die Übertragung der Eingaben und eine unabhängige Replikation bleiben offen.

## Berechnung und Eindeutigkeit

Die [Elimination](pruefung/Auswahl.md) verwendet die Uhr bei 3 als Hilfsvariable. Bei festem $Z$ folgen zuerst die abhängigen Uhren und dann die Gewichte aus 20 linearen Gleichungen in N25 oder 21 in N26. Der Rest der Reaktionsgleichung bei 7 muss verschwinden.

$$
Z=2^{21}(t_3-19/6), \qquad R_7(Z)=0.
$$

Der [Intervallbeweis](pruefung/Monotonie.md) umfasst die Modi L, B und U mit beiden Stämmen. In 66 Teilintervallen über $[-32,34]$ gilt $13\,000<R'_7(Z)<27\,500$. Genau eine Nullstelle liegt im untersuchten Intervall, und zwar zwischen $-5$ und $-2$. Die Zulässigkeit über die gesamten Bereiche stützt sich zusätzlich auf den im Archiv erneut geprüften Existenznachweis aus I1.6.

Der Browser startet bei $Z_0=0$ und verwendet $Z_{k+1}=Z_k-R_7(Z_k)/20\,000$. In exakter Arithmetik schrumpft der Fehler pro Schritt auf höchstens drei Achtel. Die Python-Prüfung nutzt ein Sekantenverfahren und zertifiziert 216 Lösungen separat mit rationalen Intervallen im ursprünglichen System. Nach der Aufteilung auf zwei gleich schwere Enden liegen die Restbeträge der 7 344 geprüften Gleichungen unter 9,06 · 10⁻⁸⁹.

## Zwei Grenzen der lokalen Bestimmung

**Vollständige Präparation bei fehlenden Gleichungen.** Lässt man bei fester Präparation die Reaktionen bei 6 und 7 frei, können sich beide Gewichte in der Umgebung jeder Referenzlösung unabhängig ändern. Fehlt nur eine der beiden Bedingungen, ändern sich beide Gewichte entlang einer Kurve. Der [Beweis zum Teilsystem](pruefung/Zweifrei.md) und 24 Teständerungen zeigen, welche zusätzlichen Bedingungen das globale Modell einbringt.

**Vollständige Gleichungen bei fehlenden Angaben.** Die [Gegenbeispiele](pruefung/Informationsgrenze.md) halten den Zweig, die Paarregel und $W=2049$ fest. Sie vergleichen jeweils stationäre Lösungen, bei denen die Angaben $D,a$ nicht separat übermittelt werden.

- Bei 16 umfasst die strikte Vergangenheit die Ereignisse 0, 1, 2 und 15. Bei $D=1941$ bleiben dort alle Felder und Reaktionsvorgaben für die beiden Extremwerte von $a$ gleich. Der Abstand der Gewichte bei 16 übersteigt in allen sechs Familien 3,888 · 10⁻⁸.
- Bei 19 kommt 16 hinzu. In L und B bestimmt die Sollreaktion bei 2 für bekanntes $s$ den Parameter $D$. Mit bekanntem $W$ und exaktem $w_{16}$ ist dann auch $a$ bestimmt. In U lassen sich $D$ und $a$ bei exakt gleichem $w_{16}$ gemeinsam ändern. Der Abstand der Gewichte bei 19 übersteigt 3,0323554 · 10⁻¹⁰ in N25 und 3,0499821 · 10⁻¹⁰ in N26.

## Reproduktion

Das [Prüfpaket](X6_SCALE_I1_15_Pruefpaket.zip) entpacken und im Ordner **X6_SCALE_I1_15** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Standardbibliothek genügt. Das Programm kontrolliert 366 SHA-256-Werte und vergleicht die Ergebnisse einschliesslich der Vorstufen mit den beiden Protokollen. Der optionale Aufruf **python3 -IBS ansicht_test.py** vergleicht die 216 Rechnungen der Browseransicht mit Python und benötigt zusätzlich Node.js.

| Datei | SHA-256 |
|---|---|
| [X6_SCALE_I1_15.html](X6_SCALE_I1_15.html) | `4ccc365dec0c197bf26bd52ad17decfdf6039e112331304b4e5115b0da9440c0` |
| [X6_SCALE_I1_15.pdf](X6_SCALE_I1_15.pdf) | `3143b3d253361709e7ffb53f7cf971054a621c1ac4678f085d6ace6345fecb9f` |
| [X6_SCALE_I1_15_Pruefpaket.zip](X6_SCALE_I1_15_Pruefpaket.zip) | `2199295cda870837194973d749dbc68da5dadc1c6ec5ec8407d8e96698edf6c3` |

[Prüfprotokoll](pruefung/Lauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
