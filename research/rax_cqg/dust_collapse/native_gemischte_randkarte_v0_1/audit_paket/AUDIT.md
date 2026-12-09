# Unabhängiger Vorversiegelungs-Audit: gemischte Randkarte

Stand: 9. Dezember 2026, Europe/Zurich. Getrennter interner Audit; keine externe Replikation und kein formaler Beweisassistent.

**Ergebnis: PASS für Herkunft, wissenschaftlichen Umfang, statischen Code- und Registervergleich sowie Berichtstruktur. Keine offenen Blocker für die Versiegelung.** Dieser Bericht hält ausdrücklich den Zustand **vor** dem Erzeugen der endgültigen Validierungsreferenz, des Studienmanifests und des ZIP-Pakets fest. Die beiden tatsächlichen vollständigen Replays sind zu diesem historischen Zeitpunkt **NOT_RUN**. Ihre späteren Lauf- und Paketaudits werden außerhalb des versiegelten Studienordners gespeichert; dieser Bericht wird dafür nicht nachträglich verändert.

## 1. Auftrag und Prüfgrundlage

Der veröffentlichte Anschlussvertrag der Blocknormstudie wurde vollständig gelesen. Ausgang ist Commit `f330e163ec69ea144f2d42253ccb54fbdcf57520`, PR #467. Die neue Studie führt ausschließlich die dort festgelegte symbolische gemischte mathematische Randkarte für N25 und N26 aus.

Der Audit umfasst den unabhängigen Byte- und Inventarvergleich der Quellen, den statischen Review der wissenschaftlichen Implementierungen und ihrer getrennten Erstversiegelung, den vollständigen Vergleich der gespeicherten Familienregister, die Datenbilanz und mathematischen Aussagegrenzen sowie Reproduktions-, Berichts- und Paketcode. Die wissenschaftlichen Rekonstruktionen werden durch Hauptrechnung, unabhängige Fraction-Rechnung und getrennte Theorieprüfung belegt. Dieser Paketaudit hat keinen zusätzlichen wissenschaftlichen Vollreplay gestartet und setzt dessen späteren Erfolg nicht voraus.

## 2. Herkunft und Eingangsversiegelung

**PASS.** Der Quellensnapshot enthält genau dieselben 164 regulären Dateien und sämtliche Bytes wie die versiegelte veröffentlichte Blocknormstudie. Die 163 ursprünglichen Manifesteinträge sind gültig. Es gibt keine symbolischen Links. Das neue Quellenregister nennt exakt diese 164 Pfade und Hashes ohne zusätzliche oder fehlende Einträge und referenziert korrekt den Ausgangscommit und PR #467.

| Gegenstand | Unabhängig bestätigter SHA-256 |
| --- | --- |
| Vorstudienmanifest | `8768281c6d28fc70edf2d47f7a2a371d446e2198b5c88936c80ffe53877acdfd` |
| Vorstudienreferenz | `df5f5ef85c92351736cb79e8a8495270048273c24a795862cf380f8c46d39073` |
| Veröffentlichter Anschlussvertrag | `cd7bc66c753e1034eed669180cbf9f03414bc8eb4182826d9d39b0ebd0af8881` |
| Neues Quellenregister | `c5431cfa90ecb73cc8bb81484860fc3b2d3f86fe74828aee8279cd6307def5c3` |
| Vorab festgelegter Ausführungsplan | `de024efff0329c5004d3c137b461e217ac0ccdc54cec58f2e5f015f9ad2d3153` |

`PLAN.sha256` stimmt mit dem Plan überein. Der Plan wahrt den veröffentlichten symbolischen Auftrag. Seine lokale Vorabfestlegung wird nicht als externe oder blinde Präregistrierung bezeichnet.

## 3. Tatsächliche Systeme, Unabhängigkeit und Register

**PASS.** Die Hauptimplementierung rekonstruiert die vollständige unveränderte Wirkung und deren Ableitungen aus den gepinnten Rohdaten. Die unabhängige Implementierung verwendet eigene dünn besetzte Polynome mit Fraction-Koeffizienten, eigene Ableitungen und eine direkte Kantenrechnung. Sie importiert weder die neue Hauptimplementierung noch deren Ergebnis als Herleitungsgrundlage. Beide Implementierungen bewahren die festgelegten Variablenrollen, die sechs bisherigen Kernänderungen und das Nullstratum.

Die tatsächlichen gemischten Systeme besitzen 32 beziehungsweise 34 Gleichungen und Unbekannte. Die Innenblöcke umfassen 28 beziehungsweise 30 ursprüngliche Unbekannte; die vier späten Uhren kommen als weitere Unbekannte hinzu. Die vollständigen Jacobians enthalten 1024 beziehungsweise 1156 Einträge, zusammen 2180, davon 272 beziehungsweise 317 nicht identisch null. Die Ableitungen nach jeweils 18 Eingaben enthalten 576 beziehungsweise 612 Einträge, zusammen 1188. Die gesamten 66 Gleichungen sind höchstens quadratisch.

