# X6 · Einladung zur unabhängigen Nachrechnung von «Klein»

[CST-DUST · Aufruf #259](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/259) · [Mathematische Herleitung](MATHEMATICS.md) · [Originalanleitung von November](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c21600d6f594dacd3a5e053fec39651ef408b33c/research/rax_cqg/dust_collapse/community_n5_v0_1/README.md)

[**In Google Colab öffnen**](https://colab.research.google.com/github/thomasmgfeller/x6-spectral-astrolabium/blob/main/research/rax_cqg/dust_collapse/community_n5_v0_1/X6_N5_Klein_Replikation.ipynb) · [Quelltext des Notebooks](X6_N5_Klein_Replikation.ipynb)

## Was wird überprüft?

Eine vollständige, zusammenhängende Rechnung bei h = μ = ¼. Alle 357 natürlich beschrifteten Ordnungen werden an 241’920 Quadraturpunkten ausgewertet. Die vier gespeicherten Abschnitte gehören zu einem lokalen Ergebniskandidaten. Gesucht wird eine von der Erstberechnung unabhängige Person, die sämtliche vier Abschnitte selbst nachrechnet. Das Notebook prüft die Konfiguration h1d4_mu1d4. Sein Vergleichswert für vier Elemente stammt aus der früheren Studie. Die übrigen drei Konfigurationen bleiben ausserhalb dieser Nachrechnung.

**Prüfstand am 12. Dezember 2026.** In der eigenen Gegenrechnung auf einer kostenlosen Colab-CPU mit Python 3.13.18 stimmten alle vier Abschnitte und die gesamte Sammlung.json exakt mit dem lokalen Lauf überein. Die vier Nachrechnungen mit Zusammenführung dauerten 92,924 Sekunden, einschliesslich Eingangskontrolle und Zeitstichprobe insgesamt 130,219 Sekunden. Diese Zeiten gelten für einen Lauf. Die Bestätigung durch eine unabhängige Person steht aus.

## Auf einem Tablet teilnehmen

1. Im [öffentlichen Aufruf](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/259) die unabhängige Prüfrolle vorab abstimmen. Beiträge sind freiwillig. Für Thomas Gfeller und das Projekt gilt CHF 0. Nur eigene oder bewilligte unentgeltliche Rechenzeit verwenden. Es werden keine Auslagen erstattet.
2. Das Notebook über den Link öffnen oder die IPYNB-Datei in Colab hochladen. Die Prüfsummen unten mit den Originalen vergleichen. Den Quelltext einschliesslich des [geprüften Archivs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c21600d6f594dacd3a5e053fec39651ef408b33c/research/rax_cqg/dust_collapse/community_n5_v0_1) vor der Ausführung ansehen. Die Datenzelle enthält dieses ZIP und die vier Originaldateien, komprimiert mit zlib und als Base64 gespeichert.
3. Eine frische, kostenlose CPU-Sitzung ohne Beschleuniger verwenden. Bei kostenpflichtigen Ressourcen abbrechen. Colab kann eine Anmeldung verlangen. Kein Zugriff auf unser Google-Konto oder private Dateien ist nötig. Das Notebook bindet kein Drive ein, installiert keine Pakete und lädt keine Daten nach. Es arbeitet interaktiv auf einer Maschine. Die Verwendung mehrerer Konten zur Umgehung von Limits und verteilte Rechenaufträge sind ausdrücklich ausgeschlossen. Es gelten die [Colab-Nutzungsgrenzen](https://research.google.com/colaboratory/faq.html).
4. **Laufzeit → Alle ausführen** wählen und in der Sitzung bleiben. Ein Kontrolllauf validiert den Plan, dann folgen eine Stichprobe und die vier vollständigen Nachrechnungen. Nach dem Lauf das ZIP aus der letzten Zelle herunterladen. Alternativ im linken Dateibereich die Datei `X6_N5_Klein_Nachrechnung.zip` herunterladen, bevor die Sitzung endet.
5. ZIP und angezeigten SHA-256-Wert prüfen. Das ZIP enthält Laufzeiten, CPU-Modell, Compiler, Betriebssystem, Architektur und Python-Version. Es enthält keine Zugangsdaten. Nur die geprüfte Rückgabe in #259 anhängen, keinen privaten Drive-Link. Bei einem Abbruch den letzten abgeschlossenen Schritt und die bereinigte Fehlermeldung melden. Keine fremden Ergebnisse als eigene verwenden.

## Vergleichswerte und Zuordnung

Die Ergebnisdateien sind im Notebook enthalten. Ihre ursprünglichen Prüfsummen machen jeden Nachweis zuordenbar.

| Abschnitt | Indexbereich, Ende ausgenommen | SHA-256 des Originals |
|---|---|---|
| 0 | 0 bis 65’536 | `cb69c4647c2a29bab21abd286d53b328ae5d7c431f7df8b53a2cae463832f0d6` |
| 1 | 65’536 bis 131’072 | `392e51ea583a345e461ac5c8512cdb4d1d4133141e2b8202e4330aa2442e6301` |
| 2 | 131’072 bis 196’608 | `83dcb1800ee1702f9f6d415b4b3175cfb547234877ce733677a93de7cafbd401` |
| 3 | 196’608 bis 241’920 | `906a401e5c1c0827e5fa96e34e75e9b7fd9ac195cc59fb82ddf7e35c40ae3ec3` |

- Notebook ohne Ausgaben · `dbe2fa56046f4de648807bb2180b007ece2a95168d74029fe2a966feb5a91eaa`
- Quellarchiv aus #259 · `b281e6a612031a16fa1529681bbeab1540b67da132094c6da357d48cad163e10`
- Neu zu erzeugende Sammlung.json · `6ba3b26a384eeefdc1afe459deed14d53f47e7021769fba917e8324c3c24cc09`

Das ZIP jeder Rückgabe hat wegen der Laufzeit und Umgebungsdaten eine eigene Prüfsumme. Der Vergleich betrifft die Eingabeprüfsummen und die exakten ganzzahligen Grenzen sowie die komplette Sammlung.json. Ein unverändertes PASS allein ist kein Beleg für Unabhängigkeit. Für die externe Prüfung werden die Prüfperson, der Bezug zur Erstberechnung, der Rückgabelink und die Nachweise je Block separat im Aufruf festgehalten. Der Kandidat bleibt bis zur externen Nachrechnung und Prüfung der Folgerungen vorläufig. P3 bleibt auf HOLD.

## Suggested independent verification

Please coordinate in [issue #259](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/259) before volunteering. Use a free CPU runtime you are authorised to use at no cost to the project. Review the code and source digest, then choose **Runtime → Run all**. Download the ZIP from the last cell or the session file panel. Check the environment information before sharing. Return your own ZIP and SHA-256 in the issue, or report a mismatch. The four original sections are verified together on one machine. No independent status is inferred from running the notebook.
