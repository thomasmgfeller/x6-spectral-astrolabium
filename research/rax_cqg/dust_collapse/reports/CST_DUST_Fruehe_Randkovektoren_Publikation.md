# Frühe mathematische Randkovektoren: Publikationsprüfung

Stand: **8. Dezember 2026, Europe/Zurich**.

Diese Publikation übernimmt die **102 Dateien** des abgeschlossenen
Originalpakets einschließlich `SHA256SUMS` unverändert nach
[native_fruehe_randkovektoren_v0_1/](../native_fruehe_randkovektoren_v0_1/).
Das [Original-Prüfpaket](../packages/CST_DUST_Fruehe_Randkovektoren_Pruefpaket.zip)
wird bytegleich veröffentlicht. Dieser gesonderte Publikationshinweis und der
[Auslieferungsnachweis](CST_DUST_Fruehe_Randkovektoren_Validierung.json) liegen
außerhalb des versiegelten Studienverzeichnisses. Ergänzungen der
Repository-Übersichten und Quelleninventare verändern keine wissenschaftlichen
Eingaben, Auswertungen oder Ergebnisregister des Pakets.

## 1. Ausgangspunkt und abgeschlossenes Ergebnis

Ausgangspunkt ist [PR #464](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/464),
Merge-Commit
[ca2fb584f8d97ff360415f757d4aae9c004339b1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ca2fb584f8d97ff360415f757d4aae9c004339b1).
Die Studie führt dessen
[Anschlussvertrag zu frühen Randkovektoren](../native_reduzierte_verklebung_v0_1/Anschlussvertrag.md)
aus. Alle **69 Dateien der Vorstudie** sind unter
[quellen/vorstudie/](../native_fruehe_randkovektoren_v0_1/quellen/vorstudie/)
unverändert enthalten; ihr vollständiger lesender Prüflauf ist Teil der neuen
Reproduktion.

Die vollständige Darstellung steht im
[Studienbericht](../native_fruehe_randkovektoren_v0_1/README.md) und im
[eigenständigen HTML-Bericht](../native_fruehe_randkovektoren_v0_1/CST_DUST_Fruehe_Randkovektoren.html).
Das [Validierungsregister](../native_fruehe_randkovektoren_v0_1/Validierung.json)
und das [Integrationsregister](../native_fruehe_randkovektoren_v0_1/Integrationsregister.json)
halten die Fallzuordnung, exakten Beweise und Aussagegrenzen fest.

**Alle 16 benannten N25/N26-Paare besitzen bei gemeinsamen gehaltenen
Parametern verschiedene frühe mathematische Uhrkovektoren.** Jede der vier
Uhrkomponentendifferenzen ist in jedem Paar uniform von null getrennt:
**64 von 64 `UNIFORMLY_SEPARATED`**. Für die eingefrorene Orientierung
`Δp=p(N26)−p(N25)` gilt durchgehend

```text
Δp_y0 < 0,    Δp_y1 > 0,    Δp_y2 < 0,    Δp_y3 > 0.
```

Die vier frühen Gewichtskovektoren sind bei identischen frühen Uhren
hingegen durch **vier exakte algebraische Identitäten** gleich. In den
16 Paaren ergeben sich daraus 64 benannte Komponentengleichheiten
`EXACT_EQUAL`; ihre Begründung ist keine Intervallsubtraktion.

| Geprüfter Gegenstand | Ergebnis |
| --- | --- |
| Vollständige symbolische Randableitungen | 36 Komponenten, 18 je Ordnung |
| Ursprüngliche uniforme Vollzertifikate | 32 von 32 reproduziert |
| Genau fünf sichere Bildschnitte je Fall | 160 Schritte: 115 neue erlaubte und 45 historische |
| Rationale Kovektoreinschließungen | 576 Komponentenintervalle |
| Gepaarte frühe Uhrdifferenzen | 64 von 64 uniform getrennt, in 16 von 16 Paaren |
| Frühe Gewichtskovektoren | Vier strukturelle Identitäten, in allen Paaren exakt gleich |
| Zweiter unabhängiger Rechenweg | Alle 576 Komponentenintervalle, 64 gekürzten Differenzen und 160 Radius-Schritte stimmen exakt überein |

Die Aussage gilt für N25/N26, heavy/light und `m=20,...,27` bei
`W=2^(−m)`. Für **jedes gemeinsame gehaltene Parameter-Tupel** in der
jeweiligen ursprünglichen Box werden die beiden zertifizierten vollständigen
stationären Lösungen miteinander verglichen. Gemeinsame gehaltene Terme
werden vor der Intervallauswertung exakt gekürzt. Die verbleibende
Einschließung über `X25×X26×P` umfasst insbesondere beide Lösungen zu
demselben Parameter-Tupel aus P. Eine statistische Unabhängigkeitsannahme
wird nicht eingeführt.

## 2. Normierung und kleinste zertifizierte Abstandsschranke

Der mathematische Randkovektor ist durch `p_b=−d_b S_on` definiert. Mit
`Q(y,w)=−38 S(sy,w)` und gemeinsamem, während der Variation festgehaltenem
`s>0`, `s²=2/(19a)`, gilt

```text
p_y = (∂Q/∂y)/38,    p_w = (∂Q/∂w)/38,    p_T = p_y/s.
```

Die vollständige freie Stationarität rechtfertigt die explizite
Randableitung durch den Hüllensatz. Die Uhren an den vier festen
Nullgewichten bleiben freie Variablen. `τ` und `y7` werden als getrennte
Randargumente differenziert, auch wenn beide archiviert den Wert 2 haben.
Die vollständige Uhrverschiebungsidentität liefert auf dem stationären Zweig

```text
Σ_(i∈{0,1,2,3}) p_yi + Σ_(i∈{7,8,9,10}) p_yi + p_τ = 0.
```

Die kleinste der berechneten sicheren unteren Abstandsschranken stammt aus
**light, m=27, Komponente y3**. Ihr exakter rationaler Wert ist größer als die
nach unten gerundete Schranke

\[
\delta=0{,}000000054604921204
=5{,}4604921204\times10^{-8}>0.
\]

Damit liegen sämtliche 64 tatsächlichen Differenzbeträge in der angegebenen
`p_y`-Normierung auf ihren benannten Parametergebieten oberhalb dieser
gemeinsamen Schranke. In den nativen Uhrvariablen lautet die entsprechende
Schranke **δ/s** für dieselbe positive Skala. Ein numerischer Wert für a oder
s wurde nicht gewählt. Zertifiziert wird eine untere Intervallschranke; das
exakte Minimum der tatsächlichen stationären Differenzen wurde nicht
bestimmt. Die vollständigen Bruchendpunkte stehen im
[Intervallregister](../native_fruehe_randkovektoren_v0_1/audit_intervalle/Intervallregister.json).

## 3. Unveränderte Artefakte und Prüfsummen

Die Publikationsprüfung bestätigt eindeutige ZIP-Mitgliedschaft, ZIP-CRC,
alle **102 Inhaltsdateien** und alle **101 Einträge** des Paketmanifests.
Die ZIP-Mitglieder und das versiegelte Studienverzeichnis stimmen bytegenau
überein. Die eingebetteten Vorstudiendateien behalten ihre ursprünglichen
Inhalte und Herkunftsnachweise.

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-Prüfpaket, 102 Archivmitglieder | 2059629 | `99fc1670a4b9502d71ddc7e9bf81e68d2e0a453b4fdb81d45e63268abda71c45` |
| Eigenständiger HTML-Bericht | 32903 | `d427e3c7cac1e13aa188b7fc6bbb48093b9da6d251e8fdc0f12e45436d23f759` |
| Studien-Validierung `Validierung.json` | 15818 | `5271d8643c062b1082f7a944a247889ce49b516c9af6b2456a3eee5cacbb2e26` |
| Gesonderter Auslieferungsnachweis | 17560 | `2d4523e88c6af0138dd822cf9b8c42b60c70f843f787de31db1081457c7c83f6` |

`LICENSE`, `NOTICE`, der interne Prüfplan, sämtliche Register und die
vollständigen ursprünglichen Quellen bleiben erhalten. Der Prüfplan wurde
nach der Quellensichtung und vor der neuen numerischen Ergebnisauswertung
mit SHA-256 festgehalten. Er wird nicht als externe oder blinde
Präregistrierung bezeichnet.

## 4. Tatsächlich ausgeführte Reproduktion

Eine **frisch entpackte Kopie des unveränderten Original-ZIP** wurde unter
Python **3.12.16**, SymPy **1.14.0** und mpmath **1.3.0** bei aktiven
Assertions vollständig mit dem gewöhnlichen lesenden Aufruf reproduziert:

```sh
python3 -B alles_pruefen.py
```

Der frische Wiederholungslauf endete am 8. Dezember 2026 um 15:54 Uhr Zürich
mit **Exit 0** und benötigte **123,091 Sekunden**. Der gesonderte
[Auslieferungsnachweis](CST_DUST_Fruehe_Randkovektoren_Validierung.json)
protokolliert diesen Lauf. Dateimitgliedschaft, Inhaltsbytes und
Änderungszeitstempel in Nanosekunden blieben für das vollständige Paket
unverändert. Der Standardprüfer kontrolliert die Quellen und das versiegelte
Dateiinventar und reproduziert Vorstudie, Theorie, Hauptintervalle,
unabhängige Gegenprüfung, Integration und HTML-Bericht.

Vom Repository-Stamm aus lautet der Aufruf nach Installation der im Paket
genannten Abhängigkeiten:

```sh
python3 -B research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/alles_pruefen.py
```

Der unabhängige Intervallprüfer liest die gepinnten JSON-Daten und
implementiert Intervallarithmetik, Residuen, Jacobians und Wirkungspolynome
erneut. Er importiert keine wissenschaftlichen Python-Implementierungen der
Vorstudie oder der anderen neuen Rollen. Eine eigene rationale
Polynomdarstellung bestätigt zusätzlich die 36 symbolischen Randableitungen
und die vier gekürzten Uhrdifferenzpolynome. Fünf gezielte Fehlerkontrollen
erkennen einen falschen Normierungsfaktor, ein umgekehrtes Vorzeichen, die
weggelassene Terminaluhr, eine veränderte Radiuskomponente und einen
veränderten gemeinsamen Parameterendpunkt.

Diese getrennten Implementierungen sind **interne rechnerische
Gegenprüfungen**, keine Replikation durch eine externe Forschungsgruppe und
keine Verifikation mit einem Beweisassistenten. Die 576 punktweisen
Ableitungskontrollen des Hauptprüfers ergänzen die Implementierungsprüfung;
die wissenschaftlichen Aussagen stützen sich auf die vollständigen rationalen
Boxeinschließungen.

Der eigenständige HTML-Bericht enthält keine externen Darstellungsressourcen
und keine Skripte. Seine Quellenübernahme, Struktur, Tabellen, Anker und
lokalen Begleitlinks wurden geprüft. Eine zusätzliche visuelle
Browserprüfung wurde nicht ausgeführt und wird nicht behauptet.

Die hier dokumentierten Reproduktionen sind von den GitHub-Prüfungen der
Repository-Integration zu unterscheiden. Dieser Hinweis nimmt keinen Erfolg
späterer CI- oder Bereitstellungsläufe vorweg; deren Status ist am zugehörigen
Pull Request gesondert zu prüfen.

## 5. Wissenschaftliche Aussagegrenzen

Der endliche Trennungsbefund zeigt: **Gleiche gehaltene frühe Koordinaten
gewährleisten in diesen Archivfällen keine Gleichheit des um die
mathematischen Uhrkovektoren ergänzten frühen Randdatensatzes.** Der
gehaltene Kragen enthält weiterhin frühe und späte Daten. Die Rechnung bleibt
ein vollständig stationäres Randwertproblem; sie liefert keine allein aus
frühen Daten bestimmte retardierte Entwicklung und keinen physikalischen
Akausalitätsnachweis.

Die beiden Kerne werden weiterhin getrennt beurteilt. Die sechs alten
Änderungen von `archived_pairs` bleiben Modellannahmen. Die 32 früheren
`pure_BD`-Archivboxen bleiben ausgeschlossen; die positiven Zertifikate des
modifizierten Kerns wählen ihn nicht zum physikalisch richtigen CST-Kern.
Die Wörter heavy und light bezeichnen die übernommenen Archivfamilien und
führen keine neue physikalische Masseneichung ein.

Andere Boxen oder Ordnungen, Zwischenwerte der acht diskreten
Terminalgewichte, `W=0` und ein kontinuierlicher Grenzübergang wurden nicht
zertifiziert. Ebenso wenig wurde eine gemeinsame vollständige physikalische
Anfangspräparation, ein physikalisches Skalarprodukt, ein physikalischer
Randimpuls oder Materietransfer hergeleitet. Ein Kollapsversuch oder ein
Nachweis der Singularitätsauflösung wurde nicht ausgeführt.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls und Materietransfer NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED; retardierte Dynamik
NOT_DERIVED.**

## 6. Genau begrenzter nächster Anschluss

Der neue [Anschlussvertrag](../native_fruehe_randkovektoren_v0_1/Anschlussvertrag.md)
betrifft den mathematischen Randantwortoperator und die Unabhängigkeit
früher Randdaten. Auf denselben 32 gefrorenen Archivzweigen sollen der
vollständige Schur-Operator hergeleitet und ausschließlich sein 4×10-Block
der frühen Uhrreaktionen gegenüber späteren und terminalen Argumenten
rational eingeschlossen werden. Das Budget benennt genau neun Neumann-Terme
mit Restschranke sowie einen vorab festen 4×4-Minor je Fall. Weitere
Bildschnitte, neue Nullstellen und eine nachträgliche Minorenwahl sind nicht
vorgesehen.

Dieser Auftrag ist **NEXT_CONTRACT_NOT_RUN** und gehört nicht zu den hier
veröffentlichten Rechenergebnissen. Auch ein späterer Rangnachweis würde nur
eine lokale mathematische Aussage liefern; eine physikalische
Anfangswerttheorie oder zusätzliche zulässige Parameterfreiheit folgt daraus
nicht automatisch.