Der separate Vergleich arbeitet über vollständige kanonische rationale Termlisten einschließlich Nullzellen, Variablenrollen, Zeilen und Spalten. Der unabhängig gelesene und vollständig verglichene Registerinhalt bestätigt:

- 30 Matrixregister mit 7406 Polynomzellen;
- 1666 nichtverschwindende Zellen und 5535 rationale Koeffiziententerme;
- bytegleich kanonisierte vollständige Familien mit gemeinsamem SHA-256 `80d406b3e4e542899ab8fbe04db31427b16adfca6a61715b78ece1cb369e6e71`;
- Hauptregister SHA-256 `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881`;
- unabhängiges Register SHA-256 `f2d1afb1043b7c957f56b4751ec7341e0abb39e07e319efb91af7033f6e3ef77`.

Die aktuellen Dateien stimmen mit sämtlichen Pins der beiden getrennten Erstversiegelungen überein. Der nachgelagerte Vergleich wird nicht mit der unabhängigen Herleitung vermischt. Die unabhängige Implementierung und die Hauptrechnung teilen Rohdaten und Ausgabeformat; diese Grenze ihrer internen Unabhängigkeit ist offengelegt.

## 4. Mathematische Aussagen und Datenbilanz

**PASS.** Residuenordnung und Normierung sind korrekt erhalten: `F=L Q_z`, `J=L H_zz` und `p_I=Q_e/38`. Der tatsächliche gemischte Jacobian besitzt die Blöcke `[[J,L H_zl],[H_ez/38,H_el/38]]`. Der direkte Block H_el ist null; der Schur-Block ist trotzdem der bereits zertifizierte stationäre Antwortblock B. Die Blockelimination, `det(G_u)=det(J) det(B)`, die impliziten Ableitungen und ihre Produktreihenfolge sind konsistent. Die getrennte Theorieprüfung umfasst 22 nichtkommutative Blockidentitäten.

Die 32 lokalen Karten beruhen auf den bereits vorhandenen Innen- und Randblockzertifikaten; es wurden dafür keine neuen numerischen Regularitätsgrenzen berechnet. Der Referenzkovektor wird für jeden vorhandenen Zustand separat definiert. Ein gemeinsamer N25-/N26-Kovektorwert oder ein gemeinsames Bildgebiet wird nicht unterstellt.

Die Eingabebilanz ist exakt: acht frühe Koordinaten, vier frühe Uhrkovektoren, vier späte Gewichte und zwei Terminaldaten ergeben 18 Argumente. Die frühen Gewichtskovektoren sind bereits Polynome in den frühen Uhren und keine zusätzlichen unabhängigen Eingaben. Die 344 Nullableitungen der Haupt- und Theorieprüfung sowie die 376 Nullableitungen der unabhängigen Prüfung unterscheiden sich nur durch deren zusätzlich einbezogene pbar-Plätze; README und Integration erklären diesen Zählunterschied korrekt.

Die vier Nullgewichte w15,w17,w20,w22 bleiben fest, ihre Uhren bleiben frei. tau und y7 bleiben verschiedene Argumente. Die sechs späten beziehungsweise terminalen Argumente sind im aktuellen Vertrag weiterhin Eingaben; ihre tatsächliche Unentbehrlichkeit wird hier nicht behauptet. Der neue Anschlussvertrag fixiert erst einen späteren Rangtest mit Status `NEXT_CONTRACT_NOT_RUN`.

Die lokale algebraische Umparametrisierung wird weder als globale inverse Karte noch als neues Variationsprinzip ausgegeben. Ein bei gehaltenen frühen Koordinaten konstanter linearer Randterm erzeugt keine neue freie Kovektorgleichung. Einelementige bisherige Parameterbereiche werden nicht erweitert. Aus diskreten Vorzeichenwechseln wird ohne nachgewiesenen stetigen Zweig keine Zwischengewichtssingularität geschlossen.

## 5. Referenz, Schreibschutz und achtstufige Reproduktion

**PASS für die statisch geprüfte Ausführungsgestaltung.** `alles_pruefen.py --write-reference` erzeugt nur eine deterministische erwartete Referenz. Der Datensatz trägt `DETERMINISTIC_REFERENCE_FOR_READ_ONLY_REPLAY`; die Kommandoausgabe kennzeichnet ausdrücklich `full_replay: NOT_RUN_BY_THIS_COMMAND`. Die Referenz enthält erwartete Stufenresultate und Artefakthashes, aber keinen behaupteten beobachteten Vollreplay.

Der normale Lauf verlangt ein vollständiges Manifest, kontrolliert dessen exakte Mitgliedschaft und sämtliche Inhaltsbytes und führt anschließend acht Stufen aus:

1. die 164 Quellen und den veröffentlichten Vertrag;
2. die vollständige unveränderte vorherige Blocknorm- und Randantwortstudie;
3. die beiden tatsächlichen symbolischen gemischten Systeme;
4. die unabhängige Fraction- und Kantenrechnung;
5. den vollständigen Vergleich nach getrennten Erstversiegelungen;
6. die getrennte Blocktheorie und Variationsprüfung;
7. Integration, lokale Regularität, Datenbilanz und Grenzen;
8. den vollständigen HTML-Bericht und seine lokalen Links.

