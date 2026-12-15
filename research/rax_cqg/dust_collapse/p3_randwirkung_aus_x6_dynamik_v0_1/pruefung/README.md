# X6 · Randwirkung · 15. Dezember 2026

X6_Randwirkung.html ist der vollständige Bericht für Tablet und Desktop. Die Datei lässt sich offline lesen. Nachweis.md enthält die Herleitung als Text. Der Stand ist eine interne Prüfung an N25 und N26. Die physikalische Identifikation der Metrik bleibt offen.

## Reproduktion

Im entpackten Ordner X6_Randwirkung mit Python 3.12 oder 3.13 ohne Optimierung arbeiten. Der numerische Teil benötigt nur die Standardbibliothek. Die Kurzprüfung kontrolliert die Prüfsummen und erzeugt die neuen vier JSON-Ergebnisse sowie den Quelltext des Moduls Ausgang zum Vergleich neu im Speicher.

```sh
python3 -I -B -S verify.py --data-only
```

Für einen vollständigen Lauf werden Lean 4.24.0 und Mathlib benötigt. Die Projektdatei fixiert den Mathlib-Commit f897ebcf72cd16f89ab4577d0c826cd14afaafc7. Die ersten beiden Befehle richten bei einer frischen Lake-Installation mit Internetzugang die Abhängigkeiten ein. Diese sind aus Platzgründen nicht im Archiv enthalten.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

Bei bereits eingerichtetem lean im PATH und Mathlib im LEAN_PATH genügt der letzte Befehl ohne lake env. Genau so wurde der beiliegende Lauf ausgeführt. Die lokale Mathlib-Kopie enthielt keine Git-Metadaten. Geprüft wurden die Lean-Binärversion samt Commit und die SHA-256 des Mathlib-Abhängigkeitsmanifests. Bei einer Mathlib-Kopie mit Git-Daten prüft das Programm zusätzlich den Commit. Für wenig Arbeitsspeicher --jobs 1 wählen.

--full wiederholt auch den Vorgängerprüfer samt den dort eingeschlossenen Autonomie-Studien 3 bis 5. Ohne --full entfallen diese Vorläufe. --data-only lässt den Lean-Lauf aus. Es werden keine Netzwerkaufrufe in den Prüfprogrammen benötigt. Eine vollständige Prüfung muss mit PASS für das Audit und dem wissenschaftlichen Status P3 HOLD enden.

## Inhalt und Vertrauensgrenze

- X6_Metrik_Pruefpaket.zip ist die unveränderte Eingabe aus #532. Ihre SHA-256 lautet 1ac12a642cf58666b1b904c15a2a3078ae2e0af56dd6b30fb56c802847250b24.
- input_x6.py liest die transitive Ordnung, die Modellfelder und die zwei Referenzwürfel aus den verschachtelten Archiven.
- verklebung.py berechnet 55 Vergleiche von Gesamtwirkung, getrennten Wirkungen und Paarformel. Verklebung.json trennt kreuzende und gleichseitige Beiträge in dieser Reihenfolge.
- ausgang.py erzeugt Ausgang.json und das Modul Ausgang. Die Ableitung der Zeithüllen aus den früheren Modellannahmen bleibt Teil des separaten Volltests.
- randantwort.py berechnet die vier linearen Reduktionen, den Gradienten und vier benachbarte Lösungen in Randantwort.json. Intervalle stehen als untere und obere Dezimalgrenze. Die Reihenfolgen stehen in ports und internal. Die Hauptminoren sind als unterer Zähler, oberer Zähler und gemeinsamer Nenner kodiert.
- einfuegen.py untersucht genau ein neues Ereignis bei festen Altdaten. Einfuegung.json enthält Schranken, Ausschlusszahlen und konkrete Erweiterungen. Die vorab gefundenen Testschwellen werden im Prüflauf verifiziert.
- X6Rand.lean importiert sieben Module. Audit.lean fragt die Abhängigkeiten aller 65 Sätze ab. Der Prüfer kompiliert aus den Quellen in einem leeren temporären Verzeichnis mit Warnungen als Fehler. Zulässig sind propext, Classical.choice und Quot.sound. Die geometrischen und physikalischen Annahmen sind in den Sätzen und im Bericht ausgewiesen.
- Axiome.txt und Prueflauf.txt dokumentieren den Referenzlauf. SHA256SUMS umfasst alle Nutzdateien ausser der Prüfsummenliste selbst. Die Prüfsummen prüfen Dateiintegrität und sind keine digitale Signatur.

Lizenz und Herkunft siehe LICENSE und NOTICE.
