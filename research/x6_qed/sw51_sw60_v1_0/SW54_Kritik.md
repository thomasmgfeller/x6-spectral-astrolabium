# SW54 · Unabhängiger Versuch einer Fehlfreigabe

[suche.py](suche.py) verwendet nur die Python-Standardbibliothek. Mit `python3 -IBS suche.py | cmp - suche.json` lässt sich das [Ergebnis](suche.json) prüfen. Alle Zeiten im Programm sind ps, alle Spannungen mV.

## Versuchsaufbau

Die Rechnung auf einer Leitung gilt für START und symmetrisch für jeden der vier Datenports. Für A summiere ich die positiven und negativen Sprungantworten der vereinigten Rechtecke. Für einen positiven Sprung ab 0 gilt mit U = 2000000/4022, T = 1000000/4022 und R = 50

    Y(t) = U · [1 − (T exp(−t/T) − R exp(−t/R)) / (T−R)].

Die anderen Zweige verwenden die monotonen Exponentialstücke des Knotens. Ein Tief unter der B-Schwelle unter 500 ps verbindet zwei Hochphasen zu einem Paar. Jede hier erzeugte Komparatorhochphase übersteht die Einschaltqualifikation von 300 ps. Der Softwaretest kontrolliert diese Voraussetzung. Die elektrische Diagnose zählt separat bei 250 mV. Der lokale Prüfer sieht nur die sechs Aufzeichnungen und die Betriebsart.

Ich lasse nacheinander die Bedingungen eines ganzen Zweiges weg. So kann selbst ein beliebig passender Ersatz im ausgelassenen Zweig keine echte Fehlfreigabe vor der Suche verbergen. Weitere Serienregeln wie Bindung und der genaue Abstand zwischen H und W sind bewusst aus diesem notwendigen lokalen Test entfernt. Ein Überlebender müsste erst den vollständigen Prüfer durchlaufen. Die Suche bewertet unter den Überlebenden die Anzahl und Lage der START-Querungen bzw. die geordnete Belegung aller 10-ns-Takte einschliesslich Mehrfachtreffern.

## Befunde

- 2130 START- und 2470 Datenfälle bei fünf Profilen einschliesslich entgegengesetzter Schwellen und Zeitfehler. Enthalten sind Überlappungen, kurze Einbrüche, Ketten bis vier Anregungen, Abstände beidseits der Sperrzeiten und Phasen nahe den Fenster-, Takt- und ID-Grenzen. Von 4600 lokalen Tests überstehen 221 alle geprüften Bedingungen. Ohne A bleiben 297, ohne B 287, ohne H 249, ohne W 237 und ohne je einen Zähler 221. Keine falsche Belegung unter diesen Fällen.
- Startet die Quelle bei 4,000 ns und erneut bei 7,170 bzw. 7,175 ns, speichert B in beiden Fällen 4,2 bis 10,3 ns. Bei 7,170 ns gibt es nur die steigende Querung bei rund 4,174 ns. Bei 7,175 ns gibt es eine zweite bei rund 7,179 ns. Die identische Breite von 6,1 ns sperrt beide. Eine Interpretation als Anzahl von Querungen wäre falsch.
- Bei 4,25 und 7,45 ns melden H und W je 4 ns, beide Zähler je eins. Der alte Alarm bleibt aus. A findet zwei Läufe von sechs und fünf Codes. B misst 6,2 ns. Der stille Ersatz der gesamten A-Aufzeichnung oder des ganzen B-Paares durch das gültige Einzelresultat bei 4,25 ns lässt jeweils eine Sperre übrig. Ersetzt man **beide** Zweige zugleich, stimmen alle lokalen Aufzeichnungen mit dem Einzelimpuls überein. Dieser gemeinsame Ausfall überschreitet den Einzelfehlervertrag. Zwei Auswertungen derselben austauschbaren Quelle wären deshalb keine ausreichende Trennung.

## Kritische Grenze des Nachweises

Die Totzeit von H oder W begrenzt den Abstand erfasster Anstiege. Bei überlappender Ansteuerung kann die erste Hochphase beliebig lang sein. Allein aus diesem Abstand folgt deshalb keine Erholung unter 250 mV. [SW53](SW53.md) schliesst die Lücke mit der unabhängigen Dauergrenze des jeweils intakten A- oder B-Zweigs. Erst zusammen mit der erzwungenen Anzahl und dem Abstand der ungerundeten Zeitpfadauslösungen folgt die Pause von mehr als 3140 ps. Die Suche mit Gleitkommazahlen prüft einzelne Fälle und ersetzt weder diese kontinuierliche Argumentation noch eine elektrische Messung.
