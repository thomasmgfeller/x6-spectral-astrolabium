# X6-SCALE N299–N338 · Reproduktion

Im entpackten Ordner X6_SCALE_N299_N338 mit Python ab 3.10, Standardbibliothek, ohne Netz ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht Dateiinventar, SHA-256, sechs Programmausgaben, die Zahlen der unabhängigen Implementierungen und die Schrittliste. Für eine identische ZIP-Datei aus dem übergeordneten Ordner in ein leeres Zielverzeichnis schreiben. Der folgende Befehl erzeugt die Datei im aktuellen Verzeichnis und überschreibt eine gleichnamige Datei.

    python3 -IBS X6_SCALE_N299_N338/pack.py

[Entscheidung und Grenzen](Entscheidung.md) · [Symmetrie](sym/Herleitung.md) · [Auswahl](wahl/Herleitung.md) · [Takt](takt/Herleitung.md) · [Integration](netz/Herleitung.md)

Die vier Plan.md wurden intern vor der jeweiligen Auswertung angelegt und um ausgewiesene explorative Teile ergänzt. Keine externe Präregistrierung. Drei getrennte Arbeiten betreffen die Symmetrie mit direkter Zählung, die stochastische Regel mit dynamischer Programmierung und die Taktstaffel. Die Integration rechnet die Schnittgrenze neu und übernimmt die Präparation sowie die Intervallarithmetik wie die Taktstaffel aus derselben Quelle. Das ist interne Evidenz.

[Vorserie N259–298](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung). Vorserie.txt ist das archivierte neue Protokoll von python3 -IBS verify.py dort. SHA-256 der dortigen SHA256SUMS ist 072e5b01942a979f99695e6b529ed0c67d9460273c93291e009ceb8a826d9d88. kern.py entspricht bytegenau grad/kern.py aus dieser Fassung. Der historische Modultext bezieht sich auf die Vorprüfung. Die aktuelle Serie importiert die Klassen und Gleichungen. Siehe LICENSE und NOTICE.