Erst nach dem erfolgreichen Abschluss aller Stufen, der bytegleichen Referenzrekonstruktion und den abschließenden Prüfungen erscheint der beobachtete Status `READ_ONLY_ALL_EIGHT_STAGES` mit PASS. Vorher-/Nachhervergleiche umfassen Dateimenge, Bytes und Änderungszeiten einschließlich des Manifests. Bytecode-Erzeugung wird abgeschaltet; symbolische Links, Bytecode-Artefakte, doppelte Manifestpfade und unsichere relative Pfade werden verworfen. Optimierte Python-Ausführung mit deaktivierten Assertions ist ausgeschlossen.

Die neuen Schreibmodi verweigern Änderungen an einer bereits versiegelten Studie. Der im Review festgestellte fehlende Schutz im Theorie-Schreibpfad wurde ergänzt und abschließend im Quelltext überprüft: Die Siegelprüfung liegt sowohl vor der Berechnung als auch vor jedem Dateischreiben. Das wissenschaftliche Theorieregister blieb dabei unverändert.

## 6. Bericht und Links

**PASS für Inhalt, Struktur und Quelltext.** Die Zahlen und Grenzen des README stimmen mit den Registern überein. Der Renderer übernimmt dessen vollständigen Text. Der HTML-Bericht hat 17348 Bytes und SHA-256 `e5695a7b68956f0e1eb01a9d36e0f84b662a0dfaac0f1cfce5baf7553e25802b`. Unabhängiges HTML-Parsing bestätigt korrekt geschlossene Struktur, genau eine Hauptüberschrift, zwei Tabellen und eindeutige Anker; ausführbare Fremdskripte sind nicht vorhanden.

Alle 12 unterschiedlichen lokalen HTML-Linkziele und 17 lokalen Markdown-Linkvorkommen wurden am Vorversiegelungsstand geprüft. Einzig die erst anschließend erzeugte `Validierung.json` fehlt erwartungsgemäß als Linkziel. Das endgültige `SHA256SUMS` ist zu diesem Zeitpunkt ebenfalls noch nicht erzeugt. Die abschließende Lesestufe verlangt nach der Versiegelung sämtliche tatsächlichen Berichtlinkziele.

Die visuelle Browserprüfung ist **NOT_RUN**. Der HTML-Bericht und die Qualitätssicherung weisen dies ausdrücklich aus. Struktur- und Quelltextkontrolle werden nicht als visuelle Browserprüfung bezeichnet.

## 7. Paketbildung und noch ausstehende beobachtete Nachweise

**PASS für den statischen Paketcode.** Der Paketbau verlangt eine bytegleich passende Referenz und erzeugt das Manifest über alle Studiendateien außer dem Manifest selbst. Das ZIP liegt außerhalb der Studie. Dateireihenfolge, Zeitstempel, Kompression und reguläre Dateirechte sind festgelegt. Bereits existierende Ausgabepakete werden nicht überschrieben. Der Paketcode kontrolliert Mitgliedschaft ohne Duplikate, CRC und sämtliche Archivbytes gegen die versiegelten Quellen. Seine Ausgabe bezeichnet den wissenschaftlichen Vollreplay ausdrücklich als `NOT_RUN_BY_THIS_COMMAND`.

Im hier geprüften Zustand sind 195 reguläre Dateien vorhanden: 164 Quellen und 31 neue Dateien. Durch die noch zu erzeugenden Dateien `Validierung.json` und `SHA256SUMS` werden 197 Dateien und 196 Manifest-Einträge erwartet. Diese Erwartung ist kein bereits beobachteter Paketbefund.

Nach der Versiegelung sind separat und außerhalb dieses Ordners zu dokumentieren:

- tatsächlicher vollständiger lesender Replay im versiegelten Original;
- tatsächlicher vollständiger lesender Replay aus einer frisch entpackten ZIP-Kopie;
- unabhängiger Vergleich von Manifest, ZIP-Pfaden, CRC, Dateiattributen und sämtlichen Inhaltsbytes;
- Prüfung beider tatsächlicher Laufbelege einschließlich Referenz- und Manifestbezug sowie unveränderter Dateimenge, Bytes und Änderungszeiten.

Diese nachgelagerten Nachweise sind in diesem Vorversiegelungsbericht noch **NOT_RUN** und werden nicht durch wissenschaftliche Teilregister oder deterministische Erwartungen ersetzt.

## 8. Unveränderte Geltungsgrenzen

P3 bleibt **HOLD**. Acht Pilotradien und 60 P3-Prüfpunkte bleiben **NOT_RUN**. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**. Gemeinsame vollständige physikalische Anfangspräparation, gemeinsame N25-/N26-Bildüberlappung und globale Invertierbarkeit bleiben **NOT_PROVED**. Endliche inverse Fortsetzungsumgebungen sind nicht zertifiziert. Die Studie enthält keine neuen Wurzelsuchen, Parameterpunkte, Antwortintervalle, Bildschnitte oder numerischen Skalenwahlen.
