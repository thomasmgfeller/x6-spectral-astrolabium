# Publikationsnotiz: gemischte mathematische Randkarte

Stand: 9. Dezember 2026, Europe/Zurich. Veröffentlichung und Zusammenführung
auf `main` sind vom Projekteigentümer ausdrücklich beauftragt.

## 1. Veröffentlichter Gegenstand

Die [Studie der gemischten Randkarten](../native_gemischte_randkarte_v0_1/README.md)
führt den symbolischen Anschlussvertrag des Quellenstands
`f330e163ec69ea144f2d42253ccb54fbdcf57520` ([PR #467](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/467)) aus.
Sie enthält die tatsächlichen Systeme mit 32 beziehungsweise 34 Gleichungen
und Unbekannten für N25/N26, die vollständigen Jacobi-Blöcke, eine getrennte
Fraction-Gegenrechnung und einen eigenen Theorieaudit.

Die gesamten 197 versiegelten Studiendateien bleiben bei dieser Veröffentlichung
bytegleich, darunter 164 unveränderte Quelldateien. Das Original-ZIP und der
tatsächliche Auslieferungsnachweis werden ebenfalls ohne Inhaltsänderung
übernommen. Beide Forschungsübersichten werden aktualisiert; die aktuellen
Quelleninventare werden um diese Publikation fortgeschrieben. Historische
Studien, ihre Verträge, Belege und Inventarverläufe bleiben erhalten.

## 2. Ergebnis und begrenzte Reichweite

Die Haupt- und unabhängige Rechnung stimmen in allen **7.406 Polynomzellen
von 30 Matrixregistern** exakt überein, einschliesslich 1.666 nichtverschwindender
Zellen und 5.535 rationaler Koeffiziententerme. Alle 2.180 Jacobi-Einträge
nach den Unbekannten und 1.188 Ableitungen nach den 18 Kartenargumenten
sind tatsächlich aufgebaut. Die Hauptrechnung gleicht 4.420 vollständige
Hesse-Einträge mit den bisherigen Quellen ab; die getrennte Theorieprüfung
bestätigt 22 nichtkommutative Blockidentitäten.

Die ursprüngliche Residuenordnung `J=L H_zz` und der Faktor `p_I=Q_e/38`
bleiben erhalten. Der direkte Block `H_el` ist exakt null. Die stationäre
Schur-Antwort B ist dennoch durch die vorhandenen Zertifikate regulär.
Die exakte Faktorisierung `det(G_u)=det(J) det(B)` liefert an allen 32
benannten stationären Archivfällen eine formale lokale gemischte Karte:
Vier frühe mathematische Uhrkovektoren ersetzen lokal vier späte Uhrvorgaben.
Die Ableitungen `l_pbar=B^(-1)`, `z_pbar=-J^(-1) F_l B^(-1)` und
`l_e=-B^(-1) R_II` sind in der richtigen Reihenfolge geprüft.

Die Karte behält **18 Argumente**: acht frühe Koordinaten, vier frühe
Uhrkovektoren, vier späte Gewichte und zwei Terminaldaten. Die frühen
Gewichtskovektoren sind abhängige Polynome der frühen Uhren. Die sechs
späten beziehungsweise terminalen Argumente bleiben im jetzigen Vertrag
als Eingaben vorgegeben. Ihre tatsächliche Unentbehrlichkeit oder unabhängige
Wirkung wird nicht als Ergebnis dieses Schritts behauptet.

Die Aussagen betreffen das unveränderte stationäre `archived_pairs`-Modell.
Es gibt keine neuen Nullstellen, Parameterpunkte, Antwortintervalle,
Bildschnitte oder numerischen Skalen. Keine einelementige Parameterdomäne
wird erweitert. Getrennte lokale Karten belegen weder eine globale Umkehrung
noch gemeinsame N25-/N26-Kovektorbildgebiete oder eine gemeinsame vollständige
physikalische Anfangspräparation. Die diskreten N26/light-Vorzeichen werden
nicht zu einer Zwischengewichtssingularität auf einem unbewiesenen Zweig
interpoliert. Das algebraische System begründet kein neues Variationsprinzip.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben **NOT_PROVED**.

## 3. Tatsächliche Replays und interne Prüfreferenz

Die [interne Validierung](../native_gemischte_randkarte_v0_1/Validierung.json)
ist ausdrücklich eine **deterministische erwartete Prüfreferenz**.
Das Erzeugen dieser Referenz ist kein wissenschaftlicher Vollreplay.
Der separat veröffentlichte
[Auslieferungsnachweis](CST_DUST_Gemischte_Randkarte_Validierung.json)
enthält dagegen die tatsächlich beobachteten Läufe einschliesslich ihrer
Zeitstempel, vollständigen äusseren Stufenlogs und des unabhängigen Abschlussaudits.

| Tatsächlicher Lauf | Start in Europe/Zurich | Ende in Europe/Zurich | Dauer | Ergebnis |
| --- | --- | --- | ---: | --- |
| Versiegeltes Original | 09.12.2026 08:49:26.278785 | 09.12.2026 08:51:31.915223 | 125.636424 s | 8/8 Stufen PASS, Exit 0 |
| Frisch entpacktes Original-ZIP | 09.12.2026 08:49:26.261671 | 09.12.2026 08:51:32.106389 | 125.844705 s | 8/8 Stufen PASS, Exit 0 |

Beide Läufe prüfen die vollständige neue Studie und die unveränderten
Vorstudien. Beide beobachteten Schlussresultate und Stufenlogs sind identisch.
In beiden Fällen bleiben alle 197 Dateiinhalte, die Dateimenge und die
Änderungszeiten unverändert. Alle 196 Manifesteinträge und 195 Artefakthashes
der internen Referenz sind geprüft. Der unabhängige Paketaufbau erzeugt
ein bytegleiches ZIP. Alle zwölf lokalen HTML-Verweisziele und 17 neuen
Markdown-Verweisvorkommen sind vorhanden. Visuelle Browserprüfung: **NOT_RUN**.

Der im tatsächlichen Nachweis angegebene Studiencommit
`5e3f4626c3bbb92e657256aaed507ccd470c5bf0` bezeichnet den lokalen geprüften
Forschungsstand vor der Publikationsintegration. Die spätere GitHub-Publikation
und ihr Merge besitzen eigene Commit-IDs. Die wissenschaftlichen Bytes und
historischen Laufbelege werden hierfür nicht nachträglich umgeschrieben.
Auch die internen Vorversiegelungs-Audits behalten ihren ausdrücklich
gekennzeichneten damaligen Zeitstand.

Die bestehenden GitHub-Workflows prüfen Repository-Integration und ihre
bisherigen Referenzen. Sie werden nicht als automatische erneute Ausführung
der neuen Randkartenstudie ausgegeben. Die tatsächlichen CI-, Merge- und
Pages-Ergebnisse werden nach ihren GitHub-Läufen gesondert kontrolliert.

## 4. Auslieferung und Prüfsummen

| Gegenstand | SHA-256 |
| --- | --- |
| [HTML-Bericht](../native_gemischte_randkarte_v0_1/CST_DUST_Gemischte_Randkarte.html) | `e5695a7b68956f0e1eb01a9d36e0f84b662a0dfaac0f1cfce5baf7553e25802b` |
| [Original-Prüfpaket](../packages/CST_DUST_Gemischte_Randkarte_Pruefpaket.zip), 4.612.599 Bytes | `55febb55c6f5de35e041a188dceec2a97fc4fd39e82223b5a65d4858a2ee10f5` |
| [Tatsächlicher Auslieferungsnachweis](CST_DUST_Gemischte_Randkarte_Validierung.json), 15.927 Bytes | `3597f7cc03e28737f0e1355779788bc70ffa2400b34b302f62c83a5b39c732cd` |
| [Studienmanifest](../native_gemischte_randkarte_v0_1/SHA256SUMS) | `cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38` |
| [Deterministische Prüfreferenz](../native_gemischte_randkarte_v0_1/Validierung.json) | `f182b8a3eef1235b04b198afb6ff615decdb76848707b421190029357c20daa9` |
| [Vollständiger Vergleich](../native_gemischte_randkarte_v0_1/audit_unabhaengig/Vergleichsregister.json) | `69675301801a9011030dff634f6d18a7f9f219682235ccc5f1f2fd6d273db47d` |

## 5. Vorbereiteter nächster Auftrag

Der [Sechs-Argumente-Vertrag](../native_gemischte_randkarte_v0_1/Anschlussvertrag.md)
bleibt **NEXT_CONTRACT_NOT_RUN**. Er betrifft die lokale Abhängigkeit von
`q=(w7,w8,w9,w10,tau,W)` bei festem frühen mathematischen Datenpaket.
Wegen `D_q u=-G_u^(-1) G_q` genügt eine Rangprüfung von G_q.
Je Ordnung wird ein deterministischer generischer Rangzeuge vor der
Intervallauswertung fixiert; vorgesehen sind anschliessend höchstens 32
einmalige Bewertungen auf genau den gepinnten letzten archivierten Zustandsboxen.
Generischer Polynomrang allein beweist keinen Rang auf dem stationären Zweig.
Nullhaltige Zeugenintervalle bleiben OPEN; keine Ersatzminor-Suche, neuen
Nullstellen, Bildschnitte, Skalen oder gemeinsamen Präparationen werden erlaubt.
